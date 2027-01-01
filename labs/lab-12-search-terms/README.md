# Lab 12: Read a search terms report

Lesson 12 of the course 'Search Ads from Zero to Hero'. About 8 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-12/` (the expected answers are used only by the check).

1. Open `search_terms.py` and read the six rules in order.
2. Fill `find_waste(rows, rules)`: one proposal per term and the spend you would save.
3. These are proposals: a person approves every negative. A decoy is a term that looks bad but converted.
4. Run `python -m checks lab-12`.

## Expected result

The check prints `PASS lab-12`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-12
```

The reference answer is in `solutions/lab-12-search-terms/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
