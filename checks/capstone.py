"""Shared by labs 8 and 14: load plan.json, score it, explain what is missing."""

from . import scorer
from .lib import Fail, jload, need


def check_plan(d, dims, label):
    plan = jload(d, "plan.json")
    need(isinstance(plan, dict), "plan.json must hold one JSON object", "start from the starter plan.json")
    sc = scorer.score(plan)
    bad = scorer.failing(plan, dims)
    if bad:
        shown = ", ".join(f"{k} {sc[k]}" for k in dims)
        first, hint = bad[0]
        more = f" (and {len(bad) - 1} more)" if len(bad) > 1 else ""
        raise Fail(f"{label}: scores {shown}; not passed: {first}{more}", hint)
    print("score " + " ".join(f"{k}={sc[k]}" for k in ("build", "measure", "operate")))
