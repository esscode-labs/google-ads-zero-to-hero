"""Helpers specific to this playground (the shared `lib.py` stays byte-identical to the sibling playground)."""

import json

from .lib import DATA, ROOT, Fail, data_json, file, load_module, need

FIX = "fixtures/ads"


def fx(rel):
    return data_json(f"{FIX}/{rel}")


def student_fn(d, filename, name):
    mod = load_module(d, filename)
    need(
        callable(getattr(mod, name, None)),
        f"{filename} has no function {name}()",
        f"keep the starter's `def {name}(...)` and fill it in",
    )
    return getattr(mod, name)


def call(fn, *args, **kwargs):
    """Call a student function; an exception becomes a Fail with a hint instead of a traceback."""
    try:
        return fn(*args, **kwargs)
    except Fail:
        raise
    except Exception as e:
        raise Fail(
            f"{fn.__name__}() raised {type(e).__name__}: {e}",
            "run the function by hand on one scenario from the fixture and read the error",
        )


def compare_codes(sid, got, exp):
    need(
        isinstance(got, list) and all(isinstance(x, str) for x in got),
        f"scenario {sid}: the function must return a list of strings, got {type(got).__name__}",
        "return a sorted list such as ['NO_RSA']; an empty list means no findings",
    )
    if sorted(got) != sorted(exp):
        missing = sorted(set(exp) - set(got))
        extra = sorted(set(got) - set(exp))
        parts = []
        if missing:
            parts.append(f"missed {missing}")
        if extra:
            parts.append(f"reported by mistake {extra}")
        if not parts:
            parts.append("duplicates in the list")
        raise Fail(
            f"scenario {sid}: " + "; ".join(parts),
            "re-read the rule list in the starter and look at that scenario's input once more",
        )
    need(
        list(got) == sorted(got),
        f"scenario {sid}: the list is not sorted",
        "return sorted(...)",
    )


def _same(a, b):
    """Equality where two numbers within 0.011 count as equal (rounding differences), booleans stay strict."""
    if isinstance(a, bool) or isinstance(b, bool):
        return a is b
    if isinstance(a, (int, float)) and isinstance(b, (int, float)):
        return abs(a - b) <= 0.011
    if isinstance(a, dict) and isinstance(b, dict):
        return a.keys() == b.keys() and all(_same(a[k], b[k]) for k in a)
    if isinstance(a, list) and isinstance(b, list):
        return len(a) == len(b) and all(_same(x, y) for x, y in zip(a, b))
    return a == b


def compare_exact(sid, got, exp):
    """Compare a JSON-like result with the expected one; tuples count as lists."""
    norm = json.loads(json.dumps(got, default=list)) if got is not None else None
    if not _same(norm, exp):
        raise Fail(
            f"scenario {sid}: got {json.dumps(norm, sort_keys=True)[:160]}, expected {json.dumps(exp, sort_keys=True)[:160]}",
            "run the function by hand on that scenario and compare it with the rules in the starter",
        )


def run_json_lab(d, filename, fname, folder):
    """Lab pattern: call fname(*args) for every scenario and compare with expected.json (lists of codes or exact)."""
    fn = student_fn(d, filename, fname)
    data = fx(f"{folder}/scenarios.json")
    exp = fx(f"{folder}/expected.json")
    for sc in data["scenarios"]:
        got = call(fn, *sc["args"])
        if data.get("kind") == "codes":
            compare_codes(sc["id"], got, exp[sc["id"]])
        else:
            compare_exact(sc["id"], got, exp[sc["id"]])


__all__ = [
    "DATA",
    "ROOT",
    "Fail",
    "file",
    "fx",
    "student_fn",
    "call",
    "compare_codes",
    "compare_exact",
    "run_json_lab",
]
