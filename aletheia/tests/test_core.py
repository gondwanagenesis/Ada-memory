"""Consistency tests.  Run from aletheia/:  PYTHONPATH=src:scripts python -m pytest -q tests"""
import sys
from pathlib import Path

import numpy as np
import pytest
import torch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))

from aletheia import lab6
from aletheia.lab6 import ProtocolOptions, V_from_pair, evaluate, random_V
from aletheia.labsearch import Lab, build_alphabet
from aletheia.platforms import platform_A, platform_C, ptm_unitary
from aletheia.qsim import DensityMatrix, Statevector, inverse, op, rx


def test_inverse_returns_to_zero():
    rng = np.random.default_rng(0)
    V = random_V(rng, 10)
    c = lab6.protocol(V) + [op("ry", 0, params=[0.3]), op("cry", 1, 2, params=[1.1])]
    sv = Statevector(6).run(c).run(inverse(c))
    assert abs(sv.probs()[0] - 1) < 1e-12


def test_density_matches_statevector():
    rng = np.random.default_rng(1)
    c = lab6.protocol(random_V(rng, 8), ProtocolOptions(env_theta=(0.4,)))
    sv = Statevector(7).run(c)
    dm = DensityMatrix(7).run(c)
    assert np.allclose(sv.probs(), dm.probs(), atol=1e-12)


@pytest.mark.parametrize("pair", [(0, 0), (0, 1), (1, 0), (1, 1)])
def test_preregistered_ideal_values(pair):
    V = V_from_pair(*pair)
    informative = pair[0] != pair[1]
    assert evaluate(V)["success"] == pytest.approx(1)
    assert evaluate(V)["return_zero"] == pytest.approx(1)
    assert evaluate(V, ProtocolOptions(omit_swap=True))["success"] == pytest.approx(0 if informative else 1)
    d = evaluate(V, ProtocolOptions(dephase_after_prep=0.0))
    assert d["success"] == pytest.approx(1) and d["return_zero"] == pytest.approx(0.5)
    assert evaluate(V, ProtocolOptions(superposed=False))["success"] == pytest.approx(1)


def test_environment_overlap_formula():
    V = V_from_pair(0, 1)
    for th in (0.3, 1.2, 2.9):
        r = evaluate(V, ProtocolOptions(env_theta=(th,)))
        assert r["return_zero_lab"] == pytest.approx((1 + np.cos(th / 2)) / 2)


def test_classical_tracker_matches_density_matrix():
    """The fast tracker used for search and for WP3 training labels must agree
    with exact density-matrix simulation, including MEAS/RESET channels."""
    from wp3_inverse_search import lab_observations, make_programs

    progs = make_programs()
    lab = Lab(progs, build_alphabet(include_swap=False, include_channels=True))
    rng = np.random.default_rng(3)
    seqs = rng.integers(0, len(lab.alphabet), (150, 8))
    dist, ret, succ = lab_observations(lab, seqs)
    for b in range(len(seqs)):
        v = lab.verify(list(seqs[b]))
        assert v["success_mean"] == pytest.approx(succ[b, -1].mean(), abs=1e-9)
        assert v["return_mean"] == pytest.approx(ret[b, -1].mean(), abs=1e-9)


def test_ptm_is_orthogonal_for_unitaries():
    R = ptm_unitary(rx(0.7), 1)
    assert np.allclose(R @ R.T, np.eye(4), atol=1e-12)


@pytest.mark.parametrize("make", [platform_A, platform_C])
def test_platform_probabilities_normalised(make):
    P = make()
    d = P.dataset(50, (0, 6), 10, np.random.default_rng(0))
    assert torch.allclose(d["true_probs"].sum(-1), torch.ones(1), atol=1e-12)
    assert (d["true_probs"] >= 0).all()
