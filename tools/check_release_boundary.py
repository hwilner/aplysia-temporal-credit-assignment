#!/usr/bin/env python3
"""Check Git-tracked paths and text against the public release boundary.

The checker intentionally obtains its candidate list from Git and reads only tracked
files. It never searches untracked directories, loads research data, downloads
resources, or writes files.
"""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path, PurePosixPath

PATH_SEGMENTS = {
    "data",
    "results",
    "outputs",
    "figures",
    "downloads",
    "archive",
    "archives",
    "external",
    "external_docs",
    "source_material",
    "notebooks",
    "logs",
}
TEXT_RULES = (
    ("direct web reference", re.compile(r"https?:" + r"//", re.IGNORECASE)),
    ("identifier-style source reference", re.compile(r"\bd" + r"oi\s*:", re.IGNORECASE)),
    ("email address", re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b")),
    (
        "known external-source identifier",
        re.compile(r"\b(?:Cos" + "ta|Dry" + "ad|Zen" + "odo)\b", re.IGNORECASE),
    ),
)

# Owner-approved waivers. Each entry names the path prefix it covers, the
# single rule it relaxes, and the reason for the relaxation. Every waiver that
# is applied is printed on each run, so a waiver stays visible instead of
# quietly disabling a rule.
WAIVERS = (
    (
        ("docs", "figures"),
        "path is in an excluded material directory",
        "generated scientific illustrations are part of the public documentation",
    ),
    (
        ("docs", "INTRODUCTION.md"),
        "direct web reference",
        "further-reading links for new readers",
    ),
    (
        ("docs", "EXTENDED_INTRODUCTION.md"),
        "direct web reference",
        "plain-language background links for non-specialists",
    ),
)


def tracked_paths(root: Path) -> list[PurePosixPath]:
    """Return Git-tracked relative paths for the supplied repository root.

    Args:
        root: Directory in which Git should enumerate tracked paths.

    Returns:
        Git-tracked paths expressed with POSIX separators.

    Raises:
        RuntimeError: If Git cannot enumerate tracked paths for ``root``.
    """
    completed = subprocess.run(
        ["git", "ls-files", "-z"],
        cwd=root,
        capture_output=True,
        check=False,
    )
    if completed.returncode:
        detail = completed.stderr.decode("utf-8", errors="replace").strip()
        raise RuntimeError(detail or "Git could not enumerate tracked paths")
    return [
        PurePosixPath(item.decode("utf-8", errors="surrogateescape"))
        for item in completed.stdout.split(b"\0")
        if item
    ]


def is_binary(data: bytes) -> bool:
    """Return whether the supplied bytes look like a binary file.

    Args:
        data: Raw bytes read from a tracked file.

    Returns:
        True when the bytes contain a null byte or do not decode as UTF-8.
    """
    if b"\0" in data:
        return True
    try:
        data.decode("utf-8")
    except UnicodeDecodeError:
        return True
    return False


def read_tracked_text(root: Path, path: PurePosixPath) -> str | None:
    """Return the text content of a tracked file, or None when it is binary.

    Tracked text is detected from the file contents rather than from its
    name, so a tracked file without a file extension is inspected as well.

    Args:
        root: Repository root containing ``path``.
        path: Git-tracked relative path to read.

    Returns:
        The decoded file text, or None when the file is not text.
    """
    data = (root / path).read_bytes()
    if is_binary(data):
        return None
    return data.decode("utf-8", errors="replace")


def waived_rule(rule: str, path: PurePosixPath) -> str | None:
    """Return the reason a rule is waived for a path, or None when it applies.

    Args:
        rule: Label of the rule being evaluated.
        path: Git-tracked relative path being evaluated.

    Returns:
        The waiver reason when the rule is waived for this path, else None.
    """
    for waived_prefix, waived_rule, reason in WAIVERS:
        if waived_rule == rule and path.parts[: len(waived_prefix)] == waived_prefix:
            return reason
    return None


def path_rule_violations(path: PurePosixPath) -> list[str]:
    """Return release-boundary violations detectable from one tracked path.

    Args:
        path: Git-tracked relative path to evaluate.

    Returns:
        Human-readable violation messages, or an empty list when the path is allowed.
    """
    violations: list[str] = []
    rules = (
        ("path is not a safe relative path", path.is_absolute() or ".." in path.parts),
        (
            "path is in an excluded material directory",
            any(part.lower() in PATH_SEGMENTS for part in path.parts),
        ),
        ("notebook file is excluded", path.suffix.lower() == ".ipynb"),
        (
            "log or access record is excluded",
            path.suffix.lower() == ".log" or path.name.lower() == "access.log",
        ),
    )
    for label, triggered in rules:
        if triggered and waived_rule(label, path) is None:
            violations.append(label)
    return violations


def text_rule_violations(path: PurePosixPath, root: Path) -> list[str]:
    """Return prohibited-text violations for one tracked text file.

    Args:
        path: Git-tracked relative path to inspect.
        root: Repository root containing ``path``.

    Returns:
        Human-readable violation messages, or an empty list for allowed text.
    """
    content = read_tracked_text(root, path)
    if content is None:
        return []
    return [
        label
        for label, pattern in TEXT_RULES
        if pattern.search(content) and waived_rule(label, path) is None
    ]


def applied_waivers(paths: list[PurePosixPath]) -> list[str]:
    """Return one description per waiver that applies to the tracked paths.

    Args:
        paths: Git-tracked relative paths of the repository.

    Returns:
        Human-readable waiver descriptions, one per applied waiver.
    """
    descriptions: list[str] = []
    for prefix, rule, reason in WAIVERS:
        if any(path.parts[: len(prefix)] == prefix for path in paths):
            descriptions.append(f"- {rule} is waived for {'/'.join(prefix)} ({reason})")
    return descriptions


def main() -> int:
    """Run the tracked-file release-boundary check.

    Returns:
        Process exit status: zero when no violations are found, otherwise nonzero.
    """
    root = Path(__file__).resolve().parents[1]
    try:
        paths = tracked_paths(root)
    except RuntimeError as error:
        print(f"Cannot perform a tracked-file-only check: {error}", file=sys.stderr)
        return 2

    violations: list[str] = []
    for path in paths:
        for message in path_rule_violations(path):
            violations.append(f"{path}: {message}")
        for message in text_rule_violations(path, root):
            violations.append(f"{path}: {message}")
    waivers = applied_waivers(paths)
    if waivers:
        print("Applied owner-approved waivers:")
        print("\n".join(waivers))
    if violations:
        print("Release-boundary violations:", file=sys.stderr)
        print("\n".join(f"- {item}" for item in violations), file=sys.stderr)
        return 1
    print(f"Release boundary passed for {len(paths)} tracked paths.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
