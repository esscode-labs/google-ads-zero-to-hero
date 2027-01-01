# Lab 10: Choose a bidding strategy

Lesson 10 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-10/` (the expected answers are used only by the check).

1. Open `bidding.py` and read the course rules (thresholds are teaching numbers).
2. Fill `pick_bidding(stats)`: a strategy name and a wait flag.
3. Try a shop with 14 conversions and one with 45 and note what changes.
4. Run `python -m checks lab-10`.

## Expected result

The check prints `PASS lab-10`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-10
```

The reference answer is in `solutions/lab-10-bidding/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
