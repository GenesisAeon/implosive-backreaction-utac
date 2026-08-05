"""Tests for implosive-backreaction-utac."""

import math

import pytest

from implosive_backreaction_utac import (
    BuchertScalingModel,
    ViscousBackreaction,
    __version__,
    buchert_accelerates,
    compare_models,
    constant_g_dust_acceleration,
    decelerating_parameter_naive,
    e_buchert,
    e_decreasing_g,
    e_lcdm,
    e_viscous,
    naive_hypothesis_accelerates,
    q_of_a,
    viscosity_threshold,
    viscous_accelerates,
    w_eff_of_q,
    wall_void_backreaction,
)


def test_version():
    assert __version__ == "1.0.0"


# --- nogo.py --------------------------------------------------------------


def test_constant_g_dust_acceleration_always_negative_for_positive_rho():
    assert constant_g_dust_acceleration(1.0) < 0.0
    assert constant_g_dust_acceleration(0.0) == 0.0


def test_constant_g_dust_acceleration_rejects_negative_rho():
    with pytest.raises(ValueError, match="rho must be >= 0"):
        constant_g_dust_acceleration(-1.0)


def test_decelerating_parameter_naive_matches_formula():
    assert decelerating_parameter_naive(0.0) == pytest.approx(0.5)
    assert decelerating_parameter_naive(0.2) == pytest.approx(0.6)


def test_naive_hypothesis_never_accelerates_for_realistic_s():
    assert naive_hypothesis_accelerates(0.2) is False
    assert naive_hypothesis_accelerates(0.0) is False
    assert naive_hypothesis_accelerates(-1.0) is False  # boundary: q=0, not < 0


def test_naive_hypothesis_accelerates_only_for_extreme_negative_s():
    assert naive_hypothesis_accelerates(-1.5) is True


# --- buchert.py -------------------------------------------------------------


def test_wall_void_backreaction_matches_formula():
    assert wall_void_backreaction(f_v=0.5, h_v=2.0, h_w=1.0) == pytest.approx(
        6.0 * 0.5 * 0.5 * 1.0**2
    )


def test_wall_void_backreaction_zero_when_rates_equal():
    assert wall_void_backreaction(f_v=0.7, h_v=1.5, h_w=1.5) == 0.0


def test_wall_void_backreaction_rejects_out_of_range_fraction():
    with pytest.raises(ValueError, match="f_v must be in"):
        wall_void_backreaction(f_v=1.5, h_v=1.0, h_w=1.0)


def test_buchert_accelerates_condition():
    assert buchert_accelerates(q_d=10.0, g_newton=1.0, mean_rho=0.1) is True
    assert buchert_accelerates(q_d=0.1, g_newton=1.0, mean_rho=10.0) is False


def test_buchert_accelerates_rejects_negative_density():
    with pytest.raises(ValueError, match="mean_rho must be >= 0"):
        buchert_accelerates(q_d=1.0, g_newton=1.0, mean_rho=-1.0)


def test_buchert_scaling_model_rejects_singular_n():
    with pytest.raises(ValueError, match="n = -2"):
        BuchertScalingModel(q0=1.0, n=-2.0)


def test_buchert_scaling_model_r0_integrability_condition():
    model = BuchertScalingModel(q0=1.0, n=0.0)
    assert model.r0 == pytest.approx(-(0.0 + 6.0) / (0.0 + 2.0) * 1.0)


def test_buchert_scaling_model_w_x_de_sitter_like_at_n_zero():
    model = BuchertScalingModel(q0=1.0, n=0.0)
    assert model.w_x == pytest.approx(-1.0)


def test_buchert_scaling_model_w_x_dynamical_at_n_minus_half():
    model = BuchertScalingModel(q0=1.0, n=-0.5)
    assert model.w_x == pytest.approx(-5.0 / 6.0)


def test_buchert_scaling_model_transition_scale_factor():
    model = BuchertScalingModel(q0=1.0, n=0.0)
    a_tr = model.transition_scale_factor(g_newton=1.0, rho_m0=4.0 * math.pi / 3.0)
    # Q_0 * a_tr^0 = 4*pi*G*rho_m0*a_tr^-3 => a_tr^3 = 4*pi*G*rho_m0/Q_0
    expected = (4.0 * math.pi * 1.0 * (4.0 * math.pi / 3.0) / 1.0) ** (1.0 / 3.0)
    assert a_tr == pytest.approx(expected)


def test_buchert_scaling_model_transition_requires_positive_q0():
    model = BuchertScalingModel(q0=-1.0, n=0.0)
    with pytest.raises(ValueError, match="q0 > 0"):
        model.transition_scale_factor(g_newton=1.0, rho_m0=1.0)


def test_buchert_scaling_model_q_d_scaling():
    model = BuchertScalingModel(q0=2.0, n=-0.5)
    assert model.q_d(4.0) == pytest.approx(2.0 * 4.0**-0.5)


def test_buchert_scaling_model_effective_density():
    model = BuchertScalingModel(q0=2.0, n=0.0)
    assert model.effective_density(g_newton=1.0) == pytest.approx(2.0 / (4.0 * math.pi * 2.0))


def test_buchert_scaling_model_transition_requires_n_above_minus_three():
    model = BuchertScalingModel(q0=1.0, n=-3.5)
    with pytest.raises(ValueError, match="n > -3"):
        model.transition_scale_factor(g_newton=1.0, rho_m0=1.0)


# --- viscous.py --------------------------------------------------------------


def test_viscosity_threshold_formula():
    assert viscosity_threshold(hubble=1.0, g_newton=1.0) == pytest.approx(1.0 / (24.0 * math.pi))


def test_viscosity_threshold_rejects_negative_hubble():
    with pytest.raises(ValueError, match="hubble must be >= 0"):
        viscosity_threshold(hubble=-1.0, g_newton=1.0)


def test_viscous_backreaction_w_eff_de_sitter_limit():
    model = ViscousBackreaction(zeta=0.05, g_newton=1.0, h0=1.0)
    assert model.w_eff(1.0e6) == pytest.approx(-1.0, abs=1.0e-3)


def test_viscous_accelerates_condition():
    threshold = viscosity_threshold(hubble=1.0, g_newton=1.0)
    assert viscous_accelerates(zeta=threshold * 2.0, hubble=1.0, g_newton=1.0) is True
    assert viscous_accelerates(zeta=threshold * 0.5, hubble=1.0, g_newton=1.0) is False


def test_viscous_backreaction_rejects_invalid_params():
    with pytest.raises(ValueError, match="zeta must be >= 0"):
        ViscousBackreaction(zeta=-1.0, g_newton=1.0, h0=1.0)
    with pytest.raises(ValueError, match="h0 must be > 0"):
        ViscousBackreaction(zeta=0.0, g_newton=1.0, h0=0.0)


def test_viscous_backreaction_hubble_at_a_one_equals_h0():
    model = ViscousBackreaction(zeta=0.01, g_newton=1.0, h0=1.0)
    assert model.hubble(1.0) == pytest.approx(model.h0)


def test_viscous_backreaction_hubble_rejects_nonpositive_a():
    model = ViscousBackreaction(zeta=0.01, g_newton=1.0, h0=1.0)
    with pytest.raises(ValueError, match="a must be > 0"):
        model.hubble(0.0)


def test_viscous_backreaction_approaches_de_sitter_at_late_times():
    model = ViscousBackreaction(zeta=0.05, g_newton=1.0, h0=1.0)
    q_late = model.q(1.0e6)
    assert q_late == pytest.approx(-1.0, abs=1.0e-3)


def test_viscous_backreaction_matter_dominated_early_on():
    model = ViscousBackreaction(zeta=0.01, g_newton=1.0, h0=1.0)
    q_early = model.q(1.0e-6)
    assert q_early == pytest.approx(0.5, abs=1.0e-2)


# --- comparison.py -----------------------------------------------------------


def test_all_models_normalize_to_one_at_a_equals_one():
    assert e_lcdm(1.0, 9.0e-5, 0.30) == pytest.approx(1.0)
    assert e_buchert(1.0, 9.0e-5, 0.30, n=-0.5) == pytest.approx(1.0)
    assert e_viscous(1.0, 9.0e-5, beta_visc=0.55) == pytest.approx(1.0)
    assert e_decreasing_g(1.0, 9.0e-5, s=0.20) == pytest.approx(1.0)


def test_q_of_a_lcdm_matches_closed_form_without_radiation():
    # q0 = (Om0 - 2*OL0)/2 for flat matter+Lambda, no radiation.
    q0 = q_of_a(lambda a: e_lcdm(a, 0.0, 0.30), 1.0)
    assert q0 == pytest.approx((0.30 - 2.0 * 0.70) / 2.0, abs=1.0e-6)


def test_q_of_a_rejects_nonpositive_a():
    with pytest.raises(ValueError, match="a must be > 0"):
        q_of_a(lambda a: e_lcdm(a, 0.0, 0.30), 0.0)


def test_w_eff_of_q_matches_formula():
    assert w_eff_of_q(-1.0) == pytest.approx(-1.0)
    assert w_eff_of_q(0.5) == pytest.approx(0.0)


def test_compare_models_returns_all_four():
    results = compare_models(
        a=1.0, omega_r0=9.0e-5, omega_m0=0.30, n_buchert=-0.5, beta_visc=0.55, s_decreasing_g=0.20
    )
    assert {r.name for r in results} == {"LambdaCDM", "Buchert", "Viscous", "DecreasingG"}
    assert all(r.a == 1.0 for r in results)


def test_decreasing_g_never_accelerates_in_comparison():
    q = q_of_a(lambda a: e_decreasing_g(a, 9.0e-5, s=0.20), 1.0)
    assert q > 0.0
