# Extra worked material for XXI-B (18, 19), XIX-A (3, 6) and X-B (2, 5). All numbers computed.
import math
# --- XXI-B 18: fee drag, active vs passive ---
yrs = list(range(0, 21, 5)); gross = .12
def grow(rate, fee, y): return round(100 * (1 + rate - fee) ** y, 1)
pas = [grow(gross, .002, y) for y in yrs]; act = [grow(gross, .02, y) for y in yrs]
# core-satellite
CORE, SAT = .7, .3
# --- XXI-B 19: duration and convexity ---
D, C = 5.0, 40.0
dys = [-2, -1, -.5, 0, .5, 1, 2]
dur_only = [round(-D * dy, 2) for dy in dys]
with_cx = [round(-D * dy + .5 * C * (dy / 100) ** 2 * 100, 2) for dy in dys]
assert round(-D * 1 + .5 * C * (.01) ** 2 * 100, 2) == -4.8 and round(D * 1 + .5 * C * (.01) ** 2 * 100, 2) == 5.2
roll = round(1.9 * .3, 2)
# --- XIX-A: lifecycle metrics ---
PI, DIST, NAVR = 100.0, 40.0, 90.0
DPI, RVPI = DIST / PI, NAVR / PI; TVPI = DPI + RVPI
assert (DPI, RVPI, round(TVPI, 2)) == (.4, .9, 1.3)
# --- X-B retirement drawdown ---
def draw(corpus, wd, ret, infl, yrs):
    c, out, w = corpus, [], wd
    for y in range(yrs + 1):
        out.append(round(max(c, 0) / 1e7, 2)); c = (c - w) * (1 + ret) if c > 0 else 0; w *= 1 + infl
    return out
ys = list(range(0, 31, 5))
d4 = [draw(1e7, 4e5, .08, .06, 30)[i] for i in ys]; d6 = [draw(1e7, 6e5, .08, .06, 30)[i] for i in ys]
d8 = [draw(1e7, 8e5, .08, .06, 30)[i] for i in ys]

EXTRA = {
("xxi-b", 18): [("h", "Costs decide more than most people think"),
  ("ch", "₹100 invested at 12% gross for 20 years: passive (0.2% cost) versus active (2% cost)", "line", yrs, [["Passive, 0.2% cost", pas], ["Active, 2.0% cost", act]], f"After 20 years passive grows to ₹{pas[-1]} and active to ₹{act[-1]}. An active manager must beat the index by about the cost gap every year just to match it.", "Years", "Value of ₹100"),
  ("tbl", [["Approach", "Idea", "Risk"], ["Passive", "Hold the index at low cost", "Tracks the market, falls with it"], ["Active, bottom-up", "Pick stocks on company analysis", "Stock-selection risk"], ["Active, top-down", "Pick sectors and countries first", "Wrong macro call"], ["Value", "Buy cheap versus fundamentals", "Value trap"], ["Growth", "Buy faster earnings growth", "Overpaying"], ["Quality / momentum factors", "Systematic rules", "Factor can lag for years"]], [0.26, 0.4, 0.34]),
  ("ex", "Core and satellite", f"A manager holds **{CORE*100:.0f}% in a low-cost index fund** (core) and **{SAT*100:.0f}% in concentrated active ideas** (satellite). If the core earns 11% and the satellite 15%, the portfolio earns 0.7 × 11 + 0.3 × 15 = **{CORE*11+SAT*15:.1f}%**, with most of the risk controlled by the core."),
  ("co", "warn", "Exam trap", "**Tracking error** measures how far a portfolio's returns stray from its benchmark. It is **not** the same as total risk (standard deviation).")],
("xxi-b", 19): [("h", "Duration and convexity"),
  ("ch", f"Price change for a yield change: duration {D:g}, convexity {C:g}", "line", dys, [["Duration only (%)", dur_only], ["With convexity (%)", with_cx]], "Duration alone is a straight line. Convexity adds a small gain whichever way yields move, so the true price curve bends above the line.", "Change in yield (percentage points)", "Price change (%)"),
  ("ex", "Rolling down the curve", f"You buy a 3-year bond yielding 7.0%. One year later it is a 2-year bond and the curve says 2-year yields are 6.7%. With modified duration 1.9, the price gains about **1.9 × 0.3% = {roll}%** on top of the coupon, if the curve does not move. This is called *riding the yield curve*."),
  ("tbl", [["Strategy", "How it works", "Best when"], ["Bullet", "All holdings near one maturity", "A known liability date"], ["Barbell", "Short and long, none in the middle", "Mixing liquidity and yield"], ["Ladder", "Equal amounts across maturities", "Steady reinvestment, low effort"], ["Immunisation", "Match portfolio duration to the horizon", "A fixed future liability"], ["Credit selection", "Earn spread over G-secs for credit risk", "Credit spreads look wide"]], [0.2, 0.46, 0.34]),
  ("co", "warn", "Exam trap", "Longer maturity and lower coupon mean **higher** duration. Duration is the first-order estimate; convexity corrects it for larger yield moves.")],
("xix-a", 3): [("h", "Reading fund metrics"),
  ("tbl", [["Metric", "Formula", "Example"], ["DPI", "Distributions ÷ paid-in capital", f"{DIST:.0f} ÷ {PI:.0f} = {DPI:.2f}"], ["RVPI", "Remaining value ÷ paid-in capital", f"{NAVR:.0f} ÷ {PI:.0f} = {RVPI:.2f}"], ["TVPI", "DPI + RVPI", f"{DPI:.2f} + {RVPI:.2f} = {TVPI:.2f}"]], [0.2, 0.45, 0.35]),
  ("co", "ok", "Remember", "**DPI is cash already returned**; RVPI is value still on paper. TVPI adds both. A high TVPI with a low DPI means the gains are not yet realised.")],
("xix-a", 6): [("h", "Risk checklist for an investor"),
  ("ul", ["**Illiquidity**: capital is locked for the fund term; no daily exit.", "**Concentration**: few holdings, so one failure matters.", "**Valuation risk**: unlisted holdings are valued by models, not market prices.", "**Manager risk**: results depend on a small team.", "**Leverage and fees**: each layer reduces net return.", "**J-curve**: reported returns are often negative in early years."])],
("xb", 2): [("h", "How long will the corpus last?"),
  ("ch", "₹1 crore corpus (8% return, 6% inflation) by yearly withdrawal", "line", ys, [["₹4 lakh a year", d4], ["₹6 lakh a year", d6], ["₹8 lakh a year", d8]], "At ₹4 lakh the corpus lasts about 34 years. At ₹6 lakh it is exhausted in year 20, and at ₹8 lakh in year 15. Small changes in the withdrawal rate change the outcome sharply.", "Years in retirement", "Corpus (₹ crore)"),
  ("co", "warn", "Planning rule", "Withdrawals must **rise with inflation**, so a fixed percentage of today's corpus is not enough. Always test the plan with a lower return and a higher inflation.")],
("xb", 5): [("h", "Biases and how an adviser responds"),
  ("tbl", [["Bias", "What the client does", "Adviser's response"], ["Loss aversion", "Sells in a fall", "Revisit the goal and the plan, not the daily price"], ["Overconfidence", "Trades often, concentrates", "Show costs and diversification"], ["Anchoring", "Waits for the old price", "Judge on fundamentals and goals"], ["Herding", "Buys what is popular", "Return to the asset allocation"], ["Recency", "Extends recent returns", "Show long-term data and cycles"], ["Mental accounting", "Treats money in silos", "Look at the whole balance sheet"]], [0.2, 0.36, 0.44])],
}
