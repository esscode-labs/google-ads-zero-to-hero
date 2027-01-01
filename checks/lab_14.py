"""Lab 14: capstone checkpoint 2, build, measure and operate must all score 100."""

from .capstone import check_plan


def check(d):
    check_plan(d, ["build", "measure", "operate"], "checkpoint 2")
