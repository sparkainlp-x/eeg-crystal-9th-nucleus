# Make100 PREREG — EEG Crystal 9th Nucleus deep

Frozen before audit. Classical toy, synthetic signals only, no brain /
consciousness / quantum / medical claim. Fresh disjoint seed sets
A=2026123100.., B=2027010100.., ensemble 16 per arm (32 for C12),
paired seeds across arms. Bars fixed here; FAILs kept.

- C1 Twisted neighbour ring, no nucleus: R<0.20 and |winding-1|<0.05.
- C2 Nucleus untwists: Kn=1.5, R>0.90 and |winding|<0.05.
- C3 Mean-field (no nucleus) untwists twist: R>0.90. Topology is cause.
- C4 Detuned nucleus (omega_n=2.5) untwist R at least 0.25 below matched.
- C5 Random init neighbour trap: Kn=0 R<0.90, Kn=1.5 R>0.95, gap>0.10.
- C6 Kn threshold at 200 steps: Kn=0.2 R<0.50, Kn=0.5 R>0.90.
- C7 Half-period delay (omega_n=1): I drops >0.20 vs delay 0;
  predictor restores within 0.03 of delay-0 I.
- C8 Delay jitter (delay 0): jitter=2.0 I at least 0.08 below jitter 0.
- C9 Predictor cannot fix jitter: half-delay+predictor jitter=1.0 I
  at least 0.05 below jitter-0 predictor I.
- C10 Joint Q/g/eps grid (q_scale .1/1/10, g .5/1/2, eps .25/1/4;
  K=Kn=1, sigma=0.8), utility U=R-0.03*log2(g*2)-0.03*log2(eps*4)
  -0.015*log2(q*10): all-max corner utility at least 0.02 below best,
  and best R>0.95. Optimum is not buy-everything corner.
- C11 Dielectric: sigma=1.2, Kn=1.5, eps_scale=16 R exceeds
  eps_scale=0.25 R by >0.05; readout ratio exactly 1/8 (1/sqrt(64)).
- C12 Material mix K=0.5 sigma=0.3 Kn=0: alternating quartz/salt R
  exceeds clustered (4+4) by >0.03. Dispersion beats segregation.
- C13 Weak material != dead: 6 stone + 2 quartz, Kn=0.5, R>0.90.
- C14 Dead channels Kn=1.5: 1 dead R>0.95; 4 alternating dead R<0.85.
- C15 Observer: blind observer K=2 lattice drop >0.08 vs none;
  fingerprint-aligned observer within 0.02 of none.
- C16 Nucleus offset-blind lattice <0.40; offset-aware >0.95.
  A centre that ignores identity erases it.
- C17 Gate attacks delta exactly 0.0: forged identity, no-consent
  high-metric, replayed nonce, revoked consent. Legit passes exact.
- C18 Identity fingerprint (neighbour+nucleus): lattice>0.95,
  raw R<0.20, shuffled-template match <0.60.
- C19 Transfer fidelity: low noise >0.95, high noise <0.60,
  sign-flipped <-0.95.
- C20 Annealing neighbour ring Kn=0: anneal 2.2->0.05 R>0.95,
  stay-hot sigma=2.2 R<0.85.
- C21 Scaling n=16 twist: Kn=0 R<0.20, Kn=1.5 R>0.90.
