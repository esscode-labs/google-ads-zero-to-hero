"""Every starter fails with a hint, every reference solution passes, and the runner behaves."""

import pytest
from checks import labs
from checks.run import main

LABS = sorted(labs.CHECKS)


def test_fourteen_labs():
    assert LABS == [f"lab-{n:02d}" for n in range(1, 15)]


@pytest.mark.parametrize("lab", LABS)
def test_starter_fails_with_a_hint(lab, capsys):
    assert main([lab]) == 1
    out = capsys.readouterr().out
    assert out.startswith(f"FAIL {lab}:") and "hint:" in out


@pytest.mark.parametrize("lab", LABS)
def test_solution_passes(lab, capsys):
    assert main([lab, "--solutions"]) == 0
    assert f"PASS {lab}" in capsys.readouterr().out


def test_all_starters_zero_pass_all_solutions_pass(capsys):
    assert main(["all"]) == 1
    assert "0 of 14 passed" in capsys.readouterr().out
    assert main(["all", "--solutions"]) == 0
    assert "14 of 14 passed" in capsys.readouterr().out


def test_unknown_lab_prints_usage(capsys):
    assert main(["lab-99"]) == 2
    assert "python -m checks" in capsys.readouterr().out
