"""Lab 4 starter: goal and budget math before you spend anything (synthetic numbers for Juniper Bakehouse).

budget_plan(inp) gets:
  {"price": 36.0, "margin_pct": 50, "cvr_pct": 3.0, "avg_cpc": 0.45, "orders_goal": 40, "owner_monthly_limit": 900}
The conversion rate and the click price are ASSUMPTIONS: the course never says they are typical.

Return a dict with six keys:
  break_even_cpa   price * margin_pct / 100                      (round 2)  what one order can pay for ads
  expected_cpa     avg_cpc * 100 / cvr_pct                       (round 2)  what one order is expected to cost
  clicks_needed    ceil(orders_goal * 100 / cvr_pct)             (integer)
  monthly_cost     clicks_needed * avg_cpc                       (round 2)
  daily_budget     monthly_cost / 30                             (round 2)
  verdict          "not viable"  if expected_cpa > break_even_cpa
                   "over limit"  else if monthly_cost > owner_monthly_limit
                   "viable"      otherwise
"""

import math  # noqa: F401  (you will need it)


def budget_plan(inp):
    # TODO: compute the six values above
    return {}
