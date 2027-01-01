# Lab 2: Lint the structure of a campaign plan

Lesson 2 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-02/` (the expected answers are used only by the check).

1. Open `structure_lint.py` and read the seven codes.
2. Fill `structure_lint(plan)`: walk the ad groups, collect codes in a set, return them sorted.
3. Remember that the same keyword text with a different match type is not a duplicate.
4. Run `python -m checks lab-02`.

## Expected result

The check prints `PASS lab-02`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-02
```

The reference answer is in `solutions/lab-02-structure/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
