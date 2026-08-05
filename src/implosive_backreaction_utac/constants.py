"""Citations and constants for implosive-backreaction-utac.

Every formalism here traces to a specific, verified, peer-reviewed
source on cosmological backreaction -- not to a GenesisAeon-internal
formula. Nothing here claims to have solved dark energy; see
DISCLAIMER.md for exactly what is and is not established.
"""

from __future__ import annotations

PACKAGE_ID: int = 98

# --- Buchert averaging / kinematical backreaction ----------------------

BUCHERT_2000_CITATION: str = (
    "Buchert, T. (2000). On average properties of inhomogeneous fluids "
    "in general relativity I: dust cosmologies. General Relativity and "
    "Gravitation, 32(1), 105-125."
)
BUCHERT_2000_DOI: str = "10.1023/A:1001800617177"
BUCHERT_2000_FINDING_NOTE: str = (
    "Derives the averaged Einstein equations for a domain D of "
    "irrotational dust: 3(a_D''/a_D) = -4*pi*G*<rho>_D + Q_D, where "
    "Q_D = (2/3)*Var(theta)_D - 2*<sigma^2>_D is the kinematical "
    "backreaction (expansion-rate variance minus shear). A positive "
    "Q_D can make the averaged scale factor accelerate even though "
    "every local dust region individually decelerates."
)

RAESAENEN_2004_CITATION: str = (
    "Raesaenen, S. (2004). Dark energy from backreaction. Journal of "
    "Cosmology and Astroparticle Physics, 0402, 003."
)
RAESAENEN_2004_DOI: str = "10.1088/1475-7516/2004/02/003"
RAESAENEN_2004_FINDING_NOTE: str = (
    "Two-region (wall/void) toy models: a domain split into a slower-"
    "expanding, collapsing 'wall' fraction and a faster-expanding "
    "'void' fraction can produce a positive, growing Q_D purely from "
    "the variance between the two regions' expansion rates -- the "
    "basis for this package's WallVoidBackreaction model."
)

WILTSHIRE_2007_CITATION: str = (
    "Wiltshire, D.L. (2007). Exact Solution to the Averaging Problem "
    "in Cosmology. Physical Review Letters, 99, 251101."
)
WILTSHIRE_2007_DOI: str = "10.1103/PhysRevLett.99.251101"
WILTSHIRE_2007_FINDING_NOTE: str = (
    "Timescape cosmology: an exact two-scale Buchert average in which "
    "observers in gravitationally bound 'wall' regions reconstruct the "
    "void-dominated averaged expansion as apparent acceleration, "
    "including differential clock rates between walls and voids -- not "
    "the claim that a_D itself literally accelerates in every frame."
)

GREEN_WALD_2011_CITATION: str = (
    "Green, S.R. & Wald, R.M. (2011). Newtonian and relativistic "
    "cosmologies. Physical Review D, 83, 084020."
)
GREEN_WALD_2011_DOI: str = "10.1103/PhysRevD.83.084020"
GREEN_WALD_2011_COUNTERPOSITION_NOTE: str = (
    "Counter-position, taken seriously here rather than omitted: within "
    "their short-wavelength formalism, small-scale inhomogeneities "
    "satisfying reasonable energy conditions do NOT produce an "
    "effective dark-energy-like backreaction term at leading order. "
    "The size and observational relevance of Q_D in the real universe "
    "is an active, unresolved dispute, not a settled result either way."
)

# --- Effective viscous pressure -----------------------------------------

ISRAEL_STEWART_1979_CITATION: str = (
    "Israel, W. & Stewart, J.M. (1979). Transient relativistic "
    "thermodynamics and kinetic theory. Annals of Physics, 118, "
    "341-372."
)
ISRAEL_STEWART_1979_DOI: str = "10.1016/0003-4916(79)90130-1"
ISRAEL_STEWART_1979_NOTE: str = (
    "The causal, relaxation-time-corrected theory of relativistic "
    "viscous fluids. The instantaneous Eckart closure (Pi = -3*zeta*H) "
    "used for the closed-form H(a) solution here is a background-level "
    "toy model; a fully causal treatment requires the Israel-Stewart "
    "relaxation equation tau*Pi_dot + Pi = -3*zeta*H + ..."
)

# --- Naive / weak-hypothesis No-Go --------------------------------------

NOGO_NOTE: str = (
    "For pressureless dust with constant G and no cosmological "
    "constant, ddot(a)/a = -4*pi*G*rho/3 < 0 for all rho > 0: a "
    "merely-decreasing average matter density approaches zero "
    "deceleration but never crosses into acceleration. A "
    "power-law-decreasing effective coupling G_eff(a) = G_0 * a^-s "
    "(s > 0) makes this WORSE, not better: q = (1+s)/2 > 1/2. This is "
    "a deliberately maximal-strictness falsification target (see "
    "DISCLAIMER.md) -- it rules out the naive 'weak' reading of the "
    "hypothesis, not the structured-backreaction 'strong' reading "
    "that WallVoidBackreaction and ViscousBackreaction implement."
)

# --- Numerical defaults (Wiltshire/Raesaenen two-region convention) ----

DEFAULT_OMEGA_M0: float = 0.30
"""Present-day mean matter density parameter, LCDM-comparable baseline."""

DEFAULT_OMEGA_R0: float = 9.0e-5
"""Present-day radiation density parameter (report's reproducible example)."""
