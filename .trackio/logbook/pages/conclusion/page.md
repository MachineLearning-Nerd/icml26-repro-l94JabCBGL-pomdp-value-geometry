# Conclusion


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_6e0aa755de6f", "created_at": "2026-07-17T09:00:55+00:00", "title": "Claim-complete local result", "pinned": true, "pinned_at": "2026-07-17T09:00:56+00:00"}
-->
## Claim-complete local result

All five scored claims for arXiv:2606.03048 / OpenReview `l94JabCBGL` are independently reproduced on CPU. The source Figure 2/3 and Figure 4/5 finite instances are used at full supplied scope, with no trained model or subset.

- **C1:** Exact determinant-sign factorization is linear under full observability and has irreducible quadratics under partial observability.
- **C2–C4:** 343 direct Figure-2/3 policies satisfy the exact Theorem 3.9 support inequalities and Theorem 4.2 zonotope LPs (max residual `6.27e-15`); 121 Figure-5 policies recover by Theorem 4.4 Cramer certificates (max policy error `2.10e-14`); all 1,681 rank-four off-image values agree across all three characterizations.
- **C5:** Independent SHGO and an exhaustive 801×801 Bellman grid agree: rho=(.2,.8) chooses (1,1), while rho=(.8,.2) chooses (0,0).

The appendix prints the K0 quadratic discriminant as 71,100; direct arithmetic gives 72,900. Both are positive, so its hyperbola conclusion is unchanged.

| Scope | Cost |
|---|---|
| 2×2×3 and 2×2×2 paper instances; no proxy | CPU only, <30 s audit |
| 343 direct C2/C3 checks; 121 direct C4 checks | 1,681 off-image three-way checks |

Publication is queued because the campaign has reached the Hugging Face Space creation quota.
