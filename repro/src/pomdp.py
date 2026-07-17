"""Independent finite-POMDP algebra used to audit Theorems 3.9, 4.2, and 4.4."""

from __future__ import annotations

from dataclasses import dataclass
from itertools import product

import numpy as np
from scipy.optimize import linprog, shgo


@dataclass(frozen=True)
class FinitePOMDP:
    """A discounted POMDP with memoryless stochastic observation policies.

    ``transitions[a, s, sp]`` and ``rewards[a, s]`` follow the paper's
    convention.  A policy has shape (observations, actions).
    """

    transitions: np.ndarray
    rewards: np.ndarray
    beta: np.ndarray
    gamma: float

    @property
    def states(self) -> int:
        return self.transitions.shape[1]

    @property
    def actions(self) -> int:
        return self.transitions.shape[0]

    @property
    def observations(self) -> int:
        return self.beta.shape[1]

    def policy_from_action_one(self, probabilities: np.ndarray) -> np.ndarray:
        """Make a binary-action policy from P(action=1 | observation)."""
        probabilities = np.asarray(probabilities, dtype=float)
        if self.actions != 2 or probabilities.shape != (self.observations,):
            raise ValueError("This convenience constructor is for binary actions only.")
        return np.column_stack((1.0 - probabilities, probabilities))

    def effective_policy(self, policy: np.ndarray) -> np.ndarray:
        policy = np.asarray(policy, dtype=float)
        if policy.shape != (self.observations, self.actions):
            raise ValueError("policy shape must be (observations, actions)")
        return self.beta @ policy

    def bellman_system(self, policy: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        tau = self.effective_policy(policy)
        transition = np.einsum("sa,ask->sk", tau, self.transitions)
        reward = np.einsum("sa,as->s", tau, self.rewards)
        return np.eye(self.states) - self.gamma * transition, reward

    def value(self, policy: np.ndarray) -> np.ndarray:
        matrix, reward = self.bellman_system(policy)
        return np.linalg.solve(matrix, reward)

    def all_binary_grid_policies(self, resolution: int) -> list[np.ndarray]:
        grid = np.linspace(0.0, 1.0, resolution)
        return [self.policy_from_action_one(np.asarray(point)) for point in product(grid, repeat=self.observations)]

    # Theorem 4.2 ---------------------------------------------------------
    def theorem42_system(self, value: np.ndarray, reference_action: int) -> tuple[np.ndarray, np.ndarray]:
        """Return D_i(x), C_i(x) in the paper's centered zonotope form.

        For binary actions, each observation has one free action after fixing
        ``reference_action``.  The theorem says exactly that C_i=D_i q_i for
        a q_i in [-1, 1]^|O|, for every reference action i.
        """
        x = np.asarray(value, dtype=float)
        free_actions = [a for a in range(self.actions) if a != reference_action]
        columns: list[np.ndarray] = []
        base_a = np.eye(self.states)
        base_b = np.zeros(self.states)
        coefficients: list[tuple[np.ndarray, np.ndarray]] = []

        for observation in range(self.observations):
            beta_column = self.beta[:, observation]
            a_ref = -self.gamma * beta_column[:, None] * self.transitions[reference_action]
            b_ref = beta_column * self.rewards[reference_action]
            base_a += a_ref
            base_b += b_ref
            for action in free_actions:
                a = -self.gamma * beta_column[:, None] * (self.transitions[action] - self.transitions[reference_action])
                b = beta_column * (self.rewards[action] - self.rewards[reference_action])
                coefficients.append((a, b))

        center = base_a @ x - base_b
        for a, b in coefficients:
            centered_coefficient = 0.5 * (a @ x - b)
            center += centered_coefficient
            columns.append(centered_coefficient)
        return np.column_stack(columns), center

    def theorem42_certificate(self, value: np.ndarray, tolerance: float = 1e-9) -> dict[str, object]:
        """Check every finite zonotope constraint in Theorem 4.2.

        Linear programming is deliberately used for rectangular D_i, avoiding
        a pseudoinverse/least-squares false positive.
        """
        certificates = []
        for reference_action in range(self.actions):
            deviation, center = self.theorem42_system(value, reference_action)
            result = linprog(
                c=np.zeros(deviation.shape[1]),
                A_eq=deviation,
                b_eq=center,
                bounds=[(-1.0, 1.0)] * deviation.shape[1],
                method="highs",
            )
            residual = float(np.max(np.abs(deviation @ result.x - center))) if result.success else float("inf")
            certificates.append(
                {
                    "reference_action": reference_action,
                    "feasible": bool(result.success and residual <= tolerance),
                    "max_residual": residual,
                    "max_abs_q": float(np.max(np.abs(result.x))) if result.success else float("inf"),
                }
            )
        return {"feasible": all(item["feasible"] for item in certificates), "certificates": certificates}

    def theorem39_max_violation(self, value: np.ndarray, reference_action: int) -> float:
        """Exact 2D support-function check for the Theorem 3.9 inequalities.

        In our two-state audit, every planar zonotope facet has a normal
        perpendicular to one of D_i's generators.  Checking those signed
        normals attains the supremum of the theorem's infinite homogeneous
        family of inequalities, including the 2x2x3 Figure-3 instance.
        """
        deviation, center = self.theorem42_system(value, reference_action)
        if deviation.shape[0] != 2:
            raise ValueError("exact support reduction is used only for two-state POMDPs")
        directions = []
        for column in deviation.T:
            normal = np.array([-column[1], column[0]])
            norm = np.linalg.norm(normal)
            if norm > 1e-14:
                directions.extend([normal / norm, -normal / norm])
        violations = [float(y @ center - np.sum(np.abs(y @ deviation))) for y in directions]
        return max(violations)

    # Theorem 4.4 ---------------------------------------------------------
    def theorem44_matrix(self, value: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Construct C(x)P=f(x) from Theorem 4.4, without author code."""
        x = np.asarray(value, dtype=float)
        columns = []
        for observation in range(self.observations):
            for action in range(self.actions):
                continuation = self.gamma * (self.transitions[action] @ x) + self.rewards[action]
                columns.append(self.beta[:, observation] * continuation)
        bellman_block = np.column_stack(columns)
        row_sums = np.zeros((self.observations, self.observations * self.actions))
        for observation in range(self.observations):
            row_sums[observation, observation * self.actions : (observation + 1) * self.actions] = 1.0
        return np.vstack((bellman_block, row_sums)), np.concatenate((x, np.ones(self.observations)))

    def theorem44_full_rank_certificate(self, value: np.ndarray, tolerance: float = 1e-9) -> dict[str, object]:
        """Cramer's-rule rank-4 stratum of Theorem 4.4 for 2x2x2 instances."""
        matrix, target = self.theorem44_matrix(value)
        if matrix.shape != (4, 4):
            raise ValueError("full-rank certificate is specialized to 2x2x2")
        determinant = float(np.linalg.det(matrix))
        replaced_determinants = []
        for column in range(4):
            replaced = matrix.copy()
            replaced[:, column] = target
            replaced_determinants.append(float(np.linalg.det(replaced)))
        if abs(determinant) <= tolerance:
            return {
                "full_rank": False,
                "determinant": determinant,
                "policy": None,
                "sign_products": [float("nan")] * 4,
                "feasible": False,
            }
        policy_flat = np.asarray(replaced_determinants) / determinant
        sign_products = [entry * determinant for entry in replaced_determinants]
        residual = float(np.max(np.abs(matrix @ policy_flat - target)))
        return {
            "full_rank": True,
            "determinant": determinant,
            "policy": policy_flat.reshape(self.observations, self.actions),
            "sign_products": sign_products,
            "residual": residual,
            "feasible": bool(min(sign_products) >= -tolerance and residual <= tolerance),
        }

    def global_objective(self, rho: np.ndarray, probabilities: np.ndarray) -> float:
        return float(np.asarray(rho) @ self.value(self.policy_from_action_one(probabilities)))

    def globally_optimize_binary_policy(self, rho: np.ndarray) -> dict[str, object]:
        """Two independent deterministic global searches over the full policy square."""
        rho = np.asarray(rho, dtype=float)
        if self.actions != 2 or self.states != 2 or self.observations != 2:
            raise ValueError("The global audit is specialized to the paper's 2x2x2 instance.")
        bounds = [(0.0, 1.0)] * self.observations
        objective = lambda p: -self.global_objective(rho, np.asarray(p))
        shgo_result = shgo(objective, bounds=bounds, n=256, iters=3, sampling_method="sobol")

        # Independent exhaustive grid computation, vectorized directly from
        # the 2x2 Bellman inverse rather than calling the optimizer's solve.
        dense = np.linspace(0.0, 1.0, 801)
        p0, p1 = np.meshgrid(dense, dense, indexing="ij")
        effective_one = self.beta[:, 0, None, None] * p0 + self.beta[:, 1, None, None] * p1
        transition = self.transitions[0, :, :, None, None] + effective_one[:, None, :, :] * (
            self.transitions[1, :, :, None, None] - self.transitions[0, :, :, None, None]
        )
        reward = self.rewards[0, :, None, None] + effective_one * (
            self.rewards[1, :, None, None] - self.rewards[0, :, None, None]
        )
        a00 = 1.0 - self.gamma * transition[0, 0]
        a01 = -self.gamma * transition[0, 1]
        a10 = -self.gamma * transition[1, 0]
        a11 = 1.0 - self.gamma * transition[1, 1]
        determinant = a00 * a11 - a01 * a10
        values0 = (reward[0] * a11 - a01 * reward[1]) / determinant
        values1 = (a00 * reward[1] - reward[0] * a10) / determinant
        grid_values = rho[0] * values0 + rho[1] * values1
        grid_index = np.unravel_index(int(np.argmax(grid_values)), grid_values.shape)
        grid_policy = np.array([dense[grid_index[0]], dense[grid_index[1]]])
        return {
            "policy": np.asarray(shgo_result.x),
            "objective": float(-shgo_result.fun),
            "grid_policy": grid_policy,
            "grid_objective": float(grid_values[grid_index]),
            "agreement": float(abs((-shgo_result.fun) - grid_values[grid_index])),
            "success": bool(shgo_result.success),
        }
