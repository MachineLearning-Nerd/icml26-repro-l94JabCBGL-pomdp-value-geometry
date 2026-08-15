# Reproduction status

## Current state

VERIFIED_SCOPED — all five paper claims have an independent computational
check on the complete supplied finite instances recorded in
outputs/summary.json. The result is scoped to those instances, exact
finite reductions, and the numerical tolerances in the audit; it does not
replace the paper's universal proofs.

The public repository is now named
[icml26-pomdp-value-function-geometry](https://github.com/MachineLearning-Nerd/icml26-pomdp-value-function-geometry).
Its only published branch is main, and its reachable commits use the
canonical MachineLearning-Nerd identity. See [BRANCH_AUDIT.md](BRANCH_AUDIT.md)
for the history and ref audit.

## Verification record

- Paper: [arXiv:2606.03048](https://arxiv.org/abs/2606.03048), OpenReview
  l94JabCBGL.
- Evidence: 343 Figure 2/3 policy values, 121 partial Figure 5 values, 121
  full Figure 5 values, and 1,681 rank-four off-image values.
- Regression suite: six tests in repro/tests/test_pomdp.py.
- Execution: CPU-only; no network, training, or model calls.
- Source manifest and limitations: [SOURCE_MANIFEST.md](SOURCE_MANIFEST.md).

The earlier campaign queue mentioned a possible Hugging Face publication, but
Space creation was quota-limited. No external publication is represented as
evidence for this repository; the reproducible GitHub source and checked-in
outputs are authoritative.
