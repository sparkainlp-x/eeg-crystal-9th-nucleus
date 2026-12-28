# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import math
import random

from model100 import simulate100, attempt, fidelity, winding


def test_winding_twist():
    theta = [2 * math.pi * i / 8 for i in range(8)]
    assert abs(winding(theta) - 1.0) < 1e-9
    assert abs(winding([0.0] * 8)) < 1e-9


def test_nucleus_untwists():
    res = simulate100(random.Random(7), twist=1, Kn=1.5)
    assert res["R"] > 0.9 and abs(res["winding"]) < 0.05


def test_gate_attacks_zero():
    pat = [1.0, -1.0, 0.5]
    seen = set()
    assert attempt(pat, True, True, 0.1, nonce="a",
                   seen_nonces=seen) == pat
    assert attempt(pat, True, True, 0.99, nonce="a",
                   seen_nonces=seen) == [0.0] * 3
    assert attempt(pat, False, True, 0.99) == [0.0] * 3
    assert attempt(pat, True, True, 0.99, revoked=True) == [0.0] * 3


def test_fidelity_sign():
    pat = [1.0, 2.0, -1.0]
    assert abs(fidelity(pat, pat) - 1.0) < 1e-12
    assert abs(fidelity(pat, [-p for p in pat]) + 1.0) < 1e-12


if __name__ == "__main__":
    test_winding_twist()
    test_nucleus_untwists()
    test_gate_attacks_zero()
    test_fidelity_sign()
    print("4/4 tests pass")
