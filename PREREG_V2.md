# PREREG V2 — EEG Crystal 9th Nucleus (frozen before V2 audit)

V1 result 20/24 + 20/24, FAILs kept: C15/C16/C24 noise arms too weak
because quartz dielectric proxy eps=4.5 shields sigma by 1/sqrt(eps),
so effective noise was ~0.47x the stated sigma; C17 golden-angle
offsets form an arithmetic progression, so a rotation-shuffled template
differs only by a global phase and matches perfectly.

V2 changes mechanism only, bars identical to PREREG.md, fresh disjoint
seeds (A base 2026123900, B base 2026223900, claim offset c*1000):
- New material proxy "bare" (Q=60, g=1, eps=1): unshielded electrode.
  C15/C16/C24 noise arms use bare so stated sigma is effective sigma.
- C15 hot sigma 2.2 (anneal 2.2->0.05), bar unchanged anneal R>0.90,
  hot R<0.65.
- C24 high-noise sigma 2.8, bar unchanged fidelity <0.65.
- C17/C20/C24 fingerprint offsets non-arithmetic identity pattern
  [0, 0.9, 2.4, 3.1, 4.7, 5.5, 1.7, 3.9] (raw R=0.036, shuffled
  template match 0.409 by construction arithmetic), bars unchanged.
All other claims, thresholds, ensemble size identical to V1.
