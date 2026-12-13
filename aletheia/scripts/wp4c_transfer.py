"""WP4c: does the learned predictive geometry transfer to a second platform?

Platform B shares no control with platform A (different gate set, noise and
readout).  We reuse A's learned latent dynamics F and outcome decoder D,
frozen, and train only (i) an action encoder for B's controls, (ii) the
initial latent state and (iii) a per-context readout bias (6 numbers).
Compared, at equal data budgets, with an RSSM trained from scratch on B and
with gate-set tomography on B.

    PYTHONPATH=src python scripts/wp4c_transfer.py
"""
from __future__ import annotations

import json
import time
from pathlib import Path

import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as Fn

from aletheia import models as Mo
from aletheia.platforms import platform_A, platform_B

torch.set_default_dtype(torch.float64)


class TransferModel(nn.Module):
    kind = "transfer"

    def __init__(self, core: Mo.LatentWorldModel, n_types: int, act_dim=32):
        super().__init__()
        self.core = core
        for p in self.core.parameters():
            p.requires_grad_(False)
        self.act = Mo.ActionEncoder(n_types, act_dim)
        self.z0 = nn.Parameter(core.z0.detach().clone())
        self.bias = nn.Parameter(torch.zeros(core.n_ctx, core.n_out))

    def logp(self, types, params, lengths):
        B, L = types.shape
        a = self.act(types, params)
        z = self.z0.expand(B, -1)
        zs = [z]
        for t in range(L):
            nz = z + self.core.F(torch.cat([z, a[:, t]], -1))
            z = torch.where((t < lengths)[:, None], nz, z)
            zs.append(z)
        z = torch.stack(zs, 1)
        logits = self.core.D(z).view(*z.shape[:-1], self.core.n_ctx, self.core.n_out) + self.bias
        return Fn.log_softmax(logits, -1)

    def aux_loss(self, *a):
        return torch.zeros(())

    def parameters(self, recurse=True):  # only trainable ones go to the optimiser
        return (p for p in super().parameters(recurse) if p.requires_grad)


def subset(d, n):
    return {k: (v[:n] if torch.is_tensor(v) and v.shape[0] == d["types"].shape[0] else v) for k, v in d.items()}


def main():
    torch.set_num_threads(2)
    A, B = platform_A(), platform_B()
    dB = torch.load(Path("results/wp2/B/data.pt"))
    out = Path("results/wp4")
    out.mkdir(parents=True, exist_ok=True)
    res = {"budgets": {}}
    for n in (50, 200, 1000):
        tr = subset(dB["train"], n)
        row = {}
        steps = 1500
        for seed in (0, 1):
            core = Mo.LatentWorldModel(len(A.gate_names), 3, 2, zdim=16)
            core.load_state_dict(torch.load(Path("results/wp2/A/models") / f"rssm_seed{seed}.pt"))
            tm = TransferModel(core, len(B.gate_names))
            t0 = time.time()
            Mo.train(tm, tr, steps=steps, lr=3e-3, seed=seed, verbose=False)
            row[f"transfer_from_A_seed{seed}"] = {t: Mo.evaluate(tm, dB[t])["excess_nll"] for t in ("test_id", "test_long")}
            row[f"transfer_from_A_seed{seed}"]["trainable_params"] = sum(p.numel() for p in tm.parameters())
            sc = Mo.LatentWorldModel(len(B.gate_names), 3, 2, zdim=16)
            Mo.train(sc, tr, steps=steps, lr=2e-3, seed=seed, verbose=False)
            row[f"scratch_seed{seed}"] = {t: Mo.evaluate(sc, dB[t])["excess_nll"] for t in ("test_id", "test_long")}
            row[f"scratch_seed{seed}"]["trainable_params"] = Mo.n_params(sc)
        tomo = Mo.AffineTomography(B)
        Mo.train(tomo, tr, steps=800, lr=1e-2, verbose=False)
        Mo.lbfgs_polish(tomo, tr)
        row["tomography"] = {t: Mo.evaluate(tomo, dB[t])["excess_nll"] for t in ("test_id", "test_long")}
        # control: a randomly initialised frozen core (is it the learned geometry that helps?)
        rnd = Mo.LatentWorldModel(len(A.gate_names), 3, 2, zdim=16)
        tr_rand = TransferModel(rnd, len(B.gate_names))
        Mo.train(tr_rand, tr, steps=steps, lr=3e-3, seed=0, verbose=False)
        row["random_frozen_core"] = {t: Mo.evaluate(tr_rand, dB[t])["excess_nll"] for t in ("test_id", "test_long")}
        res["budgets"][n] = row
        print(n, json.dumps({k: round(v["test_id"], 4) for k, v in row.items()}), flush=True)
        (out / "wp4c_transfer.json").write_text(json.dumps(res, indent=1))


if __name__ == "__main__":
    main()
