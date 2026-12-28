# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""EEG crystal 9th nucleus — classical toy simulation.

8 crystal elements on a headband ring + 9th nucleus centre oscillator
with inverter offset, extending eeg-crystal-headset-8x (crystallization
= Kuramoto phase order), arena-gravity-inverter (+,-,+ architecture,
timing laws) and dual-symmetry-gates (identity AND consent).

Synthetic EEG-like signals only. No brain / neuron / consciousness /
quantum / medical claim. "Membrane travel" is a metaphor label for
identity-pattern transfer fidelity across a simulated boundary.
Material parameters are scaled relative proxies, not measured constants:
  Q   resonance quality  -> natural-frequency spread 1.2/Q
  g   piezoelectric coupling proxy -> coupling multiplier
  eps dielectric proxy -> noise shielding sigma/sqrt(eps),
      readout attenuation 1/sqrt(eps)
"""
import math
import random

N = 8
DT = 0.05

# Scaled relative material proxies (illustrative ordering only).
MATERIALS = {
    "quartz":     {"Q": 60.0, "g": 1.0,  "eps": 4.5},
    "tourmaline": {"Q": 30.0, "g": 1.4,  "eps": 7.0},
    "salt":       {"Q": 6.0,  "g": 0.6,  "eps": 5.9},   # NaCl-like
    "stone":      {"Q": 10.0, "g": 0.25, "eps": 8.0},   # granite-like
    "bare":       {"Q": 60.0, "g": 1.0,  "eps": 1.0},   # unshielded electrode
}


def order(theta):
    """Kuramoto order parameter R and mean phase."""
    sx = sum(math.cos(t) for t in theta) / len(theta)
    sy = sum(math.sin(t) for t in theta) / len(theta)
    return math.hypot(sx, sy), math.atan2(sy, sx)


def lattice_order(theta, offsets):
    """Order relative to a target offset pattern (identity fingerprint)."""
    return order([t - o for t, o in zip(theta, offsets)])[0]


def transfer_I(theta, phi, nucleus_offset=math.pi):
    """Beam/transfer proxy vs intended (+,-,+) pattern, nucleus reference.

    I = |mean over 9 exp(i(theta_j - phi - band_offset_j))|^2,
    band_offset ring 0, nucleus = nucleus_offset.
    """
    sx = sum(math.cos(t - phi) for t in theta) + math.cos(-nucleus_offset)
    sy = sum(math.sin(t - phi) for t in theta) + math.sin(-nucleus_offset)
    return (sx * sx + sy * sy) / 81.0


def pulse_accumulation(tau_ratio, alternating=False, pulses=16):
    """Phasor accumulation of a pulse train, interval tau = tau_ratio*T."""
    sx = sy = 0.0
    for k in range(pulses):
        a = 2 * math.pi * k * tau_ratio + (math.pi * k if alternating else 0.0)
        sx += math.cos(a)
        sy += math.sin(a)
    return math.hypot(sx, sy) / pulses


def simulate(rng, K=2.0, Kn=1.5, sigma=0.05, steps=600,
             materials=None, offsets=None, nucleus_offset=math.pi,
             omega_n=0.0, nucleus_pinned=False, pacemaker=False,
             pinned=None, omega_override=None, sigma_schedule=None,
             delay_steps=0, predictor=False, observer_K=0.0,
             observer_phase=0.0, tail_avg_I=False):
    """Ring of 8 crystal phases + nucleus phase phi.

    Ring coupling is mean-field in lattice coordinates alpha=theta-offset.
    Nucleus pulls ring toward phi+nucleus_offset+offset; ring pulls a
    dynamic nucleus back. pacemaker: phi = omega_n*t exactly (synthetic
    pacemaker proxy), ring sees phi delayed by delay_steps, optionally
    phase-advanced by omega_n*tau (predictor).
    Returns dict theta, phi, R_ring, R9, I, time_to_crystal (steps|None),
    tail_I (mean transfer I over last 200 steps if requested).
    """
    mats = materials or ["quartz"] * N
    Q = [MATERIALS[m]["Q"] for m in mats]
    g = [MATERIALS[m]["g"] for m in mats]
    eps = [MATERIALS[m]["eps"] for m in mats]
    offsets = list(offsets) if offsets is not None else [0.0] * N
    theta = [rng.uniform(-math.pi, math.pi) for _ in range(N)]
    omega = [rng.gauss(0, 1.2 / q) for q in Q]
    if omega_override:
        for i, w in omega_override.items():
            omega[i] = w
    pinned = pinned or {}
    for i, p in pinned.items():
        theta[i] = p
    phi = 0.0
    phi_hist = [0.0]
    ttc = None
    tail = []
    for s in range(steps):
        sig = sigma_schedule(s, steps) if sigma_schedule else sigma
        if pacemaker:
            phi = omega_n * s * DT
        phi_hist.append(phi)
        if delay_steps and len(phi_hist) > delay_steps:
            phi_seen = phi_hist[-1 - delay_steps]
            if predictor:
                phi_seen += omega_n * delay_steps * DT
        else:
            phi_seen = phi
        alpha = [theta[i] - offsets[i] for i in range(N)]
        R, Psi = order(alpha)
        if ttc is None and order(theta)[0] > 0.9:
            ttc = s
        new = list(theta)
        for i in range(N):
            if i in pinned:
                continue
            coup = g[i] * K * R * math.sin(Psi - alpha[i])
            coup += Kn * math.sin(phi_seen + nucleus_offset + offsets[i]
                                  - theta[i])
            if observer_K:
                coup += observer_K * math.sin(observer_phase - theta[i])
            new[i] = theta[i] + DT * (omega[i] + coup) \
                + (sig / math.sqrt(eps[i])) * math.sqrt(DT) * rng.gauss(0, 1)
        theta = new
        for i, p in pinned.items():
            theta[i] = p
        if not pacemaker and not nucleus_pinned:
            back = sum(math.sin(theta[i] - offsets[i] - nucleus_offset - phi)
                       for i in range(N)) / N
            phi = phi + DT * (omega_n + Kn * back)
        if tail_avg_I and s >= steps - 200:
            tail.append(transfer_I(theta, phi, nucleus_offset))
    R_ring, Psi_ring = order(theta)
    R9, _ = order(theta + [phi])
    return {"theta": theta, "phi": phi, "R_ring": R_ring, "Psi": Psi_ring,
            "R9": R9, "I": transfer_I(theta, phi, nucleus_offset),
            "time_to_crystal": ttc if ttc is not None else steps,
            "tail_I": sum(tail) / len(tail) if tail else None}


def synthetic_signal(theta, phi, t, freq=1.0):
    """Synthetic EEG-like sum over 9 elements; amplitude ~ coherence."""
    return (sum(math.sin(2 * math.pi * freq * t + th) for th in theta)
            + math.sin(2 * math.pi * freq * t + phi)) / 9.0


def signal_amplitude(theta, phi, samples=200):
    vals = [synthetic_signal(theta, phi, s / samples) for s in range(samples)]
    return max(vals) - min(vals)


def dual_gate(identity_ok, consent, coherence):
    """Identity AND consent. Coherence metric is read by nobody."""
    _ = coherence
    return bool(identity_ok and consent)


def attempt_transfer(pattern, identity_ok, consent, coherence):
    """Gated pattern transfer across the simulated membrane boundary.

    Returns the pattern if the dual gate passes, else zeros (nothing
    crosses). Delta vs no-transfer baseline is exactly 0 when rejected.
    """
    if dual_gate(identity_ok, consent, coherence):
        return list(pattern)
    return [0.0] * len(pattern)
