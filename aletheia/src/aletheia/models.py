"""Predictive models for WP2–WP4.

Every model maps an action history to log-probabilities of basis-resolved
outcomes for every prefix and every measurement context:
    logp(types (B,L), params (B,L), lengths (B,)) -> (B, L+1, n_ctx, n_out)

Learned models receive no physics: only action type ids, a raw scalar
parameter, context ids and outcome counts.  The tomography baseline is the
"standard physics" comparator and is allowed textbook structure (linear
state space, Pauli transfer matrices, Markovian semigroups for continuous
controls) plus nominal target gates as its starting point, like GST.
"""
from __future__ import annotations

import copy
import math

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as Fn

torch.set_default_dtype(torch.float64)


def mlp(i, h, o, depth=2, act=nn.SiLU):
    layers, d = [], i
    for _ in range(depth):
        layers += [nn.Linear(d, h), act()]
        d = h
    layers.append(nn.Linear(d, o))
    return nn.Sequential(*layers)


class ActionEncoder(nn.Module):
    def __init__(self, n_types, act_dim=32, hid=64):
        super().__init__()
        self.n_types = n_types
        self.net = mlp(2 * n_types, hid, act_dim, depth=2)

    def forward(self, types, params):
        oh = Fn.one_hot(types, self.n_types).to(params.dtype)
        return self.net(torch.cat([oh, oh * params[..., None]], -1))


class LatentWorldModel(nn.Module):
    """Recurrent state-space model with deterministic belief dynamics:
        z_0 learned,  z_{t+1} = z_t + F(z_t, a_t),  y ~ Cat(D(z_t, c)).
    For a Markovian quantum system the predictive state is a deterministic
    function of the history, so no latent noise is needed; epistemic
    uncertainty comes from a seed ensemble."""

    kind = "rssm"

    def __init__(self, n_types, n_ctx, n_out, zdim=16, hid=256, act_dim=32):
        super().__init__()
        self.n_ctx, self.n_out, self.zdim = n_ctx, n_out, zdim
        self.act = ActionEncoder(n_types, act_dim)
        self.z0 = nn.Parameter(0.1 * torch.randn(zdim))
        self.F = mlp(zdim + act_dim, hid, zdim, depth=2)
        self.D = mlp(zdim, hid // 2, n_ctx * n_out, depth=2)

    def latents(self, types, params, lengths=None):
        B, L = types.shape
        a = self.act(types, params)
        z = self.z0.expand(B, -1)
        zs = [z]
        for t in range(L):
            nz = z + self.F(torch.cat([z, a[:, t]], -1))
            if lengths is not None:
                nz = torch.where((t < lengths)[:, None], nz, z)
            z = nz
            zs.append(z)
        return torch.stack(zs, 1)

    def step(self, z, types, params):
        a = self.act(types, params)
        return z + self.F(torch.cat([z, a], -1))

    def decode(self, z):
        return Fn.log_softmax(self.D(z).view(*z.shape[:-1], self.n_ctx, self.n_out), -1)

    def logp(self, types, params, lengths):
        return self.decode(self.latents(types, params, lengths))

    def aux_loss(self, types, params, lengths, mask):
        return torch.zeros(())


class JEPAWorldModel(nn.Module):
    """JEPA-style: GRU history encoder E, latent predictor P trained to match an
    EMA target encoder (stop-gradient), plus an outcome decoder so that full
    measurement distributions are preserved."""

    kind = "jepa"

    def __init__(self, n_types, n_ctx, n_out, zdim=16, hid=256, act_dim=32, ema=0.99, lam=1.0):
        super().__init__()
        self.n_ctx, self.n_out, self.zdim, self.ema, self.lam = n_ctx, n_out, zdim, ema, lam
        self.act = ActionEncoder(n_types, act_dim)
        self.gru = nn.GRU(act_dim, hid, batch_first=True)
        self.h0 = nn.Parameter(torch.zeros(hid))
        self.proj = nn.Linear(hid, zdim)
        self.P = mlp(zdim + act_dim, hid, zdim, depth=2)
        self.D = mlp(zdim, hid // 2, n_ctx * n_out, depth=2)
        self.target = None

    def _encode(self, act, gru, proj, h0, types, params):
        a = act(types, params)
        B = a.shape[0]
        out, _ = gru(a, h0.expand(1, B, -1).contiguous())
        h = torch.cat([h0.expand(B, 1, -1), out], 1)
        return proj(h), a

    def latents(self, types, params, lengths=None):
        z, _ = self._encode(self.act, self.gru, self.proj, self.h0, types, params)
        if lengths is not None:  # freeze after the end of the sequence
            idx = torch.minimum(torch.arange(z.shape[1])[None, :], lengths[:, None])
            z = torch.gather(z, 1, idx[..., None].expand(-1, -1, z.shape[-1]))
        return z

    def decode(self, z):
        return Fn.log_softmax(self.D(z).view(*z.shape[:-1], self.n_ctx, self.n_out), -1)

    def logp(self, types, params, lengths):
        return self.decode(self.latents(types, params, lengths))

    def step(self, z, types, params):
        return z + self.P(torch.cat([z, self.act(types, params)], -1))

    def _ensure_target(self):
        if self.target is None:
            self.target = [copy.deepcopy(m) for m in (self.act, self.gru, self.proj)] + [self.h0.detach().clone()]
            for m in self.target[:3]:
                for p in m.parameters():
                    p.requires_grad_(False)

    @torch.no_grad()
    def update_target(self):
        self._ensure_target()
        for tm, m in zip(self.target[:3], (self.act, self.gru, self.proj)):
            for tp, p in zip(tm.parameters(), m.parameters()):
                tp.mul_(self.ema).add_((1 - self.ema) * p)
        self.target[3].mul_(self.ema).add_((1 - self.ema) * self.h0.detach())

    def aux_loss(self, types, params, lengths, mask):
        """latent prediction loss + NLL of the predictor's decoded output is
        added by the trainer through `pred_logp`."""
        self._ensure_target()
        z, a = self._encode(self.act, self.gru, self.proj, self.h0, types, params)
        with torch.no_grad():
            zt, _ = self._encode(*self.target[:3], self.target[3], types, params)
        zhat = z[:, :-1] + self.P(torch.cat([z[:, :-1], a], -1))
        m = mask[:, 1:].to(z.dtype)[..., None]
        lat = (((zhat - zt[:, 1:]) ** 2) * m).sum() / (m.sum() * self.zdim)
        self._zhat = zhat
        return self.lam * lat

    def pred_logp(self):
        return self.decode(self._zhat)


class ClassicalFSM(nn.Module):
    """Classical finite-state stochastic model with K hidden states:
    belief b (simplex), action -> row-stochastic matrix, state -> outcome
    distribution per context.  The classical analogue of the GPT models."""

    kind = "classical"

    def __init__(self, n_types, n_ctx, n_out, K=4, hid=64):
        super().__init__()
        self.K, self.n_ctx, self.n_out, self.n_types = K, n_ctx, n_out, n_types
        self.b0 = nn.Parameter(torch.zeros(K))
        self.T = mlp(2 * n_types, hid, K * K, depth=2)
        self.E = nn.Parameter(0.5 * torch.randn(K, n_ctx, n_out))

    def logp(self, types, params, lengths):
        B, L = types.shape
        oh = Fn.one_hot(types, self.n_types).to(params.dtype)
        Tm = torch.softmax(self.T(torch.cat([oh, oh * params[..., None]], -1)).view(B, L, self.K, self.K), -1)
        b = torch.softmax(self.b0, 0).expand(B, -1)
        bs = [b]
        for t in range(L):
            nb = torch.einsum("bk,bkj->bj", b, Tm[:, t])
            b = torch.where((t < lengths)[:, None], nb, b)
            bs.append(b)
        bs = torch.stack(bs, 1)
        pe = torch.softmax(self.E, -1)
        return torch.log(torch.einsum("btk,kco->btco", bs, pe).clamp(min=1e-12))

    def aux_loss(self, *a):
        return torch.zeros(())


class AffineTomography(nn.Module):
    """Gate-set-tomography-style MLE in the Pauli transfer representation:
    discrete gates -> free PTMs (first row fixed), continuous controls ->
    exp(param * G) with a free generator, free preparation and free POVM
    effects per context.  Initialised at nominal (noise-free) targets."""

    kind = "tomography"

    def __init__(self, platform):
        super().__init__()
        P = platform
        self.d, self.n_ctx, self.n_out = P.d, len(P.contexts), P.n_out
        self.names = P.gate_names
        nom = P.meta["nominal"]
        self.disc = nn.ParameterDict()
        self.gens = nn.ParameterDict()
        for name in self.names:
            v = nom[name]
            if isinstance(v, tuple):
                self.gens[name] = nn.Parameter(torch.as_tensor(v[1])[1:].clone())
            else:
                self.disc[name] = nn.Parameter(torch.as_tensor(v)[1:].clone())
        v0 = np.zeros(P.d)
        v0[0] = 1
        # nominal |0...0>: all Z-only Pauli strings = +1
        from .platforms import pauli_labels

        for i, lab in enumerate(pauli_labels(P.n)):
            if set(lab) <= {"I", "Z"}:
                v0[i] = 1.0
        self.v0 = nn.Parameter(torch.as_tensor(v0[1:]))
        from .platforms import readout_effects

        E = np.stack([readout_effects(c, [(0.0, 0.0)] * P.n) for c in P.contexts])
        self.E = nn.Parameter(torch.as_tensor(E[:, :-1, :]).clone())  # last outcome = identity - rest

    def _full(self, rows):
        top = torch.zeros(1, self.d)
        top[0, 0] = 1
        return torch.cat([top, rows], 0)

    def action_ptms(self, types, params):
        B = types.shape[0]
        out = torch.zeros(B, self.d, self.d)
        for t, name in enumerate(self.names):
            m = types == t
            if not m.any():
                continue
            if name in self.disc:
                out[m] = self._full(self.disc[name])
            else:
                G = torch.cat([torch.zeros(1, self.d), self.gens[name]], 0)
                out[m] = torch.linalg.matrix_exp(params[m][:, None, None] * G)
        return out

    def states(self, types, params, lengths):
        B, L = types.shape
        v = torch.cat([torch.ones(1), self.v0]).expand(B, -1)
        vs = [v]
        for t in range(L):
            R = self.action_ptms(types[:, t], params[:, t])
            nv = torch.einsum("bij,bj->bi", R, v)
            v = torch.where((t < lengths)[:, None], nv, v)
            vs.append(v)
        return torch.stack(vs, 1)

    def effects(self):
        ident = torch.zeros(self.d)
        ident[0] = 1
        last = ident - self.E.sum(1)
        return torch.cat([self.E, last[:, None, :]], 1)

    def forward(self, types, params, lengths):
        return self.logp(types, params, lengths)

    def logp(self, types, params, lengths):
        v = self.states(types, params, lengths)
        p = torch.einsum("cod,btd->btco", self.effects(), v)
        return torch.log(p.clamp(min=1e-9) / p.clamp(min=1e-9).sum(-1, keepdim=True))

    def aux_loss(self, *a):
        return torch.zeros(())


class MarginalBaseline:
    kind = "marginal"

    def fit(self, data):
        c = (data["counts"] * data["mask"][..., None, None]).sum((0, 1))
        self.p = (c + 1) / (c + 1).sum(-1, keepdim=True)
        return self

    def logp(self, types, params, lengths):
        B, L = types.shape
        return torch.log(self.p).expand(B, L + 1, -1, -1)


class LastActionBaseline:
    """History-truncated lookup: outcome frequencies given the most recent
    action type (or 'no action yet'); ignores the parameter value."""

    kind = "last_action"

    def fit(self, data):
        types, lengths, counts, mask = data["types"], data["lengths"], data["counts"], data["mask"]
        n_types = int(types.max()) + 1
        key = self._keys(types, lengths)
        tab = torch.ones(n_types + 1, *counts.shape[2:])
        for k in range(n_types + 1):
            sel = (key == k) & mask
            tab[k] += counts[sel].sum(0)
        self.tab = tab / tab.sum(-1, keepdim=True)
        return self

    @staticmethod
    def _keys(types, lengths):
        B, L = types.shape
        key = torch.full((B, L + 1), types.max() + 1, dtype=torch.long)
        n = int(types.max()) + 1
        key[:, 0] = n
        key[:, 1:] = types
        return torch.where(torch.arange(L + 1)[None] <= lengths[:, None], key, key)

    def logp(self, types, params, lengths):
        key = self._keys(types, lengths).clamp(max=self.tab.shape[0] - 1)
        return torch.log(self.tab[key])


# ------------------------------------------------------------- training ----
def nll(logp, counts, mask):
    m = mask[..., None, None].to(logp.dtype)
    return -(counts * logp * m).sum() / (counts * m).sum()


def train(model, data, steps=3000, batch=256, lr=2e-3, seed=0, val=None, log_every=500, verbose=True, wd=0.0):
    torch.manual_seed(seed)
    g = torch.Generator().manual_seed(seed)
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=wd)
    sched = torch.optim.lr_scheduler.OneCycleLR(opt, max_lr=lr, total_steps=steps, pct_start=0.1)
    N = data["types"].shape[0]
    hist = []
    for it in range(steps):
        idx = torch.randint(0, N, (min(batch, N),), generator=g)
        ty, pa, le, co, ma = (data[k][idx] for k in ("types", "params", "lengths", "counts", "mask"))
        lp = model.logp(ty, pa, le)
        loss = nll(lp, co, ma)
        aux = model.aux_loss(ty, pa, le, ma)
        if getattr(model, "kind", "") == "jepa":
            loss = loss + nll(model.pred_logp(), co[:, 1:], ma[:, 1:])
        (loss + aux).backward()
        nn.utils.clip_grad_norm_(model.parameters(), 5.0)
        opt.step()
        opt.zero_grad()
        sched.step()
        if getattr(model, "kind", "") == "jepa":
            model.update_target()
        if verbose and (it % log_every == 0 or it == steps - 1):
            msg = f"  step {it:5d} loss {loss.item():.5f} aux {aux.item():.2e}"
            if val is not None:
                with torch.no_grad():
                    msg += f" val {nll(model.logp(val['types'], val['params'], val['lengths']), val['counts'], val['mask']).item():.5f}"
            print(msg, flush=True)
        hist.append(loss.item())
    return hist


def lbfgs_polish(model, data, iters=300, chunk=None):
    """Full-batch L-BFGS refinement (exact maximum likelihood) for small
    structured models such as AffineTomography."""
    opt = torch.optim.LBFGS(list(model.parameters()), lr=1.0, max_iter=iters, history_size=50,
                            line_search_fn="strong_wolfe", tolerance_grad=1e-11, tolerance_change=1e-15)

    def closure():
        opt.zero_grad()
        loss = nll(model.logp(data["types"], data["params"], data["lengths"]), data["counts"], data["mask"])
        loss.backward()
        return loss

    opt.step(closure)
    return model


def n_params(model) -> int:
    return sum(p.numel() for p in model.parameters()) if isinstance(model, nn.Module) else 0


# ----------------------------------------------------------- evaluation ----
@torch.no_grad()
def evaluate(model, data, n_bins=15) -> dict:
    lp = model.logp(data["types"], data["params"], data["lengths"])
    co, ma, pt = data["counts"], data["mask"], data["true_probs"]
    m_nll = nll(lp, co, ma).item()
    o_nll = nll(torch.log(pt.clamp(min=1e-12)), co, ma).item()
    ph = lp.exp()
    sel = ma[..., None].expand(-1, -1, ph.shape[2])
    tv = (0.5 * (ph - pt).abs().sum(-1))[sel].mean().item()
    # expected calibration error, one-vs-rest over outcomes
    p_flat = ph[sel].reshape(-1)
    f_flat = (co / co.sum(-1, keepdim=True))[sel].reshape(-1)
    bins = torch.clamp((p_flat * n_bins).long(), max=n_bins - 1)
    ece, rel = 0.0, []
    for b in range(n_bins):
        s = bins == b
        if s.sum() == 0:
            continue
        gap = (p_flat[s].mean() - f_flat[s].mean()).abs().item()
        ece += s.float().mean().item() * gap
        rel.append((p_flat[s].mean().item(), f_flat[s].mean().item(), int(s.sum())))
    return {"nll": m_nll, "oracle_nll": o_nll, "excess_nll": m_nll - o_nll, "tv_to_truth": tv, "ece": ece, "reliability": rel}
