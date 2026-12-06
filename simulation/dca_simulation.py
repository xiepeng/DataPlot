"""Dollar-cost-averaging simulation on the S&P 500 over the past 30 years.

Invests a fixed amount at the start of every month at that month's S&P 500
price, for the 360 months Dec 1996 - Nov 2026, and reports the average annual
return (money-weighted / IRR, and the mean of calendar-year returns).

Data: sp500_monthly.csv (datasets/s-and-p-500, Shiller-style monthly average
prices and annualised dividends).
"""
import csv, sys, os

MONTHLY = 1000.0
MONTHS = 360
here = os.path.dirname(os.path.abspath(__file__))
rows = list(csv.DictReader(open(os.path.join(here, "sp500_monthly.csv"))))
rows = rows[-MONTHS:]
prices = [float(r["SP500"]) for r in rows]
divs, last = [], 0.0
for r in rows:                      # annualised dividend; carry last known
    if r["Dividend"]:
        last = float(r["Dividend"])
    divs.append(last)

def irr(flows, lo=-0.5, hi=0.5):
    """Monthly IRR by bisection; flows[i] occurs at start of month i, last is terminal value."""
    f = lambda r: sum(c / (1 + r) ** i for i, c in enumerate(flows))
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return (lo + hi) / 2

def run(reinvest):
    shares, yearly = 0.0, {}
    for i, (p, d) in enumerate(zip(prices, divs)):
        if reinvest and i:                       # monthly dividend on shares held
            shares += shares * (d / 12) / p
        shares += MONTHLY / p
    value = shares * prices[-1]
    flows = [-MONTHLY] * MONTHS + [value]
    # terminal value is received at end of last month = month index MONTHS
    m = irr(flows)
    return value, (1 + m) ** 12 - 1

def calendar_returns(reinvest):
    out, by = [], {}
    for r, p, d in zip(rows, prices, divs):
        by.setdefault(r["Date"][:4], []).append((p, d))
    ys = sorted(by)
    for a, b in zip(ys, ys[1:]):
        pa, da = by[a][0]
        pb = by[b][0][0]
        out.append((pb / pa - 1) + (da / pa if reinvest else 0))
    return out

invested = MONTHLY * MONTHS
print(f"Period: {rows[0]['Date']} to {rows[-1]['Date']} ({MONTHS} months), ${MONTHLY:,.0f}/month")
print(f"Total invested: ${invested:,.0f}")
for name, rv in (("Price only", False), ("Dividends reinvested", True)):
    v, a = run(rv)
    cal = calendar_returns(rv)
    print(f"{name:22s} final value ${v:,.0f}  ({v/invested:.2f}x)  "
          f"annualised IRR {a*100:.2f}%  mean calendar-yr return {sum(cal)/len(cal)*100:.2f}%")

# --- Volatility of monthly returns (sample standard deviation) ---
import statistics
def monthly_returns(reinvest):
    return [prices[i] / prices[i-1] - 1 + (divs[i-1] / 12 / prices[i-1] if reinvest else 0)
            for i in range(1, len(prices))]

print("\nMonthly return volatility (sample std dev, 359 monthly returns)")
for name, rv in (("Price only", False), ("Dividends reinvested", True)):
    r = monthly_returns(rv)
    sd = statistics.stdev(r)
    print(f"{name:22s} mean {statistics.mean(r)*100:.2f}%  monthly std dev {sd*100:.2f}%  "
          f"annualised (x sqrt12) {sd*12**0.5*100:.2f}%")

# --- Lump sum vs. dollar-cost averaging ---
def path(reinvest, lump):
    """Month-end portfolio values (value at start of month i+1 before that month's contribution)."""
    shares = (MONTHLY * MONTHS) / prices[0] if lump else 0.0
    vals, pnl = [], []
    for i in range(MONTHS):
        if i and reinvest:
            shares += shares * (divs[i-1] / 12) / prices[i]
        if not lump:
            shares += MONTHLY / prices[i]
        vals.append(shares * prices[i])
    return vals

def max_dd(v):
    peak, dd = v[0], 0.0
    for x in v:
        peak = max(peak, x); dd = min(dd, x / peak - 1)
    return dd

print("\nLump sum ($360,000 at start) vs DCA ($1,000/month), dividends reinvested")
for name, lump in (("Lump sum", True), ("DCA", False)):
    v = path(True, lump)
    dv = [v[i] - v[i-1] for i in range(1, len(v))]
    print(f"{name:9s} final ${v[-1]:,.0f}  max drawdown {max_dd(v)*100:.1f}%  "
          f"std dev of monthly $ change ${statistics.stdev(dv):,.0f}")
lv = 360000 * 1.0
import math
sh = lv / prices[0]
for i in range(1, MONTHS):
    sh += sh * (divs[i-1] / 12) / prices[i]
fin = sh * prices[-1]
print(f"Lump sum annualised return (CAGR, 29.9 yrs): {((fin/lv)**(12/(MONTHS-1))-1)*100:.2f}%")
