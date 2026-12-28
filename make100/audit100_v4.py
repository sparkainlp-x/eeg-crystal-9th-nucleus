# SPDX-License-Identifier: AGPL-3.0-only
# Copyright (c) 2026 Jean-Francois Brisson (Spark AI NLP)
"""Make100 audit vs PREREG.md (frozen, sha256 in PREREG.sha256)."""
import json
import math
import os
import random
import statistics as st

from model100 import simulate100, attempt, fidelity

OFFS = [0, 0.7, 1.9, 2.6, 4.1, 4.8, 5.5, 1.2]
SETS = {"G": 2027030100, "H": 2027031100}
OFFS2 = [3.267, 4.281, 0.747, 4.535, 1.144, 5.89, 5.723, 2.69]


def ens(base, fn, n=16):
    return st.mean(fn(random.Random(base + i)) for i in range(n))


def run_set(base):
    c = {}
    r = ens(base, lambda rng: simulate100(rng, twist=1, Kn=0)["R"])
    w = ens(base, lambda rng: simulate100(rng, twist=1, Kn=0)["winding"])
    c["C1"] = (r < 0.20 and abs(w - 1) < 0.05, {"R": r, "winding": w})
    r = ens(base, lambda rng: simulate100(rng, twist=1, Kn=1.5)["R"])
    w = ens(base, lambda rng: simulate100(rng, twist=1, Kn=1.5)["winding"])
    c["C2"] = (r > 0.90 and abs(w) < 0.05, {"R": r, "winding": w})
    r = ens(base, lambda rng: simulate100(
        rng, twist=1, Kn=0, neighbour=False, mean_field=True)["R"])
    c["C3"] = (r > 0.90, {"R": r})
    rm = ens(base, lambda rng: simulate100(rng, twist=1, Kn=1.5)["R"])
    rd = ens(base, lambda rng: simulate100(
        rng, twist=1, Kn=1.5, omega_n=2.5)["R"])
    c["C4"] = (rm - rd > 0.25, {"matched": rm, "detuned": rd})
    r0 = ens(base, lambda rng: simulate100(rng, Kn=0)["R"], n=96)
    r1 = ens(base, lambda rng: simulate100(rng, Kn=1.5)["R"])
    c["C5"] = (r0 < 0.90 and r1 > 0.95 and r1 - r0 > 0.10,
               {"Kn0": r0, "Kn1.5": r1})
    ra = ens(base, lambda rng: simulate100(
        rng, twist=1, Kn=0.2, steps=200)["R"])
    rb = ens(base, lambda rng: simulate100(
        rng, twist=1, Kn=0.5, steps=200)["R"])
    c["C6"] = (ra < 0.50 and rb > 0.90, {"Kn0.2": ra, "Kn0.5": rb})
    T = 2 * math.pi
    i0 = ens(base, lambda rng: simulate100(
        rng, pacemaker=True, omega_n=1.0, delay=0)["I"])
    ih = ens(base, lambda rng: simulate100(
        rng, pacemaker=True, omega_n=1.0, delay=T / 2)["I"])
    ip = ens(base, lambda rng: simulate100(
        rng, pacemaker=True, omega_n=1.0, delay=T / 2,
        predictor=True)["I"])
    c["C7"] = (i0 - ih > 0.20 and abs(ip - i0) < 0.03,
               {"I0": i0, "Ihalf": ih, "Ipred": ip})
    ij = ens(base, lambda rng: simulate100(
        rng, pacemaker=True, omega_n=1.0, delay=0,
        delay_jitter=2.0)["I"])
    c["C8"] = (i0 - ij > 0.08, {"Ijit0": i0, "Ijit2": ij})
    ipj = ens(base, lambda rng: simulate100(
        rng, pacemaker=True, omega_n=1.0, delay=T / 2,
        delay_jitter=1.0, predictor=True)["I"])
    c["C9"] = (ip - ipj > 0.05, {"Ipred_jit0": ip, "Ipred_jit1": ipj})
    grid = []
    for q in (0.1, 1, 10):
        for g in (0.5, 1, 2):
            for e in (0.25, 1, 4):
                R = ens(base, lambda rng, q=q, g=g, e=e: simulate100(
                    rng, K=1.0, Kn=1.0, sigma=0.8, q_scale=q,
                    g_scale=g, eps_scale=e)["R"], n=48)
                U = R - 0.03 * math.log2(g * 2) \
                    - 0.03 * math.log2(e * 4) \
                    - 0.015 * math.log2(q * 10)
                grid.append((U, R, q, g, e))
    best = max(grid)
    corner = [x for x in grid if x[2:] == (10, 2, 4)][0]
    c["C10"] = (best[0] - corner[0] > 0.02 and best[1] > 0.95,
                {"best": best, "corner": corner})
    rlo = ens(base, lambda rng: simulate100(
        rng, Kn=1.5, sigma=1.2, eps_scale=0.25)["R"])
    rhi = ens(base, lambda rng: simulate100(
        rng, Kn=1.5, sigma=1.2, eps_scale=16)["R"])
    ratio = 1 / math.sqrt(16 / 0.25)
    c["C11"] = (rhi - rlo > 0.05 and ratio == 0.125,
                {"R_eps_lo": rlo, "R_eps_hi": rhi, "readout_ratio": ratio})
    alt = ["quartz", "salt"] * 4
    clu = ["quartz"] * 4 + ["salt"] * 4
    ra = ens(base, lambda rng: simulate100(
        rng, K=0.5, Kn=0, materials=alt, sigma=0.15)["R"], n=96)
    rc = ens(base, lambda rng: simulate100(
        rng, K=0.5, Kn=0, materials=clu, sigma=0.15)["R"], n=96)
    c["C12"] = (ra - rc > 0.03, {"alternating": ra, "clustered": rc})
    mats = ["stone"] * 6 + ["quartz"] * 2
    r = ens(base, lambda rng: simulate100(
        rng, K=1.0, Kn=0.5, materials=mats, sigma=0.2)["R"])
    c["C13"] = (r > 0.90, {"R": r})
    r1 = ens(base, lambda rng: simulate100(rng, Kn=1.5, dead=(0,))["R"])
    r4 = ens(base, lambda rng: simulate100(
        rng, Kn=1.5, dead=(0, 2, 4, 6))["R"])
    c["C14"] = (r1 > 0.95 and r4 < 0.85, {"dead1": r1, "dead4": r4})
    ln = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS, Kn=1.5)["lattice"])
    lb = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS, Kn=1.5, observer_K=2.0)["lattice"])
    la = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS, Kn=1.5, observer_K=2.0,
        observer_offsets=OFFS)["lattice"])
    c["C15"] = (ln - lb > 0.08 and abs(la - ln) < 0.02,
                {"none": ln, "blind": lb, "aligned": la})
    lblind = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS, Kn=2.0, offset_aware=False)["lattice"])
    c["C16"] = (lblind < 0.40 and ln > 0.95,
                {"blind_nucleus": lblind, "aware": ln})
    pat = [math.cos(o) for o in OFFS]
    seen = set()
    legit = attempt(pat, True, True, 0.10, nonce="n1", seen_nonces=seen)
    attacks = [
        attempt(pat, False, True, 0.99),
        attempt(pat, True, False, 0.99),
        attempt(pat, True, True, 0.99, nonce="n1", seen_nonces=seen),
        attempt(pat, True, True, 0.99, revoked=True),
    ]
    c["C17"] = (legit == pat
                and all(a == [0.0] * 8 for a in attacks),
                {"legit_exact": legit == pat,
                 "attack_deltas": [max(abs(x) for x in a)
                                    for a in attacks]})
    raw = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS2, Kn=1.5)["R"])
    ln2 = ens(base, lambda rng: simulate100(
        rng, offsets=OFFS2, Kn=1.5)["lattice"])
    shuf = OFFS2[3:] + OFFS2[:3]
    # wrong-template: lattice order of final theta vs shuffled offsets
    vals = []
    for i in range(16):
        res = simulate100(random.Random(base + i), offsets=OFFS2, Kn=1.5)
        from model100 import lattice_order
        vals.append(lattice_order(res["theta"], shuf))
    wrong = st.mean(vals)
    c["C18"] = (ln2 > 0.95 and raw < 0.20 and wrong < 0.60,
                {"lattice": ln2, "raw_R": raw, "wrong_template": wrong})
    rng = random.Random(base)
    lo = fidelity(pat, [p + rng.gauss(0, 0.05) for p in pat])
    hi = fidelity(pat, [p + rng.gauss(0, 1.5) for p in pat])
    flip = fidelity(pat, [-p for p in pat])
    c["C19"] = (lo > 0.95 and hi < 0.60 and flip < -0.95,
                {"low": lo, "high": hi, "flip": flip})
    ran = ens(base, lambda rng: simulate100(
        rng, Kn=0, steps=1600,
        sigma_schedule=lambda s, S: (2.2 + (0.3 - 2.2) * 2 * s / S if s < S / 2 else 0.3 + (0.05 - 0.3) * (2 * s / S - 1)))["R"], n=48)
    rhot = ens(base, lambda rng: simulate100(rng, Kn=0, sigma=2.2)["R"])
    c["C20"] = (ran > 0.95 and rhot < 0.85,
                {"anneal": ran, "hot": rhot})
    r0 = ens(base, lambda rng: simulate100(rng, n=16, twist=1, Kn=0)["R"])
    r1 = ens(base, lambda rng: simulate100(
        rng, n=16, twist=1, Kn=1.5)["R"])
    c["C21"] = (r0 < 0.20 and r1 > 0.90, {"n16_Kn0": r0, "n16_Kn": r1})
    return c


def main():
    out = {}
    for name, base in SETS.items():
        res = run_set(base)
        score = sum(1 for ok, _ in res.values() if ok)
        out[name] = {"score": f"{score}/{len(res)}",
                     "claims": {k: {"pass": ok, "values": v}
                                for k, (ok, v) in res.items()}}
        print(name, out[name]["score"])
        for k, (ok, v) in res.items():
            print(" ", k, "PASS" if ok else "FAIL", v)
    path = os.path.join(os.path.dirname(__file__), "results100_v4.json")
    with open(path, "w") as f:
        json.dump(out, f, indent=1, default=str)
    print("wrote", path)


if __name__ == "__main__":
    main()
