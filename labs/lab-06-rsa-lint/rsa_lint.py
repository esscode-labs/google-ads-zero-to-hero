"""Lab 6 starter: lint a responsive search ad before you submit it (fictional shop Juniper Bakehouse).

rsa_lint(rsa, facts) gets:
  rsa   = {"headlines": ["..."], "descriptions": ["..."]}
  facts = {"keyword": "sourdough starter kit", "allowed_prices": [36], "free_offer": false}
The limits below are the commonly documented ones; check the current limits in the Google Ads help (UNVERIFIED).

Return a sorted list of codes (empty when the ad is fine):
  TOO_FEW_HEADLINES       fewer than 3 headlines
  TOO_MANY_HEADLINES      more than 15 headlines
  TOO_FEW_DESCRIPTIONS    fewer than 2 descriptions
  TOO_MANY_DESCRIPTIONS   more than 4 descriptions
  HEADLINE_TOO_LONG       a headline longer than 30 characters
  DESCRIPTION_TOO_LONG    a description longer than 90 characters
  DUPLICATE_ASSET         two headlines, or two descriptions, equal after lower-casing and collapsing spaces
  BANNED_CLAIM            any asset contains one of: guaranteed, best, cheapest, #1, number one, miracle
                          (whole words, any case: "bestseller" is fine)
  UNBACKED_FREE           any asset contains the word "free" while facts["free_offer"] is false
  UNSUPPORTED_PRICE       any asset shows a price such as $36 or $36.50 that is not in facts["allowed_prices"]
  SHOUTING                a headline of 4 or more characters that is written in ALL CAPITALS
  NO_KEYWORD_HEADLINE     no headline contains facts["keyword"] (ignore case)
"""


def rsa_lint(rsa, facts):
    codes = set()
    # TODO: fill codes using the rules above
    return sorted(codes)
