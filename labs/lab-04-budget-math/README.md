# Lab 4: Goal and budget math

Lesson 4 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-04/` (the expected answers are used only by the check).

1. Open `budget_math.py` and read the six outputs.
2. Fill `budget_plan(inp)`: break-even CPA, expected CPA, clicks needed, monthly cost, daily budget and a verdict.
3. Try scenario b by hand: a plan can be impossible before you spend a cent.
4. Run `python -m checks lab-04`.

## Expected result

The check prints `PASS lab-04`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-04
```

The reference answer is in `solutions/lab-04-budget-math/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
