# XXI-B units 1-11: PM-level stories and extra blocks layered on the XXI-A chapters. Original text.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bond import price, mod, mac, conv
ST = {
1: ("Dev's first day at Lotus PMS", "Dev has just joined **Lotus PMS** as a junior portfolio manager. His mentor, **Ms Rao**, the chief investment officer, hands him a client file. \"Before you buy a single share, write down the client's **required return**, **risk** and **horizon**. A portfolio built without those is just a guess.\""),
2: ("Where the trade goes", "Ms Rao asks, \"A client's order is placed. Who holds the shares, who guarantees the trade, and who watches us?\" Dev answers from memory: demat, clearing corporation, SEBI. She nods. \"A manager who forgets the plumbing will one day break it.\""),
3: ("Reading a business", "Dev must choose between two banks. Both have similar profits. Ms Rao: \"Numbers describe the past. Valuation asks **what you are paying for the future**.\""),
4: ("The safe bond that was not", "A client holds a corporate bond fund that fell after a downgrade. \"I thought bonds were safe.\" Dev learns that **safety depends on the issuer, the duration and the covenants**, not on the word 'bond'."),
5: ("Hedge, do not gamble", "A client's ₹10 crore equity portfolio will face a volatile election month. Ms Rao: \"We could sell. Or we can hedge with index futures. Let us work out how many contracts.\""),
6: ("The cost of a pot", "The Singhania family also holds mutual funds. Dev checks the expense ratio. \"Half a percent a year does not sound like much.\" Ms Rao draws a chart over thirty years."),
7: ("The three kinds of mandate", "Three new clients walk in: one wants full delegation, one wants to approve every trade, one wants only ideas. Ms Rao: \"Same firm, three contracts, three different duties.\""),
8: ("The paperwork that protects", "A client says *'I never agreed to that fee.'* Ms Rao pulls out the signed agreement and the disclosure document. \"This is why we write everything down.\""),
9: ("Process before picks", "A new client demands a hot stock tip on day one. Ms Rao makes Dev finish the investment policy first: objective, constraints, allocation, selection, review."),
10: ("The tax statement", "In April Dev prepares capital gains statements for forty clients. One had churned heavily and paid a lot more tax. \"A good manager counts tax too,\" says Ms Rao."),
11: ("The call that crossed the line", "A broker offers Dev a free holiday for routing more orders. Ms Rao: \"That is a conflict of interest. We trade where the **client** gets best execution, not where **we** get a trip.\""),
}
def extras(n):
    if n == 1:
        return [("h", "Required rate of return"),
                ("p", "A client's **required return** is built from layers: **risk-free rate + inflation premium + risk premium (+ liquidity premium)**. The more risk and illiquidity you accept, the higher the return you should demand. An investment is only attractive when its **expected return exceeds the required return**."),
                ("ex", "Building the required return", "Risk-free rate (government security) 6.5% (this already includes expected inflation), equity risk premium 5.5%, small-company liquidity premium 1.5%. Required return for a small-cap holding = 6.5 + 5.5 + 1.5 = **13.5%**. If the analyst expects only 11%, it fails the test."),
                ("tbl", [["", "Investment", "Speculation"], ["Basis", "Analysis and a margin of safety", "Betting on price moves"], ["Horizon", "Longer", "Short"], ["Return source", "Cash flows and growth", "Price change"], ["Risk taken", "Understood and limited", "High and often unlimited"]], [0.2, 0.4, 0.4])]
    if n == 3:
        return [("h", "Valuation in brief"),
                ("p", "Intrinsic value is the **present value of future cash flows**. **Value = D1 ÷ (r − g)** for a steadily growing dividend. With D1 = ₹5.40, r = 12% and g = 8%, the value is ₹135. Compare it with the market price to see if the share is cheap or expensive. Unit 18 goes deeper."),
                ("h", "Equity research basics"),
                ("ul", ["**Industry analysis**: size, growth, competition, regulation.", "**Company analysis**: business model, management, financials (profit margins, ROE, debt-to-equity, interest cover, cash flow).", "**Valuation**: DCF and multiples against peers; then a decision with a margin of safety."])]
    if n == 4:
        P = price(8, .07, 5)
        return [("h", "Valuing a bond"),
                ("ex", "Price of an 8% five-year bond", f"Coupon 8%, face ₹100, yield 7%, half-yearly payments. Price = Σ coupon cash flows + principal, discounted at 3.5% per half-year = **₹{P:.2f}**. The bond pays more than the market yield, so it trades at a **premium**. Modified duration = {mod(8,.07,5):.2f}; Macaulay duration = {mac(8,.07,5):.2f} years."),
                ("h", "Determinants of bond safety"),
                ("ul", ["**Business risk** and the strength of cash flows.", "**Financial ratios**: interest cover, debt to equity, leverage.", "**Security and covenants**: secured or unsecured, seniority, protective clauses.", "**Rating** by an agency and its outlook; **downgrade risk** is price risk."]),
                ("p", "**Convexity** corrects duration: for large yield changes price change ≈ −modified duration × Δy + ½ × convexity × (Δy)². Positive convexity means gains from falling yields exceed losses from equal rises.")]
    if n == 5:
        lot = 24000 * 65; N = 1.1 * 10e7 / lot
        return [("h", "Pricing index futures"),
                ("p", "**Futures price = Spot × (1 + r − d)^t**, using the financing rate r, dividend yield d and time t in years. If r is above d, the future trades **above** spot (a premium); the gap shrinks to zero at expiry."),
                ("ex", "Fair value", "Nifty spot 24,000, financing rate 7%, dividend yield 1.3%, 3 months (0.25 year) to expiry. Net carry = 7% − 1.3% = 5.7%. Fair futures price ≈ 24,000 × (1 + 0.057 × 0.25) = **₹24,342**. A futures price well above this invites arbitrage; well below, reverse arbitrage."),
                ("h", "Hedging a portfolio with futures"),
                ("p", "**Number of contracts = β × portfolio value ÷ value of one contract**."),
                ("ex", "Hedge a ₹10 crore portfolio", f"Portfolio beta 1.1. One lot of Nifty futures = 24,000 × 65 = ₹{lot/1e5:.1f} lakh. Contracts = 1.1 × 10,00,00,000 ÷ {lot:,} = **{N:.1f}, about {round(N)} lots** to sell. The hedge removes market risk but **not** stock-specific risk, and it removes the gain if the market rises.")]
    if n == 6:
        return [("h", "NAV, TER and pricing"),
                ("ex", "Expense ratio in rupees", "A fund with ₹500 crore average assets and TER 1.5% charges **₹7.5 crore** a year. A direct plan at 0.7% costs **₹3.5 crore**, a saving of ₹4 crore, which belongs to investors."),
                ("p", "**NAV = (assets − liabilities) ÷ units outstanding.** Entry load is not allowed; **exit load** is credited to the scheme. The SEBI (Mutual Funds) Regulations, 2026 revised the expense-ratio structure; check the current limits.")]
    if n == 8:
        return [("h", "Valuation of securities by a portfolio manager"),
                ("ul", ["**Listed securities**: valued at the closing price on the exchange (the principal exchange).", "**Unlisted or illiquid securities**: valued at **fair value** under a documented, board-approved policy applied consistently.", "**Debt securities** are valued using rating-based or benchmark yield curves.", "Valuation must be **independent and consistent**, because fees and reporting depend on it."])]
    return []
def layer(u, n, new_n, w, title=None):
    import copy
    u = copy.deepcopy(u); u["n"] = new_n; u["w"] = w
    if title: u["title"] = title
    ch = list(u["chapter"])
    if ch and ch[0][0] == "st": ch.pop(0)
    ch.insert(0, ("st", ST[new_n][0], ST[new_n][1]))
    ex = extras(new_n)
    if ex:
        k = len(ch) - 1 if ch[-1][0] == "co" else len(ch); ch[k:k] = ex
    u["chapter"] = ch; return u
