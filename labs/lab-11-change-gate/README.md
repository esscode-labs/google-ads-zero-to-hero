# Lab 11: Gate a change log

Lesson 11 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-11/` (the expected answers are used only by the check).

1. Open `change_gate.py` and read the five codes.
2. Fill `change_gate(log)`: reasons, expectations, budget jumps, same-day changes and changes less than 7 days apart.
3. Sort the log by date before you compare neighbours.
4. Run `python -m checks lab-11`.

## Expected result

The check prints `PASS lab-11`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-11
```

The reference answer is in `solutions/lab-11-change-gate/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
