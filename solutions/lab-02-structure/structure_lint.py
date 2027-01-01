"""Lab 2 reference: lint the structure of a campaign plan."""


def structure_lint(plan):
    codes = set()
    groups = plan.get("ad_groups", [])
    if not groups:
        codes.add("NO_AD_GROUPS")
    names = [g.get("name", "").strip().lower() for g in groups]
    if len(set(names)) != len(names):
        codes.add("DUPLICATE_AD_GROUP_NAME")
    seen = set()
    for g in groups:
        kws = g.get("keywords", [])
        if not kws:
            codes.add("EMPTY_AD_GROUP")
        if len(kws) > 10:
            codes.add("TOO_MANY_KEYWORDS")
        if not g.get("rsa"):
            codes.add("NO_RSA")
        if not g.get("final_url"):
            codes.add("NO_FINAL_URL")
        for k in kws:
            key = (k["text"].strip().lower(), k["match"])
            if key in seen:
                codes.add("DUPLICATE_KEYWORD")
            seen.add(key)
    return sorted(codes)
