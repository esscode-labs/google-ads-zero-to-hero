"""Lab 13 reference: the weekly read with a noise threshold."""


def weekly_read(this, last, rules):
    if this["clicks"] < rules["min_clicks"]:
        return ["TOO_LITTLE_DATA"]
    noise = rules["noise_pct"] / 100
    codes = set()
    if last["cost"] > 0 and this["cost"] > last["cost"] * (1 + noise):
        codes.add("COST_UP")
    if last["conversions"] >= 5 and this["conversions"] < last["conversions"] * (
        1 - noise
    ):
        codes.add("CONVERSIONS_DOWN")
    if this["conversions"] > 0 and last["conversions"] > 0:
        cpa_now = this["cost"] / this["conversions"]
        cpa_before = last["cost"] / last["conversions"]
        if cpa_now > cpa_before * (1 + noise):
            codes.add("CPA_UP")
    if (
        this["conversions"] > 0
        and this["cost"] / this["conversions"] > rules["break_even_cpa"]
    ):
        codes.add("OVER_BREAK_EVEN")
    if this["conversions"] == 0 and this["cost"] >= 2 * rules["break_even_cpa"]:
        codes.add("NO_CONVERSIONS")
    return sorted(codes)
