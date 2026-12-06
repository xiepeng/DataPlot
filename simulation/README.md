# S&P 500 dollar-cost-averaging simulation

`python3 dca_simulation.py` invests $1,000 every month at the month's S&P 500 price for the 360 months Dec 1996 – Nov 2026.

| Scenario | Total invested | Final value | Annualised return (IRR) | Mean calendar-year return |
|---|---|---|---|---|
| Price only | $360,000 | $1,712,568 | 8.99% | 9.11% |
| Dividends reinvested | $360,000 | $2,408,909 | 10.75% | 10.89% |

Notes:
- Data: `sp500_monthly.csv` (datasets/s-and-p-500, monthly average index levels and annualised dividends). Monthly *average* prices stand in for the purchase price; dividends missing for the latest months carry the last known value.
- The index itself is simulated; fund fees, taxes and trading costs are not included.
- IRR is the money-weighted return of the monthly cash flows; the mean calendar-year return is the simple average of yearly index returns.

## Volatility

Sample standard deviation of the 359 month-over-month index returns (Dec 1996 – Nov 2026):

| Scenario | Mean monthly return | Monthly std dev | Annualised (× √12) |
|---|---|---|---|
| Price only | 0.72% | 3.71% | 12.86% |
| Dividends reinvested | 0.87% | 3.71% | 12.86% |

Returns are computed from monthly *average* index levels, which smooths intra-month moves and understates volatility versus month-end closes. The dividend adjustment is a near-constant monthly add-on, so it leaves the standard deviation essentially unchanged.
