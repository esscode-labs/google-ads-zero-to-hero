# Lab 7: Lint campaign settings

Lesson 7 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-07/` (the expected answers are used only by the check).

1. Open `settings_lint.py` and read the eight codes.
2. Fill `settings_lint(campaign)`: networks, location option, language, time zone and the schedule.
3. For the schedule, hours 7-12 and 12-18 touch but do not overlap.
4. Run `python -m checks lab-07`.

## Expected result

The check prints `PASS lab-07`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-07
```

The reference answer is in `solutions/lab-07-settings-lint/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
