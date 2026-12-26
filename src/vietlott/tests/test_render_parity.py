"""Tests verifying byte-for-byte parity between Python and Go README/docs renderers."""

import shutil
import subprocess
from pathlib import Path

import pytest

from vietlott.render_docs import DocsRenderer
from vietlott.render_readme import ReadmeGenerator

REPO_ROOT = Path(__file__).resolve().parents[3]


def test_python_and_go_render_readme_match(tmp_path: Path) -> None:
    """Verify Python ReadmeGenerator and Go render-readme produce identical output."""
    if shutil.which("go") is None:
        pytest.skip("go toolchain not installed")

    # Stage a temporary repo root pointing to the real data/ directory.
    (tmp_path / "data").symlink_to(REPO_ROOT / "data")
    (tmp_path / "crawler").mkdir()

    proc = subprocess.run(
        ["go", "run", "./cmd/vietlott", "--root", str(tmp_path), "render-readme"],
        cwd=REPO_ROOT / "crawler",
        check=True,
        capture_output=True,
        text=True,
    )
    assert "readme.md written" in proc.stdout

    go_readme = (tmp_path / "readme.md").read_text(encoding="utf-8")
    py_readme = ReadmeGenerator().generate_readme()

    assert py_readme == go_readme, "Python and Go README outputs differ"
    print("Verified Python and Go README outputs match byte-for-byte.")


def test_python_and_go_render_docs_match(tmp_path: Path) -> None:
    """Verify Python DocsRenderer and Go render-docs produce identical docs/index.html."""
    if shutil.which("go") is None:
        pytest.skip("go toolchain not installed")

    (tmp_path / "data").symlink_to(REPO_ROOT / "data")
    (tmp_path / "crawler").mkdir()
    (tmp_path / "docs").mkdir()

    source_html = (REPO_ROOT / "docs" / "index.html").read_text(encoding="utf-8")
    go_html_path = tmp_path / "docs" / "index.html"
    py_html_path = tmp_path / "py_index.html"
    go_html_path.write_text(source_html, encoding="utf-8")
    py_html_path.write_text(source_html, encoding="utf-8")

    proc = subprocess.run(
        ["go", "run", "./cmd/vietlott", "--root", str(tmp_path), "render-docs"],
        cwd=REPO_ROOT / "crawler",
        check=True,
        capture_output=True,
        text=True,
    )
    assert "docs/index.html updated" in proc.stdout

    DocsRenderer().update_docs_html(py_html_path)

    assert py_html_path.read_text(encoding="utf-8") == go_html_path.read_text(encoding="utf-8"), (
        "Python and Go docs/index.html outputs differ"
    )
    print("Verified Python and Go docs/index.html outputs match byte-for-byte.")
