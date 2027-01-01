"""Behaviour of the reference solutions beyond the fixtures."""

from solutions_loader import load


def test_higher_quality_can_win_with_a_lower_bid_and_pay_less():
    run = load("lab-01-auction", "auction.py").run_auction
    out = run(
        {
            "slots": 2,
            "min_rank": 100,
            "bidders": [
                {"name": "Low bid", "max_cpc": 100, "quality": 9},
                {"name": "High bid", "max_cpc": 200, "quality": 3},
            ],
        }
    )
    assert [o["name"] for o in out] == ["Low bid", "High bid"]
    assert out[0]["cpc"] < 100


def test_a_price_never_exceeds_the_max_click_price():
    run = load("lab-01-auction", "auction.py").run_auction
    for mc in (10, 55, 140, 999):
        out = run(
            {
                "slots": 3,
                "min_rank": 1,
                "bidders": [
                    {"name": "A", "max_cpc": mc, "quality": 7},
                    {"name": "B", "max_cpc": 90, "quality": 6},
                ],
            }
        )
        assert all(o["cpc"] <= (mc if o["name"] == "A" else 90) for o in out)


def test_metrics_divide_the_totals_not_the_row_ratios():
    m = load("lab-03-metrics", "metrics.py").metrics
    rows = [
        {
            "impressions": 100,
            "clicks": 10,
            "cost_micros": 10_000_000,
            "conversions": 1,
            "conversion_value": 10.0,
        },
        {
            "impressions": 1000,
            "clicks": 100,
            "cost_micros": 100_000_000,
            "conversions": 0,
            "conversion_value": 0.0,
        },
    ]
    assert (
        m(rows)["cvr_pct"] == 0.91
    )  # 1 of 110 clicks; the average of 10% and 0% would be 5%
    assert m(rows)["cpa"] == 110.0


def test_negatives_win_over_keywords():
    c = load("lab-05-keywords-negatives", "keyword_match.py").classify
    out = c(
        {
            "keywords": [{"text": "starter kit", "match": "phrase"}],
            "negatives": [{"text": "used", "match": "broad"}],
        },
        ["used starter kit"],
    )
    assert out["labels"]["used starter kit"] == "blocked"


def test_a_decoy_is_watched_not_blocked():
    f = load("lab-12-search-terms", "search_terms.py").find_waste
    rules = {"min_clicks": 5, "bad_words": ["free"], "keywords": []}
    out = f(
        [
            {
                "term": "free shipping kit",
                "clicks": 3,
                "conversions": 1,
                "cost_micros": 1_000_000,
            }
        ],
        rules,
    )
    assert (
        out["actions"]["free shipping kit"] == "watch"
        and out["negative_spend_micros"] == 0
    )
