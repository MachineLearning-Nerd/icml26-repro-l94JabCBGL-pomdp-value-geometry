#!/usr/bin/env python3
"""Fail-closed final-state checks for the POMDP reproduction repository."""

from __future__ import annotations

import json
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parent
CANONICAL = (
    "MachineLearning-Nerd",
    "MachineLearning-Nerd@users.noreply.github.com",
)
FINAL_REMOTE = "MachineLearning-Nerd/icml26-pomdp-value-function-geometry"


def run(*args: str) -> str:
    result = subprocess.run(args, cwd=ROOT, check=True, text=True, capture_output=True)
    return result.stdout.strip()


def require(condition: bool, message: str) -> None:
    if not condition:
        raise SystemExit(f"FAIL: {message}")


def number(mapping: dict, *keys: str) -> float:
    value = mapping
    for key in keys:
        value = value[key]
    return float(value)


def main() -> None:
    required = [
        "README.md",
        "STATUS.md",
        "CLAIM_EVIDENCE.md",
        "SOURCE_MANIFEST.md",
        "BRANCH_AUDIT.md",
        "CITATION.cff",
        "docs/paper_evidence.md",
        "outputs/summary.json",
        "outputs/audit_stdout.json",
        "repro/run_audit.py",
        "repro/src/audit.py",
        "repro/src/pomdp.py",
        "repro/tests/test_pomdp.py",
    ]
    for relative in required:
        require((ROOT / relative).is_file(), f"missing required file: {relative}")

    readme = (ROOT / "README.md").read_text(encoding="utf-8")
    for phrase in (
        "The Value Function Semi-Algebraic Set in Partially Observable Markov Decision Processes",
        "Ryan A. Anderson",
        "Guido Montúfar",
        "VERIFIED_SCOPED",
        "Thank you",
        "How each claim is produced",
        "finite instances",
        "MachineLearning-Nerd@users.noreply.github.com",
        "icml26-pomdp-value-function-geometry",
    ):
        require(phrase in readme, f"README missing required phrase: {phrase}")

    data = json.loads((ROOT / "outputs/summary.json").read_text(encoding="utf-8"))
    require(data["paper"] == {"arxiv": "2606.03048", "openreview": "l94JabCBGL"}, "paper identifiers changed")

    c1 = data["claim_1_semialgebraic_vs_polyhedral"]
    require(c1["fully_observed"]["has_nonlinear_factor"] is False, "full-observation factorization is not linear")
    require(c1["partially_observed"]["has_nonlinear_factor"] is True, "partial-observation factorization lost its nonlinear factor")
    require(c1["partial_k0_quadratic_discriminant"] == 72900, "corrected discriminant is missing")
    require(c1["paper_printed_discriminant"] == 71100, "paper's printed discriminant was not preserved")

    c2 = data["claim_2_theorem_3_9"]
    direct = c2["figure_2_3_direct_policy_audit"]
    cross = c2["figure_5_partial_cross_classification"]
    require(direct["policy_values_checked"] == 343, "C2 direct scope changed")
    require(number(direct, "max_theorem39_support_violation") <= 1e-10, "C2 direct support check failed")
    require(cross["rank_four_value_points_checked"] == 1681, "C2 off-image scope changed")
    require(cross["three_way_agreements"] == 1681, "C2/C3/C4 classifications disagree")
    require(number(cross, "min_theorem39_violation_infeasible") > 2e-8, "C2 separation margin disappeared")

    c3 = data["claim_3_theorem_4_2"]
    partial = c3["figure_5_partial_direct_policy_audit"]
    require(partial["policy_values_checked"] == 121, "C3 partial scope changed")
    require(partial["theorem44_full_rank_values"] == 121, "C3 partial rank scope changed")
    require(number(partial, "max_theorem42_linear_residual") <= 1e-10, "C3 LP residual is too large")

    c4 = data["claim_4_theorem_4_4"]
    full = c4["figure_5_full_direct_policy_audit"]
    require(full["policy_values_checked"] == 121, "C4 full-observation scope changed")
    require(full["theorem44_full_rank_values"] == 121, "C4 full-observation rank scope changed")
    require(number(full, "theorem44_max_policy_recovery_error") <= 1e-10, "C4 full recovery error is too large")
    require(number(partial, "theorem44_max_policy_recovery_error") <= 1e-10, "C4 partial recovery error is too large")

    c5 = data["claim_5_initial_distribution_dependence"]
    require(c5["rho_0.2"]["success"] and c5["rho_0.8"]["success"], "C5 optimizer did not succeed")
    require(c5["rho_0.2"]["grid_policy"] == [1.0, 1.0], "C5 low-state optimum changed")
    require(c5["rho_0.8"]["grid_policy"] == [0.0, 0.0], "C5 high-state optimum changed")
    require(number(c5["rho_0.2"], "agreement") <= 1e-8, "C5 low-state search/grid disagreement")
    require(number(c5["rho_0.8"], "agreement") <= 1e-8, "C5 high-state search/grid disagreement")

    remote = run("git", "remote", "get-url", "origin")
    require(FINAL_REMOTE in remote, f"origin does not point to the final repository: {remote}")
    require(run("git", "branch", "--show-current") == "main", "working branch is not main")
    refs = run("git", "for-each-ref", "--format=%(refname)").splitlines()
    require(not any("orx/" in ref for ref in refs), "an orx branch/ref remains")
    require(
        all(ref in {"refs/heads/main", "refs/remotes/origin/HEAD", "refs/remotes/origin/main"} for ref in refs),
        f"unexpected Git refs remain: {refs}",
    )

    identities = run("git", "log", "--all", "--format=%an%x00%ae%x00%cn%x00%ce").splitlines()
    for identity in identities:
        fields = identity.split("\x00")
        require(tuple(fields) == (*CANONICAL, *CANONICAL), f"non-canonical reachable identity: {identity}")
    require(not run("git", "status", "--porcelain"), "working tree is not clean")

    print("PASS: required documentation and evidence files")
    print("PASS: paper identifiers, claim scopes, and recorded metrics")
    print("PASS: final repository, branch, refs, and canonical identities")
    print("PASS: clean working tree")


if __name__ == "__main__":
    main()
