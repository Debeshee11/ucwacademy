# V-D: stories and charts layered onto the reused V-A and VIII chapters, plus extra strategy material. Original text.
def fv(p, r, n): return p * (1 + r) ** n
YR = [0, 5, 10, 15, 20, 25, 30]
ST = {
1: ("Rohan's first client", "Rohan has just become a mutual fund distributor. His first client, **Mrs Kulkarni**, a school teacher, says, \"My fixed deposit gives 6.5%. Why should I look at anything else?\" Rohan does not talk about funds. He asks one question: \"What does ₹1,000 buy today versus twenty years ago?\" She laughs. The chapter starts there: **money has to beat prices before it does anything else.**"),
2: ("The pot on the table", "At a family lunch, five cousins want to buy a ₹50 lakh plot but each has only ₹10 lakh. Rohan: \"You have just invented a mutual fund: many small amounts, one pot, one manager, and each person owns a share of the pot in proportion to what they put in.\""),
3: ("Who guards the pot?", "Mrs Kulkarni asks, \"If the fund company runs off with my money?\" Rohan draws three boxes: the **sponsor** who starts it, the **trustees** who watch, the **AMC** who manages. A fourth box, the **custodian**, holds the securities. \"No single hand holds everything.\""),
4: ("The rulebook behind the counter", "A client forwards a WhatsApp tip: *'Fund guarantees 18% a year!'* Rohan shakes his head. \"No distributor may promise returns. SEBI makes the rules, AMFI keeps us honest. Break them and the licence goes.\""),
5: ("Reading the label", "Mr Bose wants a fund 'for the long term'. Rohan opens the scheme document. \"Every fund must say what it buys, what it costs and how risky it is, on one page. Learn to read the label and you stop selling names.\""),
6: ("Who sells the fund?", "Two distributors sit in a café: one earns commission on a **regular plan**, the other charges a fee to **direct plan** clients. Rohan, newly empanelled, asks both how clients are treated, and learns the difference between a **seller** and an **adviser**."),
7: ("The ₹10 that became ₹12", "Mrs Kulkarni invests ₹10,000 at NAV ₹10 and gets 1,000 units. A month later NAV is ₹12. \"I have ₹12,000? But I did nothing!\" Rohan: \"The pot grew. Your **units** stayed, the **price per unit** moved.\""),
8: ("The tax surprise", "Mr Bose sells equity fund units after two years, happily. A year later: *'Why did I get a tax notice?'* Rohan makes a chart of holding period against tax. \"Nobody pays tax they did not know about. Today you will.\""),
9: ("The panic call", "At 9:40 a.m. on a market-fall day, Mrs Kulkarni calls: \"Sell everything!\" Rohan listens first. \"Let us look at your goal date, your SIP and the fund. Then we decide.\" This chapter is every service a distributor gives so that this call ends well."),
10: ("Two funds, same average", "Fund A rose 50% then fell 50%. Fund B returned a steady 0%. A client says 'the average of A is zero too, so they are equal'. Rohan draws two lines. **Averages hide the path.**"),
11: ("The report card", "A fund beat its benchmark by 3%. Mr Bose is thrilled. \"Did it take extra risk to do it?\" Rohan asks. This chapter teaches how to grade a fund fairly: against a benchmark, over a full cycle, adjusted for risk."),
12: ("Putting it together", "Mrs Kulkarni is 38, wants to fund her son's college in 12 years and cannot sleep when markets fall. Rohan must choose a scheme. He starts not with a fund but with a checklist: goal, horizon, risk, cost, past behaviour, taxes, and then, only then, the product."),
}
def drag_series(yrs):
    return [round(fv(10, .12 - .005, y) , 1) for y in yrs], [round(fv(10, .12 - .015, y), 1) for y in yrs]
def charts():
    lo, hi = drag_series(YR)
    return {
1: ("ch", "What ₹1 lakh buys over time at 6% inflation", "line", YR, [["Purchasing power of ₹1 lakh (₹ thousand)", [round(100 / 1.06 ** y, 1) for y in YR]]], "After 12 years the same ₹1 lakh buys half as much. Idle cash is not safe.", "Years from today", "Value in today's rupees (₹ thousand)"),
7: ("ch", "Cost matters: ₹10 lakh at 12% a year before costs", "line", YR, [["Expense ratio 0.5%", lo], ["Expense ratio 1.5%", hi]], f"A one-point gap in yearly cost leaves the investor about ₹{lo[-1]-hi[-1]:.0f} lakh poorer after 30 years. Costs compound too.", "Years invested", "Value (₹ lakh)"),
10: ("ch", "Same average return, very different end value", "line", [0, 1, 2], [["Fund A: +50%, then −50%", [100, 150, 75]], ["Fund B: flat", [100, 100, 100]]], "Fund A's two returns average 0%, yet ₹100 became ₹75. Losses hurt more than equal gains help.", "Year", "Value of ₹100"),
11: ("ch", "Return per unit of risk (illustrative)", "bar", ["Fund X", "Fund Y"], [["Return above risk-free (%)", [6, 5]], ["Std deviation (%)", [12, 8]], ["Sharpe ratio", [0.5, 0.63]]], "Fund X earned more, but Fund Y earned more **per unit of risk**: Sharpe = (return − risk-free) ÷ standard deviation.", "", ""),
}
def sip_chart():
    nav = [10, 8, 6, 8, 10, 12]; amt = 6000
    units = [amt / n for n in nav]; avg_cost = amt * len(nav) / sum(units); avg_nav = sum(nav) / len(nav)
    return ("ch", "A ₹6,000 SIP over 6 months as NAV moves", "bar", ["M1", "M2", "M3", "M4", "M5", "M6"], [["NAV (₹)", nav], ["Units bought", [round(u) for u in units]]],
            f"Cheap months buy more units. Average cost per unit = ₹{avg_cost:.2f}, below the simple average NAV of ₹{avg_nav:.2f}. This is rupee-cost averaging, not a guarantee of profit.", "", "")
def layer(u, n, new_n, w):
    u = dict(u); u["n"] = new_n; u["w"] = w
    ch = list(u["chapter"]); t = ST[n]; ch.insert(0, ("st", t[0], t[1]))
    C = charts()
    if n in C:
        # place chart before the final exam-trap box if present
        idx = len(ch) - 1 if ch and ch[-1][0] == "co" else len(ch); ch.insert(idx, C[n])
    if n == 9:
        idx = len(ch) - 1 if ch[-1][0] == "co" else len(ch); ch.insert(idx, sip_chart())
    u["chapter"] = ch; return u
EXTRA17 = [
("h", "More strategies the exam asks about"),
("tbl", [["Strategy", "How built", "View", "Max loss", "Max profit"], ["Bear put spread", "Buy higher-strike put, sell lower-strike put", "Moderately bearish", "Net premium", "Strike gap − net premium"], ["Short straddle", "Sell call and put, same strike", "Market stays calm", "Unlimited", "Total premium"], ["Long strangle", "Buy OTM call and OTM put", "Big move", "Total premium", "Unlimited"], ["Futures hedge", "Hold shares, sell index futures", "Protect value", "Basis and tracking gaps", "Gives up the rise"]], [0.19, 0.27, 0.19, 0.17, 0.18]),
("ex", "Why exact hedging is hard", "A ₹10 lakh share portfolio tracks the Nifty closely (beta 1). If Nifty is at 24,000 and the lot is 65 units, one lot is worth ₹15.6 lakh, which is **larger than the whole portfolio**. One short lot would over-hedge, so a small investor hedges with options or accepts the risk. Lot sizes make exact hedges possible only for larger portfolios."),
("h", "Why this matters for SIFs"),
("p", "A **Specialized Investment Fund** is a mutual fund product with a ₹10 lakh minimum per investor that can take **limited unhedged short positions** through derivatives (up to 25% in equity long-short strategies). Its managers use exactly the tools in this module: index futures to hedge, options for protection and short derivative positions for a bearish view. Understand these chapters and the SIF documents stop looking exotic. Note that the SIF framework is **not** a separate chapter in NISM's test objectives for this exam, so treat this as context, not syllabus."),
]
