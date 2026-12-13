"""Minimal, dependency-light quantum simulator (NumPy only).

Circuits are lists of ``Op`` records.  Qubit 0 is the most significant bit of
every printed bitstring.  Both pure-state (statevector) and mixed-state
(density matrix) evolution are supported; channels (dephasing, depolarising,
amplitude damping, measurement-with-discarded-outcome, reset) are only
available on density matrices.

This file is intentionally independent of Qiskit so that the benchmark can be
cross-checked against a second implementation (see ``tests/``).
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Iterable, Sequence

import numpy as np

# ---------------------------------------------------------------- gates ----
I2 = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.array([[1, 0], [0, -1]], dtype=complex)
H = np.array([[1, 1], [1, -1]], dtype=complex) / np.sqrt(2)
S = np.diag([1, 1j]).astype(complex)
T = np.diag([1, np.exp(1j * np.pi / 4)]).astype(complex)


def rx(t: float) -> np.ndarray:
    c, s = np.cos(t / 2), np.sin(t / 2)
    return np.array([[c, -1j * s], [-1j * s, c]], dtype=complex)


def ry(t: float) -> np.ndarray:
    c, s = np.cos(t / 2), np.sin(t / 2)
    return np.array([[c, -s], [s, c]], dtype=complex)


def rz(t: float) -> np.ndarray:
    return np.diag([np.exp(-1j * t / 2), np.exp(1j * t / 2)]).astype(complex)


def phase(t: float) -> np.ndarray:
    return np.diag([1, np.exp(1j * t)]).astype(complex)


def controlled(u: np.ndarray, n_ctrl: int = 1) -> np.ndarray:
    d = u.shape[0]
    m = np.eye(d * 2**n_ctrl, dtype=complex)
    m[-d:, -d:] = u
    return m


SWAP = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)

UNITARY = {
    # name: (n_qubits, n_params, matrix factory)
    "x": (1, 0, lambda: X),
    "y": (1, 0, lambda: Y),
    "z": (1, 0, lambda: Z),
    "h": (1, 0, lambda: H),
    "s": (1, 0, lambda: S),
    "sdg": (1, 0, lambda: S.conj().T),
    "t": (1, 0, lambda: T),
    "tdg": (1, 0, lambda: T.conj().T),
    "rx": (1, 1, rx),
    "ry": (1, 1, ry),
    "rz": (1, 1, rz),
    "p": (1, 1, phase),
    "cx": (2, 0, lambda: controlled(X)),
    "cz": (2, 0, lambda: controlled(Z)),
    "swap": (2, 0, lambda: SWAP),
    "cry": (2, 1, lambda t: controlled(ry(t))),
    "crx": (2, 1, lambda t: controlled(rx(t))),
    "ccx": (3, 0, lambda: controlled(X, 2)),
}
SELF_INVERSE = {"x", "y", "z", "h", "cx", "cz", "swap", "ccx"}
DAGGER_NAME = {"s": "sdg", "sdg": "s", "t": "tdg", "tdg": "t"}
ANGLE_GATES = {"rx", "ry", "rz", "p", "cry", "crx"}
CHANNELS = {"dephase", "depol1", "depol2", "ampdamp", "measure", "reset"}


@dataclass(frozen=True)
class Op:
    name: str
    qubits: tuple
    params: tuple = field(default_factory=tuple)

    @property
    def unitary(self) -> bool:
        return self.name in UNITARY

    def matrix(self) -> np.ndarray:
        n, k, f = UNITARY[self.name]
        assert len(self.qubits) == n and len(self.params) == k, self
        return f(*self.params)

    def dagger(self) -> "Op":
        if not self.unitary:
            raise ValueError(f"channel {self.name} has no inverse")
        if self.name in SELF_INVERSE:
            return self
        if self.name in DAGGER_NAME:
            return Op(DAGGER_NAME[self.name], self.qubits)
        if self.name in ANGLE_GATES:
            return Op(self.name, self.qubits, tuple(-p for p in self.params))
        raise ValueError(self.name)


def op(name: str, *qubits: int, params: Sequence[float] = ()) -> Op:
    return Op(name, tuple(qubits), tuple(params))


def inverse(circ: Sequence[Op], skip_channels: bool = False) -> list:
    """Circuit inverse.  With ``skip_channels`` the non-unitary operations are
    dropped: this models a controller that undoes everything it *can* undo."""
    out = []
    for o in reversed(circ):
        if o.unitary:
            out.append(o.dagger())
        elif not skip_channels:
            raise ValueError("circuit contains a channel; pass skip_channels=True")
    return out


# ------------------------------------------------------------ kernels ----
def _apply(tensor: np.ndarray, mat: np.ndarray, axes: Sequence[int]) -> np.ndarray:
    k = len(axes)
    m = mat.reshape((2,) * (2 * k))
    out = np.tensordot(m, tensor, axes=(list(range(k, 2 * k)), list(axes)))
    # tensordot puts the k new axes first; move them back in place.
    return np.moveaxis(out, list(range(k)), list(axes))


def kraus(o: Op) -> list:
    n = o.name
    if n == "dephase":  # off-diagonals multiplied by lam (lam in [-1, 1])
        lam = o.params[0]
        return [np.sqrt((1 + lam) / 2) * I2, np.sqrt((1 - lam) / 2) * Z]
    if n == "measure":  # computational-basis measurement, outcome discarded
        return [np.diag([1, 0]).astype(complex), np.diag([0, 1]).astype(complex)]
    if n == "reset":
        return [np.array([[1, 0], [0, 0]], complex), np.array([[0, 1], [0, 0]], complex)]
    if n == "ampdamp":
        g = o.params[0]
        return [np.array([[1, 0], [0, np.sqrt(1 - g)]], complex), np.array([[0, np.sqrt(g)], [0, 0]], complex)]
    if n == "depol1":
        p = o.params[0]
        return [np.sqrt(1 - 3 * p / 4) * I2] + [np.sqrt(p / 4) * P for P in (X, Y, Z)]
    if n == "depol2":
        p = o.params[0]
        paulis = [I2, X, Y, Z]
        ks = []
        for i, a in enumerate(paulis):
            for j, b in enumerate(paulis):
                w = 1 - 15 * p / 16 if (i == 0 and j == 0) else p / 16
                ks.append(np.sqrt(w) * np.kron(a, b))
        return ks
    raise ValueError(n)


class Statevector:
    def __init__(self, n: int, psi: np.ndarray | None = None):
        self.n = n
        if psi is None:
            psi = np.zeros((2,) * n, dtype=complex)
            psi[(0,) * n] = 1
        self.t = psi.reshape((2,) * n).astype(complex)

    def run(self, circ: Iterable[Op]) -> "Statevector":
        for o in circ:
            if not o.unitary:
                raise ValueError(f"statevector cannot apply channel {o.name}")
            self.t = _apply(self.t, o.matrix(), o.qubits)
        return self

    def probs(self) -> np.ndarray:
        return np.abs(self.t.reshape(-1)) ** 2

    def vec(self) -> np.ndarray:
        return self.t.reshape(-1).copy()


class DensityMatrix:
    def __init__(self, n: int, rho: np.ndarray | None = None):
        self.n = n
        if rho is None:
            rho = np.zeros((2**n, 2**n), dtype=complex)
            rho[0, 0] = 1
        self.t = rho.reshape((2,) * (2 * n)).astype(complex)

    @classmethod
    def from_statevector(cls, sv: Statevector) -> "DensityMatrix":
        v = sv.vec()
        return cls(sv.n, np.outer(v, v.conj()))

    def _unitary(self, mat, qubits):
        self.t = _apply(self.t, mat, qubits)
        self.t = _apply(self.t, mat.conj(), [q + self.n for q in qubits])

    def run(self, circ: Iterable[Op]) -> "DensityMatrix":
        for o in circ:
            if o.unitary:
                self._unitary(o.matrix(), o.qubits)
            else:
                acc = np.zeros_like(self.t)
                for k in kraus(o):
                    tmp = _apply(self.t, k, o.qubits)
                    tmp = _apply(tmp, k.conj(), [q + self.n for q in o.qubits])
                    acc += tmp
                self.t = acc
        return self

    def matrix(self) -> np.ndarray:
        return self.t.reshape(2**self.n, 2**self.n)

    def probs(self) -> np.ndarray:
        return np.real(np.diag(self.matrix())).clip(min=0)

    def purity(self) -> float:
        m = self.matrix()
        return float(np.real(np.trace(m @ m)))


# ------------------------------------------------------------ helpers ----
def bitstring(index: int, n: int) -> str:
    return format(index, f"0{n}b")


def bits(index: int, n: int) -> tuple:
    return tuple(int(c) for c in bitstring(index, n))


def sample_counts(probs: np.ndarray, shots: int, rng: np.random.Generator) -> np.ndarray:
    p = np.clip(probs, 0, None)
    return rng.multinomial(shots, p / p.sum())
