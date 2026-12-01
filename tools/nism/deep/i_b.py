# Extra worked material for NISM I. All numbers computed.
LOT = 1000
def inr(x, d=2):
    s = f"{abs(x):,.{d}f}"; return ("−" if x < 0 else "") + "₹" + s
# MTM table: long 10 lots at 85.20
px = [85.20, 85.35, 85.05, 85.40, 85.25]; q = 10
mtm = [round((px[i] - px[i - 1]) * LOT * q) for i in range(1, len(px))]; cum = [sum(mtm[:i + 1]) for i in range(len(mtm))]
assert sum(mtm) == round((px[-1] - px[0]) * LOT * q) == 500
# effective hedge rates for exporter
spot_exp = [83.0, 84.0, 85.0, 86.0, 87.0]; fut_sold = 85.40
eff = [round(s + (fut_sold - s) , 2) for s in spot_exp]  # spot receipt + futures gain at expiry spot=future
assert all(abs(e - fut_sold) < 1e-9 for e in eff)
# option-hedged exporter: buys 85.00 put at 0.35
put_k, put_p = 85.0, 0.35
opt_eff = [round(max(s, put_k) - put_p, 2) for s in spot_exp]
# parity table for forward points
FP = [(m, round(85 * (1 + .065 * m / 12) / (1 + .045 * m / 12), 2)) for m in (1, 3, 6, 12)]
# swap example
SW = 85.0; FWD6 = round(85 * (1 + .065 * .5) / (1 + .045 * .5), 2)
# option premium decomposition
SPOT = 85.8; K = 85.5; PREM = .65; INTR = round(SPOT - K, 2); TV = round(PREM - INTR, 2)
assert INTR == .30 and TV == .35
# tax turnover
TR = abs(40000) + abs(25000) + abs(-30000) + abs(-15000)

EXTRA = {
1: [("h", "Worked practice"),
    ("ex", "Cross rate with a bid-ask", "EUR/USD is 1.0800 / 1.0804 and USD/INR is 84.98 / 85.02. To **buy** one euro with rupees you pay the dealer's ask on both legs: 1.0804 × 85.02 = **₹91.86**. To **sell** one euro you receive the bid on both: 1.0800 × 84.98 = **₹91.78**. The gap, ₹0.08, is the cost of dealing."),
    ("tbl", [["Term", "Plain meaning", "Example"], ["Pip", "Smallest standard quote step (₹0.0025 on USDINR futures)", "85.0000 → 85.0025"], ["Appreciation", "Currency buys more of another", "USD/INR 85 → 84"], ["Depreciation", "Currency buys less of another", "USD/INR 85 → 86"], ["Spread", "Ask minus bid", "85.02 − 84.98 = 0.04"], ["Spot (T+2)", "Settles in two working days", "Trade Monday, settle Wednesday"]], [0.2, 0.5, 0.3]),
    ("co", "ok", "Quick test", "If USD/INR moves from 85 to 87, by how much has the **rupee** fallen against the dollar? The dollar rose 2.35%; the rupee lost about **2.3%** of its dollar value (1/85 to 1/87)."),
   ],
2: [("h", "Forward points by maturity"),
    ("tbl", [["Months", "Forward USD/INR", "Premium over spot"]] + [[str(m), f"₹{f:.2f}", f"₹{f-85:.2f}"] for m, f in FP], [0.25, 0.4, 0.35]),
    ("ch", "Forward premium grows with time (rates 6.5% India, 4.5% US)", "bar", [f"{m}M" for m, _ in FP], [["Premium (₹)", [round(f - 85, 2) for _, f in FP]]], "The premium widens in proportion to time: about ₹0.14 per month at these rates.", "Maturity", "Premium over spot (₹)"),
    ("st", "A currency swap in one picture", f"A company needs dollars today and will return them in six months. In a **swap** it sells rupees and buys dollars **spot at ₹85.00**, and agrees to reverse at the **forward ₹{FWD6:.2f}**. The six-month cost of borrowing dollars this way is the forward premium, about ₹{FWD6-85:.2f} per dollar."),
   ],
3: [("h", "Mark-to-market over five days"),
    ("tbl", [["Day", "Settlement price", "Day's MTM", "Cumulative"]] + [[str(i + 1), f"₹{px[i+1]:.2f}", ("+" if mtm[i] >= 0 else "−") + f"₹{abs(mtm[i]):,}", ("+" if cum[i] >= 0 else "−") + f"₹{abs(cum[i]):,}"] for i in range(4)], [0.15, 0.3, 0.3, 0.25]),
    ("ch", "A long position of 10 lots bought at ₹85.20: cumulative MTM", "bar", ["Day 1", "Day 2", "Day 3", "Day 4"], [["Cumulative MTM (₹)", cum]], "The account is credited or debited every day. The total equals (final settlement − entry) × 1,000 × 10 = ₹500.", "Day", "Cumulative MTM (₹)"),
    ("h", "What the exporter really locks in"),
    ("ch", "Exporter sells USDINR futures at 85.40: effective rate vs spot at expiry", "line", spot_exp, [["Unhedged rate (₹)", spot_exp], ["Hedged rate (₹)", eff]], "Whatever the spot does, the hedged exporter receives about ₹85.40 per dollar (before costs and basis). The flat line is the hedge.", "USD/INR at expiry (₹)", "Rupees received per dollar"),
    ("co", "gold", "Formula sheet", "Four formulas decide most numerical questions in this unit."),
    ("ul", ["**Futures P&L** = (exit − entry) × 1,000 × lots for a long; reverse for a short.", "**Tick value** = 0.0025 × 1,000 = ₹2.50 per lot.", "**Lots to hedge** = dollar exposure ÷ 1,000.", "**Forward** = Spot × (1 + rINR × t) ÷ (1 + rUSD × t)."]),
    ("ul", ["**Basis risk**: the future and the spot need not move together exactly, and the hedge may expire before the payment date.", "**Over- and under-hedging**: lots are whole numbers; round to the nearest lot.", "**Margin**: a hedge needs cash for margin calls even when the business is in profit."]),
   ],
4: [("h", "Option hedge versus futures hedge"),
    ("ch", f"Exporter: rupees received per dollar with a ₹{put_k} put (premium ₹{put_p})", "line", spot_exp, [["Unhedged (₹)", spot_exp], ["Futures hedge (₹)", eff], ["Put hedge (₹)", opt_eff]], "The put sets a floor of ₹84.65 (85.00 − 0.35) but keeps the upside; the future fixes the rate at ₹85.40 both ways.", "USD/INR at expiry (₹)", "Rupees received per dollar"),
    ("h", "What is inside the premium"),
    ("ex", "Intrinsic and time value", f"The 85.50 call costs ₹{PREM:.2f} when spot is ₹{SPOT}. **Intrinsic value** = {SPOT} − 85.50 = ₹{INTR:.2f}. **Time value** = {PREM:.2f} − {INTR:.2f} = **₹{TV:.2f}**. Time value falls to zero by expiry."),
    ("tbl", [["Factor rising", "Call premium", "Put premium"], ["Spot rate", "Up", "Down"], ["Strike", "Down", "Up"], ["Volatility", "Up", "Up"], ["Time to expiry", "Up", "Up"], ["Interest-rate gap (INR higher)", "Up", "Down"]], [0.42, 0.29, 0.29]),
    ("co", "warn", "Common mistake", "A put gains when USD/INR **falls**. An importer worried about a **rise** needs a **call**, not a put. Read the direction before the name."),
   ],
5: [("h", "Choosing the tool"),
    ("tbl", [["Your view or need", "Tool", "Why"], ["Rate certainty, no premium", "Futures", "Locks the rate, margin only"], ["Cap the loss, keep the gain", "Option (buy)", "Pay a premium for insurance"], ["Big move, direction unknown", "Straddle", "Gains from volatility"], ["Gap between expiries", "Calendar spread", "Low margin, small risk"], ["Futures above parity value", "Cash-and-carry arbitrage", "Sell expensive, buy cheap"]], [0.34, 0.26, 0.4]),
   ],
7: [("h", "Margin in practice"),
    ("fl", "Margin call", ["Position loses value", "MTM debits margin", "Balance falls below requirement", "Broker issues a margin call", "Top up or the position is squared off"]),
    ("co", "ok", "Remember", "Initial margin covers the worst likely one-day loss (SPAN). MTM is paid in cash every day. **Position limits** stop one participant from dominating the market."),
   ],
9: [("h", "Turnover and tax"),
    ("ex", "Turnover", f"Trade profits and losses: +₹40,000, +₹25,000, −₹30,000, −₹15,000. Net profit is ₹20,000, but **turnover = 40,000 + 25,000 + 30,000 + 15,000 = ₹{TR:,}**. Audit and ITR form depend on turnover and profit limits, so always sum the absolute values."),
    ("ul", ["Income is **non-speculative business income** at slab rates.", "Business losses carry forward up to **8 years** against business income, if the return is filed on time.", "No STT applies to currency derivatives."]),
   ],
}
