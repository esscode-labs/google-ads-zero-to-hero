"""Lab 11 starter: gate a change log during the first weeks of a campaign (synthetic log).

change_gate(log) gets a list of planned or made changes:
  {"date": "2027-03-01", "kind": "budget", "what": "raise daily budget", "reason": "...", "expected": "...", "pct": 15}
kind is one of: budget, keywords, ads, bidding, settings. pct is only used for budget changes (percent change).

Return a sorted list of codes (empty when the log is disciplined):
  NO_REASON           a change with an empty "reason" (missing or only spaces)
  NO_EXPECTED         a change with an empty "expected" (what you expect to see, and by when)
  BUDGET_JUMP         a budget change whose pct is above 20 or below -20
  SAME_DAY_MULTIPLE   two or more changes on the same date (you could not tell which one did what)
  TOO_SOON            two changes on different dates less than 7 days apart (compare neighbours in date order)
Dates are ISO strings; datetime.date.fromisoformat reads them.
"""


def change_gate(log):
    codes = set()
    # TODO: fill codes using the rules above
    return sorted(codes)
