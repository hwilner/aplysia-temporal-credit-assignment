# Results Register

This file is the paper-style results register for the repository. Under the release
boundary ([RELEASE_BOUNDARY.md](RELEASE_BOUNDARY.md)) the public tree carries a
qualitative account of completed research work only: no numerical outcomes, no
pair-level or participant-level values, and no result-bearing artifacts. The
register therefore records research-component status, the software-safeguard
record, and the validation record in captioned tables, plus one pre-registered
captioned shell table for the gated follow-up protocols. The root
[results.md](../results.md) is the automated software-verification record and is
maintained separately from this register.

**Table 1.** Research component status of the completed re-analysis. Qualitative
outcomes as recorded in [STATUS_AND_PLAN.md](STATUS_AND_PLAN.md) and
[CURRENT_RESULTS_AND_DISCUSSION.md](CURRENT_RESULTS_AND_DISCUSSION.md).

| Component | Status | Recorded outcome |
|---|---|---|
| Deterministic Python non-negative matrix factorization re-analysis | Completed | Planned contingent-minus-yoked timing contrast directionally negative in most matched pairs; direction retained in leave-one-pair-out summaries. |
| Component-count sensitivity check | Completed | Non-supportive: no planned component count yields a precise, stable contrast. |
| Smoothing sensitivity check | Completed | Non-supportive: no planned smoothing choice yields a precise, stable contrast. |
| Component-selection audit | Completed | Selected components showed the intended positive interval association under the prescribed rule within each fit. |
| Descriptive comparison with an archived reference | Completed | Broad preparation-level directional correspondence; incomplete pair-level agreement; methods not identical — quality-control signal only. |
| Exact reference-workflow execution | Not performed | No exact reproduction, numerical replication, or method-equivalence claim is made. |

**Current conclusion:** the completed re-analysis is **directionally suggestive
but inconclusive**.

**Table 2.** Software-safeguard record: retained data-free utilities and the
synthetic tests that pin their documented contracts (details in
[METHODS.md](METHODS.md)).

| Utility | Contract pinned | Synthetic test coverage |
|---|---|---|
| `src/preprocessing.py::spike_times_to_logical` | One-based padded indices to a boolean matrix; zero/non-finite padding ignored; non-integral or out-of-range indices rejected | Mapping, padding handling, out-of-range rejection |
| `src/preprocessing.py::gaussian_smooth` | Normalized finite kernel; centered shape-preserving trim; zero half-window is the identity map | Shape/finiteness, zero-half-window edge case, invalid-parameter rejection |
| `src/factorization.py::downsample_mean` | Exact consecutive non-overlapping windows; indivisible time axis rejected | Exact-window averaging, uneven-axis rejection |
| `src/factorization.py::normalise_intervals` | One-based boundaries to sorted inclusive zero-based bins; a sample below one or an interval whose end precedes its start is rejected | Single/multiple input forms, out-of-order sorting, inverted-interval rejection, non-positive-sample rejection |
| `src/factorization.py::interval_mask` / `retraction_association_scores` | Inclusive limits; inside-minus-outside scoring | Inclusive masking, interval-enrichment scoring |
| `src/factorization.py::median_peak_phase` | Median earliest-maximal phase; one-bin intervals return phase zero | Earliest-tie behavior, one-bin edge case |
| `src/factorization.py::fit_primary_factorization` | Deterministic fixed-settings NMF route over caller-provided segments | Exercised through its sub-utilities |
| `tools/check_release_boundary.py` | Every tracked path and every tracked text file is checked; each waiver relaxes a single named rule and is reported on every run | Clean-tree acceptance, per-rule rejection, waiver reporting, binary-content handling |

**Table 3.** Validation record: executions of the repository's own cheap checks
(`python -m pytest -q` and `python tools/check_release_boundary.py`). A passing
suite verifies internal code consistency only; it does not verify any scientific
claim (see the standing caveats in [results.md](../results.md)).

| Date | Scope | Environment | Outcome |
|---|---|---|---|
| 2026-11-02 | Full synthetic test suite on `main` | Python 3.11, CPU-only | 13 passed, 0 failed (automated record) |
| 2026-12-09 | Full synthetic test suite on `main` plus release-boundary scanner, clean-room reconstruction verified bit-identical to committed blobs | Python 3.12, CPU-only | 14 passed, 0 failed; scanner exit 0 |
| 2026-12-19 | Full synthetic test suite and release-boundary scanner on `main` at `bf3537c`, executed from a fresh clone of the published repository | Python 3.12.16 and 3.13.18, CPU-only | 26 passed, 0 failed; scanner exit 0; the same two commands ran in the continuous-integration workflow and succeeded on both interpreters |

**Table 4.** Pre-registered shell for the prospective matched timing-contrast
evaluation and the reference-workflow qualitative comparison. Both protocols are
blocked pending the Scientific Owner Gate and an approved external data boundary
(umbrella issues `#17` and `#18` with their atomic children); no data are
retrieved, processed, or represented here. Cells remain pending until those
gates are satisfied and any approved work is recorded outside this public tree.

| Planned element | Pre-specification status | Outcome |
|---|---|---|
| Timing-evaluation protocol (question, data boundary, preprocessing, matching rule, component-selection rule, model settings, uncertainty assessment, decision criteria) | Pending — drafted under issue `#17` and children `#19`, `#23`, `#25` | Pending gate |
| Reporting and anti-cherry-picking safeguards | Pending — child issue `#25` | Pending gate |
| Reference-workflow qualitative-comparison framing, access, criteria, and retention plan | Pending — drafted under issue `#18` and children `#21`, `#24`, `#26` | Pending gate |

**Figure 1.** Concept schematic of the contingent-versus-yoked design and the
timing question, tracked at `docs/figures/01-concept-schematic.png` under the
owner-approved `docs/figures/` exemption documented in
`tools/check_release_boundary.py`; editable Mermaid text source in
[concept_figure.md](concept_figure.md). No result-bearing figure exists in the
public tree, and none may be added while the release boundary stands.

## Provenance and null-result policy

Every entry in this register is either (a) a qualitative restatement of a
completed, already-documented result with its supporting record cited, or (b) a
software-validation metric produced by running the repository's own checks.
Non-supportive findings are recorded with the same prominence as supportive
ones (Table 1), and favorable-setting selection after outcome inspection is
explicitly out of bounds ([STATUS_AND_PLAN.md](STATUS_AND_PLAN.md)). Any future
numerical result enters the public tree only after the release boundary is
explicitly reviewed and changed by the owner.
