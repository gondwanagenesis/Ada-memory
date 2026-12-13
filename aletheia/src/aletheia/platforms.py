"""Simulated measurement platforms for WP2/WP4 (Pauli-transfer representation).

A platform is a black box that takes a sequence of control actions (a type id
and one real parameter), applied to a fixed initial state, and returns counts
of basis-resolved measurement outcomes in a chosen context (measurement basis).
The learning code only ever sees (actions, context, counts).  True
probabilities and true states are stored for evaluation and probing only.

State representation: v_P = Tr(rho P) for Pauli strings P (v_I = 1); every
channel is a real 4^n x 4^n matrix (Pauli transfer matrix, PTM).
"""
from __future__ import annotations

import itertools
from dataclasses import dataclass, field

import numpy as np
import torch

from .qsim import H as Hg, I2, S as Sg, X, Y, Z, controlled, rx, ry, rz

torch.set_default_dtype(torch.float64)
PAULI = {"I": I2, "X": X, "Y": Y, "Z": Z}


def pauli_labels(n: int) -> list:
    return ["".join(p) for p in itertools.product("IXYZ", repeat=n)]


def pauli_mats(n: int) -> list:
    out = []
    for lab in pauli_labels(n):
        m = np.array([[1.0 + 0j]])
        for ch in lab:
            m = np.kron(m, PAULI[ch])
        out.append(m)
    return out


def ptm_from_superop(fn, n: int) -> np.ndarray:
    P = pauli_mats(n)
    d = len(P)
    R = np.zeros((d, d))
    for j in range(d):
        out = fn(P[j])
        for i in range(d):
            R[i, j] = np.real(np.trace(P[i] @ out)) / 2**n
    return R


def ptm_unitary(U: np.ndarray, n: int) -> np.ndarray:
    return ptm_from_superop(lambda r: U @ r @ U.conj().T, n)


def ptm_kraus(Ks: list, n: int) -> np.ndarray:
    return ptm_from_superop(lambda r: sum(k @ r @ k.conj().T for k in Ks), n)


def lindblad_generator(Hm: np.ndarray, Ls: list, n: int) -> np.ndarray:
    def L(r):
        out = -1j * (Hm @ r - r @ Hm)
        for l in Ls:
            ld = l.conj().T
            out += l @ r @ ld - 0.5 * (ld @ l @ r + r @ ld @ l)
        return out

    return ptm_from_superop(L, n)


def embed(op1: np.ndarray, q: int, n: int) -> np.ndarray:
    m = np.array([[1.0 + 0j]])
    for k in range(n):
        m = np.kron(m, op1 if k == q else I2)
    return m


def depol_ptm(p: float, qubits, n: int) -> np.ndarray:
    """Depolarise each listed qubit independently with probability p."""
    labs = pauli_labels(n)
    diag = np.ones(len(labs))
    for i, lab in enumerate(labs):
        for q in qubits:
            if lab[q] != "I":
                diag[i] *= 1 - p
    return np.diag(diag)


def readout_effects(context: str, confusion: list) -> np.ndarray:
    """E (2^n x 4^n): p(outcome s) = E[s] . v, including readout confusion."""
    n = len(context)
    labs = pauli_labels(n)
    E = np.zeros((2**n, 4**n))
    for s in range(2**n):
        sb = [int(c) for c in format(s, f"0{n}b")]
        for S in itertools.product([0, 1], repeat=n):
            lab = "".join(context[q] if S[q] else "I" for q in range(n))
            sign = np.prod([(-1) ** sb[q] for q in range(n) if S[q]]) if any(S) else 1.0
            E[s, labs.index(lab)] += sign / 2**n
    C = np.array([[1.0]])
    for (e0, e1) in confusion:  # P(1|0)=e0, P(0|1)=e1
        C = np.kron(C, np.array([[1 - e0, e1], [e0, 1 - e1]]))
    return C @ E


@dataclass
class Platform:
    name: str
    n: int
    gate_names: list            # action type names (index = type id)
    discrete: dict              # name -> PTM
    continuous: dict            # name -> (generator, fixed post-PTM, train range, test range)
    v0: np.ndarray
    contexts: list
    effects: np.ndarray         # (n_ctx, n_out, d)
    anomaly_eps: float = 0.0    # state-dependent z-precession during WAIT (1 qubit)
    meta: dict = field(default_factory=dict)

    @property
    def d(self):
        return 4**self.n

    @property
    def n_out(self):
        return 2**self.n

    # ---------------------------------------------------------------------
    def action_ptms(self, types: torch.Tensor, params: torch.Tensor) -> torch.Tensor:
        """Batched PTMs (B, d, d) for one action per batch element."""
        B = types.shape[0]
        out = torch.zeros(B, self.d, self.d)
        for t, name in enumerate(self.gate_names):
            m = types == t
            if not m.any():
                continue
            if name in self.discrete:
                out[m] = torch.as_tensor(self.discrete[name])
            else:
                G, post, *_ = self.continuous[name]
                p = params[m][:, None, None]
                out[m] = torch.as_tensor(post) @ torch.linalg.matrix_exp(p * torch.as_tensor(G))
        return out

    def _anomaly(self, v, types, params):
        if self.anomaly_eps == 0 or "WAIT" not in self.gate_names:
            return v
        m = types == self.gate_names.index("WAIT")
        if not m.any():
            return v
        # v = (1, x, y, z) for one qubit
        phi = self.anomaly_eps * params[m] * v[m, 3]
        x, y = v[m, 1].clone(), v[m, 2].clone()
        v = v.clone()
        v[m, 1] = torch.cos(phi) * x - torch.sin(phi) * y
        v[m, 2] = torch.sin(phi) * x + torch.cos(phi) * y
        return v

    def simulate(self, types: torch.Tensor, params: torch.Tensor, lengths: torch.Tensor):
        """types/params (B, L).  Returns states (B, L+1, d) for every prefix
        (prefixes beyond a sequence's length repeat its final state)."""
        B, L = types.shape
        v = torch.as_tensor(self.v0).repeat(B, 1)
        states = [v]
        for t in range(L):
            active = t < lengths
            R = self.action_ptms(types[:, t], params[:, t])
            nv = torch.einsum("bij,bj->bi", R, v)
            nv = self._anomaly(nv, types[:, t], params[:, t])
            v = torch.where(active[:, None], nv, v)
            states.append(v)
        return torch.stack(states, 1)

    def probs(self, states: torch.Tensor) -> torch.Tensor:
        """(B, T, d) -> (B, T, n_ctx, n_out)"""
        p = torch.einsum("cod,btd->btco", torch.as_tensor(self.effects), states)
        return p.clamp(min=0) / p.clamp(min=0).sum(-1, keepdim=True)

    def sample_sequences(self, n_seq: int, L_range: tuple, rng: np.random.Generator,
                         param_mode: str = "train", type_subset: list | None = None):
        Lmax = L_range[1]
        lengths = rng.integers(L_range[0], L_range[1] + 1, n_seq)
        allowed = type_subset if type_subset is not None else list(range(len(self.gate_names)))
        types = rng.choice(allowed, size=(n_seq, Lmax))
        params = np.zeros((n_seq, Lmax))
        for t, name in enumerate(self.gate_names):
            if name in self.continuous:
                lo, hi = self.continuous[name][2 if param_mode == "train" else 3]
                m = types == t
                params[m] = rng.uniform(lo, hi, m.sum())
        return torch.as_tensor(types), torch.as_tensor(params), torch.as_tensor(lengths)

    def dataset(self, n_seq, L_range, shots, rng, param_mode="train", type_subset=None):
        types, params, lengths = self.sample_sequences(n_seq, L_range, rng, param_mode, type_subset)
        states = self.simulate(types, params, lengths)
        p = self.probs(states)
        flat = p.reshape(-1, self.n_out).numpy()
        counts = np.stack([rng.multinomial(shots, q / q.sum()) for q in flat]).reshape(p.shape)
        T = types.shape[1] + 1
        mask = torch.arange(T)[None, :] <= lengths[:, None]          # valid prefixes
        return {"types": types, "params": params, "lengths": lengths, "counts": torch.as_tensor(counts, dtype=torch.float64),
                "mask": mask, "true_probs": p, "true_states": states, "shots": shots}


# ------------------------------------------------------------ platforms ----
def _wait_generator(n, T1, T2, detuning, zz=0.0):
    Hm = sum(0.5 * detuning[q] * embed(Z, q, n) for q in range(n))
    if n == 2 and zz:
        Hm = Hm + 0.25 * zz * np.kron(Z, Z)
    sm = np.array([[0, 1], [0, 0]], complex)  # |0><1|: decay towards |0>
    Ls = []
    for q in range(n):
        Ls.append(np.sqrt(1 / T1[q]) * embed(sm, q, n))
        tphi = 1 / (1 / T2[q] - 1 / (2 * T1[q]))
        Ls.append(np.sqrt(1 / (2 * tphi)) * embed(Z, q, n))
    return lindblad_generator(Hm, Ls, n)


def _rz_generator(q, n):
    """d/dθ of PTM(rz(θ)) at θ=0  (rotation generator)."""
    h = 1e-6
    return (ptm_unitary(embed(rz(h), q, n), n) - ptm_unitary(embed(rz(-h), q, n), n)) / (2 * h)


def _rx_generator(q, n):
    h = 1e-6
    return (ptm_unitary(embed(rx(h), q, n), n) - ptm_unitary(embed(rx(-h), q, n), n)) / (2 * h)


def platform_A(anomaly_eps: float = 0.0) -> Platform:
    """'Transmon-like' qubit: fixed X90/Y90 pulses with over-rotation, virtual
    RZ(θ), idle WAIT(τ) with detuning, T1, T2; asymmetric readout error."""
    n = 1
    dep = depol_ptm(0.003, [0], n)
    disc = {
        "X90": dep @ ptm_unitary(rx(np.pi / 2 * 1.03), n),
        "Y90": dep @ ptm_unitary(ry(np.pi / 2 * 0.98), n),
        "H": dep @ ptm_unitary(Hg, n),
    }
    cont = {
        "RZ": (_rz_generator(0, n), np.eye(4), (0.0, np.pi), (np.pi, 2 * np.pi)),
        "WAIT": (_wait_generator(n, [60.0], [35.0], [0.25]), np.eye(4), (0.0, 6.0), (6.0, 18.0)),
    }
    names = ["X90", "Y90", "H", "RZ", "WAIT"]
    v0 = np.array([1, 0, 0, 0.98])
    ctx = ["X", "Y", "Z"]
    eff = np.stack([readout_effects(c, [(0.02, 0.06)]) for c in ctx])
    nominal = {"X90": ptm_unitary(rx(np.pi / 2), n), "Y90": ptm_unitary(ry(np.pi / 2), n), "H": ptm_unitary(Hg, n),
               "RZ": ("gen", _rz_generator(0, n)), "WAIT": ("gen", np.zeros((4, 4)))}
    return Platform("A", n, names, disc, cont, v0, ctx, eff, anomaly_eps, meta={"nominal": nominal})


def platform_B() -> Platform:
    """'Spin-like' qubit: continuous RX(θ), fixed Y90, strong dephasing,
    opposite detuning, symmetric readout error.  Shares no action with A."""
    n = 1
    dep = depol_ptm(0.006, [0], n)
    disc = {"Y90": dep @ ptm_unitary(ry(np.pi / 2), n), "S": dep @ ptm_unitary(Sg, n)}
    cont = {
        "RX": (_rx_generator(0, n), dep, (0.0, np.pi), (np.pi, 2 * np.pi)),
        "WAIT": (_wait_generator(n, [800.0], [12.0], [-0.4]), np.eye(4), (0.0, 6.0), (6.0, 18.0)),
    }
    names = ["Y90", "S", "RX", "WAIT"]
    v0 = np.array([1, 0, 0, 0.95])
    ctx = ["X", "Y", "Z"]
    eff = np.stack([readout_effects(c, [(0.04, 0.04)]) for c in ctx])
    nominal = {"Y90": ptm_unitary(ry(np.pi / 2), n), "S": ptm_unitary(Sg, n),
               "RX": ("gen", _rx_generator(0, n)), "WAIT": ("gen", np.zeros((4, 4)))}
    return Platform("B", n, names, disc, cont, v0, ctx, eff, meta={"nominal": nominal})


def platform_C() -> Platform:
    """Two coupled qubits: local X90/Y90, RZ(θ) on each, CZ, idle with ZZ crosstalk."""
    n = 2
    d1 = lambda q: depol_ptm(0.003, [q], n)
    cz = controlled(Z)
    disc = {
        "X90_0": d1(0) @ ptm_unitary(embed(rx(np.pi / 2 * 1.02), 0, n), n),
        "X90_1": d1(1) @ ptm_unitary(embed(rx(np.pi / 2 * 0.99), 1, n), n),
        "Y90_0": d1(0) @ ptm_unitary(embed(ry(np.pi / 2), 0, n), n),
        "Y90_1": d1(1) @ ptm_unitary(embed(ry(np.pi / 2), 1, n), n),
        "CZ": depol_ptm(0.015, [0, 1], n) @ ptm_unitary(cz, n),
    }
    cont = {
        "RZ_0": (_rz_generator(0, n), np.eye(16), (0.0, np.pi), (np.pi, 2 * np.pi)),
        "RZ_1": (_rz_generator(1, n), np.eye(16), (0.0, np.pi), (np.pi, 2 * np.pi)),
        "WAIT": (_wait_generator(n, [60.0, 45.0], [35.0, 30.0], [0.2, -0.15], zz=0.12), np.eye(16), (0.0, 6.0), (6.0, 18.0)),
    }
    names = ["X90_0", "X90_1", "Y90_0", "Y90_1", "CZ", "RZ_0", "RZ_1", "WAIT"]
    v0 = np.zeros(16)
    labs = pauli_labels(2)
    v0[labs.index("II")] = 1
    v0[labs.index("ZI")] = 0.98
    v0[labs.index("IZ")] = 0.97
    v0[labs.index("ZZ")] = 0.98 * 0.97
    ctx = [a + b for a in "XYZ" for b in "XYZ"]
    eff = np.stack([readout_effects(c, [(0.02, 0.05), (0.03, 0.06)]) for c in ctx])
    nominal = {"X90_0": ptm_unitary(embed(rx(np.pi / 2), 0, n), n), "X90_1": ptm_unitary(embed(rx(np.pi / 2), 1, n), n),
               "Y90_0": ptm_unitary(embed(ry(np.pi / 2), 0, n), n), "Y90_1": ptm_unitary(embed(ry(np.pi / 2), 1, n), n),
               "CZ": ptm_unitary(cz, n), "RZ_0": ("gen", _rz_generator(0, n)), "RZ_1": ("gen", _rz_generator(1, n)),
               "WAIT": ("gen", np.zeros((16, 16)))}
    return Platform("C", n, names, disc, cont, v0, ctx, eff, meta={"nominal": nominal})
