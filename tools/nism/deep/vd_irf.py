# NISM V-D, Module 3 (chapters 18-22): interest rate derivatives. Original text for UpperCrust Academy.
import math
from bond import price, mac, mod, conv, pvbp
def N(x): return 0.5 * (1 + math.erf(x / math.sqrt(2)))
def inr(x):
    x = int(round(x)); s = str(abs(x)); h = s[-3:]; r = s[:-3]
    while r: h = r[-2:] + "," + h; r = r[:-2]
    return ("-" if x < 0 else "") + h
R = lambda xs, f: [round(f(x), 2) for x in xs]

# ---- numbers used in text and charts (computed once) ----
YS = [3, 4, 5, 6, 7, 8, 9, 10, 11]
P0 = price(7, .07, 10); MD = mod(7, .07, 10); CV = conv(7, .07, 10); MC = mac(7, .07, 10); PV = pvbp(7, .07, 10)
tp = lambda y: P0 * (1 - MD * (y / 100 - .07))
p5, p6, p8, p9 = price(7, .05, 10), price(7, .06, 10), price(7, .08, 10), price(7, .09, 10)
# hedge example
PORT_CR = 50; PORT_C, PORT_Y, PORT_N = 7.2, .0695, 8
pp = price(PORT_C, PORT_Y, PORT_N); pm = mod(PORT_C, PORT_Y, PORT_N)
FUT_C, FUT_Y, FUT_N = 6.48, .0648, 9
fp = price(FUT_C, FUT_Y, FUT_N); fm = mod(FUT_C, FUT_Y, FUT_N)
port_pvbp = PORT_CR * 1e7 * pm * 1e-4                      # rupees per bp for the portfolio
lot_pvbp = 2000 * fp * fm * 1e-4                           # rupees per bp for one lot (2000 units x price)
LOTS = round(port_pvbp / lot_pvbp)
def pnl(dbp):
    ps = PORT_CR * 1e7 / pp * 0 + PORT_CR * 1e7 * (price(PORT_C, PORT_Y + dbp / 1e4, PORT_N) / pp - 1)
    fs = -LOTS * 2000 * (price(FUT_C, FUT_Y + dbp / 1e4, FUT_N) - fp)        # short futures
    return ps, fs, ps + fs
DB = [-100, -75, -50, -25, 0, 25, 50, 75, 100]
cr = lambda v: round(v / 1e7, 2)
S50 = pnl(50); Sm50 = pnl(-50)
# futures pricing example
SPOT, RF, DAYS, CPN = 103.00, .065, 60, 7.0
carry = SPOT * RF * DAYS / 365; inc = CPN * DAYS / 365; FUTP = SPOT + carry - inc

U18 = dict(n=18, title="Introduction to Interest Rate, Interest Rate Instruments and Fixed Income Market", w=6,
overview="Bonds from the ground up: what an interest rate is, how a bond is priced from its cash flows, why price and yield move opposite ways, and how duration, PVBP and convexity measure that sensitivity. These tools carry the whole interest-rate module.",
focus=["Read yield curves and bond classifications.", "Compute accrued interest, current yield and the price-yield link.", "Explain Macaulay and modified duration, PVBP and convexity.", "Describe the Indian primary and secondary debt market."],
chapter=[
("st", "The bond that lost money", "Riya reads a headline: *RBI raises rates, bond prices fall.* She frowns. \"But a bond pays a fixed coupon. How can it lose?\" Mr Iyer takes a ₹100 note and a pen. \"You bought a bond paying 7%. Tomorrow the market pays 8% on new ones. Who will pay full price for your 7%? Nobody. Your bond must get **cheaper** until its return matches the market. That one idea is the whole chapter.\""),
("h", "What an interest rate is"),
("p", "An **interest rate** is the price of using money for a period, quoted as a percentage per year. It pays the lender for **delaying consumption**, for **inflation** eating the value of what comes back and for the **risk** of not being repaid. Higher expected inflation or higher credit risk means a higher rate."),
("ul", ["**Simple interest** is paid only on the original sum. **Compound interest** is also paid on earlier interest.", "**Payment and compounding frequency** matter: 8% paid half-yearly is better than 8% paid yearly, because the first half's interest starts earning at once.", "**Day-count basis** decides how many days count in a period. Government securities use **30/360** (every month 30 days, year 360). Treasury bills use **actual/365**.", "**Business-day adjustment**: if a payment date is a holiday, the contract states whether payment moves to the next or the previous working day."]),
("h", "Fixed income securities"),
("p", "A **fixed income security** promises a stream of payments set in advance. Its parts: **face value** (principal repaid at maturity), **coupon** (interest as a percentage of face value), **maturity date** and the **issuer**. Government of India securities (**G-secs**) pay coupons **half-yearly**."),
("tbl", [["Basis of classification", "Types"], ["Cash flow pattern", "Zero-coupon (sold at a discount, one payment at maturity); fixed-coupon; floating-rate (coupon resets to a benchmark); amortising (principal repaid in parts); inflation-linked"], ["Tenor", "Money market (up to 1 year, such as T-bills); short, medium and long-term bonds"], ["Issuer", "Central government (G-secs, T-bills), state governments (SDLs), PSUs, banks, corporates"]], [0.28, 0.72]),
("tbl", [["", "Equity (share)", "Debt (bond)"], ["Holder is", "Part-owner", "Lender"], ["Return", "Dividend and price gain; not fixed", "Fixed coupon plus principal"], ["Claim on wind-up", "Last, after all creditors", "Before shareholders"], ["Life", "Perpetual", "Fixed maturity"], ["Voting rights", "Yes", "No"]], [0.25, 0.375, 0.375]),
("p", "The **risk-free rate** is the return on an investment with no default risk. In India the yield on **government securities** is the benchmark, because the government can repay in its own currency. Every other rate is built as risk-free rate **plus a spread** for extra risk."),
("h", "The yield curve"),
("p", "The **term structure of interest rates**, or **yield curve**, plots yield against maturity for similar-quality bonds, usually government securities."),
("ch", "Three yield curve shapes (illustrative)", "line", [1, 2, 3, 5, 7, 10, 15, 20], [["Normal (upward)", [6.0, 6.1, 6.2, 6.4, 6.55, 6.7, 6.95, 7.05]], ["Flat", [6.6, 6.6, 6.6, 6.6, 6.6, 6.6, 6.6, 6.6]], ["Inverted", [7.2, 7.1, 7.0, 6.9, 6.8, 6.7, 6.6, 6.55]]], "Normal: investors want more for locking money longer. Inverted: short rates above long rates, often when markets expect rates to fall or growth to slow.", "Years to maturity", "Yield (% a year)"),
("ul", ["**Parallel shift**: all yields move by the same amount.", "**Steepening**: long yields rise more than short yields (the gap widens). **Flattening**: the gap narrows.", "A rising curve often signals growth and inflation expectations; an inverted one is often read as a warning of slower growth."]),
("h", "Accrued interest, clean and dirty price"),
("p", "A bond earns coupon every day but pays it twice a year. When a bond is sold between coupon dates, the buyer pays the seller the **accrued interest** for the days the seller held it. **Accrued interest = coupon × days since last coupon ÷ days in the year** (30/360 for G-secs). The quoted market price excludes it and is the **clean price**; what the buyer actually pays is the **dirty price (clean + accrued)**."),
("ex", "Accrued interest", "A 7% G-sec last paid its coupon on 15 January. You settle a purchase on 15 March. Days on 30/360 = 60. Accrued = 7 × 60 ÷ 360 = **₹1.1667 per ₹100**. If the clean price is ₹101.00, you pay a dirty price of **₹102.1667**."),
("h", "Spot rates, holding period return and yields"),
("ul", ["**Spot (zero) rate**: the yield on a zero-coupon investment to a given date. It is the 'pure' rate for one maturity.", "**Holding period return** = (price at sale − price paid + income received) ÷ price paid, for whatever period you held.", "**Coupon rate** = annual coupon ÷ face value. It is fixed at issue.", "**Current yield** = annual coupon ÷ current market price. It ignores gain or loss at maturity.", "**Yield to maturity (YTM)** is the single discount rate that makes the present value of all remaining cash flows equal to the bond's price. It assumes you hold to maturity and reinvest coupons at the same YTM."]),
("ex", "Three yields on one bond", f"A 7% coupon, 10-year bond (face ₹100) trades at ₹{p8:.2f}. Coupon rate = 7%. Current yield = 7 ÷ {p8:.2f} = **{7/p8*100:.2f}%**. YTM is **8.00%**, the rate that discounts all 20 half-yearly cash flows back to ₹{p8:.2f}."),
("h", "Price is the present value of the cash flows"),
("p", "A bond is a promise of fixed cash flows. Its **price = Σ cash flow ÷ (1 + y/2)^(number of half-years)**, with y as the annual yield. Raise y and every term shrinks, so **price falls when yield rises, and rises when yield falls**."),
("tbl", [["Yield (YTM)", "Price of 7% 10-year bond (₹)", "Relative to ₹100 face"], ["5%", f"{p5:.2f}", "Premium"], ["6%", f"{p6:.2f}", "Premium"], ["7%", f"{P0:.2f}", "Par (yield = coupon)"], ["8%", f"{p8:.2f}", "Discount"], ["9%", f"{p9:.2f}", "Discount"]], [0.2, 0.4, 0.4]),
("ch", "Price versus yield: a curve, not a line", "line", YS, [["Actual price of a 7%, 10-year bond", R(YS, lambda y: price(7, y / 100, 10))], ["Straight-line estimate from duration", R(YS, tp)]], "The straight line is a good guide for small yield moves. For big moves the true curve bends away: it falls less than the line when yields rise and rises more when yields fall. That bend is **convexity**.", "Yield (% a year)", "Price (₹)"),
("co", "gold", "Three rules to remember", "1) Yield up, price down. 2) Bond **at par** has yield = coupon; **discount** has yield > coupon; **premium** has yield < coupon. 3) A **longer** bond and a **lower-coupon** bond move more for the same yield change."),
("h", "Duration, PVBP and convexity"),
("p", "How much does the price move when yield moves? That is **interest rate risk**, and it is measured by four numbers."),
("tbl", [["Measure", "Meaning", "For the 7%, 10-year bond at 7%"], ["Macaulay duration", "Weighted average time (in years) to receive the cash flows, weights being present values", f"{MC:.2f} years"], ["Modified duration", "Macaulay duration ÷ (1 + y/2). Approximate % price change for a 1% (100 bp) change in yield", f"{MD:.2f}"], ["Rupee duration", "Modified duration × price. Rupee price change for a 1% change in yield", f"₹{MD*P0:.2f} per ₹100 face"], ["PVBP (PV01, DV01)", "Rupee change in price for **one basis point** (0.01%) change in yield = rupee duration × 0.0001", f"₹{PV:.4f} per ₹100 face"], ["Convexity", "How much the duration itself changes as yield changes. Positive convexity helps the holder", f"{CV:.1f}"]], [0.2, 0.5, 0.3]),
("ex", "Using modified duration", f"The bond above has modified duration {MD:.2f}. If yield rises by 1%, price falls by about {MD:.2f}%, roughly ₹{MD:.2f} on ₹100. Actual price at 8% is ₹{p8:.2f}, a fall of ₹{P0-p8:.2f}. At 6% it is ₹{p6:.2f}, a rise of ₹{p6-P0:.2f}. The rise is **bigger** than the fall: convexity at work."),
("ex", "PVBP of a position", f"PVBP is ₹{PV:.4f} per ₹100 face. A holding of ₹10 crore face value has PVBP = 10,00,00,000 ÷ 100 × {PV:.4f} = **₹{inr(1e8/100*PV)} per basis point**. A 25 bp rise in yield costs about ₹{inr(1e8/100*PV*25)}."),
("ul", ["Duration is **higher** for longer maturity and **lower** for higher coupon (cash comes back sooner) and higher yield.", "A **zero-coupon bond's** Macaulay duration equals its maturity.", "Duration is a **linear** guess; adding convexity fixes the curve: change in price ≈ −MD × Δy + ½ × convexity × (Δy)²."]),
("h", "The debt market in India"),
("p", "Debt markets let the government fund roads and schools, let companies fund factories and give savers a place for money. The G-sec yield curve is the reference for pricing everything else, so a healthy debt market is a **national development** tool."),
("tbl", [["Segment", "How it works"], ["Primary market for G-secs", "The government borrows through **RBI auctions**. Bidders include banks, primary dealers, insurers, mutual funds and, through non-competitive bids, small investors. Auctions are **price-based or yield-based**"], ["Treasury bills", "Zero-coupon money-market bills of 91, 182 and 364 days"], ["State development loans (SDLs)", "Bonds issued by state governments, also by auction"], ["Corporate bonds", "Issued publicly or by **private placement**, with a credit rating; SEBI regulates listed issues"], ["Secondary market", "Mostly **over-the-counter, screen-based trading** on the RBI's NDS-OM platform and on exchanges, with settlement through the clearing corporation. Retail investors can buy G-secs through **RBI Retail Direct**"]], [0.28, 0.72]),
("co", "warn", "Exam trap", "**Yield and price move in opposite directions.** A bond with a **higher** modified duration is **more** sensitive to rate changes. And **current yield** is not YTM: it ignores the gain or loss at maturity."),
])

U19 = dict(n=19, title="Interest Rate Derivatives", w=2,
overview="A short map of the derivative family applied to rates: what derivatives do, the four types, who trades them, the two kinds of underlying, and how OTC differs from exchange-traded.",
focus=["List the economic functions of derivatives.", "Recognise forwards, futures, options and swaps.", "Separate interest rate derivatives from bond derivatives.", "Compare OTC and exchange-traded contracts."],
chapter=[
("st", "A bank's headache", "Mrs D'Souza runs the treasury of a small co-operative bank holding ₹50 crore of bonds. Sleepless nights come from one worry: *what if rates jump next month?* Riya asks, \"Can she not just sell?\" Mr Iyer: \"Selling costs spreads and may book a loss. A **derivative** lets her protect the bonds without touching them.\""),
("h", "What a derivative is for"),
("p", "A **derivative** is a contract whose value depends on an underlying asset or rate. Its economic functions: **transfer risk** from those who do not want it to those who do, **discover prices** of the future, **add liquidity** and **lower the cost** of managing risk compared with trading the underlying."),
("h", "The four types"),
("tbl", [["Type", "What it is", "Where traded"], ["Forward", "Private agreement to buy or sell at a fixed price on a future date; customised", "OTC"], ["Futures", "Standardised forward on an exchange, with daily settlement of gains and losses", "Exchange"], ["Option", "Right (not obligation) to buy or sell at a fixed price; buyer pays a premium", "Exchange and OTC"], ["Swap", "Agreement to exchange two streams of payments, such as fixed for floating interest", "Mostly OTC"]], [0.18, 0.57, 0.25]),
("h", "Interest rate derivatives and bond derivatives"),
("p", "Two kinds of underlying exist. **Interest rate derivatives** have a **rate** as underlying (for example, a forward rate agreement on a benchmark rate or an overnight index swap). **Bond derivatives** have a **bond price** as underlying, such as futures and options on a government security. Because bond prices move opposite to yields, a bond derivative is a derivative on rates in disguise."),
("ul", ["**Forward rate agreement (FRA)**: OTC contract that fixes today the interest rate for a future period; only the interest difference is paid.", "**Interest rate swap (IRS)**: parties swap fixed for floating payments on a notional principal that is never exchanged. In India the floating leg commonly refers to an overnight benchmark rate.", "**Exchange-traded interest rate futures and options**: contracts on a government security, the focus of the next three chapters."]),
("h", "Who uses them"),
("tbl", [["Player", "Use"], ["Banks and primary dealers", "Hedge bond books, manage balance-sheet gaps, trade"], ["Insurance companies and pension funds", "Hedge long-dated liabilities against falling rates"], ["Mutual funds", "Hedge bond schemes, adjust duration quickly"], ["Corporates", "Fix the cost of future borrowing"], ["Traders and arbitrageurs", "Take views, capture mispricing"]], [0.4, 0.6]),
("p", "Growth drivers: **more volatile rates**, **globalisation**, better **technology** for pricing and risk and the lower **transaction cost** of derivatives than of trading the underlying."),
("h", "OTC versus exchange-traded"),
("tbl", [["Feature", "OTC (forwards, FRAs, swaps)", "Exchange-traded (futures, options)"], ["Terms", "Customised", "Standardised"], ["Counterparty risk", "Each party to the other", "Clearing corporation guarantees"], ["Liquidity", "Depends on dealer", "Visible order book"], ["Price transparency", "Private", "Public"], ["Margin", "Negotiated or none", "Initial plus daily mark-to-market"], ["Exit", "Negotiate or cancel with the counterparty", "Square off any time"]], [0.22, 0.39, 0.39]),
("co", "warn", "Exam trap", "A **swap exchanges payments**, not the principal. A **future** is a standardised forward and settles daily; a **forward** does not."),
])

U20 = dict(n=20, title="Exchange Traded Interest Rate Futures", w=10,
overview="The contract itself: what an interest rate future is, its specification, tick value, margin and daily settlement, how its price is built from spot plus cost of carry, and how it compares with a forward rate agreement.",
focus=["State the contract specifications and compute tick value.", "Work out profit and loss on long and short futures.", "Compute the futures price from cost of carry.", "Compare futures with FRAs."],
chapter=[
("st", "The ₹2 lakh handshake", "Mrs D'Souza decides to hedge. Mr Iyer pulls up the screen. \"This is an **interest rate future**. One lot is ₹2 lakh of a government bond. If bond prices fall, the person who sold the future earns, and that cancels the loss on the bonds. Price down, short wins. Price up, long wins.\" Riya writes it on her hand: *future price moves with bond price, against yield*."),
("h", "What is an interest rate future?"),
("p", "An **interest rate future (IRF)** is a standardised contract to buy or sell a government security at a fixed price on a future date. The exchange-traded IRF in India is **cash-settled**: no bond changes hands, only rupees. A **long** position profits when the bond price rises (yield falls). A **short** position profits when the bond price falls (yield rises)."),
("h", "Contract specification (NSE)"),
("tbl", [["Item", "Specification"], ["Underlying", "A specified Government of India security. The symbol shows coupon, type and maturity year: **648GS2035** is the 6.48% GS maturing 2035"], ["Lot size", "₹2 lakh face value of the security = **2,000 units**. Orders are placed in lots"], ["Contract value", "Quoted price × 2,000"], ["Quotation", "Same as the price of the government security (per ₹100 face value)"], ["Tick size", "**₹0.0025**"], ["Trading hours", "Monday to Friday, 9:00 a.m. to 5:00 p.m."], ["Trading cycle", "Three serial monthly contracts, followed by three quarterly contracts of the March, June, September, December cycle"], ["Expiry", "Last Thursday of the contract month (check the circular for the exact date)"], ["Settlement", "Cash-settled in rupees. Daily settlement by mark-to-market; final settlement uses the price of the underlying bond on expiry day, with a benchmark price if trade is thin"], ["Order size limit", "Orders above the quantity freeze limit (1,250 lots per order in the 2025-26 listing circulars) are rejected"]], [0.22, 0.78]),
("co", "gold", "Contracts change", "The exchange lists new underlying securities and retires old ones through circulars (for example 648GS2035 in October 2025 and 636GS2031 and 694GS2036 in May 2026). Learn the **structure**; check the live circular for the current list."),
("h", "Tick value: the smallest move"),
("ex", "Tick value", "Tick size ₹0.0025 × 2,000 units = **₹5 per lot per tick**. A price move from 102.0000 to 102.0500 is 20 ticks, worth 20 × ₹5 = **₹100 per lot**."),
("h", "Profit and loss on a futures position"),
("ex", "Long future", "You buy 10 lots at ₹102.00. Final price 103.00. Gain per unit ₹1.00 × 2,000 units × 10 lots = **₹20,000**. If it ends at ₹101.00 you lose ₹20,000."),
("ch", "One lot of IRF bought or sold at ₹102", "payoff", [100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], [["Long (bought at 102)", R([100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], lambda s: (s - 102) * 2000)], ["Short (sold at 102)", R([100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], lambda s: (102 - s) * 2000)]], "Each ₹1 move in the price is ₹2,000 per lot. The two lines are mirror images: one side's gain is the other's loss.", "Futures price at expiry (₹)", "Profit or loss per lot (₹)"),
("h", "Margins and daily settlement"),
("fl", "How a futures position lives", ["Pay initial margin to the clearing corporation", "Each day the position is marked to the settlement price", "Gain is credited, loss is debited that evening", "If margin falls too low, top up (margin call)", "Close out or hold to expiry"]),
("p", "**Initial margin** is a good-faith deposit set by the exchange from the volatility of the contract. **Mark-to-market (MTM)** settles gains and losses every day in cash, so losses never pile up unpaid. The **clearing corporation** becomes the counterparty to both sides, which removes counterparty risk."),
("h", "Futures price: spot plus cost of carry"),
("p", "Holding the bond until the futures expiry means paying a **financing cost** but collecting **coupon income**. The futures price makes the two routes equal: buy the future, or buy the bond and carry it."),
("p", "**Futures price ≈ Spot price + financing cost − coupon income**, where financing cost = spot × financing rate × days ÷ 365 and coupon income = annual coupon × days ÷ 365 (a simplified clean-price form; the full version uses dirty prices)."),
("ex", "Pricing a future", f"Spot ₹{SPOT:.2f}, financing rate {RF*100:.1f}%, coupon ₹{CPN:.0f}, {DAYS} days to expiry. Financing = {SPOT} × 0.065 × 60 ÷ 365 = **₹{carry:.4f}**. Coupon income = 7 × 60 ÷ 365 = **₹{inc:.4f}**. Futures price = {SPOT} + {carry:.4f} − {inc:.4f} = **₹{FUTP:.2f}**. Here coupon income exceeds financing cost ('positive carry'), so the future trades **below** spot."),
("ul", ["If financing rate is **higher** than the bond's current yield, the future trades **above** spot (negative carry). If **lower**, below spot.", "Futures price and spot **converge** as expiry nears; on expiry day they are the same.", "The gap between spot and futures is the **basis**."]),
("h", "Why India wanted exchange-traded IRF"),
("ul", ["To give banks, insurers and funds a **transparent, guaranteed** way to hedge rate risk.", "To improve **price discovery** and liquidity in the bond market.", "To replace costly OTC hedges with a **low-cost** exchange product.", "Early attempts (2003 and 2009) saw little trading; the 2014 contract on an actual bond with cash settlement worked far better."]),
("h", "Futures versus forward rate agreements"),
("tbl", [["", "Interest rate future", "FRA"], ["Market", "Exchange", "OTC"], ["Terms", "Standard", "Tailored to the user's date and amount"], ["Counterparty risk", "Removed by clearing corporation", "Present"], ["Settlement", "Daily MTM", "Once, at start of the period"], ["Underlying", "A bond price", "An interest rate"], ["Limitation", "Fixed lot, dates; basis risk; daily cash needs", "Illiquid; credit risk; hard to exit"]], [0.22, 0.39, 0.39]),
("co", "warn", "Exam trap", "A **buyer** of an IRF is bullish on **bond prices**, which means he expects **yields to fall**. Do not confuse the price direction with the yield direction. And IRF in India is **cash-settled**, not delivery-based."),
])

U21 = dict(n=21, title="Exchange Traded Interest Rate Options", w=6,
overview="Options on the same government security: rights versus obligations, moneyness, what drives the premium, the Greeks, pricing models and implied volatility, payoff diagrams, and exchange-traded versus OTC options.",
focus=["Contrast option and futures rights and obligations.", "Classify options as ITM, ATM or OTM.", "Explain the price drivers and Greeks.", "Draw call and put payoffs on a bond."],
chapter=[
("st", "Insurance for bonds", "Mrs D'Souza asks, \"The future locks my price, but if rates fall I lose the gain.\" Mr Iyer smiles. \"Then buy a **put option** instead. You pay a premium once, like insurance. If bond prices crash, the put pays. If they rise, you keep the gain and lose only the premium.\" Riya: \"A future is a promise. An option is a choice.\""),
("h", "Option basics"),
("p", "An **option** gives the buyer the **right, not the obligation**, to buy (call) or sell (put) the underlying at the **strike price** on or before expiry. The buyer pays the **premium** to the seller (**writer**), who must perform if the buyer exercises. On NSE the underlying is a government security and one lot is ₹2 lakh face value, the same 2,000 units as the future; premium is quoted in rupees with a tick of ₹0.0025."),
("tbl", [["", "Buyer (long)", "Seller / writer (short)"], ["Futures", "Obligation to buy", "Obligation to sell"], ["Call option", "Right to buy; pays premium", "Obligation to sell if exercised; receives premium"], ["Put option", "Right to sell; pays premium", "Obligation to buy if exercised; receives premium"], ["Loss", "Limited to premium", "Potentially large"], ["Gain", "Large", "Limited to premium"]], [0.2, 0.4, 0.4]),
("ul", ["**European option**: exercisable only at expiry. **American option**: exercisable any time up to expiry. The exchange-traded interest rate option in India is European style; check the contract specification.", "**Settlement** is in cash, like the future."]),
("h", "Moneyness"),
("tbl", [["", "Call", "Put"], ["In-the-money (ITM)", "Spot above strike", "Spot below strike"], ["At-the-money (ATM)", "Spot equals strike", "Spot equals strike"], ["Out-of-the-money (OTM)", "Spot below strike", "Spot above strike"]], [0.34, 0.33, 0.33]),
("h", "What sets the premium"),
("p", "**Premium = intrinsic value + time value.** Intrinsic value is what exercise would pay right now; time value is what remains for the chance of further movement."),
("tbl", [["Factor", "Call price", "Put price"], ["Underlying price rises", "Up", "Down"], ["Strike price higher", "Down", "Up"], ["More time to expiry", "Up", "Up"], ["Higher volatility", "Up", "Up"], ["Higher risk-free rate", "Up", "Down"], ["Coupon paid during the life", "Down", "Up"]], [0.4, 0.3, 0.3]),
("h", "The Greeks"),
("tbl", [["Greek", "Measures"], ["Delta", "Change in option price for a ₹1 change in the underlying price. 0 to 1 for a call, 0 to −1 for a put"], ["Gamma", "How fast delta changes"], ["Theta", "Time decay: loss of value each day. Hurts buyers, helps sellers"], ["Vega", "Change in price for a 1% change in volatility"], ["Rho", "Change in price for a 1% change in interest rates"]], [0.2, 0.8]),
("ch", "Delta of a call on a bond: strike 102, three months to expiry", "line", [99, 100, 101, 102, 103, 104, 105], [["Call delta", R([99, 100, 101, 102, 103, 104, 105], lambda s: N((math.log(s / 102) + .5 * .05 * .05 * .25) / (.05 * math.sqrt(.25))))]], "Delta rises from near 0 (deep out-of-the-money) toward 1 (deep in-the-money) and is about 0.5 at the money. Puts mirror it from 0 to −1.", "Bond price (₹)", "Delta"),
("h", "Pricing models and implied volatility"),
("p", "Common models: the **Black (Black-76) model**, an adaptation of Black-Scholes for options on futures and bonds, the **binomial tree** and **short-rate models** such as Vasicek. All need the same inputs: underlying price, strike, time, rate and **volatility**. Volatility is the only input that cannot be seen. **Implied volatility** is the volatility that, put into the model, reproduces the market premium, so it reads the market's expectation of future movement."),
("h", "Payoff diagrams"),
("ch", "Long call and long put on a bond (strike 102)", "payoff", [100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], [["Long call, premium 0.60", R([100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], lambda s: max(s - 102, 0) - .6)], ["Long put, premium 0.55", R([100, 100.5, 101, 101.5, 102, 102.5, 103, 103.5, 104], lambda s: max(102 - s, 0) - .55)]], "Call: break-even 102.60, loss limited to 0.60 (₹1,200 per lot). Put: break-even 101.45, loss limited to 0.55 (₹1,100 per lot).", "Bond price at expiry (₹)", "Profit or loss per unit (₹)"),
("ex", "Option P&L", "You buy 5 lots of the 102 call at ₹0.60. The bond ends at ₹103.40. Payoff = (103.40 − 102) × 2,000 × 5 = ₹14,000. Cost = 0.60 × 2,000 × 5 = ₹6,000. Profit = **₹8,000**."),
("p", "A call on a bond **gains when bond prices rise**, which is when **yields fall**. A put gains when bond prices fall, when **yields rise**. So bond holders worried about rate rises buy **puts**."),
("h", "Exchange-traded versus OTC options"),
("tbl", [["", "Exchange-traded", "OTC (caps, floors, swaptions)"], ["Strikes and expiries", "Fixed menu", "Any"], ["Liquidity", "Order book, can exit", "Dealer dependent"], ["Counterparty risk", "Clearing corporation", "Present"], ["Fit to exposure", "Approximate", "Exact"]], [0.28, 0.36, 0.36]),
("co", "warn", "Exam trap", "A **put on a bond** is a bet that **yields will rise**. **Higher volatility** raises the price of both calls and puts. **Theta** works against the buyer."),
])

U22 = dict(n=22, title="Strategies Using Exchange Traded Interest Rate Futures and Options", w=6,
overview="Putting the contracts to work: hedging a bond portfolio with the PVBP hedge ratio, speculating on rate views, arbitrage, spreads, option strategies, and the limits of hedging.",
focus=["Compute a PVBP-based hedge ratio.", "Choose a hedge for borrowers and investors.", "Describe speculation, arbitrage and spread trades.", "State the limitations of hedging with IRD."],
chapter=[
("st", "The ₹50 crore hedge", f"Mrs D'Souza holds ₹{PORT_CR} crore of bonds. She fears a rate rise. Mr Iyer: \"First, **measure** the exposure. Your bonds lose about ₹{port_pvbp/1e5:.2f} lakh for every basis point. One lot of the future gains about ₹{lot_pvbp:.0f} per basis point if rates rise and you are short. So how many lots cancel the exposure?\" Riya grins. \"{inr(port_pvbp)} ÷ {lot_pvbp:.0f}. About {inr(LOTS)} lots.\""),
("h", "Three kinds of players"),
("tbl", [["Player", "Aim", "Example"], ["Hedger", "Reduce an existing risk", "Bond fund sells futures to protect value"], ["Speculator", "Profit from a view; takes risk", "Buys futures expecting yields to fall"], ["Arbitrageur", "Locks risk-free gain from mispricing", "Cash-and-carry trade between bond and future"]], [0.2, 0.4, 0.4]),
("h", "Hedging a bond portfolio with futures"),
("p", "Whoever **holds bonds** fears rising yields, so **sells futures**. Whoever **will buy bonds later** (or will borrow later) fears falling yields or rising borrowing costs; an investor who must buy later **buys futures** to lock in today's price."),
("p", "The **hedge ratio** sets how many lots offset the exposure: **Number of lots = PVBP of portfolio ÷ PVBP of one futures lot**."),
("ex", "Hedging ₹50 crore of bonds", f"Portfolio price ₹{pp:.2f}, modified duration {pm:.2f}. Portfolio PVBP = ₹{PORT_CR} crore × {pm:.2f} × 0.0001 = **₹{inr(port_pvbp)} a basis point**. Futures price ₹{fp:.2f}, modified duration {fm:.2f}, so one lot (2,000 units) has PVBP = 2,000 × {fp:.2f} × {fm:.2f} × 0.0001 = **₹{inr(lot_pvbp)}**. Lots to **sell** = {inr(port_pvbp)} ÷ {inr(lot_pvbp)} ≈ **{inr(LOTS)}**."),
("ch", "Unhedged versus hedged, if yields move (₹ crore)", "line", DB, [["Bonds only (unhedged)", [cr(pnl(d)[0]) for d in DB]], [f"Short {inr(LOTS)} futures lots", [cr(pnl(d)[1]) for d in DB]], ["Hedged total", [cr(pnl(d)[2]) for d in DB]]], f"A 50 bp rise costs the bonds ₹{-cr(S50[0]):.2f} crore, but the futures earn ₹{cr(S50[1]):.2f} crore. The hedged line stays close to zero. Small leftovers are basis and convexity differences.", "Change in yield (basis points)", "Profit or loss (₹ crore)"),
("co", "warn", "The price of the hedge", "The hedge also removes the **gain** if yields fall. Hedging trades uncertainty for certainty; it does not add return."),
("h", "Hedging with options"),
("ul", ["**Protective put**: hold bonds and **buy a put** on the government security. Loss is capped near the strike; upside stays open; you pay the premium.", "**Covered call**: hold bonds and **sell a call**. Premium income cushions small falls but caps gains.", "**Long straddle** (call and put at the same strike): profits from a big move either way, useful before a policy announcement. Loss is limited to both premiums.", "**Bull call spread** or **bear put spread**: a cheaper view with limited gain and limited loss."]),
("ch", "Protective put on a bond held at 102 (put strike 100, premium 0.45)", "payoff", [98, 99, 100, 101, 102, 103, 104, 105, 106], [["Bond + put", R([98, 99, 100, 101, 102, 103, 104, 105, 106], lambda s: (s - 102) + max(100 - s, 0) - .45)], ["Bond alone", R([98, 99, 100, 101, 102, 103, 104, 105, 106], lambda s: s - 102)]], "Worst case 2.45 per unit (the 2 gap to strike plus the 0.45 premium). The gain on the upside is the bond's gain less 0.45.", "Bond price at expiry (₹)", "Profit or loss per unit (₹)"),
("h", "Speculation"),
("p", "A trader who believes the RBI will cut rates expects yields to fall and bond prices to rise, so she **buys** futures or **calls**. If she expects higher yields she **sells** futures or **buys puts**. Because only margin is paid, **leverage** magnifies both profit and loss."),
("ex", "Leverage", "Lot value at ₹102 = ₹2,04,000. Suppose margin is ₹10,000 (illustrative). A price rise of ₹0.50 gains ₹1,000 = **10% on the margin**, but a fall of ₹0.50 loses 10% too, and a bigger fall can exceed the margin."),
("h", "Arbitrage"),
("ul", ["**Cash-and-carry**: if the future is **dearer** than spot plus carry, buy the bond (borrow to do it) and sell the future. Lock the difference at expiry.", "**Reverse cash-and-carry**: if the future is **cheaper** than fair value, sell the bond (where short selling is permitted) and buy the future.", "Such trades keep futures and spot prices close and bring the basis back to fair value."]),
("h", "Spread trading"),
("ul", ["**Calendar spread**: buy one expiry, sell another expiry of the same bond. Profits from a change in the **gap**, not the direction.", "**Inter-contract (yield curve) spread**: buy a short-maturity contract and sell a long-maturity one, or the reverse, to trade a **steepening or flattening** of the curve. Spread trades need less margin since the two legs offset each other."]),
("h", "Limits of hedging with interest rate derivatives"),
("ul", ["**Basis risk**: futures and the portfolio do not move one for one.", "**Duration mismatch** and the **non-parallel** shift of the yield curve leave residual risk.", "**Credit spread risk**: corporate bonds can fall because of credit even when G-sec yields do not move.", "**Lots are fixed**, so the hedge cannot be exact.", "**Margin and MTM** need cash at short notice while the bond loss is only on paper.", "The hedge ratio **changes** as yields move and must be reset."]),
("co", "warn", "Exam trap", "To hedge a **bond holding** you **sell** futures (or buy puts). To lock in a **future purchase** you **buy** futures. And hedge ratio uses **PVBP**, not just the face values."),
])

# ---- facts: (term, definition, example, wrong idea) ----
F = {
18: [("Yield to maturity", "YTM is the single discount rate that makes the present value of a bond's cash flows equal its price.", "A 7% bond priced below par has a YTM above 7%.", "YTM is the same as the coupon rate."),
     ("Price and yield", "A bond's price and its yield move in opposite directions.", "When market yields rise, existing bond prices fall.", "A rise in yields lifts bond prices."),
     ("Modified duration", "Modified duration is Macaulay duration divided by (1 + y/2); it approximates the percentage price change for a 1% yield change.", "Modified duration of 7 means about a 7% price fall if yield rises 1%.", "Duration is measured in rupees only."),
     ("PVBP", "Price value of a basis point is the rupee change in price for a one basis point change in yield.", "A portfolio PVBP of ₹3 lakh loses about ₹3 lakh when yield rises by 1 bp.", "PVBP measures the change for a 1% move in yield."),
     ("Convexity", "Convexity measures how duration changes with yield; positive convexity means price gains from falling yields exceed losses from equal rises.", "A bond gains more when yield falls 1% than it loses when yield rises 1%.", "Convexity makes price change a straight line in yield."),
     ("Yield curve", "The yield curve plots yields of similar bonds against their maturities.", "An inverted curve has short-term yields above long-term yields.", "A normal yield curve slopes downward."),
     ("Clean and dirty price", "The dirty price is the clean price plus accrued interest.", "The buyer pays clean price plus accrued coupon.", "The quoted market price already includes accrued interest.")],
19: [("Derivative", "A derivative is a contract whose value is derived from an underlying asset or rate.", "A futures contract on a government security.", "A derivative is a separate asset with its own independent value."),
     ("Swap", "A swap is an agreement to exchange streams of payments on a notional amount.", "Paying fixed and receiving floating interest.", "The principal is exchanged at the start of an interest rate swap."),
     ("Forward rate agreement", "An FRA is an OTC contract that fixes an interest rate for a future period; only the interest difference is settled.", "A company fixes its borrowing rate for six months starting in three months.", "An FRA is traded on an exchange with daily margin."),
     ("OTC versus exchange", "OTC contracts are customised and carry counterparty risk; exchange contracts are standardised and guaranteed by the clearing corporation.", "A forward is OTC, a future is exchange-traded.", "Exchange-traded contracts can be tailored to any date.")],
20: [("Lot size of IRF", "One interest rate futures lot is ₹2 lakh face value of the government security, or 2,000 units.", "Contract value = quoted price × 2,000.", "One lot is ₹1 lakh face value."),
     ("Tick size", "The tick size of IRF is ₹0.0025, worth ₹5 per lot.", "A 20-tick move changes a lot's value by ₹100.", "The tick size is ₹0.01."),
     ("Cash settlement", "Interest rate futures in India are settled in cash; no bond is delivered.", "Gains and losses are paid in rupees at expiry.", "The seller delivers the bond to the buyer."),
     ("Cost of carry", "Futures price ≈ spot + financing cost − coupon income over the period.", "Coupon income above financing cost pushes futures below spot.", "Futures price always equals spot price."),
     ("Long IRF", "A long position in IRF gains when the bond price rises and the yield falls.", "A buyer expects the RBI to cut rates.", "A long IRF position gains when yields rise."),
     ("Mark-to-market", "Mark-to-market settles futures gains and losses in cash every day.", "A loss is debited to the trader's margin account that evening.", "Losses are settled only at expiry.")],
21: [("Call and put on a bond", "A call gains when bond prices rise; a put gains when bond prices fall (yields rise).", "A bond holder buys a put to protect against a rate rise.", "A call on a bond gains when yields rise."),
     ("Moneyness", "A call is in-the-money when spot exceeds strike; a put is in-the-money when spot is below strike.", "Spot 103, strike 102: the call is ITM.", "A put is ITM when spot is above strike."),
     ("Delta", "Delta is the change in option price for a ₹1 change in the underlying.", "A delta of 0.5 means ₹0.50 change for ₹1 move.", "Delta is the time decay of the option."),
     ("Theta", "Theta measures the loss in option value as time passes.", "An option loses value each day, all else equal.", "Time decay helps the option buyer."),
     ("Implied volatility", "Implied volatility is the volatility that makes a model price equal to the market premium.", "A higher premium implies higher volatility.", "Implied volatility is the historical movement of the bond."),
     ("European option", "A European option can be exercised only at expiry.", "The exchange-traded interest rate option in India is European style.", "A European option can be exercised any time.")],
22: [("Hedge ratio", "The number of futures lots to hedge equals the portfolio PVBP divided by the PVBP of one lot.", "A portfolio PVBP of about ₹3.0 lakh ÷ a lot PVBP of about ₹135 gives roughly 2,230 lots.", "The hedge ratio depends only on face values."),
     ("Hedging a bond holding", "A holder of bonds fears a yield rise and so sells futures or buys puts.", "A fund sells IRF to protect its bond portfolio.", "A bond holder buys futures to hedge."),
     ("Basis risk", "Basis risk is the risk that the hedge and the hedged asset do not move together.", "A corporate bond portfolio hedged with G-sec futures.", "A hedge removes all risk."),
     ("Arbitrage", "Arbitrage locks a risk-free profit from a price gap between spot and futures.", "Buy the bond and sell an overpriced future.", "Arbitrage requires a view on the direction of yields."),
     ("Calendar spread", "A calendar spread is long one expiry and short another expiry of the same contract.", "Buy the June contract, sell the September contract.", "A calendar spread profits only from direction."),
     ("Protective put", "A protective put limits the loss on held bonds to the strike gap plus the premium.", "Own the bond at 102, buy a 100 put for 0.45: worst loss 2.45.", "A protective put removes the upside.")],
}
