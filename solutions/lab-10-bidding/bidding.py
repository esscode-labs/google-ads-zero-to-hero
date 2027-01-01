"""Lab 10 reference: choose a starting bidding strategy from the data you have."""


def pick_bidding(stats):
    n = stats["conversions_30d"]
    if n < 15:
        strategy = "max_clicks_cap"
    elif n < 30:
        strategy = "max_conversions"
    elif stats.get("has_value") and stats.get("roas_target_known"):
        strategy = "target_roas"
    elif stats.get("cpa_target_known"):
        strategy = "target_cpa"
    else:
        strategy = "max_conversions"
    return {"strategy": strategy, "wait": stats["days_since_change"] < 7}
