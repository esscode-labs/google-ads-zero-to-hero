# Lab 1: Run a tiny auction

Lesson 1 of the course 'Search Ads from Zero to Hero'. About 7 minutes. Work in this folder; run commands from the playground root. Nothing here talks to an ad account, a server or a network; everything is synthetic and the fictional shop is Juniper Bakehouse.

## Task

Fixture: `data/fixtures/ads/lab-01/` (the expected answers are used only by the check).

1. Open `auction.py` and read the five rules (ad rank = max click price x quality).
2. Fill `run_auction(case)`: keep the eligible bidders, sort them, show the first slots, price each one from the bidder below.
3. Notice in scenario a that the bidder with the lowest max click price can win position 1.
4. Run `python -m checks lab-01`.

## Expected result

The check prints `PASS lab-01`. A failing check names the first problem and gives a hint.

## Check yourself

```
python -m checks lab-01
```

The reference answer is in `solutions/lab-01-auction/`: open it after you pass the check. Every rule here is a course rule that you can test; the current behaviour of Google Ads changes, so check the official help before you rely on any of it.
