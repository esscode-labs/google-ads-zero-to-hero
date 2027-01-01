# Lab 3: Compute the five numbers from totals

Lesson 3 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-03/` (the expected answers are used only by the check).

1. Open `metrics.py` and read the five formulas.
2. Fill `metrics(rows)`: sum clicks, impressions, cost and conversions first, then divide once.
3. Return `None` when a denominator is zero, and turn micros into currency units (divide by 1,000,000).
4. Run `python -m checks lab-03`.

## Expected result

The check prints `PASS lab-03`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-03
```

The reference answer is in `solutions/lab-03-metrics/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
