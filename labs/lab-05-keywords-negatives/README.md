# Lab 5: Keywords against negatives

Lesson 5 of the course 'Search Ads from Zero to Hero'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-05/` (the expected answers are used only by the check).

1. Open `keyword_match.py` and read the course match rules (exact, phrase, broad).
2. Write one helper that says whether a phrase hits a term, then label every term blocked, matched or unmatched.
3. Find the conflicts: keywords that your own negatives would block.
4. Run `python -m checks lab-05`.

## Expected result

The check prints `PASS lab-05`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-05
```

The reference answer is in `solutions/lab-05-keywords-negatives/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
