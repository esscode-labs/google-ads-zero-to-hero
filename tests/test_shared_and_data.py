"""Drift guards: shared files stay byte-identical to the sibling playground, and the fixtures stay clean."""

import json
import re
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parent.parent
SIB = ROOT.parent / "django-first-app-safely"
SHARED = [
    "checks/__init__.py",
    "checks/__main__.py",
    "checks/run.py",
    "checks/lib.py",
    "pytest.ini",
    "requirements.txt",
    ".gitignore",
]


@pytest.mark.skipif(
    not SIB.is_dir(),
    reason="the sibling playground is not next to this one (standalone copy)",
)
@pytest.mark.parametrize("rel", SHARED)
def test_shared_file_is_identical_to_the_sibling(rel):
    assert (ROOT / rel).read_bytes() == (SIB / rel).read_bytes(), (
        f"{rel} drifted: copy it again, do not edit it here"
    )


def test_no_real_addresses_or_long_hashes_or_pyc_or_log_files():
    ip = re.compile(r"\b\d{1,3}(?:\.\d{1,3}){3}\b")
    ok = re.compile(r"^(?:192\.0\.2\.\d+|127\.0\.0\.1|0\.0\.0\.0)$")
    longhex = re.compile(r"\b[0-9a-f]{40,}\b")
    for p in ROOT.rglob("*"):
        if not p.is_file() or "__pycache__" in p.parts or ".pytest_cache" in p.parts:
            continue
        assert p.suffix not in {".pyc", ".log"}, p
        if p.suffix in {".json", ".md", ".py", ".txt", ".yml", ".yaml", ""}:
            t = p.read_text(encoding="utf-8", errors="replace")
            for m in ip.finditer(t):
                assert ok.match(m.group(0)), (p, m.group(0))
            assert not longhex.search(t), p
            assert chr(0x2014) not in t, f"em-dash in {p}"


def test_every_lab_has_both_readmes_and_a_solution_folder():
    labs = sorted(p.name for p in (ROOT / "labs").iterdir() if p.is_dir())
    sols = sorted(p.name for p in (ROOT / "solutions").iterdir() if p.is_dir())
    assert labs == sols and len(labs) == 14
    for name in labs:
        assert (ROOT / "labs" / name / "README.md").is_file(), name
        assert (ROOT / "labs" / name / "README.es.md").is_file(), name


def test_fixtures_are_valid_json_and_have_expected_answers():
    dirs = sorted((ROOT / "data/fixtures/ads").iterdir())
    assert len(dirs) == 12  # labs 8 and 14 are graded by the scorer, not by a fixture
    for d in dirs:
        sc = json.loads((d / "scenarios.json").read_text(encoding="utf-8"))
        exp = json.loads((d / "expected.json").read_text(encoding="utf-8"))
        ids = [s["id"] for s in sc["scenarios"]]
        assert ids and all(i in exp for i in ids), d.name
        assert sc["kind"] in {"codes", "exact"}
