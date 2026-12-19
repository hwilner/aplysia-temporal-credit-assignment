# Release Boundary

## Purpose

This public repository preserves data-free methods and a concise, qualitative research-status record. The status record reports the completed re-analysis direction and its limitations without distributing research artifacts or numerical outputs.

## Included material

The public tree may contain data-free source code, synthetic tests, plain-language methods documentation, contribution guidance, release-boundary tooling, and a qualitative account of completed research work. Any public outcome statement must be pre-specified in scope, free of numerical values and source-specific operational details, and paired with its material limitations.

## Excluded material

The public tree must exclude raw or derived data, numerical results, pair-level or participant-level results, figures and figure specifications, downloads, archives, external source material and metadata, internal indexes, access logs, notebooks, and caches. It also excludes unsupported causal, mechanistic, exact-replication, or readiness assertions and personal contact details.

## Automated check

`tools/check_release_boundary.py` evaluates Git-tracked paths and eligible tracked text only: it obtains the Git-tracked file list, then checks those paths and the contents of tracked text files. Tracked text is recognized from the file contents rather than from the file name, so a tracked file whose name carries no file extension is inspected as well, and a tracked binary file is skipped rather than read as text.

The scanner keeps a short table of owner-approved waivers. Each waiver names the single rule it relaxes and the reason for it, and every applied waiver is printed on each run. The only current path waiver admits the owner-approved concept illustration tracked under `docs/figures/`, which is a schematic of the experimental design and carries no result and no numerical outcome; no other excluded material category is waived.

The scanner does not traverse untracked directories, load data, download material, or write files, and it never accesses research data. The check is intended as a conservative guard; it does not substitute for human release-boundary review.
