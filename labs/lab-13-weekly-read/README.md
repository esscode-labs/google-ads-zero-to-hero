# Lab 13: The weekly read

Lesson 13 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-13/` (the expected answers are used only by the check).

1. Open `weekly_read.py` and read the rules, including the noise band.
2. Fill `weekly_read(this, last, rules)` and return sorted codes.
3. A quiet answer (an empty list) is a good answer when the change is inside the noise.
4. Run `python -m checks lab-13`.

## Expected result

The check prints `PASS lab-13`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-13
```

The reference answer is in `solutions/lab-13-weekly-read/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
