"""Lab 13 starter: the weekly read. Compare this week with last week and ignore noise (synthetic totals).

weekly_read(this, last, rules) gets totals of a week as {"clicks": 120, "cost": 54.0, "conversions": 3}
(cost in currency units) and
  rules = {"noise_pct": 20, "min_clicks": 50, "break_even_cpa": 18.0}

Return a sorted list of codes:
  if this week has fewer than min_clicks clicks, return exactly ["TOO_LITTLE_DATA"] (do not read anything into it)
  otherwise any of:
  COST_UP           last week's cost is above 0 and this week's cost is more than noise_pct percent higher
  CONVERSIONS_DOWN  last week had 5 or more conversions and this week has fewer than (100 - noise_pct) percent of them
  CPA_UP            both weeks have conversions and this week's cost per conversion is more than noise_pct percent higher
  OVER_BREAK_EVEN   this week has conversions and its cost per conversion is above break_even_cpa
  NO_CONVERSIONS    this week has 0 conversions and a cost of at least twice break_even_cpa
Changes inside the noise band produce no code: a quiet list is a good answer.
"""


def weekly_read(this, last, rules):
    # TODO: follow the rules above
    return []
