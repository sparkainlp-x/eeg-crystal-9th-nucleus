# Make100 PREREG V2 — mechanism fixes only, bars unmoved

V1 18/21 + 19/21, FAILs kept: C12 (A), C18 (both), C20 (both).
Fresh disjoint seeds C=2027011100.., D=2027012100... Same 21 bars as
PREREG.md. Mechanism changes only:
- C12: K=0.75 (was 0.5) — coupling enough for dispersion to matter.
- C18: fingerprint offsets redesigned for low rotation autocorrelation
  [3.267,4.281,0.747,4.535,1.144,5.89,5.723,2.69] (V1 offsets had a
  rotation-correlated shuffle, wrong-template 0.615).
- C20: anneal over 1600 steps (was 800) — slower cooling schedule.
All other claims/arms identical. Classical toy, no brain/consciousness
claim.
