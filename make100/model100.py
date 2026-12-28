# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 deep: neighbour-only ring + 9th nucleus. Classical toy only.

Synthetic EEG-like signals only. No brain / neuron / consciousness /
quantum / medical claim. Material Q/g/eps are scaled relative proxies.
Extends ../eeg_crystal_nucleus.py: neighbour coupling (not mean-field),
twisted initial states, delay jitter, offset-aware vs offset-blind
nucleus, material mixes, observer alignment, gate attacks.
"""
import math
import random
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from eeg_crystal_nucleus import MATERIALS, order, lattice_order, dual_gate  # noqa: E402

DT = 0.05


def winding(theta):
    """Integer winding number of phases around the ring."""
    n = len(theta)
    tot = 0.0
    for i in range(n):
        d = theta[(i + 1) % n] - theta[i]
        d = (d + math.pi) % (2 * math.pi) - math.pi
        tot += d
    return tot / (2 * math.pi)


def simulate100(rng, n=8, K=2.0, Kn=1.5, sigma=0.05, steps=800,
                materials=None, offsets=None, nucleus_offset=math.pi,
                omega_n=0.0, twist=0, neighbour=True, mean_field=False,
                offset_aware=True, pacemaker=False, delay=0.0,
                delay_jitter=0.0, predictor=False, observer_K=0.0,
                observer_offsets=None, dead=(), pinned=None,
                sigma_schedule=None, q_scale=1.0, g_scale=1.0,
                eps_scale=1.0, omega_spread=None):
    """Neighbour ring of n crystal phases + nucleus phi.

    delay/delay_jitter in time units (pacemaker mode): ring sees
    phi(t - tau_k), tau_k ~ max(0, gauss(delay, delay_jitter)) resampled
    each step; predictor advances by omega_n*delay (mean only).
    dead: indices with g=0 (no coupling in, still noisy/detuned).
    Returns theta, phi, R, R9, I, winding, lattice (if offsets).
    """
    mats = materials or ["quartz"] * n
    Q = [MATERIALS[m]["Q"] * q_scale for m in mats]
    g = [MATERIALS[m]["g"] * g_scale for m in mats]
    eps = [MATERIALS[m]["eps"] * eps_scale for m in mats]
    for i in dead:
        g[i] = 0.0
    offsets = list(offsets) if offsets is not None else [0.0] * n
    if twist:
        theta = [2 * math.pi * twist * i / n + rng.gauss(0, 0.05)
                 for i in range(n)]
    else:
        theta = [rng.uniform(-math.pi, math.pi) for _ in range(n)]
    if omega_spread is not None:
        omega = [rng.gauss(0, omega_spread) for _ in range(n)]
    else:
        omega = [rng.gauss(0, 1.2 / q) for q in Q]
    pinned = pinned or {}
    for i, p in pinned.items():
        theta[i] = p
    phi = 0.0
    ttc = None
    for s in range(steps):
        sig = sigma_schedule(s, steps) if sigma_schedule else sigma
        t = s * DT
        if pacemaker:
            phi = omega_n * t
            tau = max(0.0, rng.gauss(delay, delay_jitter)) \
                if delay_jitter else delay
            phi_seen = omega_n * (t - tau)
            if predictor:
                phi_seen += omega_n * delay
        else:
            phi_seen = phi
        alpha = [theta[i] - offsets[i] for i in range(n)]
        R, Psi = order(alpha)
        if ttc is None and order(theta)[0] > 0.9:
            ttc = s
        new = list(theta)
        for i in range(n):
            if i in pinned:
                continue
            coup = 0.0
            if neighbour:
                coup += 0.5 * K * (
                    math.sin(alpha[(i - 1) % n] - alpha[i])
                    + math.sin(alpha[(i + 1) % n] - alpha[i]))
            if mean_field:
                coup += K * R * math.sin(Psi - alpha[i])
            coup *= g[i]
            target = phi_seen + nucleus_offset + \
                (offsets[i] if offset_aware else 0.0)
            coup += Kn * g[i] * math.sin(target - theta[i]) \
                if i not in dead else 0.0
            if observer_K:
                oo = observer_offsets[i] if observer_offsets else 0.0
                coup += observer_K * math.sin(oo - theta[i])
            new[i] = theta[i] + DT * (omega[i] + coup) \
                + (sig / math.sqrt(eps[i])) * math.sqrt(DT) \
                * rng.gauss(0, 1)
        theta = new
        for i, p in pinned.items():
            theta[i] = p
        if not pacemaker:
            back = sum(math.sin(theta[i] - offsets[i] - nucleus_offset - phi)
                       for i in range(n)) / n
            phi = phi + DT * (omega_n + Kn * back)
    R_ring, _ = order(theta)
    # transfer I vs (+,-,+) pattern, nucleus reference
    sx = sum(math.cos(th - phi) for th in theta) \
        + math.cos(-nucleus_offset)
    sy = sum(math.sin(th - phi) for th in theta) \
        + math.sin(-nucleus_offset)
    I = (sx * sx + sy * sy) / (n + 1) ** 2
    return {"theta": theta, "phi": phi, "R": R_ring,
            "R9": order(theta + [phi])[0], "I": I,
            "winding": winding(theta),
            "lattice": lattice_order(theta, offsets),
            "time_to_crystal": ttc if ttc is not None else steps,
            "omega": omega}


# --- gate attack surface (architectural, exact zeros expected) ---

def attempt(pattern, identity_ok, consent, coherence, nonce=None,
            seen_nonces=None, revoked=False):
    """Dual gate + nonce replay + revocation. Metric never gates."""
    if revoked:
        return [0.0] * len(pattern)
    if nonce is not None and seen_nonces is not None:
        if nonce in seen_nonces:
            return [0.0] * len(pattern)
    if dual_gate(identity_ok, consent, coherence):
        if nonce is not None and seen_nonces is not None:
            seen_nonces.add(nonce)
        return list(pattern)
    return [0.0] * len(pattern)


def fidelity(pattern, received):
    """Cosine fidelity of transferred pattern (membrane metaphor)."""
    num = sum(a * b for a, b in zip(pattern, received))
    da = math.sqrt(sum(a * a for a in pattern)) or 1.0
    db = math.sqrt(sum(b * b for b in received)) or 1.0
    return num / (da * db)
