"""Background E(a)=H(a)/H0 comparison across LCDM and the three mechanisms.

Demonstration calculations, not data fits (see DISCLAIMER.md): these
functions let a caller compare q(z) shapes across models for chosen
parameters. Fitting real Pantheon+/DESI/CMB data is out of scope for
this package.
"""

from __future__ import annotations

import math
from collections.abc import Callable
from dataclasses import dataclass


def e_lcdm(a: float, omega_r0: float, omega_m0: float) -> float:
    """E(a) for flat LambdaCDM. omega_x0 = 1 - omega_r0 - omega_m0."""
    omega_x0 = 1.0 - omega_r0 - omega_m0
    return math.sqrt(omega_r0 * a**-4 + omega_m0 * a**-3 + omega_x0)


def e_buchert(a: float, omega_r0: float, omega_m0: float, n: float) -> float:
    """E(a) with a Buchert-scaling backreaction term a^n replacing Lambda."""
    omega_x0 = 1.0 - omega_r0 - omega_m0
    return math.sqrt(omega_r0 * a**-4 + omega_m0 * a**-3 + omega_x0 * a**n)


def e_viscous(a: float, omega_r0: float, beta_visc: float) -> float:
    """E(a) for constant-zeta Eckart viscous cosmology. beta_visc = H_inf/H0."""
    transient = math.sqrt(max(0.0, 1.0 - omega_r0)) - beta_visc
    return math.sqrt(omega_r0 * a**-4 + (beta_visc + transient * a**-1.5) ** 2)


def e_decreasing_g(a: float, omega_r0: float, s: float) -> float:
    """E(a) for the naive decreasing-G_eff control model (the No-Go case)."""
    return math.sqrt(omega_r0 * a**-4 + (1.0 - omega_r0) * a ** (-(3.0 + s)))


def q_of_a(e_func: Callable[[float], float], a: float, eps: float = 1.0e-5) -> float:
    """q(a) = -1 - d(ln E)/d(ln a), centered logarithmic derivative."""
    if a <= 0.0:
        raise ValueError(f"a must be > 0, got {a}")
    d_ln_e = (
        math.log(e_func(a * math.exp(eps))) - math.log(e_func(a * math.exp(-eps)))
    ) / (2.0 * eps)
    return -1.0 - d_ln_e


def w_eff_of_q(q: float) -> float:
    """Reconstructed effective background equation of state w_eff = (2q-1)/3.

    A background reconstruction of the total effective fluid, not
    necessarily the state of any single real component.
    """
    return (2.0 * q - 1.0) / 3.0


@dataclass(frozen=True)
class ModelComparison:
    """q(a) and w_eff(a) for a named model at a given scale factor."""

    name: str
    a: float
    q: float
    w_eff: float


def compare_models(
    a: float,
    omega_r0: float,
    omega_m0: float,
    n_buchert: float,
    beta_visc: float,
    s_decreasing_g: float,
) -> list[ModelComparison]:
    """Run all four E(a) models at *a* and return their q/w_eff side by side."""
    models = {
        "LambdaCDM": lambda x: e_lcdm(x, omega_r0, omega_m0),
        "Buchert": lambda x: e_buchert(x, omega_r0, omega_m0, n_buchert),
        "Viscous": lambda x: e_viscous(x, omega_r0, beta_visc),
        "DecreasingG": lambda x: e_decreasing_g(x, omega_r0, s_decreasing_g),
    }
    results = []
    for name, e_func in models.items():
        q = q_of_a(e_func, a)
        results.append(ModelComparison(name=name, a=a, q=q, w_eff=w_eff_of_q(q)))
    return results
