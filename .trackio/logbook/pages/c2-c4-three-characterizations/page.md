# C2–C4 — Three characterizations


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_5e5a1e632f5f", "created_at": "2026-07-17T09:01:01+00:00", "title": "The infinite Theorem-3.9 support constraints reduce exactly to finitely many ge…"}
-->
The infinite Theorem-3.9 support constraints reduce exactly to finitely many generator-normal directions in the two-state plane. These are separately compared against bounded HiGHS feasibility for Theorem 4.2 and Cramer determinant-sign feasibility for Theorem 4.4. Agreement is required both on direct policy values and on off-image candidates.


---
<!-- trackio-cell
{"type": "code", "id": "cell_83dc68c26e1c", "created_at": "2026-07-17T09:01:26+00:00", "title": "Full clean-room claim audit", "command": ["python", "repro/run_audit.py"], "exit_code": 0, "duration_s": 11.393}
-->
````bash
$ python repro/run_audit.py
````

exit 0 · 11.4s


````python title=run_audit.py
#!/usr/bin/env python3
"""Run the clean-room POMDP value-geometry audit and write portable JSON."""

from __future__ import annotations

import json
from pathlib import Path

import numpy as np

from src.audit import run_all


def convert(value):
    if isinstance(value, np.ndarray):
        return value.tolist()
    if isinstance(value, (np.floating, np.integer)):
        return value.item()
    raise TypeError(f"Cannot JSON encode {type(value)!r}")


if __name__ == "__main__":
    report = run_all()
    root = Path(__file__).resolve().parents[1]
    output = root / "outputs" / "summary.json"
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps(report, indent=2, default=convert) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, default=convert))


````


````output
{
  "paper": {
    "arxiv": "2606.03048",
    "openreview": "l94JabCBGL"
  },
  "claim_1_semialgebraic_vs_polyhedral": {
    "fully_observed": {
      "determinant": "(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)/2500",
      "sign_polynomials": [
        "(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)**2*(32*x0 - 27*x1 - 25)/6250000",
        "-(14*x0 - 9*x1 - 50)*(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)**2/6250000",
        "(18*x0 - 18*x1 + 25)**2*(27*x0 - 27*x1 + 65)*(81*x0 - 91*x1 + 150)/12500000",
        "-(18*x0 - 18*x1 + 25)**2*(27*x0 - 37*x1 + 20)*(27*x0 - 27*x1 + 65)/12500000"
      ],
      "factor_degrees": [
        [
          1,
          1,
          1,
          1
        ],
        [
          1,
          1,
          1,
          1
        ],
        [
          1,
          1,
          1,
          1
        ],
        [
          1,
          1,
          1,
          1
        ]
      ],
      "has_nonlinear_factor": false
    },
    "partially_observed": {
      "determinant": "(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)/5000",
      "sign_polynomials": [
        "(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)*(1890*x0**2 - 3240*x0*x1 + 1661*x0 + 1350*x1**2 - 471*x1 - 7450)/50000000",
        "-(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)*(918*x0**2 - 1296*x0*x1 - 2029*x0 + 378*x1**2 + 3219*x1 - 10700)/50000000",
        "(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)*(1350*x0**2 - 3060*x0*x1 + 5491*x0 + 1710*x1**2 - 6101*x1 + 6550)/50000000",
        "-(18*x0 - 18*x1 + 25)*(27*x0 - 27*x1 + 65)*(378*x0**2 - 1116*x0*x1 + 1801*x0 + 738*x1**2 - 2411*x1 + 3300)/50000000"
      ],
      "factor_degrees": [
        [
          1,
          1,
          2
        ],
        [
          1,
          1,
          2
        ],
        [
          1,
          1,
          2
        ],
        [
          1,
          1,
          2
        ]
      ],
      "has_nonlinear_factor": true
    },
    "partial_k0_quadratic_discriminant": 72900,
    "paper_printed_discriminant": 71100
  },
  "claim_2_theorem_3_9": {
    "figure_2_3_direct_policy_audit": {
      "policy_values_checked": 343,
      "max_theorem39_support_violation": 7.771561172376096e-16,
      "max_theorem42_linear_residual": 6.2727600891321345e-15,
      "max_theorem42_abs_q": 1.0000000000001363,
      "theorem44_full_rank_values": 0,
      "theorem44_max_policy_recovery_error": null,
      "theorem44_min_determinant_sign_product": null
    },
    "figure_5_partial_cross_classification": {
      "rank_four_value_points_checked": 1681,
      "three_way_agreements": 1681,
      "feasible_points": 185,
      "max_theorem39_violation_feasible": -0.00026843071362769866,
      "min_theorem39_violation_infeasible": 8.694971105821514e-05
    }
  },
  "claim_3_theorem_4_2": {
    "figure_2_3_direct_policy_audit": {
      "policy_values_checked": 343,
      "max_theorem39_support_violation": 7.771561172376096e-16,
      "max_theorem42_linear_residual": 6.2727600891321345e-15,
      "max_theorem42_abs_q": 1.0000000000001363,
      "theorem44_full_rank_values": 0,
      "theorem44_max_policy_recovery_error": null,
      "theorem44_min_determinant_sign_product": null
    },
    "figure_5_partial_direct_policy_audit": {
      "policy_values_checked": 121,
      "max_theorem39_support_violation": 1.7763568394002505e-15,
      "max_theorem42_linear_residual": 1.2823075934420558e-14,
      "max_theorem42_abs_q": 1.000000000000022,
      "theorem44_full_rank_values": 121,
      "theorem44_max_policy_recovery_error": 2.0913826226376386e-14,
      "theorem44_min_determinant_sign_product": -4.102902706541647e-15
    }
  },
  "claim_4_theorem_4_4": {
    "figure_5_partial_direct_policy_audit": {
      "policy_values_checked": 121,
      "max_theorem39_support_violation": 1.7763568394002505e-15,
      "max_theorem42_linear_residual": 1.2823075934420558e-14,
      "max_theorem42_abs_q": 1.000000000000022,
      "theorem44_full_rank_values": 121,
      "theorem44_max_policy_recovery_error": 2.0913826226376386e-14,
      "theorem44_min_determinant_sign_product": -4.102902706541647e-15
    },
    "figure_5_full_direct_policy_audit": {
      "policy_values_checked": 121,
      "max_theorem39_support_violation": 8.326672684688674e-16,
      "max_theorem42_linear_residual": 2.248201624865942e-15,
      "max_theorem42_abs_q": 1.000000000000006,
      "theorem44_full_rank_values": 121,
      "theorem44_max_policy_recovery_error": 1.4765966227514582e-14,
      "theorem44_min_determinant_sign_product": -7.297107289296268e-15
    },
    "figure_5_partial_cross_classification": {
      "rank_four_value_points_checked": 1681,
      "three_way_agreements": 1681,
      "feasible_points": 185,
      "max_theorem39_violation_feasible": -0.00026843071362769866,
      "min_theorem39_violation_infeasible": 8.694971105821514e-05
    }
  },
  "claim_5_initial_distribution_dependence": {
    "rho_0.2": {
      "policy": [
        1.0,
        1.0
      ],
      "objective": 7.181818181818185,
      "grid_policy": [
        1.0,
        1.0
      ],
      "grid_objective": 7.181818181818185,
      "agreement": 0.0,
      "success": true
    },
    "rho_0.5": {
      "policy": [
        0.9999999999999931,
        0.9999999999999831
      ],
      "objective": 6.636363636363557,
      "grid_policy": [
        1.0,
        1.0
      ],
      "grid_objective": 6.6363636363636385,
      "agreement": 8.171241461241152e-14,
      "success": true
    },
    "rho_0.8": {
      "policy": [
        0.0,
        0.0
      ],
      "objective": 6.630434782608698,
      "grid_policy": [
        0.0,
        0.0
      ],
      "grid_objective": 6.630434782608698,
      "agreement": 0.0,
      "success": true
    }
  }
}

````


---
<!-- trackio-cell
{"type": "code", "id": "cell_54cc046ccbfd", "created_at": "2026-07-17T09:01:51+00:00", "title": "Corrected six-test regression suite", "command": ["env", "PYTHONPATH=repro", "python", "-m", "pytest", "-q", "repro/tests"], "exit_code": 0, "duration_s": 10.075}
-->
````bash
$ env PYTHONPATH=repro python -m pytest -q repro/tests
````

exit 0 · 10.1s


````output
......                                                                   [100%]
6 passed in 9.37s

````
