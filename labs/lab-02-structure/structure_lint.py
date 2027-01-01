"""Lab 2 starter: lint the structure of a campaign plan (fictional shop Juniper Bakehouse, synthetic data).

structure_lint(plan) gets a dict with a list "ad_groups". Each ad group looks like:
  {"name": "...", "final_url": "https://...", "keywords": [{"text": "...", "match": "exact"}], "rsa": {...} or missing}

Return a sorted list of codes (empty when the structure is fine):
  NO_AD_GROUPS              the plan has no ad groups at all
  DUPLICATE_AD_GROUP_NAME   two ad groups share a name (ignore case and outer spaces)
  EMPTY_AD_GROUP            an ad group has no keywords
  TOO_MANY_KEYWORDS         an ad group has more than 10 keywords (a course rule: one theme, few keywords)
  NO_RSA                    an ad group has no "rsa" (missing or empty)
  NO_FINAL_URL              an ad group has no final_url (missing or empty)
  DUPLICATE_KEYWORD         the same keyword text (ignore case, outer spaces) with the same match type appears twice
                            anywhere in the plan, in one ad group or in two
"""


def structure_lint(plan):
    codes = set()
    # TODO: fill codes using the rules above
    return sorted(codes)
