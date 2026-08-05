"""Buchert kinematical backreaction -- the 'strong' hypothesis.

Implements Raesaenen (2004)'s wall/void two-region toy model and the
analytic power-law closure of Buchert (2000)'s averaged Einstein
equations. This is the package's actual representation of "implosive
structuring": matter collapses into walls while voids expand faster,
and the resulting variance of regional expansion rates (Q_D) can act
as an effective, geometrically-sourced accelerating term.
"""

from __future__ import annotations

import math
from dataclasses import dataclass


def wall_void_backreaction(f_v: float, h_v: float, h_w: float) -> float:
    """Q_D = 6*f_v*f_w*(H_v-H_w)^2 (Raesaenen 2004 two-region approximation).

    f_v: void volume fraction (0 <= f_v <= 1). f_w = 1 - f_v.
    h_v, h_w: void and wall regional Hubble rates.
    Always >= 0: variance between regions can only add to Q_D, never
    subtract, in this two-region approximation (shear neglected).
    """
    if not 0.0 <= f_v <= 1.0:
        raise ValueError(f"f_v must be in [0, 1], got {f_v}")
    f_w = 1.0 - f_v
    return 6.0 * f_v * f_w * (h_v - h_w) ** 2


def accelerates(q_d: float, g_newton: float, mean_rho: float) -> bool:
    """Buchert (2000) acceleration condition at Lambda=0: Q_D > 4*pi*G*<rho>_D."""
    if mean_rho < 0:
        raise ValueError(f"mean_rho must be >= 0, got {mean_rho}")
    return q_d > 4.0 * math.pi * g_newton * mean_rho


@dataclass(frozen=True)
class BuchertScalingModel:
    """Power-law closure Q_D = Q_0*a^n, <R>_D = R_0*a^n (Buchert 2000 Sec. on integrability).

    R_0 is fixed by the integrability condition, not a free parameter:
    R_0 = -(n+6)/(n+2) * Q_0.
    """

    q0: float
    n: float

    def __post_init__(self) -> None:
        if self.n == -2.0:
            raise ValueError("n = -2 is excluded (integrability condition is singular)")

    @property
    def r0(self) -> float:
        """Curvature-scaling amplitude fixed by the integrability condition."""
        return -(self.n + 6.0) / (self.n + 2.0) * self.q0

    def q_d(self, a: float) -> float:
        return float(self.q0 * a**self.n)

    def effective_density(self, g_newton: float) -> float:
        """rho_X = Q_0 / (4*pi*G*(n+2)) -- the backreaction fluid's density amplitude."""
        return self.q0 / (4.0 * math.pi * g_newton * (self.n + 2.0))

    @property
    def w_x(self) -> float:
        """Effective equation of state w_X = -(n+3)/3.

        w_X < -1/3 (accelerating) whenever n > -2, given Q_0 > 0.
        """
        return -(self.n + 3.0) / 3.0

    def transition_scale_factor(self, g_newton: float, rho_m0: float) -> float:
        """a_tr where Q_0*a^n = 4*pi*G*rho_m0*a^-3 (matter-backreaction equality).

        Requires q0 > 0 and n > -3 (matter always overtaken at late times).
        """
        if self.q0 <= 0.0:
            raise ValueError("transition requires q0 > 0 (matter must be overtaken)")
        if self.n <= -3.0:
            raise ValueError(
                "transition requires n > -3 (backreaction must fall slower than matter)"
            )
        ratio = (4.0 * math.pi * g_newton * rho_m0) / self.q0
        return float(ratio ** (1.0 / (self.n + 3.0)))
