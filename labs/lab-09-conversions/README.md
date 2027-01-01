# Lab 9: Lint conversion actions

Lesson 9 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-09/` (the expected answers are used only by the check).

1. Open `conversion_lint.py` and read the eight codes.
2. Fill `conversion_lint(spec)`: primary actions, counting, values, tests, personal data in the URL and consent.
3. Use `urllib.parse.parse_qs` for the query string.
4. Run `python -m checks lab-09`.

## Expected result

The check prints `PASS lab-09`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-09
```

The reference answer is in `solutions/lab-09-conversions/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
