# PREREG — EEG Crystal 9th Nucleus (frozen before audit)

Classical toy simulation. Synthetic EEG-like signals only. No brain,
neuron, consciousness, quantum, medical, or real-EEG claim. "Travel in
the holographic membrane" = metaphor for identity-pattern transfer
fidelity across a simulated boundary, nothing else. Material parameters
are scaled relative proxies (illustrative), not measured constants.

Architecture: 8 crystal elements on a headband ring (Kuramoto phases,
material proxies: resonance Q -> frequency spread 1.2/Q, piezoelectric
coupling g -> coupling multiplier, dielectric eps -> noise shielding
sigma/sqrt(eps) + readout attenuation 1/sqrt(eps)) + 9th nucleus centre
oscillator (synthetic "brain" pacemaker proxy) with inverter offset
0 (+) or pi (-). Arena analogy: ring (+) / nucleus (-) / reference (+).
Transfer I = |mean over 9 of exp(i(theta_j - phi - band_offset_j))|^2,
band_offset ring 0, nucleus pi for (+,-,+). Dual gate identity AND
consent; coherence metric never gates.

Ensemble: 16 realizations per claim per seed set. Seed set A base
2026122800, set B base 2026222800, claim c offset c*1000, disjoint.
dt=0.05 Euler. Claims on ensemble means unless exact identity stated.

- C1 cold crystal (+,+,+): R9 > 0.95.
- C2 (+,-,+) inverter: transfer I > 0.90 AND raw R9 within 0.06 of 7/9.
- C3 half-ring flip (4 of 8 offsets pi): transfer I vs intended
  (+,-,+) pattern < 0.45. Position matters, not flip count.
- C4 pulse timing: accumulation A(tau=T) > 0.99, A(tau=T/2) < 0.01.
- C5 alternating inverter: A_alt(tau=T/2) > 0.99 (rescues),
  A_alt(tau=T) < 0.01 (destroys).
- C6 feedback delay = inverter: half-period delayed nucleus feedback
  transfer I drops > 0.25 vs no delay; phase-advance predictor restores
  I within 0.05 of no-delay.
- C7 nucleus nucleation: pinned nucleus coupling crystallizes ring at
  short horizon, R_ring(Kn=2) - R_ring(Kn=0) > 0.30.
- C8 nucleus agreement: alignment cos(phi+off_n-Psi_ring) matched
  freq > 0.85, detuned (omega_n=2.5, Kn=1) < 0.35.
- C9 material Q: R(quartz-like Q=60) - R(salt-like Q=6) > 0.08 at K=0.8.
- C10 piezoelectric g: mean time-to-crystal (first R>0.9) ratio
  g=2 / g=0.5 < 0.65.
- C11 dielectric tradeoff: under external noise sigma=1.4,
  R(eps=9) - R(eps=1) > 0.12 AND readout attenuation 1/sqrt(9) < 0.4.
- C12 mixed-material ring (quartz/tourmaline/salt/stone proxies x2):
  R_ring > 0.90. Heterogeneity tolerated.
- C13 stone exclusion: one low-g detuned stone channel signed alignment
  < 0.55 while quartz others > 0.90.
- C14 nucleation seeds: 2 adjacent pinned R - 2 opposite pinned R > 0.15.
- C15 annealing: cooling sigma 1.6->0.05 ends R > 0.90; staying hot
  sigma=1.6 ends R < 0.65.
- C16 noise melt monotone: R(0.05) > R(1.0) > R(2.5), total drop > 0.40.
- C17 identity fingerprint: golden-angle lattice order > 0.95, raw
  R < 0.35, shuffled-template match < 0.55.
- C18 consent gate: forged-identity and no-consent transfer delta
  exactly 0.0; metric never gates (R=0.99 no-consent rejected,
  R=0.10 with identity+consent accepted).
- C19 assisted retry: noisy legit acceptance within 5 tries >= 0.95,
  attacker acceptance exactly 0.
- C20 observer: passive readout delta exactly 0.0; strong active
  observer (Ko=3 to fixed phase) drops fingerprint lattice order > 0.25.
- C21 symmetries: global flip dR < 1e-9 with signal sign flip;
  checkerboard ring cluster order > 0.99, global R < 0.15.
- C22 energy paid: utility U=R-0.06K argmax over K in {0.5,1,2,4,8}
  at K <= 2, and R(8)-R(2) < 0.03 (saturation).
- C23 readout: coherent/incoherent synthetic amplitude ratio > 3;
  one anti-phase defect in 8 gives R = 0.75 +- 0.02 (phasor identity).
- C24 membrane transfer fidelity (metaphor): pattern fidelity vs
  nucleus reference > 0.95 at sigma=0.05, < 0.65 at sigma=2.0, and
  sign-flipped readout fidelity < 0 (pattern arrives inverted).

FAILs kept forever. Bars never moved; fixes only under new prereg on
fresh seeds.
