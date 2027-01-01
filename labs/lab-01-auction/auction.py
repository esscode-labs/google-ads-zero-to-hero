"""Lab 1 starter: a tiny, simplified search auction for the fictional shop Juniper Bakehouse.

This is a COURSE MODEL to build intuition. The real auction uses more signals and changes over time (UNVERIFIED).

run_auction(case) gets:
  {"slots": 3, "min_rank": 500,
   "bidders": [{"name": "A", "max_cpc": 200, "quality": 8}, ...]}      money is in cents (integers)

Rules:
  1. ad rank of a bidder = max_cpc * quality
  2. only bidders with ad rank >= min_rank are eligible
  3. eligible bidders are sorted by ad rank, highest first (ties: by name, A before B)
  4. the first `slots` bidders are shown, position 1, 2, 3 ...
  5. a shown bidder pays  min(own max_cpc, next_rank // own_quality + 1)  cents, where next_rank is the ad rank of the
     next eligible bidder below it (even if that one is not shown); for the last eligible bidder next_rank = min_rank

Return a list, best position first:  [{"name": "A", "position": 1, "cpc": 157}, ...]
"""


def run_auction(case):
    # TODO: follow the five rules above
    return []
