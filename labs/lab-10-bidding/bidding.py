"""Lab 10 starter: choose a bidding strategy from the data you have (synthetic stats).

pick_bidding(stats) gets:
  {"conversions_30d": 12, "has_value": false, "cpa_target_known": false, "roas_target_known": false,
   "days_since_change": 20}

This models the cautious school for an account with no verified conversion tag. With a verified tag, many practitioners start on conversion bidding instead (UNVERIFIED; the lesson shows both camps).

COURSE RULES (teaching thresholds, not Google's numbers; the help pages give their own guidance and change, UNVERIFIED):
  fewer than 15 conversions in 30 days   ->  "max_clicks_cap"   (clicks with a maximum click price you set)
  15 to 29 conversions                   ->  "max_conversions"
  30 or more conversions:
      has_value AND roas_target_known    ->  "target_roas"
      else cpa_target_known              ->  "target_cpa"
      else                               ->  "max_conversions"
  wait: true when days_since_change is below 7 (a change needs time before the next one), else false

Return {"strategy": "<one of the names above>", "wait": true or false}.
"""


def pick_bidding(stats):
    # TODO: follow the rules above
    return {}
