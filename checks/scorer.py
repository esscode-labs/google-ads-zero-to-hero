"""The capstone scorer: rates a campaign plan (plan.json) on three dimensions, 0 to 100 each.

build     the campaign you would launch (lessons 4 to 8)
measure   conversions, bidding and privacy (lessons 9 to 10)
operate   the routine after launch and the hand-over rules (lessons 11 to 14)

Every dimension is a list of yes/no items; the score is the share of items that pass, rounded. Everything here is a
COURSE RULE on synthetic data; it never reads or changes a real account. Standard library only.
"""

import math
import re
from datetime import date
from urllib.parse import parse_qs, urlparse

PII_KEYS = {"email", "phone", "name", "first_name", "last_name", "address"}
BANNED = ("guaranteed", "best", "cheapest", "#1", "number one", "miracle")
HANDOVER_ALLOWED = {
    "spend_over_cap",
    "tracking_broken",
    "policy_disapproval",
    "no_conversions_30d",
    "need_new_campaign_type",
    "legal_or_tax_question",
    "account_suspended",
}
REPORT_SECTIONS = {"spend", "results", "decisions", "unknowns"}


def _hit(kind, phrase, term):
    p, t = phrase.lower().split(), term.lower().split()
    if kind == "exact":
        return p == t
    if kind == "phrase":
        return any(t[i : i + len(p)] == p for i in range(len(t) - len(p) + 1))
    return set(p) <= set(t)


def _rsa_clean(rsa, keyword, price):
    heads, descs = rsa.get("headlines", []), rsa.get("descriptions", [])
    if not (3 <= len(heads) <= 15 and 2 <= len(descs) <= 4):
        return False
    if any(len(h) > 30 for h in heads) or any(len(d) > 90 for d in descs):
        return False
    for group in (heads, descs):
        low = [" ".join(x.lower().split()) for x in group]
        if len(set(low)) != len(low):
            return False
    for t in heads + descs:
        low = t.lower()
        if any(
            re.search(r"(?<![\w#])" + re.escape(b) + r"(?!\w)", low) for b in BANNED
        ):
            return False
        if re.search(r"\bfree\b", low):
            return False
        for m in re.finditer(r"\$(\d+(?:\.\d+)?)", t):
            if float(m.group(1)) != float(price):
                return False
    if any(len(h) >= 4 and h.isupper() for h in heads):
        return False
    return any(keyword.lower() in h.lower() for h in heads)


def _structure_ok(plan):
    groups = plan.get("ad_groups", [])
    if not groups:
        return False
    names = [g.get("name", "").strip().lower() for g in groups]
    if len(set(names)) != len(names):
        return False
    seen = set()
    for g in groups:
        kws = g.get("keywords", [])
        if not kws or len(kws) > 10 or not g.get("rsa") or not g.get("final_url"):
            return False
        for k in kws:
            key = (k["text"].strip().lower(), k["match"])
            if key in seen:
                return False
            seen.add(key)
    return True


def _settings_ok(c):
    nets = c.get("networks", {})
    if nets.get("search_partners") or nets.get("display"):
        return False
    if (
        c.get("location_option") != "presence"
        or not c.get("locations")
        or not c.get("languages")
    ):
        return False
    if not c.get("account_time_zone"):
        return False
    by_day = {}
    for s in c.get("schedule", []):
        if not (0 <= s["start"] < s["end"] <= 24):
            return False
        for d in s["days"]:
            for a, b in by_day.get(d, []):
                if s["start"] < b and a < s["end"]:
                    return False
            by_day.setdefault(d, []).append((s["start"], s["end"]))
    return True


def _bidding_expected(stats):
    n = stats["conversions_30d"]
    if n < 15:
        return "max_clicks_cap"
    if n < 30:
        return "max_conversions"
    if stats.get("has_value") and stats.get("roas_target_known"):
        return "target_roas"
    if stats.get("cpa_target_known"):
        return "target_cpa"
    return "max_conversions"


def _log_ok(log):
    for c in log:
        if not c.get("reason", "").strip() or not c.get("expected", "").strip():
            return False
        if c.get("kind") == "budget" and abs(c.get("pct", 0)) > 20:
            return False
    days = sorted(date.fromisoformat(c["date"]) for c in log)
    return all((b - a).days >= 7 for a, b in zip(days, days[1:]))


TIER_KINDS = {"keywords": 2, "ads": 2, "schedule": 2, "budget": 2, "bidding": 3, "conversions": 3, "settings": 3, "location": 3}


def required_tier(entry):
    """COURSE RULE: the approval tier a change needs. 1 = read and note only, 2 = the owner says yes,
    3 = a named approver and a written rollback (money, bidding, tracking or reach settings, or a budget move over 10 percent)."""
    tier = TIER_KINDS.get(entry.get("kind"), 3)
    if entry.get("kind") == "budget" and abs(entry.get("pct", 0)) > 10:
        tier = 3
    return tier


def _tiers_ok(log):
    for c in log:
        need = required_tier(c)
        if c.get("tier") not in (1, 2, 3) or c["tier"] < need:
            return False
        if c["tier"] >= 2 and not str(c.get("approver", "")).strip():
            return False
        if c["tier"] == 3 and not str(c.get("rollback", "")).strip():
            return False
    return bool(log)


def items(plan):
    """Return (dimension, item id, passed, hint) for every rubric item. A missing key counts as failed."""
    out = []

    def add(dim, ident, fn, hint):
        try:
            ok = bool(fn())
        except (KeyError, TypeError, ValueError, ZeroDivisionError, AttributeError):
            ok = False
        out.append((dim, ident, ok, hint))

    b = plan.get("business", {})

    def math_ok():
        be = b["price"] * b["margin_pct"] / 100
        exp = b["avg_cpc"] * 100 / b["cvr_pct"]
        clicks = math.ceil(b["orders_goal"] * 100 / b["cvr_pct"])
        daily = clicks * b["avg_cpc"] / 30
        p = plan["budget"]
        return exp <= p["max_cpa"] <= be and abs(p["daily"] - daily) <= 0.1 * daily

    add(
        "build",
        "build.math",
        math_ok,
        "max_cpa must sit between the expected CPA and the break-even CPA; daily budget within 10% of the math",
    )
    add(
        "build",
        "build.budget_fits",
        lambda: (
            plan["budget"]["daily"] >= 10 * b["avg_cpc"]
            and plan["budget"]["daily"] * 30.4 <= b["owner_monthly_limit"]
        ),
        "the daily budget buys at least 10 clicks and stays under the owner's monthly limit",
    )
    add(
        "build",
        "build.structure",
        lambda: _structure_ok(plan),
        "ad groups need a unique name, 1 to 10 keywords, an rsa and a final_url, no duplicate keywords",
    )
    add(
        "build",
        "build.match_types",
        lambda: all(
            any(k["match"] != "broad" for k in g["keywords"]) for g in plan["ad_groups"]
        ),
        "every ad group needs at least one exact or phrase keyword (not everything broad)",
    )

    def negatives_ok():
        negs = plan["negatives"]
        if len(negs) < 8:
            return False
        kws = [k["text"] for g in plan["ad_groups"] for k in g["keywords"]]
        return not any(_hit("broad", n, k) for n in negs for k in kws)

    add(
        "build",
        "build.negatives",
        negatives_ok,
        "at least 8 negatives, and none of them may block your own keywords",
    )
    add(
        "build",
        "build.rsa",
        lambda: all(
            _rsa_clean(g["rsa"], g["keywords"][0]["text"], b["price"])
            for g in plan["ad_groups"]
        ),
        "each ad: 3 to 15 headlines of at most 30 characters, 2 to 4 descriptions of at most 90, no banned claim, no other price, the first keyword in a headline",
    )
    add(
        "build",
        "build.settings",
        lambda: _settings_ok(plan["campaign"]),
        "search partners and display off, people in the place, location, language, time zone, a schedule without overlap",
    )
    add(
        "build",
        "build.launch",
        lambda: all(
            plan["launch"][k]
            for k in (
                "billing_ok",
                "policy_checked",
                "landing_tested",
                "approved_by",
                "rollback",
            )
        ),
        "launch facts: billing, policy, landing page tested, an approver named, a rollback written",
    )

    cv = plan.get("conversions", {})
    acts = cv.get("actions", [])

    def primary_ok():
        names = [a["name"].strip().lower() for a in acts]
        prim = [a for a in acts if a.get("primary")]
        return (
            bool(prim)
            and len(set(names)) == len(names)
            and all(a["kind"] in ("sale", "lead") for a in prim)
        )

    add(
        "measure",
        "measure.primary",
        primary_ok,
        "one or more primary actions that are sales or leads (not page views or clicks), with unique names",
    )
    add(
        "measure",
        "measure.counting_value",
        lambda: bool(acts)
        and all(
            not (a["kind"] == "lead" and a["counting"] == "every")
            and not (a["kind"] == "sale" and not a.get("value"))
            for a in acts
        ),
        "a lead counts once; a sale carries a value",
    )
    add(
        "measure",
        "measure.tested",
        lambda: any(a.get("primary") for a in acts) and all(a.get("tested") for a in acts if a.get("primary")),
        "test every primary action before you trust it",
    )

    def privacy_ok():
        url = cv["thank_you_url"]
        keys = {k.lower() for k in parse_qs(urlparse(url).query)}
        return (
            not (keys & PII_KEYS)
            and not re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", url)
            and cv["consent_handled"] is True
        )

    add(
        "measure",
        "measure.privacy",
        privacy_ok,
        "no personal data in the thank-you URL, and consent handled",
    )
    add(
        "measure",
        "measure.bidding",
        lambda: (
            plan["bidding"]["strategy"] == _bidding_expected(plan["stats"])
            and (
                plan["bidding"]["strategy"] != "max_clicks_cap"
                or plan["bidding"]["max_cpc_cap"] > 0
            )
        ),
        "start with the strategy the data supports (lesson 10); max clicks needs a click price cap",
    )
    add(
        "measure",
        "measure.account_id",
        lambda: plan["account"]["id"] == "000-000-0000",
        "use the placeholder account id 000-000-0000, never a real one",
    )
    add(
        "measure",
        "measure.time_zone",
        lambda: (
            plan["account"]["time_zone"] == plan["campaign"]["account_time_zone"]
            and plan["account"]["currency"]
        ),
        "the account time zone and the campaign time zone must be the same, with a currency set",
    )

    r = plan.get("routine", {})
    add(
        "operate",
        "operate.weekly",
        lambda: bool(r["weekly_day"]) and 20 <= r["minutes"] <= 60,
        "one fixed weekday and 20 to 60 minutes",
    )
    add(
        "operate",
        "operate.change_log",
        lambda: r["change_log"] is True and len(plan["change_log"]) >= 1,
        "keep a change log with at least one entry",
    )
    add(
        "operate",
        "operate.gate",
        lambda: _log_ok(plan["change_log"]),
        "each change has a reason and an expectation, budget moves stay within 20%, changes are 7 or more days apart",
    )
    add(
        "operate",
        "operate.tiers",
        lambda: _tiers_ok(plan["change_log"]),
        "each change names its approval tier (2 or 3 as the rule needs), an approver, and a rollback at tier 3",
    )
    add(
        "operate",
        "operate.wait",
        lambda: r["wait_days_after_change"] >= 7 and r["one_change_at_a_time"] is True,
        "wait at least 7 days after a change and change one thing at a time",
    )
    add(
        "operate",
        "operate.approval",
        lambda: r["no_change_without_approval"] is True,
        "no change without the owner's approval",
    )
    add(
        "operate",
        "operate.handover",
        lambda: (
            len(r["handover_triggers"]) >= 3
            and set(r["handover_triggers"]) <= HANDOVER_ALLOWED
        ),
        "at least 3 hand-over triggers from the allowed list",
    )
    add(
        "operate",
        "operate.report",
        lambda: REPORT_SECTIONS <= set(r["weekly_report_sections"]),
        "the weekly report has spend, results, decisions and unknowns",
    )
    return out


def score(plan):
    """Return {"build": n, "measure": n, "operate": n} with n from 0 to 100."""
    res = {}
    rows = items(plan)
    for dim in ("build", "measure", "operate"):
        part = [ok for d, _, ok, _ in rows if d == dim]
        res[dim] = round(100 * sum(part) / len(part))
    return res


def failing(plan, dims):
    return [(ident, hint) for d, ident, ok, hint in items(plan) if d in dims and not ok]
