# Aplysia Temporal Credit Assignment

This independent research repository records a completed deterministic Python re-analysis of temporal credit assignment in *Aplysia* together with the data-free utilities used to make the analysis testable and reviewable.

## Introduction

The repository addresses one timing question: after training in which an outcome is linked to an animal's own behavior (contingent) versus delivered on a matched playback schedule (yoked), does the behavior-linked component of the feeding-network recording peak earlier within each action cycle in contingent animals than in yoked partners? A completed deterministic Python non-negative matrix factorization re-analysis found the planned contingent-minus-yoked contrast directionally negative in most matched pairs, with the direction retained in leave-one-pair-out summaries — but the contrast was not precise or stable across the planned component-count and smoothing checks. The recorded conclusion is therefore **directionally suggestive but inconclusive**; no confirmatory, causal, mechanistic, or exact-replication claim is made. The full text is in [Introduction for new readers](docs/INTRODUCTION.md).

## Extended introduction

The plain-language background — the contingent-versus-yoked design, why the yoked control isolates contingency, what an additive component decomposition is, and the worked arithmetic of the timing contrast — is in [Extended introduction for non-neuroscientists](docs/EXTENDED_INTRODUCTION.md).

![Concept schematic of the contingent-versus-yoked design and the timing question](docs/figures/01-concept-schematic.png)

**Figure 1.** The experiment and the analysis in one picture: two animals receive identical rewards on identical schedules, but only the contingent animal's own bites cause the reward; recordings are compressed into a few additive components, and the scientific contrast is the per-pair difference in within-cycle peak timing of the behavior-linked component. The rendered schematic is tracked as an owner-approved illustration under `docs/figures/` (exemption documented in `tools/check_release_boundary.py`); its editable text source is the Mermaid diagram in [docs/concept_figure.md](docs/concept_figure.md).

## Materials and methods

The public tree retains data-free utilities only: every function accepts caller-provided arrays and returns arrays, with no data loader, output writer, or repository-local execution route. `src/preprocessing.py` provides padded one-based spike-index conversion to a boolean time-by-feature matrix (zero and non-finite padding ignored) and Gaussian smoothing with a normalized finite kernel and centered shape-preserving trim. `src/factorization.py` provides exact-window mean downsampling (an indivisible time axis is rejected, never truncated or padded), normalization of one-based sample boundaries to sorted inclusive zero-based bins, inclusive interval masks, inside-minus-outside interval association scores, median within-interval peak phase (earliest maximum wins ties, one-bin intervals get phase zero), and a deterministic end-to-end non-negative matrix factorization helper (`init="nndsvda"`, `solver="cd"`, fixed tolerance and iteration cap, no random state). Design decisions and their rationale are documented in [Methods guide for new contributors](docs/METHODS.md) and [Methods scope](docs/METHODS_SCOPE.md); the release boundary enforced by `tools/check_release_boundary.py` is documented in [Release boundary](docs/RELEASE_BOUNDARY.md).

Work is planned and tracked as atomic GitHub issues with explicit dependency notes (26 issues, `#1`–`#26`). Completed archival, documentation-clarification, and synthetic-test cards (`#1`–`#15`) are closed. Open work is organized under three umbrella cards with Depends-on chains: issue `#16` (Scientific Owner Gate planning; children `#20`, ready, and `#22`, blocked by `#20`); issue `#17` (blocked pre-specified timing-evaluation protocol; children `#19` — blocked by `#9`–`#14`, all closed — `#23` blocked by `#19`, and `#25` blocked by `#23`); and issue `#18` (blocked reference-workflow comparison protocol, blocked by closed `#15`; children `#21`, `#24` blocked by `#21`, and `#26` blocked by `#24`). All protocol work remains gated on scientific-owner approval and an approved external data boundary.

## Results

**Table 1.** Research status of the completed re-analysis (qualitative; numerical outcomes and pair-level detail remain outside the public tree under the release boundary).

| Completed work | Outcome |
|---|---|
| Deterministic Python non-negative matrix factorization re-analysis | The planned contingent-minus-yoked contrast was directionally negative in most matched pairs and retained that direction in leave-one-pair-out summaries. |
| Planned component-count and smoothing checks | The timing contrast was not precise or stable enough across these choices to support a robust conclusion. |
| Descriptive comparison with an archived reference | Preparation-level directional correspondence was broad, but pair-level correspondence was incomplete and the methods were not identical. |
| Exact reference-workflow execution | Not performed. The project uses a Python route and does not claim an exact rerun or replication. |

**Current conclusion:** the completed re-analysis is **directionally suggestive but inconclusive**. It does not support a strong confirmatory, causal, mechanistic, or exact-replication claim. The full discussion is in [Current results and discussion](docs/CURRENT_RESULTS_AND_DISCUSSION.md), and the paper-style results register — component status, software-safeguard record, validation record, pre-registered gated shell table, and figure inventory — is in [docs/RESULTS.md](docs/RESULTS.md). The root [results.md](results.md) is the automated software-verification record and is maintained separately.

## Use and validation

Python 3.12 or newer is required: the pinned `scipy` release publishes no distribution for Python 3.11, and `requirements.txt` declares that floor. Install the Python requirements in an isolated environment, then run:

```bash
python -m pytest -q
python tools/check_release_boundary.py
```

Both commands also run on every push and pull request, on each supported Python version.

The scanner reads tracked files and their text only. It does not inspect, load, download, create, or modify research data or output directories.

## What is included

| Path | Contents |
|---|---|
| `src/preprocessing.py` | Array-based spike-time conversion and Gaussian smoothing utilities. |
| `src/factorization.py` | Deterministic matrix preprocessing and component-timing helper functions. |
| `tests/` | Synthetic tests for retained utilities. |
| `tools/check_release_boundary.py` | Tracked-text and tracked-path release-boundary scanner. |
| `docs/` | Research status, methods scope, deferred directions, and contribution guidance. |

## Keywords

*Aplysia*, temporal credit assignment, neural time series, non-negative matrix factorization, reproducible re-analysis, synthetic testing.

## Contributing

Contributions are welcome, especially focused improvements to data-free methods, synthetic tests, documentation, and release-boundary safeguards. Please read [Contributing](CONTRIBUTING.md) and the [research status](docs/STATUS_AND_PLAN.md) before opening a change.

## Documentation

- [Introduction for new readers](docs/INTRODUCTION.md)
- [Extended introduction for non-neuroscientists](docs/EXTENDED_INTRODUCTION.md)
- [Methods guide for new contributors](docs/METHODS.md)
- [Current results and discussion](docs/CURRENT_RESULTS_AND_DISCUSSION.md)
- [Results register](docs/RESULTS.md)
- [Research status and plan](docs/STATUS_AND_PLAN.md)
- [Methods scope](docs/METHODS_SCOPE.md)
- [Release boundary](docs/RELEASE_BOUNDARY.md)
- [Deferred and dropped directions](docs/DEFERRED_AND_DROPPED_DIRECTIONS.md)
