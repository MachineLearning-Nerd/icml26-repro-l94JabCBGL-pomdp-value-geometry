# Claim-to-evidence ledger

This ledger explains what is checked, where the check is implemented, and
what the result does—and does not—establish. VERIFIED_SCOPED is intentionally
used instead of an unqualified theorem-level “verified.”

## C1 — semi-algebraic geometry

- **Paper connection:** Theorem 4.4, Remark 4.5, and Appendix E.4/Figure 5.
- **Implementation:** repro/src/audit.py::semialgebraic_geometry_audit and
  _sympy_model construct C(x)P=f(x) from rationalized supplied-instance
  constants. Every Cramer's-rule determinant-sign polynomial is factored with
  SymPy.
- **Evidence:** Under β=I, all four sign-polynomial factor-degree lists are
  [1, 1, 1, 1] and has_nonlinear_factor is false. Under the partial-
  observation kernel, all four lists are [1, 1, 2] and
  has_nonlinear_factor is true.
- **Arithmetic note:** The direct discriminant of
  945 x0² − 1620 x0 x1 + 675 x1² is 72,900; the paper prints 71,100.
  Both are positive, so this correction does not change the hyperbola
  conclusion.
- **Scope:** This is an exact algebraic check of the supplied 2×2×2 instance,
  not a proof for arbitrary model parameters.

## C2 — Theorem 3.9

- **Paper connection:** Theorem 3.9 and equations 5–8.
- **Implementation:** FinitePOMDP.theorem39_max_violation evaluates the
  exact finite support-function reduction for two-state planar zonotopes.
  direct_policy_audit checks every policy in the supplied grids and
  cross_classification_audit checks off-image values.
- **Evidence:** The complete Figure 2/3 policy grid contains 343 values; the
  maximum support violation is 7.771561172376096e-16. The partial Figure 5
  cross-classification checks 1,681 rank-four values, with 1,681 agreements
  among C2, C3, and C4.
- **Scope:** The finite facet reduction is exact for these two-state models;
  this repository does not claim to enumerate an arbitrary higher-dimensional
  infinite family.

## C3 — Theorem 4.2

- **Paper connection:** Proposition 4.1 and Theorem 4.2, equation 9.
- **Implementation:** FinitePOMDP.theorem42_system independently forms the
  centered D_i(x), C_i(x) systems. theorem42_certificate solves each
  bounded feasibility problem with SciPy/HiGHS, then records residuals and
  q bounds.
- **Evidence:** The Figure 2/3 audit checks 343 values with maximum residual
  6.2727600891321345e-15. The partial Figure 5 audit checks 121 values with
  maximum residual 1.2823075934420558e-14; the largest observed |q| is
  1.000000000000022.
- **Scope:** The LP is a numerical certificate for the supplied finite
  instances and tolerance, not a symbolic proof of the theorem.

## C4 — Theorem 4.4

- **Paper connection:** Theorem 4.4's finite determinantal description.
- **Implementation:** FinitePOMDP.theorem44_matrix builds the 2×2×2 Bellman
  system and theorem44_full_rank_certificate applies Cramer's rule. The
  sign products enforce policy nonnegativity; the residual checks the solved
  system. The same points are classified independently by C2 and C3.
- **Evidence:** All 121 partial-observation Figure 5 values and all 121
  full-observation values are full rank. Maximum policy-recovery errors are
  2.0913826226376386e-14 and 1.4765966227514582e-14, respectively. The
  off-image cross-check agrees at all 1,681 rank-four values; 185 are feasible.
- **Scope:** The certificate is restricted to the full-rank 2×2×2 stratum used
  by this audit.

## C5 — initial-distribution dependence

- **Paper connection:** Section 5, Figure 4, and Appendix E.2.
- **Implementation:** FinitePOMDP.globally_optimize_binary_policy searches
  the entire two-dimensional policy square with SHGO, then independently
  evaluates a vectorized 801×801 Bellman grid. The audit requires both methods
  to agree and the extrema to differ.
- **Evidence:**

  | Initial distribution ρ | SHGO/grid policy | Objective |
  | --- | --- | ---: |
  | (0.2, 0.8) | (1, 1) | 7.181818181818185 |
  | (0.5, 0.5) | (1, 1) | 6.6363636363636385 |
  | (0.8, 0.2) | (0, 0) | 6.630434782608698 |

- **Scope:** This reproduces the paper's supplied example and does not claim
  that every POMDP has an initial-distribution-dependent optimum.

## Re-running and reading the evidence

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
PYTHONPATH=repro .venv/bin/python repro/run_audit.py
PYTHONPATH=repro .venv/bin/python -m pytest -q repro/tests
python3 verify_final.py
~~~

The machine-readable result is outputs/summary.json; the full captured
stdout is outputs/audit_stdout.json. Source provenance and the PDF hash are
in SOURCE_MANIFEST.md and docs/paper_evidence.md.
