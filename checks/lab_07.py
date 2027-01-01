"""Lab 7: campaign settings lint."""

from .vlib import run_json_lab


def check(d):
    run_json_lab(d, "settings_lint.py", "settings_lint", "lab-07")
