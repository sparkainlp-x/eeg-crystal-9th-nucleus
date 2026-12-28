# Make100 SUMMARY — EEG Crystal 9th Nucleus deep

5 years old: eight crystal lights holding hands in a ring can get
stuck twisted like a knot. The ninth light in the middle unties the
knot — but only if it listens to each light's own pattern. A centre
that shouts one pattern erases everybody.

Classical toy simulation, synthetic signals only. No brain, neuron,
consciousness, quantum, medical, or real-EEG claim. Material Q/g/eps
are scaled relative proxies, not measured constants.

## Scores (FAILs kept, bars never moved, fresh seeds each version)
- V1 18/21 + 19/21 (prereg sha256 `f13b32f3…`): FAIL C12 mix (A),
  C18 wrong-template 0.615 (rotation-correlated fingerprint),
  C20 anneal 0.88/0.94 (cooling too fast for neighbour ring).
- V2 18/21 + 21/21: fingerprint redesigned (wrong-template 0.136),
  C10/C12/C20 variance FAILs on one set.
- V3 20/21 + 20/21: two-stage anneal + precision; C12/C5 borderline.
- V4 **20/21 + 20/21**: only C12 FAIL both sets — alternating vs
  clustered quartz/salt gap −0.019/+0.023 at ensemble 96.
  **Dispersion is not a law at these parameters. Ceiling kept.**
- Tests 4/4 (`test_model100.py`).

## Laws (V4, both sets unless noted)
- Neighbour ring traps twist: Kn=0 R≈0.013–0.017, winding exactly 1.
  Mean-field untwists without nucleus (R≈0.9999) — topology is cause.
- Nucleus untwists: Kn=1.5 R≈0.9999, winding 0; threshold sharp,
  Kn=0.2 R≈0.24 vs Kn=0.5 R≈0.9998 at 200 steps. Scales to n=16.
- Detuned nucleus (omega_n=2.5): R≈0.51–0.53, excluded, not obeyed.
- Random-init neighbour trap R≈0.76–0.82 (bimodal), nucleus 0.9999.
- Delay = inverter: half-period delay I 0.956→0.649, predictor
  restores exactly. Jitter is the unfixable part: jitter 2.0 drops
  I to 0.74–0.78; predictor+jitter 1.0 still loses ~0.15.
  Predict the mean, suffer the variance.
- Joint Q/g/eps optimum is not buy-everything: all-max corner
  utility 0.718 vs best 0.903–0.906 (low Q-scale, high g, low eps
  under stated costs), best R 0.963–0.966 vs corner R 0.998 —
  last 0.035 of R is the expensive part.
- Dielectric wall both directions: eps shielding R 0.89–0.92→0.998,
  readout ratio exactly 1/8.
- Weak material != dead: 6 stone + 2 quartz R≈0.94–0.95 with nucleus;
  1 dead channel R≈0.999, 4 alternating dead R≈0.71.
- Observer agreement: blind observer lattice 0.85, fingerprint-
  aligned observer 0.99997 ≈ none. Watching in the pattern's own
  coordinates preserves it; watching blind rewrites it.
- Offset-blind nucleus lattice 0.198 vs offset-aware 0.9999:
  a centre that ignores identity erases it. Agreement, not force.
- Gate attacks (forged, no-consent high-metric, replay nonce,
  revoked) delta exactly 0.0; legit exact. Metric never gates.
- Identity: lattice 0.9999, raw R≈0.125, wrong template 0.136 —
  fingerprint design needs low rotation autocorrelation.
- Transfer fidelity 0.997 low noise, 0.26–0.32 high noise,
  sign-flip −1.000. Sign is information.
- Two-stage anneal neighbour ring R≈0.9997 vs stay-hot 0.70–0.72:
  slow cooling unties what fast cooling knots.

## Breakdown
1. The 9th nucleus earns its place topologically: neighbour-only
   rings have stable twisted states no local rule escapes; a centre
   reference breaks the winding. That is the strongest result here.
2. But centre authority must be offset-aware and frequency-matched,
   or it erases identity (0.198) or is excluded (R 0.51).
   Authority by agreement, measured three ways.
3. Latency engineering: fixed delay is invertible by prediction,
   jitter is not. Budget jitter, not just delay.
4. Materials: buy coupling g first, shielding eps trades readout,
   Q past agreement buys little; mix geometry (alternating vs
   clustered) did NOT replicate as a law — do not design on it.
5. Honest form of "travel": pattern fidelity across a boundary,
   degraded by noise, inverted by sign error, gated by identity
   AND consent. Nothing moves a mind.

## Limits
Toy parameters, illustrative material proxies, exact zeros
architectural, bimodal trap arms need large ensembles, C12 ceiling
kept, zero external replication. Next falsifiable: neighbour ring
with two nuclei (agreement vs conflict), jitter spectrum (1/f vs
white), real EEG only with credentialed collaborator.
