"""The naive/weak-hypothesis No-Go (deliberately maximal-strictness).

Establishes, honestly and explicitly, why a merely-decreasing average
gravitational coupling density does NOT by itself produce late-time
acceleration -- see DISCLAIMER.md for why this is included as a
falsification target for the *weak* reading of the hypothesis, not a
refutation of the *strong* reading (WallVoidBackreaction / viscous
backreaction) that this package actually implements.
"""

from __future__ import annotations

import math


def constant_g_dust_acceleration(rho: float, g_newton: float = 1.0) -> float:
    """ddot(a)/a for pressureless dust, constant G, Lambda=0 (Buchert 2000 baseline).

    Always < 0 for rho > 0: deceleration approaches zero as rho -> 0 but
    never changes sign. Raises ValueError for rho < 0 (unphysical).
    """
    if rho < 0:
        raise ValueError(f"rho must be >= 0, got {rho}")
    return -4.0 * math.pi * g_newton * rho / 3.0


def decelerating_parameter_naive(s: float) -> float:
    """q for G_eff(a) = G_0 * a^(-s), rho_m = rho_m0 * a^-3, no extra dynamics.

    q = (1+s)/2. For s > 0 (decreasing G_eff), q > 1/2: MORE deceleration
    than standard matter domination (q=1/2 at s=0), not acceleration.
    """
    return (1.0 + s) / 2.0


def naive_hypothesis_accelerates(s: float) -> bool:
    """True only if decelerating_parameter_naive(s) < 0 (q < 0 means acceleration).

    For any s >= -1, this is False: the naive, undynamical "decreasing
    coupling" reading of the hypothesis cannot produce acceleration on
    its own. This is the formal statement of the package's No-Go.
    """
    return decelerating_parameter_naive(s) < 0.0
