"""Lab 3 reference: the five numbers you read first, computed from totals."""


def _div(a, b):
    return round(a / b, 2) if b else None


def metrics(rows):
    impr = sum(r["impressions"] for r in rows)
    clicks = sum(r["clicks"] for r in rows)
    cost = sum(r["cost_micros"] for r in rows) / 1_000_000
    conv = sum(r["conversions"] for r in rows)
    value = sum(r["conversion_value"] for r in rows)
    return {
        "ctr_pct": _div(clicks * 100, impr),
        "avg_cpc": _div(cost, clicks),
        "cvr_pct": _div(conv * 100, clicks),
        "cpa": _div(cost, conv),
        "roas": _div(value, cost),
    }
