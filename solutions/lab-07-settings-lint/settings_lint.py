"""Lab 7 reference: lint campaign settings."""

DAYS = ("mon", "tue", "wed", "thu", "fri", "sat", "sun")


def settings_lint(campaign):
    codes = set()
    nets = campaign.get("networks", {})
    if nets.get("search_partners"):
        codes.add("SEARCH_PARTNERS_ON")
    if nets.get("display"):
        codes.add("DISPLAY_ON")
    if campaign.get("location_option") != "presence":
        codes.add("LOCATION_OPTION_BROAD")
    if not campaign.get("locations"):
        codes.add("NO_LOCATION")
    if not campaign.get("languages"):
        codes.add("NO_LANGUAGE")
    if not campaign.get("account_time_zone"):
        codes.add("NO_TIME_ZONE")
    by_day = {}
    for s in campaign.get("schedule", []):
        if not (0 <= s["start"] < s["end"] <= 24):
            codes.add("SCHEDULE_BAD_HOURS")
            continue
        for d in s["days"]:
            for a, b in by_day.get(d, []):
                if s["start"] < b and a < s["end"]:
                    codes.add("SCHEDULE_OVERLAP")
            by_day.setdefault(d, []).append((s["start"], s["end"]))
    return sorted(codes)
