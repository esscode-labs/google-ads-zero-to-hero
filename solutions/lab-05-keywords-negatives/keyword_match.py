"""Lab 5 reference: classify search terms against keywords and negatives (course match rules)."""


def _hit(kind, phrase, term):
    p = phrase.lower().split()
    t = term.lower().split()
    if kind == "exact":
        return p == t
    if kind == "phrase":
        return any(t[i : i + len(p)] == p for i in range(len(t) - len(p) + 1))
    return set(p) <= set(t)  # broad, simplified


def classify(rules, terms):
    kws = rules["keywords"]
    negs = rules["negatives"]
    labels = {}
    for term in terms:
        if any(_hit(n["match"], n["text"], term) for n in negs):
            labels[term] = "blocked"
        elif any(_hit(k["match"], k["text"], term) for k in kws):
            labels[term] = "matched"
        else:
            labels[term] = "unmatched"
    conflicts = sorted(
        {
            k["text"]
            for k in kws
            if any(_hit(n["match"], n["text"], k["text"]) for n in negs)
        }
    )
    return {"labels": labels, "conflicts": conflicts}
