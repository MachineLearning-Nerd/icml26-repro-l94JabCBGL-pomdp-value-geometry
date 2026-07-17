from __future__ import annotations

import numpy as np

from src.audit import (
    cross_classification_audit,
    direct_policy_audit,
    initial_distribution_audit,
    semialgebraic_geometry_audit,
)
from src.instances import figure4_222, figure5_222, geometry_223
from src.pomdp import FinitePOMDP


def test_figure_223_direct_values_satisfy_theorems_39_and_42():
    result = direct_policy_audit(FinitePOMDP(*geometry_223()), resolution=5)
    assert result["policy_values_checked"] == 125
    assert result["max_theorem39_support_violation"] <= 2e-8


def test_figure5_partial_values_recover_policies_by_cramers_rule():
    result = direct_policy_audit(FinitePOMDP(*figure5_222(True)), resolution=7)
    assert result["theorem44_full_rank_values"] == 49
    assert result["theorem44_max_policy_recovery_error"] < 1e-10


def test_three_theorem_characterizations_agree_off_the_policy_image():
    result = cross_classification_audit(FinitePOMDP(*figure5_222(True)), policy_resolution=9, value_resolution=35)
    assert result["three_way_agreements"] == result["rank_four_value_points_checked"]
    assert result["min_theorem39_violation_infeasible"] > 2e-8


def test_full_and_partial_observation_have_the_paper_factorization_contrast():
    result = semialgebraic_geometry_audit()
    assert not result["fully_observed"]["has_nonlinear_factor"]
    assert result["partially_observed"]["has_nonlinear_factor"]


def test_initial_distribution_changes_global_optimum():
    result = initial_distribution_audit()
    assert np.allclose(result["rho_0.2"]["policy"], [1.0, 1.0])
    assert np.allclose(result["rho_0.8"]["policy"], [0.0, 0.0])


def test_theorem44_recovers_an_interior_policy_not_just_a_corner():
    model = FinitePOMDP(*figure4_222())
    policy = model.policy_from_action_one(np.array([0.37, 0.61]))
    certificate = model.theorem44_full_rank_certificate(model.value(policy))
    assert certificate["feasible"]
    assert np.max(np.abs(certificate["policy"] - policy)) < 1e-10

