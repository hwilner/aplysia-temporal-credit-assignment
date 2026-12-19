# Results

**The automated software-verification record of this repository. Each row of the
table below records one executed run of this repository's own checks against a
named revision of `main`. The rows are historical records: each states what was
true at the revision it names, and no row is rewritten.**

## Verification runs

| Date | Revision | Tests passed | Tests failed | Errors | Skipped | Suite time | Environment | Scope |
|---|---|---|---|---|---|---|---|---|
| 2026-11-02 | `f902363`, the commit that carries this record | 13 | 0 | 0 | 0 | 3.8 s | Python 3.11, CPU-only, no GPU | Full synthetic test suite |
| 2026-12-19 | `main` at `bf3537c` | 26 | 0 | 0 | 0 | 7.4 s | Python 3.12.16 and 3.13.18, CPU-only, no GPU | Full synthetic test suite and the release-boundary scanner, executed from a fresh clone of the published repository after installing the pinned requirements |

The 2026-12-19 run was executed against `main` at `bf3537c` in a fresh clone of
the published repository. Both documented commands completed with exit status
zero: `python -m pytest -q` reported 26 passed and 0 failed, and
`python tools/check_release_boundary.py` reported that the release boundary
passed for 26 tracked paths. The same two commands ran in the continuous
integration workflow on Python 3.12 and on Python 3.13, and that workflow run
reached a successful conclusion on both interpreters.

## What this establishes

- The code imports cleanly and the synthetic test suite passes with 0
  failures: 26 tests at `main` @ `bf3537c`.
- The release-boundary scanner completes with exit status zero on the tracked
  tree of that same revision.
- That is real evidence, and it is the kind of evidence this project previously
  lacked.

## What this does NOT establish

- **No scientific claim is verified by a passing unit test.** These tests check
  that functions behave as specified -- not that a biological or computational
  hypothesis holds.
- **No benchmark, metric, or comparative result was reproduced.** The unit tests
  are not experiments.
- **Coverage was not measured.** A passing suite can still leave large areas
  untested.
- **Statistical significance was not assessed.** No experiment was run, so there
  is nothing to test.

## Negative and unverified results

Recorded explicitly, so they are not mistaken for successes:

- **No empirical result was reproduced for this repository.** Any finding
  described in the README or `docs/` was not re-derived here.
- **The test suite passing is not evidence the research is correct.** It is
  evidence the code is internally consistent.

## Reproducing

Python 3.12 or newer is required; `requirements.txt` declares that floor.

```bash
python -m pytest -q
python tools/check_release_boundary.py
```
