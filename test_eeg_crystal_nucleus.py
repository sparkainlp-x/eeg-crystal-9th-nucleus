# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
import math
import random

from eeg_crystal_nucleus import (attempt_transfer, dual_gate, lattice_order,
                                 order, pulse_accumulation, simulate,
                                 transfer_I)

FINGERPRINT = [0, 0.9, 2.4, 3.1, 4.7, 5.5, 1.7, 3.9]


def test_cold_crystal():
    r = simulate(random.Random(1), nucleus_offset=0.0)
    assert r["R9"] > 0.95


def test_inverter_transfer_and_raw():
    r = simulate(random.Random(2), nucleus_offset=math.pi)
    assert r["I"] > 0.90
    assert abs(r["R9"] - 7 / 9) < 0.06


def test_timing_identities():
    assert pulse_accumulation(1.0) > 0.99
    assert pulse_accumulation(0.5) < 0.01
    assert pulse_accumulation(0.5, True) > 0.99
    assert pulse_accumulation(1.0, True) < 0.01


def test_gate_metric_never_gates():
    assert not dual_gate(True, False, 0.99)
    assert dual_gate(True, True, 0.10)
    assert attempt_transfer([1.0] * 8, False, True, 0.99) == [0.0] * 8
    assert attempt_transfer([1.0] * 8, True, True, 0.10) == [1.0] * 8


def test_fingerprint_kept_not_collapsed():
    r = simulate(random.Random(3), K=2.5, Kn=0.0, offsets=FINGERPRINT)
    assert lattice_order(r["theta"], FINGERPRINT) > 0.95
    assert r["R_ring"] < 0.35


def test_global_flip_invariance():
    th = [0.4, 1.1, -0.7, 2.0, 0.0, -1.9, 0.9, 2.8]
    assert abs(order(th)[0]
               - order([t + math.pi for t in th])[0]) < 1e-12
    assert abs(transfer_I(th, 0.3) - transfer_I(
        [t + math.pi for t in th], 0.3 + math.pi)) < 1e-12
