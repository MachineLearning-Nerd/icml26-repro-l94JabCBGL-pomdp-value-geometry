# Source manifest

## Primary paper

- Title: *The Value Function Semi-Algebraic Set in Partially Observable Markov
  Decision Processes*.
- Authors: Ryan A. Anderson and Guido Montúfar.
- arXiv: [2606.03048](https://arxiv.org/abs/2606.03048), submitted version v1.
- OpenReview: [l94JabCBGL](https://openreview.net/forum?id=l94JabCBGL).
- PDF URL: https://arxiv.org/pdf/2606.03048.
- Local PDF download date: 2026-07-17.
- Local PDF SHA-256:
  374b98536bc9c7918fb91dae626be5e921867cc4e0bd0fdaa8bf089e6493e113.

## Independent implementation inputs

- repro/src/instances.py: the supplied finite transition, reward, observation,
  and discount instances encoded as source data.
- repro/src/pomdp.py: independent Bellman, support, zonotope LP, Cramer, and
  initial-distribution calculations.
- repro/src/audit.py: claim-level orchestration and assertions.
- repro/tests/test_pomdp.py: six focused regression tests.
- requirements.txt: NumPy 2.5.1, SciPy 1.18.0, SymPy 1.14.0, and pytest
  9.1.1.

No dataset, pretrained model, network service, or author module is imported at
runtime.

## Author release cross-check

The public author implementation is
[ryan-a-anderson/pomdp-value-geometry](https://github.com/ryan-a-anderson/pomdp-value-geometry)
at commit
[d7a01b1fe16a3e38c7f4063fab6fae8e7704d6dc](https://github.com/ryan-a-anderson/pomdp-value-geometry/commit/d7a01b1fe16a3e38c7f4063fab6fae8e7704d6dc).
It was inspected as a cross-check and is not vendored or imported by this
repository.

## Generated evidence

- outputs/summary.json: portable claim-level JSON produced by repro/run_audit.py.
- outputs/audit_stdout.json: captured full audit output.
- .trackio/logbook/: static local experiment logbook documenting the same run
  and scope.

The equation-level mapping and the Appendix E.4 arithmetic correction are in
[docs/paper_evidence.md](docs/paper_evidence.md).
