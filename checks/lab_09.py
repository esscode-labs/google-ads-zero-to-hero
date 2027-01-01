"""Lab 9: conversion actions lint."""

from .vlib import run_json_lab


def check(d):
    run_json_lab(d, "conversion_lint.py", "conversion_lint", "lab-09")
