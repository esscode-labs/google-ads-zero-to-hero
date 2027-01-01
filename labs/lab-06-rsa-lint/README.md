# Lab 6: Lint a responsive search ad

Lesson 6 of the course 'Search Ads from Zero to Hero'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-06/` (the expected answers are used only by the check).

1. Open `rsa_lint.py` and read the twelve codes.
2. Fill `rsa_lint(rsa, facts)`: count assets, measure lengths, look for banned claims and prices that are not in `facts`.
3. Whole words only: `bestseller` must not trigger BANNED_CLAIM.
4. Run `python -m checks lab-06`.

## Expected result

The check prints `PASS lab-06`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-06
```

The reference answer is in `solutions/lab-06-rsa-lint/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
