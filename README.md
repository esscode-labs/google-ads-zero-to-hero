# Search Ads from Zero to Hero: playground

For use with the course. Synthetic data, fictional shop (Juniper Bakehouse, an online bakery; the domain is `juniper-bakehouse.example.test`). No real ad account, no real account ID, no network.

Practice repository for a beginner course on building and reading one Search campaign. Every lab runs **offline** with the Python standard library only: no server, no key, no login to any ad platform. Each lab is a small function or a plan file you fix: an auction model, a structure linter, a metrics calculator, budget math, keyword and negative matching, an ad linter, a settings linter, a conversion linter, a bidding chooser, a change gate, a search terms reader and a weekly read. Two labs (8 and 14) are the **capstone**: you fix one campaign plan (`plan.json`) and a scorer rates it from 0 to 100 on three parts: build, measure and operate.

The rules the checks use (for example: a daily budget must buy at least 10 clicks, a change needs a reason and 7 days of waiting) are **course rules** so that you can test your thinking. Google Ads changes its menus, names and defaults often: check the official help before you rely on any of them. Nothing here is legal, tax or financial advice.

## Start in 3 steps

**GitHub Codespaces**
1. Click "Use this template", then "Open in a codespace".
2. Wait for the container to build (it installs pytest by itself).
3. In the terminal run `python -m checks all`. You should see 14 lines starting with FAIL: the labs are not done yet. That is the starting point.

**Local (Python 3.12 or newer)**
1. Clone the repository and open the folder.
2. `python -m venv .venv`, activate it, then `pip install -r requirements.txt`.
3. Run `python -m checks all`.

## How it works

- `labs/lab-NN-slug/`: one folder per lesson with a README (English and Spanish) and the starter file. Commands run from this root folder.
- `data/fixtures/ads/lab-NN/`: the scenarios the checks use; the expected answers sit next to them. Labs 8 and 14 have no fixture: `checks/scorer.py` rates your `plan.json`.
- `solutions/`: the reference solutions. Open them only after you try.
- `checks/`: `python -m checks lab-03` prints PASS or FAIL with a hint. `python -m checks all` checks every lab. `--solutions` checks the reference solutions (every one passes; the capstone plan scores 100, 100, 100).
- `tests/`: `pytest -q` tests the repository itself: starters fail with a hint, solutions pass, the scorer catches each single fault, shared files are byte-identical to the sibling playground `django-first-app-safely`.

## Labs

| Lab | Lesson | Folder | You write or fix |
|---|---|---|---|
| 01 | 1 | `labs/lab-01-auction/` | `auction.py` |
| 02 | 2 | `labs/lab-02-structure/` | `structure_lint.py` |
| 03 | 3 | `labs/lab-03-metrics/` | `metrics.py` |
| 04 | 4 | `labs/lab-04-budget-math/` | `budget_math.py` |
| 05 | 5 | `labs/lab-05-keywords-negatives/` | `keyword_match.py` |
| 06 | 6 | `labs/lab-06-rsa-lint/` | `rsa_lint.py` |
| 07 | 7 | `labs/lab-07-settings-lint/` | `settings_lint.py` |
| 08 | 8 | `labs/lab-08-capstone-build/` | `plan.json` (capstone checkpoint 1: build) |
| 09 | 9 | `labs/lab-09-conversions/` | `conversion_lint.py` |
| 10 | 10 | `labs/lab-10-bidding/` | `bidding.py` |
| 11 | 11 | `labs/lab-11-change-gate/` | `change_gate.py` |
| 12 | 12 | `labs/lab-12-search-terms/` | `search_terms.py` |
| 13 | 13 | `labs/lab-13-weekly-read/` | `weekly_read.py` |
| 14 | 14 | `labs/lab-14-capstone-final/` | `plan.json` (capstone checkpoint 2: measure and operate) |

Lessons 1 to 14 of the course match labs 1 to 14.

## For the course authors

Shared files are copied, never imported across folders: `checks/__init__.py`, `__main__.py`, `run.py`, `lib.py`, `pytest.ini`, `requirements.txt` and the ignore file are byte-identical to the playground `django-first-app-safely` (`tests/test_shared_and_data.py` guards them). `checks/vlib.py`, `checks/labs.py`, `checks/capstone.py`, `checks/scorer.py` and `checks/lab_NN.py` are specific to this course.

## What the checks really test

The labs run real Python (the standard library) on synthetic files: each check calls your function with fixed scenarios and compares the result with a reference, and the capstone scorer computes real values from the plan (totals, caps, steps, approval tiers). They do not call the Google Ads API, open the real interface or read a real account: the rules are the course's own simplified models. Where a lesson names a menu or a setting of the live platform, it is tagged UNVERIFIED in the lesson and listed in the course owner-review file.

## Troubleshooting

- `No module named checks`: run commands from the playground root folder (the one with this README).
- A check says a file is missing: you are in the wrong folder, or you deleted a starter file. Restore it from the repository.
