"""Lab 3 starter: compute the numbers you read first from rows of a synthetic report.

metrics(rows) gets a list of rows:
  {"impressions": 1200, "clicks": 60, "cost_micros": 54000000, "conversions": 3, "conversion_value": 108.0}
cost_micros is money in millionths of the currency unit: 54000000 micros = 54.00.

Return a dict with five keys, each rounded to 2 decimals, or None when the denominator is zero:
  ctr_pct   clicks * 100 / impressions
  avg_cpc   cost / clicks
  cvr_pct   conversions * 100 / clicks
  cpa       cost / conversions
  roas      conversion_value / cost

Compute every ratio from the TOTALS of all rows (sum first, divide once). Do not average the row ratios.
"""


def metrics(rows):
    # TODO: sum the rows, then divide once per metric
    return {}
