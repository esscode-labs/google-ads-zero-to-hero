"""Lab 4 reference: break-even CPA, clicks needed and a daily budget."""

import math


def budget_plan(inp):
    break_even = round(inp["price"] * inp["margin_pct"] / 100, 2)
    expected_cpa = round(inp["avg_cpc"] * 100 / inp["cvr_pct"], 2)
    clicks = math.ceil(inp["orders_goal"] * 100 / inp["cvr_pct"])
    monthly = round(clicks * inp["avg_cpc"], 2)
    daily = round(monthly / 30, 2)
    if expected_cpa > break_even:
        verdict = "not viable"
    elif monthly > inp["owner_monthly_limit"]:
        verdict = "over limit"
    else:
        verdict = "viable"
    return {
        "break_even_cpa": break_even,
        "expected_cpa": expected_cpa,
        "clicks_needed": clicks,
        "monthly_cost": monthly,
        "daily_budget": daily,
        "verdict": verdict,
    }
