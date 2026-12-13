"""Six-qubit Wigner's-friend laboratory (Experiment A of the proposal).

Registers (qubit index, MSB first in bitstrings):
    Q=0 measured qubit, R=1 room / branch label, F=2 friend's outcome record,
    A=3 reversible workspace, M=4 message memory, P=5 persistent written message.

Protocol (after Violaris, arXiv:2601.08102, Fig. 2):
    1. Q -> |+>, copy its basis record to F and R (CNOTs)
    2. run reversible observer dynamics V controlled by F  (writes a_b, m_b)
    3. copy M to P
    4. apply V^dagger (reset A, M)
    5. flip Q, R, F (branch labels / records), leave P untouched
    6. re-apply V and read out.
Ideal output:  sum_b |bbb>|a_b>|m_b>|m_{1-b}> / sqrt2.

Optional extra qubits (index >= 6) model environment records that the
controller does or does not control.
"""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from .qsim import DensityMatrix, Op, Statevector, bits, inverse, op

Q, R, F, A, M, P = range(6)
NAMES = "QRFAMP"
N = 6


# ------------------------------------------------------- observer dynamics --
def V_from_pair(m0: int, m1: int) -> list:
    """The minimal V used in the proposal's preliminary check: CNOT and X only.
    Workspace a_b = b (a lab record that the friend saw outcome b)."""
    c = [op("cx", F, A)]
    if m0:
        c.append(op("x", M))
    if m0 != m1:
        c.append(op("cx", F, M))
    return c


# Gates allowed inside a random observer program: F is never a target, so V is
# block-diagonal in F ("controlled by F") and classical-reversible.
_RANDOM_GATES = [
    ("x", (A,)), ("x", (M,)),
    ("cx", (F, A)), ("cx", (F, M)), ("cx", (A, M)), ("cx", (M, A)),
    ("ccx", (F, A, M)), ("ccx", (F, M, A)), ("swap", (A, M)),
]


def random_V(rng: np.random.Generator, depth: int | None = None) -> list:
    depth = int(rng.integers(1, 13)) if depth is None else depth
    return [op(g, *q) for g, q in (_RANDOM_GATES[i] for i in rng.integers(0, len(_RANDOM_GATES), depth))]


def classical_action(V: list, b: int) -> tuple:
    """(a_b, m_b) produced by V from |F=b, A=0, M=0>  (V is a permutation)."""
    sv = Statevector(N)
    sv.run([op("x", F)] if b else [])
    sv.run(V)
    idx = int(np.argmax(sv.probs()))
    bb = bits(idx, N)
    return bb[A], bb[M]


def message_table(V: list) -> dict:
    (a0, m0), (a1, m1) = classical_action(V, 0), classical_action(V, 1)
    return {"a": (a0, a1), "m": (m0, m1)}


# ----------------------------------------------------------- the protocol --
@dataclass
class ProtocolOptions:
    omit_uncompute: bool = False
    omit_swap: bool = False
    superposed: bool = True          # False -> single-branch control (Q in |b0>)
    b0: int = 0                      # basis state used when not superposed
    dephase_after_prep: float | None = None   # lambda in [0,1]; 0 = full dephasing
    env_theta: tuple = ()            # one partial which-way record per angle
    phase: float = 0.0               # relative branch phase (for fringe scans)


def protocol(V: list, o: ProtocolOptions = ProtocolOptions()) -> list:
    c: list[Op] = []
    # step 1 ------------------------------------------------------------
    if o.superposed:
        c.append(op("h", Q))
        if o.phase:
            c.append(op("p", Q, params=[o.phase]))
    elif o.b0:
        c.append(op("x", Q))
    c += [op("cx", Q, F), op("cx", Q, R)]
    if o.dephase_after_prep is not None:
        c.append(Op("dephase", (Q,), (o.dephase_after_prep,)))
    # step 2 ------------------------------------------------------------
    c += V
    # uncontrolled environment records created while the friend is "aware"
    for k, th in enumerate(o.env_theta):
        c.append(op("cry", F, N + k, params=[th]))
    # step 3 ------------------------------------------------------------
    c.append(op("cx", M, P))
    # step 4 ------------------------------------------------------------
    if not o.omit_uncompute:
        c += inverse(V)
    # step 5 ------------------------------------------------------------
    if not o.omit_swap:
        c += [op("x", Q), op("x", R), op("x", F)]
    # step 6 ------------------------------------------------------------
    c += V
    return c


def n_qubits(o: ProtocolOptions) -> int:
    return N + len(o.env_theta)


def is_env_op(g: Op) -> bool:
    return any(q >= N for q in g.qubits)


# ---------------------------------------------------------------- metrics --
def success_mask(V: list, n: int = N) -> np.ndarray:
    """Basis states that count as a correct exchange: records Q=R=F=b agree,
    workspace and memory are the branch-b values, paper holds m_{1-b}."""
    t = message_table(V)
    mask = np.zeros(2**n, dtype=bool)
    for idx in range(2**n):
        bb = bits(idx, n)
        b = bb[F]
        if bb[Q] == bb[R] == b and bb[A] == t["a"][b] and bb[M] == t["m"][b] and bb[P] == t["m"][1 - b]:
            mask[idx] = True
    return mask


def run_density(circ: list, n: int) -> DensityMatrix:
    return DensityMatrix(n).run(circ)


def evaluate(V: list, o: ProtocolOptions = ProtocolOptions(), control_env: bool = False) -> dict:
    """Ideal (noiseless) metrics for one protocol variant.

    success     P(correct exchange pattern) after step 6
    return_zero P(all qubits back in |0>) after the controller applies the
                inverse of every unitary it controls.  Channels are not
                undoable.  Environment gates are undone only if control_env.
    """
    n = n_qubits(o)
    circ = protocol(V, o)
    rho = run_density(circ, n)
    probs = rho.probs()
    succ = float(probs[success_mask(V, n)].sum())
    undo = [g for g in inverse(circ, skip_channels=True) if control_env or not is_env_op(g)]
    rho2 = DensityMatrix(n, rho.matrix()).run(undo)
    p0 = float(rho2.probs()[0])
    # same statistic restricted to the six lab qubits (environment traced out)
    p0_lab = float(rho2.probs().reshape(2**N, -1)[0].sum())
    return {"success": succ, "return_zero": p0, "return_zero_lab": p0_lab, "probs": probs}


def to_qiskit(circ: list, n: int):
    """Convert to a qiskit QuantumCircuit (qubit 0 = MSB convention handled by
    reversing bit order when reading counts)."""
    from qiskit import QuantumCircuit

    qc = QuantumCircuit(n)
    for g in circ:
        if g.name == "dephase":
            raise ValueError("convert dephasing separately")
        if g.name == "measure":
            raise ValueError("mid-circuit measurement not used in hardware runs")
        getattr(qc, g.name)(*g.params, *g.qubits)
    return qc
