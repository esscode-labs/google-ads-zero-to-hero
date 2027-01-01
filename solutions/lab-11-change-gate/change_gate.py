"""Lab 11 reference: gate a change log."""

from datetime import date


def change_gate(log):
    codes = set()
    for c in log:
        if not c.get("reason", "").strip():
            codes.add("NO_REASON")
        if not c.get("expected", "").strip():
            codes.add("NO_EXPECTED")
        if c.get("kind") == "budget" and abs(c.get("pct", 0)) > 20:
            codes.add("BUDGET_JUMP")
    days = sorted(date.fromisoformat(c["date"]) for c in log)
    for a, b in zip(days, days[1:]):
        gap = (b - a).days
        if gap == 0:
            codes.add("SAME_DAY_MULTIPLE")
        elif gap < 7:
            codes.add("TOO_SOON")
    return sorted(codes)
