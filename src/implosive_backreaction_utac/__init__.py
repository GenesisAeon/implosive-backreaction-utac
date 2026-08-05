"""implosive-backreaction-utac -- GenesisAeon Package 98.

Cosmological backreaction (Buchert 2000/Raesaenen 2004 kinematical
backreaction, Israel & Stewart 1979-consistent effective viscosity) as
a testable, falsifiable mechanism for late-time acceleration without a
fundamental dark-energy component. Distinct from implosive-genesis
(P73, consciousness/spacetime emergence) and implosive-origin-utac
(P33, pre-inflationary dark matter) -- see DISCLAIMER.md.
"""

from implosive_backreaction_utac.buchert import (
    BuchertScalingModel,
    wall_void_backreaction,
)
from implosive_backreaction_utac.buchert import (
    accelerates as buchert_accelerates,
)
from implosive_backreaction_utac.comparison import (
    ModelComparison,
    compare_models,
    e_buchert,
    e_decreasing_g,
    e_lcdm,
    e_viscous,
    q_of_a,
    w_eff_of_q,
)
from implosive_backreaction_utac.constants import (
    BUCHERT_2000_CITATION,
    BUCHERT_2000_DOI,
    GREEN_WALD_2011_CITATION,
    GREEN_WALD_2011_DOI,
    ISRAEL_STEWART_1979_CITATION,
    ISRAEL_STEWART_1979_DOI,
    PACKAGE_ID,
    RAESAENEN_2004_CITATION,
    RAESAENEN_2004_DOI,
    WILTSHIRE_2007_CITATION,
    WILTSHIRE_2007_DOI,
)
from implosive_backreaction_utac.nogo import (
    constant_g_dust_acceleration,
    decelerating_parameter_naive,
    naive_hypothesis_accelerates,
)
from implosive_backreaction_utac.viscous import (
    ViscousBackreaction,
    viscosity_threshold,
)
from implosive_backreaction_utac.viscous import (
    accelerates as viscous_accelerates,
)

__version__ = "1.0.0"

__all__ = [
    "BUCHERT_2000_CITATION",
    "BUCHERT_2000_DOI",
    "GREEN_WALD_2011_CITATION",
    "GREEN_WALD_2011_DOI",
    "ISRAEL_STEWART_1979_CITATION",
    "ISRAEL_STEWART_1979_DOI",
    "PACKAGE_ID",
    "RAESAENEN_2004_CITATION",
    "RAESAENEN_2004_DOI",
    "WILTSHIRE_2007_CITATION",
    "WILTSHIRE_2007_DOI",
    "BuchertScalingModel",
    "ModelComparison",
    "ViscousBackreaction",
    "buchert_accelerates",
    "compare_models",
    "constant_g_dust_acceleration",
    "decelerating_parameter_naive",
    "e_buchert",
    "e_decreasing_g",
    "e_lcdm",
    "e_viscous",
    "naive_hypothesis_accelerates",
    "q_of_a",
    "viscosity_threshold",
    "viscous_accelerates",
    "w_eff_of_q",
    "wall_void_backreaction",
]
