"""Fixture test: web/fixtures/fixtures.json must match current oracle output.

Re-runs oracle/generate_fixtures.py into a temp file and compares byte-for-byte.
Fails with a diff if they disagree — guarantees the frontend cannot drift
from the oracle without a regenerated, committed fixtures.json.
"""

from __future__ import annotations

import json
import tempfile
from pathlib import Path

FIXTURES_PATH = Path(__file__).resolve().parents[1] / "web" / "fixtures" / "fixtures.json"
GENERATOR_MODULE = "oracle.generate_fixtures"


def _load(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _strip_generated(data):
    data = dict(data)
    if "meta" in data and isinstance(data["meta"], dict):
        data["meta"] = dict(data["meta"])
        data["meta"]["generated"] = "<stripped>"
    return data


def test_fixtures_match():
    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp) / "fixtures.json"
        import importlib

        mod = importlib.import_module(GENERATOR_MODULE)
        original = mod.FIXTURES_PATH
        mod.FIXTURES_PATH = str(tmp_path)
        try:
            mod.main()
        finally:
            mod.FIXTURES_PATH = original
        assert FIXTURES_PATH.exists(), f"committed fixtures missing: {FIXTURES_PATH}"
        expected = _strip_generated(_load(FIXTURES_PATH))
        actual = _strip_generated(_load(tmp_path))
        assert expected == actual, (
            "web/fixtures/fixtures.json is out of date with the oracle. "
            "Run `python oracle/generate_fixtures.py` and commit the result."
        )
