"""Synthetic tests for the tracked-file release-boundary scanner.

The tests build a throwaway copy of the tracked tree, inject a prohibited
string into one tracked file, and run the scanner against that copy. Every
fixture is created in a temporary directory, so no test writes into the
repository tree.
"""

from __future__ import annotations

import importlib.util
import shutil
import subprocess
import sys
from pathlib import Path, PurePosixPath

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
SCANNER_PATH = REPO_ROOT / "tools" / "check_release_boundary.py"

# The prohibited strings are assembled at run time so that this test file
# does not itself carry a literal that the scanner would report.
CONTACT_ADDRESS = "maintainer" + "@" + "example.org"
SOURCE_IDENTIFIER = "d" + "oi: 10.1234/example"


def _scanner_module() -> object:
    """Return the imported release-boundary scanner module."""
    spec = importlib.util.spec_from_file_location("check_release_boundary", SCANNER_PATH)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _tracked_tree(tmp_path: Path) -> Path:
    """Return a throwaway Git tree holding a copy of the tracked files."""
    tree = tmp_path / "tree"
    shutil.copytree(
        REPO_ROOT,
        tree,
        ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache"),
    )
    subprocess.run(["git", "init", "--quiet"], cwd=tree, check=True)
    subprocess.run(["git", "add", "--all"], cwd=tree, check=True)
    return tree


def _run_scanner(tree: Path) -> subprocess.CompletedProcess:
    """Run the release-boundary scanner against a prepared tree."""
    return subprocess.run(
        [sys.executable, "tools/check_release_boundary.py"],
        cwd=tree,
        capture_output=True,
        text=True,
        check=False,
    )


def _inject(tree: Path, relative_path: str, text: str) -> None:
    """Append text to one tracked file of the prepared tree."""
    target = tree / relative_path
    target.write_text(target.read_text(encoding="utf-8") + text, encoding="utf-8")


def test_scanner_accepts_the_unmodified_tracked_tree(tmp_path: Path) -> None:
    """Accept a clean copy of the tracked tree."""
    tree = _tracked_tree(tmp_path)

    result = _run_scanner(tree)

    assert result.returncode == 0, result.stderr


def test_scanner_rejects_a_contact_address_in_a_tracked_markdown_file(
    tmp_path: Path,
) -> None:
    """Reject a tracked Markdown file that carries a contact address."""
    tree = _tracked_tree(tmp_path)
    _inject(tree, "README.md", "\nContact: " + CONTACT_ADDRESS + "\n")

    result = _run_scanner(tree)

    assert result.returncode == 1
    assert "email address" in result.stderr


def test_scanner_rejects_a_contact_address_in_the_waived_introduction(
    tmp_path: Path,
) -> None:
    """Reject a contact address in the file whose web-reference rule is waived.

    The waiver for docs/INTRODUCTION.md covers the direct-web-reference rule
    only, so the remaining text rules still apply to that file.
    """
    tree = _tracked_tree(tmp_path)
    _inject(tree, "docs/INTRODUCTION.md", "\nContact: " + CONTACT_ADDRESS + "\n")

    result = _run_scanner(tree)

    assert result.returncode == 1
    assert "email address" in result.stderr


def test_scanner_rejects_a_source_identifier_in_the_waived_introduction(
    tmp_path: Path,
) -> None:
    """Reject a source identifier in the file whose web-reference rule is waived."""
    tree = _tracked_tree(tmp_path)
    _inject(tree, "docs/INTRODUCTION.md", "\nSource " + SOURCE_IDENTIFIER + "\n")

    result = _run_scanner(tree)

    assert result.returncode == 1
    assert "identifier-style source reference" in result.stderr


def test_scanner_rejects_a_contact_address_in_an_extensionless_tracked_file(
    tmp_path: Path,
) -> None:
    """Reject a contact address in a tracked file whose name has no extension.

    Tracked text is recognised from the file contents, so a tracked file such
    as LICENSE is inspected even though its name carries no file extension.
    """
    tree = _tracked_tree(tmp_path)
    _inject(tree, "LICENSE", "\nContact: " + CONTACT_ADDRESS + "\n")

    result = _run_scanner(tree)

    assert result.returncode == 1
    assert "email address" in result.stderr


def test_scanner_reports_every_applied_waiver(tmp_path: Path) -> None:
    """Report the applied waivers, with their rule and reason, on every run."""
    tree = _tracked_tree(tmp_path)

    result = _run_scanner(tree)

    assert result.returncode == 0, result.stderr
    assert "Applied owner-approved waivers:" in result.stdout
    assert "direct web reference is waived for docs/INTRODUCTION.md" in result.stdout


def test_scanner_keeps_the_tracked_illustration_out_of_the_text_rules(
    tmp_path: Path,
) -> None:
    """Treat the tracked raster illustration as binary rather than as text.

    The illustration is a tracked file that the owner-approved path waiver
    admits, but its bytes are not text, so the text rules must not be applied
    to them.
    """
    tree = _tracked_tree(tmp_path)
    scanner = _scanner_module()
    figure = PurePosixPath("docs/figures/01-concept-schematic.png")

    tracked = subprocess.run(
        ["git", "ls-files"], cwd=tree, capture_output=True, text=True, check=True
    )
    assert "docs/figures/01-concept-schematic.png" in tracked.stdout
    assert scanner.read_tracked_text(tree, figure) is None


@pytest.mark.parametrize(
    "payload, expected_binary",
    [
        (b"plain tracked text\n", False),
        (b"text with a null byte\x00inside\n", True),
        (b"\x89PNG\r\n\x1a\n", True),
    ],
)
def test_scanner_recognises_binary_content_from_its_bytes(
    payload: bytes, expected_binary: bool
) -> None:
    """Recognise binary tracked content from the bytes rather than the name."""
    scanner = _scanner_module()

    assert scanner.is_binary(payload) is expected_binary
