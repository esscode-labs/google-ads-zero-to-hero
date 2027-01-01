"""Lab 1 reference: a tiny, simplified search auction (a course model, not the real system)."""


def _rank(b):
    return b["max_cpc"] * b["quality"]


def run_auction(case):
    min_rank = case["min_rank"]
    eligible = sorted(
        (b for b in case["bidders"] if _rank(b) >= min_rank),
        key=lambda b: (-_rank(b), b["name"]),
    )
    shown = eligible[: case["slots"]]
    out = []
    for i, b in enumerate(shown):
        nxt = _rank(eligible[i + 1]) if i + 1 < len(eligible) else min_rank
        price = min(b["max_cpc"], nxt // b["quality"] + 1)
        out.append({"name": b["name"], "position": i + 1, "cpc": price})
    return out
