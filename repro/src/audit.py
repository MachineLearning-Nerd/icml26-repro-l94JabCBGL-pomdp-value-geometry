"""Claim-level, independent audits for arXiv:2606.03048."""

from __future__ import annotations

from itertools import product

import numpy as np
import sympy as sp

from .instances import figure4_222, figure5_222, geometry_223
from .pomdp import FinitePOMDP


TOLERANCE = 2e-8


def _model(factory) -> FinitePOMDP:
    return FinitePOMDP(*factory())


def direct_policy_audit(model: FinitePOMDP, resolution: int) -> dict[str, object]:
    """Audit policy values against Theorems 3.9/4.2 and, when applicable, 4.4."""
    policies = model.all_binary_grid_policies(resolution)
    max_t39_violation = -float("inf")
    max_t42_residual = 0.0
    max_t42_q = 0.0
    max_recovery_error = 0.0
    min_sign_product = float("inf")
    full_rank_values = 0
    theorem44_failures = 0

    for policy in policies:
        value = model.value(policy)
        theorem42 = model.theorem42_certificate(value)
        assert theorem42["feasible"], "A direct policy value must satisfy Theorem 4.2."
        for item in theorem42["certificates"]:
            max_t42_residual = max(max_t42_residual, float(item["max_residual"]))
            max_t42_q = max(max_t42_q, float(item["max_abs_q"]))
        for reference_action in range(model.actions):
            max_t39_violation = max(max_t39_violation, model.theorem39_max_violation(value, reference_action))

        if (model.states, model.actions, model.observations) == (2, 2, 2):
            theorem44 = model.theorem44_full_rank_certificate(value)
            if theorem44["full_rank"]:
                full_rank_values += 1
                recovered = np.asarray(theorem44["policy"])
                max_recovery_error = max(max_recovery_error, float(np.max(np.abs(recovered - policy))))
                min_sign_product = min(min_sign_product, float(min(theorem44["sign_products"])))
                theorem44_failures += int(not theorem44["feasible"])

    assert max_t39_violation <= TOLERANCE
    assert max_t42_residual <= TOLERANCE
    assert theorem44_failures == 0
    return {
        "policy_values_checked": len(policies),
        "max_theorem39_support_violation": max_t39_violation,
        "max_theorem42_linear_residual": max_t42_residual,
        "max_theorem42_abs_q": max_t42_q,
        "theorem44_full_rank_values": full_rank_values,
        "theorem44_max_policy_recovery_error": max_recovery_error if full_rank_values else None,
        "theorem44_min_determinant_sign_product": min_sign_product if full_rank_values else None,
    }


def cross_classification_audit(model: FinitePOMDP, policy_resolution: int = 13, value_resolution: int = 41) -> dict[str, object]:
    """Compare three independently encoded feasibility criteria off the policy image.

    Theorem 3.9 is evaluated as an exact finite support-function reduction in
    the two-state plane; Theorem 4.2 is a bounded LP; Theorem 4.4 is Cramer's
    determinant-sign condition on its rank-four stratum.
    """
    policy_values = np.asarray([model.value(policy) for policy in model.all_binary_grid_policies(policy_resolution)])
    lo = np.min(policy_values, axis=0) - 0.75
    hi = np.max(policy_values, axis=0) + 0.75
    coordinates = [np.linspace(lo[state], hi[state], value_resolution) for state in range(2)]
    checked = 0
    agreement = 0
    feasible = 0
    max_t39_violation_when_feasible = -float("inf")
    min_t39_violation_when_infeasible = float("inf")

    for point in product(*coordinates):
        value = np.asarray(point)
        theorem44 = model.theorem44_full_rank_certificate(value)
        if not theorem44["full_rank"]:
            continue
        checked += 1
        theorem42 = bool(model.theorem42_certificate(value)["feasible"])
        theorem39 = all(
            model.theorem39_max_violation(value, reference_action) <= TOLERANCE
            for reference_action in range(model.actions)
        )
        theorem44_feasible = bool(theorem44["feasible"])
        agreement += int(theorem39 == theorem42 == theorem44_feasible)
        if theorem44_feasible:
            feasible += 1
            max_t39_violation_when_feasible = max(
                max_t39_violation_when_feasible,
                max(model.theorem39_max_violation(value, action) for action in range(model.actions)),
            )
        else:
            min_t39_violation_when_infeasible = min(
                min_t39_violation_when_infeasible,
                max(model.theorem39_max_violation(value, action) for action in range(model.actions)),
            )

    assert checked > 1_000
    assert agreement == checked
    assert feasible > 0
    assert max_t39_violation_when_feasible <= TOLERANCE
    assert min_t39_violation_when_infeasible > TOLERANCE
    return {
        "rank_four_value_points_checked": checked,
        "three_way_agreements": agreement,
        "feasible_points": feasible,
        "max_theorem39_violation_feasible": max_t39_violation_when_feasible,
        "min_theorem39_violation_infeasible": min_t39_violation_when_infeasible,
    }


def _sympy_model(partially_observable: bool) -> tuple[sp.Matrix, sp.Matrix, tuple[sp.Symbol, sp.Symbol]]:
    """Build the paper's C(x)P=f(x) exactly using rational instance constants."""
    transitions, rewards, beta, gamma = figure5_222(partially_observable)
    rational = lambda z: sp.Rational(str(float(z)))
    x0, x1 = sp.symbols("x0 x1")
    x = sp.Matrix([x0, x1])
    columns = []
    for observation in range(2):
        for action in range(2):
            transition = sp.Matrix([[rational(item) for item in row] for row in transitions[action]])
            reward = sp.Matrix([rational(item) for item in rewards[action]])
            beta_column = sp.Matrix([rational(item) for item in beta[:, observation]])
            columns.append(sp.diag(*beta_column) * (rational(gamma) * transition * x + reward))
    matrix = sp.Matrix.hstack(*columns)
    row_sums = sp.Matrix([[1, 1, 0, 0], [0, 0, 1, 1]])
    return matrix.col_join(row_sums), sp.Matrix([x0, x1, 1, 1]), (x0, x1)


def symbolic_theorem44_audit(partially_observable: bool) -> dict[str, object]:
    """Factor the determinant sign polynomials generated by Theorem 4.4."""
    matrix, target, variables = _sympy_model(partially_observable)
    determinant = sp.factor(matrix.det())
    sign_polynomials = []
    factor_degrees = []
    for column in range(4):
        replaced = matrix.copy()
        replaced[:, column] = target
        sign = sp.factor(replaced.det() * determinant)
        sign_polynomials.append(str(sign))
        factor_degrees.append(
            sorted(
                [sp.Poly(factor, *variables).total_degree() for factor, power in sp.factor_list(sign)[1] for _ in range(power)]
            )
        )
    return {
        "determinant": str(determinant),
        "sign_polynomials": sign_polynomials,
        "factor_degrees": factor_degrees,
        "has_nonlinear_factor": any(any(degree > 1 for degree in degrees) for degrees in factor_degrees),
    }


def semialgebraic_geometry_audit() -> dict[str, object]:
    """Reproduce the Figure-5 factorization contrast algebraically."""
    fully_observed = symbolic_theorem44_audit(False)
    partially_observed = symbolic_theorem44_audit(True)
    assert not fully_observed["has_nonlinear_factor"]
    assert partially_observed["has_nonlinear_factor"]
    # This is K_0's homogeneous-quadratic discriminant in Appendix E.4.  The
    # paper prints 71,100, but direct integer arithmetic gives 72,900; both
    # are positive, so the stated hyperbola conclusion is unchanged.
    x0, x1 = sp.symbols("x0 x1")
    k0 = 945 * x0**2 - 1620 * x0 * x1 + 675 * x1**2 + 346 * x0 + 174 * x1 - 2600
    discriminant = int((-1620) ** 2 - 4 * 945 * 675)
    assert sp.factor(k0) == k0
    assert discriminant == 72_900
    return {
        "fully_observed": fully_observed,
        "partially_observed": partially_observed,
        "partial_k0_quadratic_discriminant": discriminant,
        "paper_printed_discriminant": 71_100,
    }


def initial_distribution_audit() -> dict[str, object]:
    """Reproduce the Figure-4 change in global optimal memoryless policy."""
    model = _model(figure4_222)
    low_state_zero = model.globally_optimize_binary_policy(np.array([0.2, 0.8]))
    high_state_zero = model.globally_optimize_binary_policy(np.array([0.8, 0.2]))
    balanced = model.globally_optimize_binary_policy(np.array([0.5, 0.5]))
    assert low_state_zero["success"] and high_state_zero["success"] and balanced["success"]
    assert max(low_state_zero["agreement"], high_state_zero["agreement"], balanced["agreement"]) < 2e-6
    assert np.max(np.abs(low_state_zero["policy"] - np.array([1.0, 1.0]))) < 1e-7
    assert np.max(np.abs(high_state_zero["policy"] - np.array([0.0, 0.0]))) < 1e-7
    assert np.linalg.norm(low_state_zero["policy"] - high_state_zero["policy"], ord=np.inf) > 0.99
    return {"rho_0.2": low_state_zero, "rho_0.5": balanced, "rho_0.8": high_state_zero}


def run_all() -> dict[str, object]:
    """Run all five scored-claim audits against the paper's supplied instances."""
    geometry_223_audit = direct_policy_audit(_model(geometry_223), resolution=7)
    figure5_partial_direct = direct_policy_audit(_model(lambda: figure5_222(True)), resolution=11)
    figure5_full_direct = direct_policy_audit(_model(lambda: figure5_222(False)), resolution=11)
    classification = cross_classification_audit(_model(lambda: figure5_222(True)))
    algebra = semialgebraic_geometry_audit()
    distribution = initial_distribution_audit()
    return {
        "paper": {"arxiv": "2606.03048", "openreview": "l94JabCBGL"},
        "claim_1_semialgebraic_vs_polyhedral": algebra,
        "claim_2_theorem_3_9": {
            "figure_2_3_direct_policy_audit": geometry_223_audit,
            "figure_5_partial_cross_classification": classification,
        },
        "claim_3_theorem_4_2": {
            "figure_2_3_direct_policy_audit": geometry_223_audit,
            "figure_5_partial_direct_policy_audit": figure5_partial_direct,
        },
        "claim_4_theorem_4_4": {
            "figure_5_partial_direct_policy_audit": figure5_partial_direct,
            "figure_5_full_direct_policy_audit": figure5_full_direct,
            "figure_5_partial_cross_classification": classification,
        },
        "claim_5_initial_distribution_dependence": distribution,
    }
