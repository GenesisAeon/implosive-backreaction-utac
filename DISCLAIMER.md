# DISCLAIMER — Real Physics, Honest Status, No Framework Bridge

**Status: real, peer-reviewed cosmological formalisms + a falsified naive reading + an open strong reading**

## What this is

- A testable implementation of **kinematical backreaction** (Buchert
  2000; Raesaenen 2004) and **effective viscous pressure** (Israel &
  Stewart 1979-consistent) as candidate mechanisms for late-time
  cosmic acceleration **without a fundamental dark-energy component**.
- The `WallVoidBackreaction`/`BuchertScalingModel` classes implement
  this package's actual representation of "implosive structuring":
  matter collapses into walls and filaments while voids expand faster;
  the variance between regional expansion rates (Q_D) can act as a
  positive, geometrically-sourced term in the *averaged* Einstein
  equations — not new energy, but a real consequence of nonlinear
  averaging (Buchert 2000).
- `ViscousBackreaction` implements a second, independent mechanism: an
  effective non-equilibrium pressure with a closed-form `H(a)` that
  transitions from matter-domination (`q -> 1/2`) to de-Sitter-like
  acceleration (`q -> -1`).
- `nogo.py` proves, honestly, that the **naive/weak** reading of the
  hypothesis ("a merely-decreasing average gravitational coupling
  density accelerates the universe") is mathematically false: for
  pressureless dust with constant G, `ddot(a)/a < 0` always, and a
  power-law-decreasing `G_eff(a)` makes deceleration *worse*, not
  better. This was a deliberately maximal-strictness falsification
  target — see "Origin of the No-Go" below — not a refutation of the
  mechanisms this package actually implements.

## What this is NOT

- **Not a claim that dark energy is solved.** The "strong" reading
  (structured backreaction / effective viscosity) is mathematically
  viable and falsifiable, not empirically confirmed. Green & Wald
  (2011) argue, within their own short-wavelength formalism, that
  small-scale inhomogeneities under reasonable energy conditions do
  NOT produce a relevant backreaction term — this is a live, unresolved
  dispute in the literature, represented here rather than hidden.
- **Not a data fit.** `compare_models()` and the example parameters in
  the README are demonstration calculations, matching the deep-research
  report's own framing ("Demonstrationsrechnungen, keine Datenfits").
  Fitting real Pantheon+ supernova, DESI BAO, or CMB data is out of
  scope for this package.
- **Not connected to `implosive-genesis` (P73) or `implosive-origin-utac`
  (P33).** Despite the similar name, this package is mathematically
  unrelated to both: `implosive-genesis` models consciousness/spacetime
  emergence (V_RIG, OIPK, Phi-scaling) and traces to the same Zenodo
  record (20722530) this package's originating research prompt
  referenced by name; `implosive-origin-utac` models pre-inflationary
  dark matter (UTAC Type-6). This package is deliberately, separately
  named to avoid a fourth meaning colliding with either.
- **No UTAC/CREP/AFET bridge.** Standalone cosmology; does not import
  any other GenesisAeon package.

## Origin of the No-Go (context, not an excuse)

The No-Go was produced by a deep-research prompt that deliberately
instructed maximal-strictness falsification of the plainest possible
reading of the hypothesis. That reading — "distributed matter simply
weakens gravitational deceleration" — is a real strawman worth ruling
out explicitly (it is a common first-intuition error), but it was never
the actual mechanism intended. The actual mechanism —  structured
collapse and void formation producing a growing variance term — is the
"strong" reading this package implements as `WallVoidBackreaction`, and
it is NOT ruled out by the No-Go.

## References

- Buchert, T. (2000). *General Relativity and Gravitation*, 32(1), 105-125. DOI: 10.1023/A:1001800617177.
- Raesaenen, S. (2004). *JCAP*, 0402, 003. DOI: 10.1088/1475-7516/2004/02/003.
- Wiltshire, D.L. (2007). *Physical Review Letters*, 99, 251101. DOI: 10.1103/PhysRevLett.99.251101.
- Green, S.R. & Wald, R.M. (2011). *Physical Review D*, 83, 084020. DOI: 10.1103/PhysRevD.83.084020.
- Israel, W. & Stewart, J.M. (1979). *Annals of Physics*, 118, 341-372. DOI: 10.1016/0003-4916(79)90130-1.

All five verified directly via web search (2026-08-05) before being
cited here, following this ecosystem's standard citation-verification
discipline.
