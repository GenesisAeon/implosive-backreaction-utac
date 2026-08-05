"""Effective volume-viscosity backreaction (Eckart closure, background-level).

A third, independently-viable mechanism (Israel & Stewart 1979 provide
the causal theory this instantaneous Eckart closure approximates at
background level). Constant bulk viscosity zeta acting on pressureless
dust has a closed-form H(a) solution that transitions smoothly from
matter-dominated deceleration (q -> 1/2) to de-Sitter-like acceleration
(q -> -1) -- exactly the "structured-relaxation dominates late" shape
the hypothesis needs, without inhomogeneity/averaging at all.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def viscosity_threshold(hubble: float, g_newton: float) -> float:
    """Minimum zeta for acceleration: zeta > H / (24*pi*G)."""
    if hubble < 0:
        raise ValueError(f"hubble must be >= 0, got {hubble}")
    return hubble / (24.0 * math.pi * g_newton)


def accelerates(zeta: float, hubble: float, g_newton: float) -> bool:
    """True iff zeta exceeds viscosity_threshold(hubble, g_newton)."""
    return zeta > viscosity_threshold(hubble, g_newton)


@dataclass(frozen=True)
class ViscousBackreaction:
    """Constant-zeta Eckart cosmology: dH/dt = -1.5*H^2 + 12*pi*G*zeta*H.

    Closed-form solution: H(a) = H_inf + (H_0 - H_inf) * a^(-3/2), where
    H_inf = 8*pi*G*zeta is the asymptotic de-Sitter rate.
    """

    zeta: float
    g_newton: float
    h0: float

    def __post_init__(self) -> None:
        if self.zeta < 0.0:
            raise ValueError(f"zeta must be >= 0, got {self.zeta}")
        if self.h0 <= 0.0:
            raise ValueError(f"h0 must be > 0, got {self.h0}")

    @property
    def h_inf(self) -> float:
        """Asymptotic (de-Sitter-like) Hubble rate as a -> infinity."""
        return 8.0 * math.pi * self.g_newton * self.zeta

    def hubble(self, a: float) -> float:
        if a <= 0.0:
            raise ValueError(f"a must be > 0, got {a}")
        return float(self.h_inf + (self.h0 - self.h_inf) * a ** (-1.5))

    def w_eff(self, a: float) -> float:
        """Effective equation of state w_eff = Pi/rho = -H_inf/H(a)."""
        return -self.h_inf / self.hubble(a)

    def q(self, a: float) -> float:
        """Deceleration parameter q = 1/2 - 1.5*H_inf/H(a).

        q -> 1/2 as a -> 0 (early, matter-dominated); q -> -1 as
        a -> infinity (late, de-Sitter-like acceleration).
        """
        return 0.5 - 1.5 * self.h_inf / self.hubble(a)
