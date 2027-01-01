# Lab 14: Capstone checkpoint 2: measure and operate

Lesson 14 of the course 'Search Ads from Zero to Hero'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: the scorer in `checks/scorer.py` reads your `plan.json`.

1. Open `plan.json`: the build part is already right; measure and operate are not.
2. Run `python -m checks lab-14` and fix the first item named in the hint; repeat until the scorer prints 100 for build, measure and operate.
3. Every change in the log needs a approval tier (2 or 3, as the rule in lesson 11 says), an approver and, at tier 3, a written rollback.
4. The scorer is a course rule set on synthetic data; it never reads a real account.
5. Run `python -m checks lab-14`.

## Expected result

The check prints `PASS lab-14`. On success it also prints the three scores, build, measure and operate. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-14
```

The reference answer is in `solutions/lab-14-capstone-final/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
