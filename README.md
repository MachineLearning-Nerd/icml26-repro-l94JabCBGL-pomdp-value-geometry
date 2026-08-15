# ICML 2026 — POMDP Value-Function Geometry

Independent, CPU-only reproduction of the finite computational evidence for
**The Value Function Semi-Algebraic Set in Partially Observable Markov Decision
Processes** by Ryan A. Anderson and Guido Montúfar.

| Field | Value |
| --- | --- |
| Paper | [arXiv:2606.03048](https://arxiv.org/abs/2606.03048) |
| Paper HTML | [arxiv.org/html/2606.03048](https://arxiv.org/html/2606.03048) |
| OpenReview | [l94JabCBGL](https://openreview.net/forum?id=l94JabCBGL) |
| Repository | [MachineLearning-Nerd/icml26-pomdp-value-function-geometry](https://github.com/MachineLearning-Nerd/icml26-pomdp-value-function-geometry) |
| Former campaign name | icml26-repro-l94JabCBGL-pomdp-value-geometry |
| Reproduction status | VERIFIED_SCOPED |
| Runtime | CPU only; no network or model calls |
| Branches | main only; see [BRANCH_AUDIT.md](BRANCH_AUDIT.md) |

## What the paper does

The paper studies the set of value functions produced by infinite-horizon
POMDPs with memoryless stochastic policies. In a fully observable MDP the
corresponding value set is polyhedral. Under partial observation, the paper
shows that the set is instead described by polynomial equalities and
inequalities: a semi-algebraic geometry whose boundary can contain nonlinear
pieces. It gives three equivalent descriptions of the feasible value set—an
infinite piecewise-linear description, a finite zonotope description, and a
finite determinantal description—and shows that the best memoryless policy can
change when the initial-state distribution changes.

This repository independently implements those finite checks for the paper's
complete supplied Figure 2/3, Figure 4, and Figure 5 instances. It is a
computational audit, not a replacement for the paper's universal proofs.

## Claim results and scope

VERIFIED_SCOPED means that the claim is independently reproduced on the
specified finite instances and tolerances. It does not mean that this small
program proves the theorem for every POMDP.

| Claim | Paper connection | Independent evidence | Result |
| --- | --- | --- | --- |
| C1 — semi-algebraic rather than polyhedral geometry | Theorem 4.4, Remark 4.5, Appendix E.4/Figure 5 | Exact rational Cramer's-rule sign polynomials are factored for fully and partially observed versions of the supplied 2×2×2 instance. Full observation has only linear factors; partial observation has irreducible quadratic factors. | VERIFIED_SCOPED |
| C2 — infinite piecewise-linear characterization | Theorem 3.9, equations 5–8 | The exact planar support-function reduction checks 343 complete Figure 2/3 policy values and classifies 1,681 off-image rank-four values. Maximum direct support violation is 7.77e-16; all 1,681 three-way classifications agree. | VERIFIED_SCOPED |
| C3 — finite zonotope characterization | Proposition 4.1 and Theorem 4.2 | For every reference action, HiGHS solves the bounded systems D_i(x)q_i=C_i(x) with q_i∈[-1,1]. The audit checks 343 Figure 2/3 values and 121 partial Figure 5 values; maximum residual is 1.28e-14. | VERIFIED_SCOPED |
| C4 — finite determinantal characterization | Theorem 4.4 | Cramer's rule recovers all 121 full-rank partial-observation and all 121 full-observation Figure 5 policies, with maximum recovery error 2.10e-14; the rank-four off-image checks agree with C2 and C3 at all 1,681 points. | VERIFIED_SCOPED |
| C5 — dependence on the initial distribution | Section 5, Figure 4, Appendix E.2 | SHGO searches the complete [0,1]^2 policy square and is independently checked against an 801×801 Bellman grid. ρ=(0.2,0.8) selects (1,1); ρ=(0.8,0.2) selects (0,0). | VERIFIED_SCOPED |

The audit also records a small source correction: the printed Appendix E.4
homogeneous quadratic has direct discriminant 72,900, while the paper prints
71,100. Both are positive, so the stated hyperbola conclusion is unchanged.
The discrepancy is recorded transparently in outputs/summary.json and
[docs/paper_evidence.md](docs/paper_evidence.md).

## How each claim is produced

The production path is deliberately visible in code and in the portable JSON
record:

| Claim | Production path |
| --- | --- |
| C1 | repro/src/audit.py::semialgebraic_geometry_audit constructs the paper's C(x)P=f(x) system with rational constants, uses SymPy to factor every Cramer's-rule sign polynomial, and checks the Appendix E.4 discriminant directly. |
| C2 | repro/src/pomdp.py::theorem39_max_violation reduces the two-state infinite support family to the finite planar zonotope facet normals; direct_policy_audit and cross_classification_audit record the direct and off-image checks. |
| C3 | repro/src/pomdp.py::theorem42_certificate forms the centered D_i(x), C_i(x) systems and uses bounded HiGHS linear programs, including residual and box-bound checks. |
| C4 | repro/src/pomdp.py::theorem44_full_rank_certificate builds the 2×2×2 Bellman matrix, applies Cramer's rule, checks determinant-sign feasibility, and compares it with C2/C3 in cross_classification_audit. |
| C5 | repro/src/pomdp.py::globally_optimize_binary_policy uses SHGO over the whole policy square and an independently vectorized 801×801 Bellman calculation; repro/src/audit.py::initial_distribution_audit requires the optimum to flip. |

repro/run_audit.py runs all five paths and writes outputs/summary.json;
outputs/audit_stdout.json is the captured full run. The six focused regression
tests live in repro/tests/test_pomdp.py.

## Reproduce

~~~bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
PYTHONPATH=repro .venv/bin/python repro/run_audit.py
PYTHONPATH=repro .venv/bin/python -m pytest -q repro/tests
python3 verify_final.py
~~~

The audit uses the pinned numerical dependencies in
[requirements.txt](requirements.txt). It reads no external data at runtime,
does not train a model, and does not import the authors' implementation.

## Source and citation

The source paper, equation-level mapping, PDF hash, and author-release
cross-check are recorded in [docs/paper_evidence.md](docs/paper_evidence.md)
and [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md). The author release is pinned
for comparison only:
[ryan-a-anderson/pomdp-value-geometry@d7a01b1](https://github.com/ryan-a-anderson/pomdp-value-geometry/commit/d7a01b1fe16a3e38c7f4063fab6fae8e7704d6dc).

BibTeX for the paper:

~~~bibtex
@inproceedings{anderson2026value,
  title     = {The Value Function Semi-Algebraic Set in Partially Observable Markov Decision Processes},
  author    = {Anderson, Ryan A. and Mont{\'u}far, Guido},
  booktitle = {Proceedings of the 43rd International Conference on Machine Learning},
  year      = {2026},
  eprint    = {2606.03048},
  archivePrefix = {arXiv}
}
~~~

Please also see [CITATION.cff](CITATION.cff) for the software citation.

## Thank you

Thank you to Ryan A. Anderson and Guido Montúfar for the clear paper, the
carefully specified examples, and the public implementation that made an
independent reproduction and cross-check possible. Their code is treated as a
reference release here, not as a runtime dependency.

## Attribution

This reproduction and its audit trail are maintained by **MachineLearning-Nerd**.
All published repository commits use the canonical
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com> identity.
