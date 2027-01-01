"""The capstone scorer: the reference plan scores 100/100/100, each single fault costs exactly its item, and the
scorer agrees with the reference lab solutions."""

import copy
import json

import pytest
from checks import scorer
from solutions_loader import load

from tests_paths import PLAN_FINAL, PLAN_START_1, PLAN_START_2

REF = json.loads(PLAN_FINAL.read_text(encoding="utf-8"))


def test_reference_plan_scores_100_100_100():
    assert scorer.score(REF) == {"build": 100, "measure": 100, "operate": 100}


def test_starters_do_not():
    s1 = scorer.score(json.loads(PLAN_START_1.read_text(encoding="utf-8")))
    s2 = scorer.score(json.loads(PLAN_START_2.read_text(encoding="utf-8")))
    assert s1["build"] < 50
    assert s2["build"] == 100 and s2["measure"] < 50 and s2["operate"] < 50


FAULTS = {
    "build.math": lambda p: p["budget"].update(max_cpa=25.0),
    "build.budget_fits": lambda p: p["business"].update(owner_monthly_limit=100),
    "build.structure": lambda p: p["ad_groups"][0].update(final_url=""),
    "build.match_types": lambda p: p["ad_groups"][1].update(
        keywords=[{"text": "bread baking box", "match": "broad"}]
    ),
    "build.negatives": lambda p: p.update(negatives=["free"]),
    "build.rsa": lambda p: p["ad_groups"][0]["rsa"]["headlines"].append("x" * 31),
    "build.settings": lambda p: p["campaign"]["networks"].update(display=True),
    "build.launch": lambda p: p["launch"].update(approved_by=""),
    "measure.primary": lambda p: p["conversions"]["actions"][0].update(kind="page_view"),
    "measure.counting_value": lambda p: p["conversions"]["actions"][0].update(value=0),
    "measure.tested": lambda p: p["conversions"]["actions"][0].update(tested=False),
    "measure.privacy": lambda p: p["conversions"].update(consent_handled=False),
    "measure.bidding": lambda p: p["bidding"].update(strategy="target_roas"),
    "measure.account_id": lambda p: p["account"].update(id="123-456-7890"),
    "measure.time_zone": lambda p: p["account"].update(time_zone="Europe/Madrid"),
    "operate.weekly": lambda p: p["routine"].update(minutes=5),
    "operate.change_log": lambda p: p["routine"].update(change_log=False),
    "operate.gate": lambda p: p["change_log"][0].update(reason=""),
    "operate.tiers": lambda p: p["change_log"][1].update(tier=2),
    "operate.wait": lambda p: p["routine"].update(wait_days_after_change=2),
    "operate.approval": lambda p: p["routine"].update(no_change_without_approval=False),
    "operate.handover": lambda p: p["routine"].update(
        handover_triggers=["spend_over_cap"]
    ),
    "operate.report": lambda p: p["routine"].update(weekly_report_sections=["results"]),
}


@pytest.mark.parametrize("item", sorted(FAULTS))
def test_one_fault_fails_exactly_its_item(item):
    plan = copy.deepcopy(REF)
    FAULTS[item](plan)
    failed = [i for _, i, ok, _ in scorer.items(plan) if not ok]
    assert failed == [item]


def test_scorer_has_the_declared_items():
    assert sorted(i for _, i, _, _ in scorer.items(REF)) == sorted(FAULTS)


def test_missing_keys_count_as_failed_not_as_a_crash():
    assert scorer.score({}) == {"build": 0, "measure": 0, "operate": 0}


def test_scorer_agrees_with_the_lab_solutions_on_the_reference_plan():
    assert load("lab-02-structure", "structure_lint.py").structure_lint(REF) == []
    assert (
        load("lab-07-settings-lint", "settings_lint.py").settings_lint(REF["campaign"])
        == []
    )
    assert (
        load("lab-09-conversions", "conversion_lint.py").conversion_lint(
            REF["conversions"]
        )
        == []
    )
    assert (
        load("lab-11-change-gate", "change_gate.py").change_gate(REF["change_log"])
        == []
    )
    assert (
        load("lab-10-bidding", "bidding.py").pick_bidding(REF["stats"])["strategy"]
        == REF["bidding"]["strategy"]
    )
    rsa = load("lab-06-rsa-lint", "rsa_lint.py").rsa_lint
    for g in REF["ad_groups"]:
        facts = {
            "keyword": g["keywords"][0]["text"],
            "allowed_prices": [REF["business"]["price"]],
            "free_offer": False,
        }
        assert rsa(g["rsa"], facts) == []
    b = REF["business"]
    plan = load("lab-04-budget-math", "budget_math.py").budget_plan(
        {
            k: b[k]
            for k in (
                "price",
                "margin_pct",
                "cvr_pct",
                "avg_cpc",
                "orders_goal",
                "owner_monthly_limit",
            )
        }
    )
    assert plan["verdict"] == "viable"
    assert (
        abs(plan["daily_budget"] - REF["budget"]["daily"]) <= 0.1 * plan["daily_budget"]
    )
