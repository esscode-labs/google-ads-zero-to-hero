"""Lab 9 reference: lint a list of conversion actions."""

import re
from urllib.parse import parse_qs, urlparse

PII_KEYS = {"email", "phone", "name", "first_name", "last_name", "address"}


def conversion_lint(spec):
    codes = set()
    actions = spec.get("actions", [])
    primaries = [a for a in actions if a.get("primary")]
    if not primaries:
        codes.add("NO_PRIMARY")
    names = [a["name"].strip().lower() for a in actions]
    if len(set(names)) != len(names):
        codes.add("DUPLICATE_NAME")
    for a in actions:
        if a.get("primary") and a.get("kind") in ("page_view", "click"):
            codes.add("PAGEVIEW_PRIMARY")
        if a.get("kind") == "lead" and a.get("counting") == "every":
            codes.add("EVERY_COUNT_LEAD")
        if a.get("kind") == "sale" and not a.get("value"):
            codes.add("SALE_NO_VALUE")
        if a.get("primary") and not a.get("tested"):
            codes.add("UNTESTED")
    url = spec.get("thank_you_url", "")
    q = {k.lower() for k in parse_qs(urlparse(url).query)}
    if q & PII_KEYS or re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", url):
        codes.add("PII_IN_URL")
    if not spec.get("consent_handled"):
        codes.add("NO_CONSENT")
    return sorted(codes)
