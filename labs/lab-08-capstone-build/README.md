# Lab 8: Capstone checkpoint 1: make the plan launch-ready

Lesson 8 of the course 'Search Ads from Zero to Hero'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: the scorer in `checks/scorer.py` reads your `plan.json`.

1. Open `plan.json`: the plan for the fictional shop Juniper Bakehouse, with problems in the build part.
2. Run `python -m checks lab-08` and fix the first item named in the hint; repeat until it passes.
3. Use what labs 4 to 7 taught. Every number is a synthetic assumption; never put a real account ID in the plan.
4. Run `python -m checks lab-08`.

## Expected result

The check prints `PASS lab-08`. On success it also prints the three scores, build, measure and operate. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-08
```

The reference answer is in `solutions/lab-08-capstone-build/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
