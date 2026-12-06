"""Repo-wide leak gate (scripts/check-leaks.mjs) as a test. Needs node on PATH (CI installs it)."""

from __future__ import annotations

import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.skipif(shutil.which("node") is None, reason="node not installed")
def test_repo_has_no_leaks() -> None:
    proc = subprocess.run(["node", str(ROOT / "scripts" / "check-leaks.mjs")], capture_output=True, text=True, cwd=ROOT)
    assert proc.returncode == 0, proc.stdout + proc.stderr
    assert "0 finding(s)" in proc.stdout
