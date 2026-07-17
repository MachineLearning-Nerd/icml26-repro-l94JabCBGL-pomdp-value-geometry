# POMDP value-function geometry — claim-complete reproduction

This is a clean-room, CPU-only reproduction of all five scored claims for
**“The Value Function Semi-Algebraic Set in Partially Observable Markov
Decision Processes”** (Anderson & Montúfar, ICML 2026; arXiv:2606.03048;
OpenReview `l94JabCBGL`).

The audit operates on the paper's complete finite Figure 2/3, Figure 4, and
Figure 5 instances—not a reduced benchmark, trained model, or sampled proxy.
It implements the Bellman systems and certificates independently of the
authors' code.  The author release is pinned only as an implementation
cross-check: `ryan-a-anderson/pomdp-value-geometry@d7a01b1`.

## Result

All five claims are locally supported.  `outputs/summary.json` is the portable
claim-level record; `outputs/audit_stdout.json` is the captured full run.

| Claim | Independent evidence | Result |
|---|---|---|
| C1 — feasible POMDP value set is semi-algebraic, unlike the fully observed polyhedral case | Exact Cramer's-rule sign polynomials from Theorem 4.4 factor only into linear factors under `β=I`, while the partial-observation instance has irreducible quadratic factors. | verified |
| C2 — Theorem 3.9 infinite piecewise-linear characterization | Exact support-function reduction checks every planar zonotope facet. 343 paper-instance policy values have max violation `7.77e-16`; 1,681 off-image rank-four points agree with C2/C3/C4. | verified |
| C3 — Theorem 4.2 finite zonotope characterization | Bounded LP certificates (`D_i q_i=C_i`, `q_i∈[-1,1]`) pass every reference action for 343 Figure-2/3 policy values; max residual `6.27e-15`. | verified |
| C4 — Theorem 4.4 finite semi-algebraic/determinantal description | 121 complete Figure-5 policies have full-rank determinant certificates, with policy recovery error at most `2.10e-14`; the three characterizations agree at all 1,681 rank-four off-image points. | verified |
| C5 — partial observation makes an optimum depend on the initial distribution | Independent SHGO global search and exhaustive 801×801 Bellman grid agree. For `ρ=(.2,.8)` the optimum is `(1,1)`; for `ρ=(.8,.2)` it is `(0,0)`. | verified |

The Appendix E.4 printed discriminant has a minor arithmetic typo: direct
integer computation is `72,900`, rather than `71,100`.  It remains positive,
so the claimed hyperbolic nonlinear-boundary conclusion is unchanged.

## Re-run

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
PYTHONPATH=repro .venv/bin/python repro/run_audit.py
PYTHONPATH=repro .venv/bin/python -m pytest -q repro/tests
```

## Scope and cost

| Item | Value |
|---|---|
| Hardware | CPU only |
| Network / model calls | none at execution time |
| Main audit | under 30 seconds on this host |
| Evidence scale | full supplied 2×2×3 and 2×2×2 theorem instances; 343 direct Figure-2/3 policies, 121 Figure-5 policies, and 1,681 off-image determinant checks |
| What this establishes | Direct, independent computational reproductions of each finite theorem/geometry claim and the supplied initial-distribution example |
| What it does not claim | A replacement for the paper's universal proofs or an empirical claim beyond the paper's specified finite instances |

See [the source and method record](docs/paper_evidence.md) for equation-level
mapping and source hashes.

