"""Lab 12 starter: read a synthetic search terms report and PROPOSE actions. Nothing here changes an account.

find_waste(rows, rules) gets:
  rows  = [{"term": "free sourdough recipe", "clicks": 9, "conversions": 0, "cost_micros": 4500000}, ...]
  rules = {"min_clicks": 5, "bad_words": ["free", "recipe", "jobs"], "keywords": ["sourdough starter kit", ...]}

For every row choose ONE action, checking in this order:
  1. conversions > 0 and the term contains a bad word (a whole word)  ->  "watch"       (a decoy: it looks bad but paid)
  2. conversions > 0 and the term equals a keyword (ignore case)      ->  "keep"
  3. conversions > 0 otherwise                                         ->  "add_keyword"
  4. no conversions and the term contains a bad word                   ->  "negative"    (propose it as a negative)
  5. no conversions and clicks >= min_clicks                           ->  "review"      (relevant-looking but spending:
                                                                                         look at the page, do not block yet)
  6. anything else                                                     ->  "keep"        (too little data to judge)

Return {"actions": {term: action, ...}, "negative_spend_micros": the sum of cost_micros of the rows whose action is "negative"}.
"""


def find_waste(rows, rules):
    # TODO: follow the six rules above
    return {"actions": {}, "negative_spend_micros": 0}
