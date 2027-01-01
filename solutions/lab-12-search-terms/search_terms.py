"""Lab 12 reference: read a search terms report and propose actions (proposals only)."""


def find_waste(rows, rules):
    bad = {w.lower() for w in rules["bad_words"]}
    keywords = {k.lower() for k in rules["keywords"]}
    actions = {}
    waste = 0
    for r in rows:
        term = r["term"]
        is_bad = bool(bad & set(term.lower().split()))
        if r["conversions"] > 0:
            if is_bad:
                act = "watch"
            elif term.lower() in keywords:
                act = "keep"
            else:
                act = "add_keyword"
        elif is_bad:
            act = "negative"
            waste += r["cost_micros"]
        elif r["clicks"] >= rules["min_clicks"]:
            act = "review"
        else:
            act = "keep"
        actions[term] = act
    return {"actions": actions, "negative_spend_micros": waste}
