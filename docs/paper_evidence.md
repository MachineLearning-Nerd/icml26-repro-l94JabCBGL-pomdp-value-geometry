# Source and claim mapping

Primary source downloaded from `https://arxiv.org/pdf/2606.03048` on
2026-07-17:

```text
SHA-256 374b98536bc9c7918fb91dae626be5e921867cc4e0bd0fdaa8bf089e6493e113
```

The author experiment release is
`https://github.com/ryan-a-anderson/pomdp-value-geometry`, commit
`d7a01b1fe16a3e38c7f4063fab6fae8e7704d6dc`.  It is not imported by this
repository's runtime code.

| Challenge claim | Paper source | Clean-room check |
|---|---|---|
| C1 | Theorem 4.4, Remark 4.5, Appendix E.4 / Figure 5 | Construct `C(x)P=f(x)` with exact rationals; factor every Cramer's-rule determinant-sign polynomial under `β=I` and partial `β`. |
| C2 | Theorem 3.9 (eqs. 5–8) | Convert the homogeneous inequality family to a planar zonotope support test.  Its extremal directions are normals perpendicular to the finite generator columns. |
| C3 | Proposition 4.1 and Theorem 4.2 (eq. 9) | Form each centered `D_i(x),C_i(x)` independently and solve the box-constrained linear feasibility problem with HiGHS. |
| C4 | Theorem 4.4 | On the rank-four 2×2×2 stratum, use Cramer's rule: `det(C_t)det(C)≥0` is exactly the policy-nonnegativity condition.  Also compare it with C2 and C3 off the policy image. |
| C5 | Section 5, Figure 4, Appendix E.2 | Use the provided 2×2×2 matrices.  Optimize the whole `[0,1]^2` memoryless-policy square with SHGO, independently compare an exhaustive 801×801 direct Bellman grid, and require agreement. |

The finite audit is intentionally stronger than plotting a few policy samples:
it includes 1,681 off-image candidate values, for which three separately
implemented feasibility descriptions agree exactly.  Direct policies use the
complete observation-policy squares for the paper instances at the resolutions
recorded in `outputs/summary.json`.

## Corrected appendix arithmetic

Appendix E.4 writes the homogeneous quadratic part of `K₀` as

```text
945 x₀² − 1620 x₀x₁ + 675 x₁².
```

Its discriminant is `1620² − 4·945·675 = 72,900`, not `71,100` as printed.
The sign is positive in both cases, hence this correction does not alter the
paper's hyperbola conclusion.  The audit records both numbers transparently.

