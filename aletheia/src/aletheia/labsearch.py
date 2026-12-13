"""Fast classical tracking of the six-qubit lab for protocol search (WP3).

Every action in the search alphabet maps computational basis states to basis
states (X, CX, SWAP, observer dynamics V / V^dagger) or is a computational-
basis channel (MEAS, RESET).  Starting from the two-branch state after step 3,
the lab is therefore described exactly by one 6-bit string per branch, per
observer program, plus a flag recording whether branch-distinguishing
information has been irreversibly discarded.  Candidates found this way are
re-verified with the density-matrix simulator in qsim/lab6.
"""
from __future__ import annotations

import numpy as np

from . import lab6
from .lab6 import A, F, M, N, P, Q, R
from .qsim import DensityMatrix, Op, Statevector, inverse, op

NAMES = "QRFAMP"


def bitmask(q: int) -> int:
    return 1 << (N - 1 - q)


def build_alphabet(include_swap=False, include_channels=True) -> list:
    acts = [("X", (q,)) for q in range(N)]
    acts += [("CX", (c, t)) for c in range(N) for t in range(N) if c != t]
    if include_swap:
        acts += [("SWAP", (a, b)) for a in range(N) for b in range(a + 1, N)]
    acts += [("RUN", ()), ("UNRUN", ())]
    if include_channels:
        acts += [("MEAS", (q,)) for q in range(N)] + [("RESET", (q,)) for q in range(N)]
    return acts


def act_label(a) -> str:
    name, qs = a
    return name if not qs else f"{name}({','.join(NAMES[q] for q in qs)})"


def program_perm(V: list) -> np.ndarray:
    """64-entry permutation of basis states implemented by V."""
    perm = np.zeros(64, dtype=np.int64)
    for s in range(64):
        psi = np.zeros(64, complex)
        psi[s] = 1
        out = Statevector(N, psi).run(V).probs()
        perm[s] = int(np.argmax(out))
    return perm


class Lab:
    """Vectorised classical tracker for a set of observer programs."""

    def __init__(self, programs: list, alphabet: list):
        self.programs = programs
        self.alphabet = alphabet
        self.P = len(programs)
        self.perm = np.stack([program_perm(V) for V in programs])         # (P, 64)
        self.iperm = np.stack([np.argsort(p) for p in self.perm])
        self._pidx = np.arange(len(programs))[None, :, None]
        self.tables = [lab6.message_table(V) for V in programs]
        # initial state after steps 1-3: branch b: Q=R=F=b, A=a_b, M=m_b, P=m_b
        s0 = np.zeros((self.P, 2), dtype=np.int64)
        goal_relabel = np.zeros((self.P, 2), dtype=np.int64)
        goal_keep = np.zeros((self.P, 2), dtype=np.int64)
        for i, t in enumerate(self.tables):
            for b in (0, 1):
                s0[i, b] = self.encode(b, b, b, t["a"][b], t["m"][b], t["m"][b])
            g = [self.encode(b, b, b, t["a"][b], t["m"][b], t["m"][1 - b]) for b in (0, 1)]
            goal_relabel[i] = [g[1], g[0]]     # branch-0 component ends labelled 1
            goal_keep[i] = [g[0], g[1]]        # no relabelling
        self.s0, self.goal_relabel, self.goal_keep = s0, goal_relabel, goal_keep
        self.goal_set = [set(g) for g in goal_keep]  # unordered success pattern per program

    @staticmethod
    def encode(q, r, f, a, m, p):
        return (q << 5) | (r << 4) | (f << 3) | (a << 2) | (m << 1) | p

    # ------------------------------------------------------------------
    def apply(self, states: np.ndarray, flags: np.ndarray, k: int):
        """states (B, P, 2) int, flags (B, P) bool -> new arrays for action k."""
        name, qs = self.alphabet[k]
        s = states.copy()
        f = flags.copy()
        if name == "X":
            s ^= bitmask(qs[0])
        elif name == "CX":
            c, t = qs
            s ^= np.where(s & bitmask(c), bitmask(t), 0)
        elif name == "SWAP":
            a, b = qs
            ba, bb = (s & bitmask(a)) > 0, (s & bitmask(b)) > 0
            s = s & ~(bitmask(a) | bitmask(b)) | np.where(ba, bitmask(b), 0) | np.where(bb, bitmask(a), 0)
        elif name == "RUN":
            s = self.perm[self._pidx, s]
        elif name == "UNRUN":
            s = self.iperm[self._pidx, s]
        elif name in ("MEAS", "RESET"):
            # decoherence is per observer program: (B, P) flags
            bit = bitmask(qs[0])
            differ = ((s[..., 0] ^ s[..., 1]) & bit).astype(bool)
            f = f | differ
            if name == "RESET":
                s = s & ~bit
        return s, f

    def inverse_apply(self, states: np.ndarray, k: int):
        name, qs = self.alphabet[k]
        if name in ("X", "CX", "SWAP"):
            return self.apply(states, np.zeros(states.shape[:2], bool), k)[0]
        if name == "RUN":
            return self.iperm[self._pidx, states]
        if name == "UNRUN":
            return self.perm[self._pidx, states]
        raise ValueError("channels have no inverse")

    def success(self, states: np.ndarray) -> np.ndarray:
        """(B,) bool: every program shows the exchange pattern (any branch map)."""
        ok = np.ones(len(states), bool)
        for i in range(self.P):
            g0, g1 = self.goal_keep[i]
            si = states[:, i]
            ok &= ((si[:, 0] == g0) & (si[:, 1] == g1)) | ((si[:, 0] == g1) & (si[:, 1] == g0))
        return ok

    def relabels(self, states: np.ndarray) -> np.ndarray:
        """True where the branch-0 component ends with F=1 for every program."""
        return ((states[:, :, 0] & bitmask(F)) > 0).all(-1)

    # ---------------------------------------------------- exact verification --
    def to_circuit(self, seq, V):
        c = []
        for k in seq:
            name, qs = self.alphabet[k]
            if name == "X":
                c.append(op("x", *qs))
            elif name == "CX":
                c.append(op("cx", *qs))
            elif name == "SWAP":
                c.append(op("swap", *qs))
            elif name == "RUN":
                c += V
            elif name == "UNRUN":
                c += inverse(V)
            elif name == "MEAS":
                c.append(Op("measure", qs))
            elif name == "RESET":
                c.append(Op("reset", qs))
        return c

    def verify(self, seq, programs=None) -> dict:
        """Density-matrix check: prefix (steps 1-3) + candidate, success and
        return-to-|0> after the controller undoes every unitary it applied."""
        programs = programs if programs is not None else self.programs
        succ, ret = [], []
        for V in programs:
            prefix = [op("h", Q), op("cx", Q, F), op("cx", Q, R)] + V + [op("cx", M, P)]
            circ = prefix + self.to_circuit(seq, V)
            rho = DensityMatrix(N).run(circ)
            succ.append(float(rho.probs()[lab6.success_mask(V)].sum()))
            rho2 = DensityMatrix(N, rho.matrix()).run(inverse(circ, skip_channels=True))
            ret.append(float(rho2.probs()[0]))
        return {"success_min": min(succ), "success_mean": float(np.mean(succ)),
                "return_min": min(ret), "return_mean": float(np.mean(ret))}


def unique_rows(states: np.ndarray, flags: np.ndarray | None = None):
    """Deduplicate (B, P, 2) states (+flags).  Returns unique arrays, inverse idx."""
    B = len(states)
    flat = states.reshape(B, -1).astype(np.uint8)
    if flags is not None:
        flat = np.concatenate([flat, flags.reshape(B, -1).astype(np.uint8)], 1)
    view = np.ascontiguousarray(flat).view(np.dtype((np.void, flat.shape[1])))
    _, first, inv = np.unique(view, return_index=True, return_inverse=True)
    return first, inv.reshape(-1)
