"""Lab 6 reference: lint a responsive search ad."""

import re

BANNED = ("guaranteed", "best", "cheapest", "#1", "number one", "miracle")


def _dupes(items):
    low = [" ".join(i.lower().split()) for i in items]
    return len(set(low)) != len(low)


def rsa_lint(rsa, facts):
    heads = rsa.get("headlines", [])
    descs = rsa.get("descriptions", [])
    allt = heads + descs
    codes = set()
    if len(heads) < 3:
        codes.add("TOO_FEW_HEADLINES")
    if len(heads) > 15:
        codes.add("TOO_MANY_HEADLINES")
    if len(descs) < 2:
        codes.add("TOO_FEW_DESCRIPTIONS")
    if len(descs) > 4:
        codes.add("TOO_MANY_DESCRIPTIONS")
    if any(len(h) > 30 for h in heads):
        codes.add("HEADLINE_TOO_LONG")
    if any(len(d) > 90 for d in descs):
        codes.add("DESCRIPTION_TOO_LONG")
    if _dupes(heads) or _dupes(descs):
        codes.add("DUPLICATE_ASSET")
    for t in allt:
        low = t.lower()
        if any(
            re.search(r"(?<![\w#])" + re.escape(b) + r"(?!\w)", low) for b in BANNED
        ):
            codes.add("BANNED_CLAIM")
        if re.search(r"\bfree\b", low) and not facts.get("free_offer"):
            codes.add("UNBACKED_FREE")
        for m in re.finditer(r"\$(\d+(?:\.\d+)?)", t):
            if float(m.group(1)) not in [
                float(p) for p in facts.get("allowed_prices", [])
            ]:
                codes.add("UNSUPPORTED_PRICE")
    if any(len(h) >= 4 and h.isupper() for h in heads):
        codes.add("SHOUTING")
    kw = facts["keyword"].lower()
    if not any(kw in h.lower() for h in heads):
        codes.add("NO_KEYWORD_HEADLINE")
    return sorted(codes)
