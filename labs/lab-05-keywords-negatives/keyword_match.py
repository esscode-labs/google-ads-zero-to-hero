"""Lab 5 starter: which search terms would your keywords catch, and which would your negatives block?

classify(rules, terms) gets:
  rules = {"keywords":  [{"text": "sourdough starter kit", "match": "phrase"}, ...],
           "negatives": [{"text": "free", "match": "broad"}, ...]}
  terms = ["buy sourdough starter kit", "free sourdough recipe", ...]

COURSE MATCH RULES (simplified on purpose: the real match types are smarter and change, UNVERIFIED). Lower-case everything
and split on spaces. A phrase "hits" a term when:
  exact    the words are the same, in the same order, and nothing else
  phrase   the words appear one after another inside the term (other words may come before or after)
  broad    every word of the phrase appears somewhere in the term, in any order

For every term the label is:
  "blocked"    if ANY negative hits it (negatives win)
  "matched"    else if ANY keyword hits it
  "unmatched"  otherwise

Also find conflicts: keywords whose own text is hit by some negative (you would block your own keyword).

Return {"labels": {term: label, ...}, "conflicts": sorted list of keyword texts}.
"""


def classify(rules, terms):
    # TODO: write a small helper that says whether a phrase hits a term, then use it for negatives and keywords
    return {"labels": {}, "conflicts": []}
