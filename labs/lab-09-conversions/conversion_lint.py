"""Lab 9 starter: lint the conversion actions of the shop before the first ad runs (synthetic, Juniper Bakehouse).

conversion_lint(spec) gets:
  {"actions": [{"name": "Purchase", "primary": true, "kind": "sale", "counting": "every", "value": 36.0, "tested": true}, ...],
   "thank_you_url": "https://juniper-bakehouse.example.test/thanks?order=1042",
   "consent_handled": true}
kind is one of: sale, lead, page_view, click. counting is "one" or "every".

Return a sorted list of codes (empty when fine):
  NO_PRIMARY         no action has primary true
  DUPLICATE_NAME     two actions share a name (ignore case and outer spaces)
  PAGEVIEW_PRIMARY   a primary action whose kind is page_view or click (visits are not results)
  EVERY_COUNT_LEAD   a lead action that counts every conversion (one person filling the form twice is one lead)
  SALE_NO_VALUE      a sale action with no value or value 0
  UNTESTED           a PRIMARY action whose "tested" is not true
  PII_IN_URL         the thank_you_url carries personal data: a query key among email, phone, name, first_name,
                     last_name, address (any case), or an email address anywhere in the URL
  NO_CONSENT         consent_handled is not true
Whether consent is needed, and how it is collected, depends on the law of the place: basics, not legal advice.
"""


def conversion_lint(spec):
    codes = set()
    # TODO: fill codes using the rules above (urllib.parse helps with the query string)
    return sorted(codes)
