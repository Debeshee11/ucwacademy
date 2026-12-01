# NISM I (Currency Derivatives), units 1-10. Original text for UpperCrust Academy.
# Illustrative rates only; USD-INR levels below are teaching numbers, not live quotes.
import math
R = lambda xs, f: [round(f(x), 2) for x in xs]
S0, RINR, RUSD, T = 85.00, .065, .045, .25
FWD = S0 * (1 + RINR * T) / (1 + RUSD * T); PREM = FWD - S0
LOT = 1000
PX = [84.0, 84.5, 85.0, 85.5, 86.0, 86.5, 87.0]
TICK = 0.0025

U1 = dict(n=1, title="Introduction to currency markets", w=10,
overview="How currencies are quoted and traded: pairs, bid-ask and pips, direct and indirect quotes, cross rates, spot and forward markets, what moves exchange rates and how RBI manages the rupee.",
focus=["Read a currency quote.", "Compute cross rates.", "Explain spot and forward settlement.", "List factors that move exchange rates."],
chapter=[
("st", "Riya's coffee machine", "Riya's firm imports a coffee machine for $10,000, payable in three months. Today ₹85 buys $1. She asks her boss, \"What if the dollar costs ₹88 when we pay?\" He smiles: \"Then the same machine costs us ₹30,000 more, for doing nothing. Welcome to **currency risk**.\""),
("h", "What the foreign exchange market is"),
("p", "The **foreign exchange (forex) market** is where one currency is exchanged for another. It is the largest financial market in the world, open round the clock across time zones. Participants: **banks and dealers**, **central banks**, **exporters and importers**, **investors**, **speculators**."),
("h", "Currency pairs and quotes"),
("p", "A currency pair shows the **base currency** first and the **quote currency** second. **USD/INR = 85.00** means one US dollar costs 85 rupees. **Major pairs** involve the dollar and large currencies (EUR/USD, GBP/USD, USD/JPY). Quotes are given as **bid** (price at which the dealer buys the base) and **ask** (price at which the dealer sells); the **spread** is the difference. The smallest quote step is a **pip**."),
("ex", "Bid and ask", "USD/INR is quoted **84.98 / 85.02**. You can **sell** a dollar for ₹84.98 and **buy** one for ₹85.02. The spread is ₹0.04. Buying and selling at once costs the spread."),
("tbl", [["Quote type", "Meaning", "Example"], ["Direct", "Units of home currency per one unit of foreign currency", "₹85 per $1 (from India)"], ["Indirect", "Units of foreign currency per one unit of home currency", "$0.01176 per ₹1"]], [0.2, 0.5, 0.3]),
("h", "Cross rates"),
("p", "A **cross rate** is an exchange rate derived from two others, without using the third currency. **EUR/INR = EUR/USD × USD/INR**."),
("ex", "Cross rate", "EUR/USD = 1.08 and USD/INR = 85.00. **EUR/INR = 1.08 × 85.00 = ₹91.80**."),
("h", "Spot and forward"),
("ul", ["**Spot**: delivery in two working days (T+2) at today's rate.", "**Forward**: delivery on a later fixed date at a rate agreed today. The difference between forward and spot is the **forward premium** (if forward is higher) or **discount**.", "**Appreciation** means a currency buys more of another; **depreciation** means it buys less."]),
("h", "What moves exchange rates"),
("ul", ["**Interest rate differences**: higher rates attract capital and support the currency.", "**Inflation**: higher inflation weakens a currency over time.", "**Trade balance** and **capital flows** (FPI and FDI).", "**Economic growth**, **political stability**, **crude oil prices** (for India), **global dollar strength**.", "**Central bank action**: RBI buys or sells dollars from its reserves to curb sharp swings; it does not fix the rate, since India follows a **managed float**."]),
("co", "warn", "Exam trap", "In USD/INR the **base** is the dollar and the **quote** is the rupee. A **rise** in USD/INR means the **rupee depreciated**. A cross rate is the **product** of the two rates when the common currency cancels."),
])

U2 = dict(n=2, title="Foreign exchange derivatives", w=5,
overview="Forwards, futures, options and swaps on currencies, why each exists and how interest rate parity ties forward prices to interest rates.",
focus=["Define currency forwards, futures, options and swaps.", "Compute a forward rate from interest rate parity.", "Differentiate OTC and exchange-traded contracts."],
chapter=[
("st", "Fixing the price today", "Riya's boss: \"We cannot control the rate. But we can **fix** it today for a payment in three months. That is a derivative: a contract whose value depends on an exchange rate.\""),
("tbl", [["Contract", "What it is", "Market"], ["Forward", "Customised agreement to exchange currencies at a fixed rate on a future date", "OTC with banks"], ["Futures", "Standardised forward traded on an exchange; marked to market daily", "Exchange"], ["Options", "Right but not obligation to buy or sell currency at a fixed rate", "Exchange and OTC"], ["Swap", "Exchange of currency amounts now and reversal later (and sometimes interest)", "OTC"]], [0.16, 0.56, 0.28]),
("h", "Interest rate parity"),
("p", "A forward rate is not a forecast. It follows from **interest rates in the two countries**. Holding rupees earns the rupee rate; holding dollars earns the dollar rate. For no arbitrage: **Forward = Spot × (1 + rINR × t) ÷ (1 + rUSD × t)**. The currency with the **higher interest rate trades at a forward discount**."),
("ex", "Forward rate", f"Spot ₹{S0:.2f}, INR rate {RINR*100:.1f}%, USD rate {RUSD*100:.1f}%, 3 months (0.25 year). Forward = 85.00 × (1 + 0.065 × 0.25) ÷ (1 + 0.045 × 0.25) = **₹{FWD:.2f}**. Premium = ₹{PREM:.2f}, about {PREM/S0*400:.1f}% a year. The dollar is at a **premium** against the rupee because rupee interest rates are higher."),
("ch", "Forward USD/INR rises with time (rate gap 2%)", "line", [0, 1, 2, 3, 4, 5, 6], [["Forward rate (₹)", [round(S0 * (1 + RINR * m / 12) / (1 + RUSD * m / 12), 2) for m in range(7)]]], "Starting at ₹85.00 the forward rate climbs about ₹0.14 a month. The higher-interest currency (rupee) is forward at a discount to the dollar.", "Months to settlement", "USD/INR forward (₹)"),
("h", "OTC versus exchange-traded"),
("tbl", [["", "OTC forward", "Exchange-traded future"], ["Size and date", "Any", "Standard lot and expiry"], ["Counterparty risk", "Yes", "Clearing corporation guarantees"], ["Margin", "Usually none", "Initial plus daily mark-to-market"], ["Price visibility", "Private quote", "Public order book"], ["Exit", "Negotiate or cancel", "Square off any time"]], [0.24, 0.38, 0.38]),
("co", "warn", "Exam trap", "A forward premium is **not a prediction**: it follows from the **interest-rate gap**. The currency with the **higher** interest rate trades at a forward **discount**."),
])

U3 = dict(n=3, title="Exchange traded currency futures", w=20,
overview="The NSE currency futures contract in detail: specifications, tick value, margin, mark-to-market, pricing, hedging examples and payoffs.",
focus=["State the contract specifications and compute tick value.", "Work out profit and loss on long and short positions.", "Price a currency future.", "Hedge with futures."],
chapter=[
("st", "Riya's first hedge", f"Riya must pay $10,000 in three months. Spot is ₹{S0:.0f}. Her boss **buys 10 lots of USD-INR futures** (each lot $1,000). If the dollar rises, the loss on the payment is offset by the gain on the future. \"Like an umbrella,\" says Riya. \"Exactly,\" he says."),
("h", "Contract specification (NSE)"),
("tbl", [["Item", "USD-INR futures"], ["Underlying", "US dollar quoted in rupees"], ["Lot size", "**US$ 1,000**"], ["Tick size", f"₹{TICK} (0.25 paise)"], ["Tick value", f"₹{TICK} × 1,000 = **₹{TICK*LOT:.2f}** per lot"], ["Contract trading cycle", "12 monthly contracts"], ["Trading hours", "Monday to Friday, 9:00 a.m. to 5:00 p.m."], ["Last trading day", "Two working days before the last business day of the expiry month, at 12:30 p.m.; weekly contracts also exist"], ["Settlement", "**Cash-settled in rupees**; daily settlement T+1, final settlement T+2; final settlement price is the RBI reference rate on the expiry day"], ["Other pairs", "EUR-INR, GBP-INR (lot 1,000 units) and JPY-INR (lot 1,00,000 yen)"]], [0.26, 0.74]),
("co", "gold", "Check the circular", "Exchanges change lot sizes, contract cycles and limits through circulars. Learn the structure; check the latest NSE circular for the live numbers."),
("h", "Profit and loss"),
("ex", "A long position", f"You buy 5 lots of USD-INR at ₹85.00. It settles at ₹85.50. Profit = (85.50 − 85.00) × 1,000 × 5 = **₹2,500**. At ₹84.60 you lose (85.00 − 84.60) × 5,000 = **₹2,000**."),
("ch", "One lot of USD-INR futures bought or sold at ₹85.50", "payoff", PX, [["Long (bought at 85.50)", R(PX, lambda s: (s - 85.5) * LOT)], ["Short (sold at 85.50)", R(PX, lambda s: (85.5 - s) * LOT)]], "Each ₹1 change is ₹1,000 per lot. A rise in USD-INR (rupee weaker) gains the long and loses the short.", "USD/INR at expiry (₹)", "Profit or loss per lot (₹)"),
("h", "Margin and mark-to-market"),
("fl", "Daily life of a futures position", ["Pay initial margin (SPAN plus exposure)", "Position marked to the daily settlement price", "Gain credited or loss debited", "Top up if margin falls short", "Close or hold to expiry"]),
("p", "**Initial margin** is the deposit to cover possible loss in a day or two. **Mark-to-market (MTM)** moves losses from the losing side to the winning side every day, so no dues accumulate. The clearing corporation guarantees performance."),
("h", "Pricing"),
("p", "**Futures price = Spot × (1 + rINR × t) ÷ (1 + rUSD × t)** (the interest rate parity price). A future trading above this value invites arbitrage: **sell the future, buy the currency, hold**; below it, the reverse."),
("h", "Hedging with futures"),
("tbl", [["Who", "Exposure", "Hedge"], ["Importer", "Will pay dollars later; fears dollar rises", "**Buy** USD futures"], ["Exporter", "Will receive dollars later; fears dollar falls", "**Sell** USD futures"], ["Borrower in dollars", "Must repay dollars", "Buy USD futures"], ["Investor with foreign assets", "Dollar assets lose value if the dollar falls", "Sell USD futures"]], [0.25, 0.45, 0.3]),
("ex", "Number of contracts", "An exporter will receive $250,000 in two months. Each lot is $1,000. Lots = 250,000 ÷ 1,000 = **250 lots to sell**. The hedge fixes the rupee value but also removes the gain if the dollar rises."),
("co", "warn", "Exam trap", "Importers **buy** USD futures; exporters **sell**. The tick value is **₹2.50**. Currency futures are **cash-settled in rupees**, no dollar delivery."),
])

U4 = dict(n=4, title="Exchange traded currency options", w=20,
overview="Currency options: calls and puts, rights and obligations, moneyness, premium, the Greeks in brief, payoffs, and how options differ from futures.",
focus=["Define call, put, strike and premium.", "Classify moneyness.", "Draw payoffs for buyers and sellers.", "Explain premium determinants and Greeks."],
chapter=[
("st", "The cheaper umbrella with a choice", f"Riya's boss: \"A future locks us in. If the dollar **falls**, we lose the chance of a cheaper payment. An **option** lets us walk away.\" He buys a **call on USD-INR at ₹86 for a premium of ₹0.40**. Now the worst case is fixed: the premium."),
("h", "The basics"),
("p", "A **call** gives the right to **buy** USD at the **strike**; a **put** gives the right to **sell**. The buyer pays a **premium** (quoted in rupees per dollar, lot $1,000). The seller (writer) must perform if exercised. NSE's USD-INR options are **European** (exercised at expiry only) and **cash-settled**."),
("tbl", [["Position", "Right / obligation", "Max loss", "Max profit"], ["Long call", "Right to buy", "Premium", "Unlimited"], ["Short call", "Obligation to sell", "Unlimited", "Premium"], ["Long put", "Right to sell", "Premium", "Strike − premium"], ["Short put", "Obligation to buy", "Strike − premium", "Premium"]], [0.22, 0.3, 0.24, 0.24]),
("tbl", [["", "Call", "Put"], ["In-the-money (ITM)", "Spot above strike", "Spot below strike"], ["At-the-money (ATM)", "Spot equals strike", "Spot equals strike"], ["Out-of-the-money (OTM)", "Spot below strike", "Spot above strike"]], [0.34, 0.33, 0.33]),
("ch", "Long call and long put on USD-INR at 85.50 strike (premium ₹0.40)", "payoff", PX, [["Long call", R(PX, lambda s: (max(s - 85.5, 0) - .4) * LOT)], ["Long put", R(PX, lambda s: (max(85.5 - s, 0) - .4) * LOT)]], "Per lot of $1,000. The call breaks even at 85.90; the put at 85.10. The most the buyer loses is the premium: ₹400.", "USD/INR at expiry (₹)", "Profit or loss per lot (₹)"),
("ex", "Option profit", "You buy 10 lots of the 85.50 call at ₹0.40. Expiry rate ₹86.30. Payoff = 0.80 × 1,000 × 10 = ₹8,000. Cost = 0.40 × 1,000 × 10 = ₹4,000. **Net profit ₹4,000**. If expiry is ₹85.20, the call expires worthless and you lose ₹4,000."),
("h", "Premium and Greeks"),
("p", "**Premium = intrinsic value + time value.** It rises with volatility, with time to expiry and (for a call) with the spot rate; it falls as expiry nears (**time decay**)."),
("tbl", [["Greek", "Measures"], ["Delta", "Change in premium for a ₹1 change in the exchange rate"], ["Gamma", "Change in delta"], ["Theta", "Time decay"], ["Vega", "Sensitivity to volatility"], ["Rho", "Sensitivity to interest rates"]], [0.25, 0.75]),
("h", "Futures versus options"),
("tbl", [["", "Futures", "Options"], ["Buyer's obligation", "Yes", "No, only a right"], ["Upfront cost", "Margin", "Premium (buyer)"], ["Loss", "Unlimited both sides", "Buyer limited"], ["Hedge outcome", "Locks rate", "Sets worst case, keeps upside"]], [0.3, 0.35, 0.35]),
("co", "warn", "Exam trap", "A **call buyer** profits when USD-INR **rises** above strike plus premium. An **importer** worried about a stronger dollar **buys a call** or a future. **Seller's loss can be unlimited** for a short call."),
])

U5 = dict(n=5, title="Strategies using exchange traded currency derivatives", w=10,
overview="How hedgers, speculators and arbitrageurs use currency futures and options: importer and exporter hedges, spreads, straddles and arbitrage.",
focus=["Pick the right hedge for each exposure.", "Describe speculative trades.", "Explain calendar spreads and arbitrage.", "Draw a straddle payoff."],
chapter=[
("st", "Three people, one currency", "A trader, an exporter and an arbitrageur sit at one table. The **exporter** wants to avoid risk, the **trader** wants a bet and the **arbitrageur** wants nothing but a price gap. Same contracts, three purposes."),
("h", "Hedging"),
("ul", ["**Importer**: buy futures, or buy a call, to cap the future cost.", "**Exporter**: sell futures, or buy a put, to protect future receipts.", "**Option hedges** cost a premium but keep the favourable move.", "A hedge removes the risk of loss **and** the chance of unexpected gain (for futures)."]),
("h", "Speculation"),
("p", "A trader who expects the rupee to weaken **buys** USD-INR futures or calls; one who expects it to strengthen **sells** futures or buys puts. With **leverage**, small moves create large gains or losses."),
("ex", "Leverage", "Margin of about ₹3,000 for one lot worth ₹85,000 (illustrative). A move of ₹0.30 in USD-INR changes the lot by ₹300, or 10% of the margin. A bigger move can wipe out the margin."),
("h", "Spreads"),
("ul", ["**Calendar spread**: buy one expiry and sell another of the same pair; profits from a change in the **gap**.", "**Inter-currency spread**: long one pair and short another.", "Spreads need less margin because the legs offset."]),
("h", "Option strategies"),
("ch", "Long straddle: buy 85.50 call and 85.50 put (total premium ₹0.80)", "payoff", PX, [["Long straddle", R(PX, lambda s: (max(s - 85.5, 0) + max(85.5 - s, 0) - .8) * LOT)]], "Profits if the rate moves far in either direction (below 84.70 or above 86.30); loses up to ₹800 per lot if it stays near 85.50. Useful before big announcements such as RBI policy.", "USD/INR at expiry (₹)", "Profit or loss per lot (₹)"),
("h", "Arbitrage"),
("p", "If futures trade away from the interest-rate-parity price, an arbitrageur sells the expensive leg and buys the cheap one, locking a gain. Such trades keep the future close to fair value."),
("co", "warn", "Exam trap", "A **straddle** buyer wants **volatility**, not direction. **Spreads** profit from the **gap**, not the level. **Hedging** reduces risk but is not a profit strategy."),
])

U6 = dict(n=6, title="Trading mechanism in exchange traded currency derivatives", w=10,
overview="How orders are placed and matched, order types, trading hours, who can trade and how membership works.",
focus=["Describe the order-matching system.", "Know order types and validity.", "Know trading hours and cycles.", "Understand member categories."],
chapter=[
("st", "The order that jumped the queue", "Riya places a limit buy at 85.10 and a colleague places another at 85.12. The colleague's order fills first. Why? Because the exchange matches by **price, then time**."),
("ul", ["Trading is on an **anonymous, screen-based order-driven system**: orders go to a central order book and match by **price-time priority**.", "**Order types**: market, limit, stop-loss; validity: day, immediate-or-cancel (IOC).", "**Trading hours**: 9:00 a.m. to 5:00 p.m., Monday to Friday.", "**Contract cycle**: 12 monthly contracts for the main pairs; options on USD-INR.", "**Lot size and tick** are fixed by the exchange; **price bands** limit extreme moves."]),
("tbl", [["Member type", "Can do"], ["Trading member", "Trades for itself and clients; clears through a clearing member"], ["Clearing member", "Clears and settles trades for itself and others"], ["Professional clearing member", "Clears only for others"], ["Self-clearing member", "Trades and clears its own business"]], [0.35, 0.65]),
("p", "Clients must complete **KYC**, sign the **risk disclosure and client–broker agreement** and receive a **unique client code (UCC)**. The member sends a **contract note** after trades."),
("co", "warn", "Exam trap", "Matching is by **price then time**. The **clearing member** settles; the **trading member** only trades if it is not also a clearing member."),
])

U7 = dict(n=7, title="Clearing, settlement and risk management in exchange traded currency derivatives", w=10,
overview="What happens after a trade: the clearing corporation as counterparty, margins (SPAN, exposure, MTM), daily and final settlement and position limits.",
focus=["Explain novation and guarantee.", "List margin types.", "Describe daily and final settlement.", "Know position limits and surveillance."],
chapter=[
("st", "Who pays if the other side vanishes?", "Riya asks, \"What if I win, and the other party cannot pay?\" The answer: **you never face them**. The clearing corporation steps between every buyer and seller. That promise is what makes exchange-traded derivatives trustworthy."),
("ul", ["**Novation**: the clearing corporation becomes the buyer to every seller and the seller to every buyer and **guarantees settlement**.", "**Initial margin** based on **SPAN** (a portfolio risk model) covers the worst likely one-day loss; **exposure margin** is extra cover; **MTM margin** collects daily losses.", "**Daily settlement**: profits and losses on open positions are settled in cash every day at the daily settlement price.", "**Final settlement** at expiry at the **RBI reference rate**, in rupees, on T+2 (daily MTM settles on T+1).", "**Position limits** cap how much one client or member can hold.", "**Settlement guarantee fund** and **margin collection** back the guarantee; **surveillance** looks for manipulation."]),
("ex", "A day's MTM", "You hold 10 lots long at 85.20; the settlement price is 85.35. Gain = 0.15 × 1,000 × 10 = **₹1,500**, credited that evening. Next day it settles at 85.05; you lose ₹3,000, debited from your margin."),
("co", "warn", "Exam trap", "**MTM** is paid **daily**, not at expiry. **Final settlement price** uses the **RBI reference rate**. Margin is a **deposit**, not a cost."),
])

U8 = dict(n=8, title="Regulatory framework for exchange traded currency derivatives", w=5,
overview="Which laws and regulators govern currency derivatives: RBI and SEBI roles, FEMA, who may trade and limits on participants.",
focus=["Match RBI and SEBI to their roles.", "Know the governing law and eligibility.", "Understand why a hedge limit applies."],
chapter=[
("st", "Two regulators, one market", "Riya wonders why a bank and the exchange both mention rules. The answer: the **RBI** regulates foreign exchange and **SEBI** regulates the exchanges and brokers. Both frameworks apply to currency derivatives."),
("ul", ["**RBI** regulates foreign exchange under **FEMA, 1999** and sets who may hedge and the limits.", "**SEBI** regulates the exchange-traded contracts, trading members and clearing, under the **Securities Contracts (Regulation) Act, 1956** and the **SEBI Act**.", "**Residents** (individuals, companies) can trade currency derivatives, within position limits. **Non-resident investors** have separate limits for hedging INR exposure.", "Exchange-traded contracts must be on **permitted pairs** and **cash-settled in rupees**.", "Trading members must be **registered, meet net-worth norms** and maintain **segregated client accounts**."]),
("co", "warn", "Exam trap", "**FEMA** governs foreign exchange; the **SCRA** governs securities and derivatives contracts. Both regulators matter."),
])

U9 = dict(n=9, title="Accounting and taxation of exchange traded currency derivatives", w=5,
overview="How gains and losses are recorded and taxed: mark-to-market accounting, non-speculative business income, turnover, audit and loss set-off.",
focus=["Explain MTM accounting.", "Classify the income for tax.", "Compute turnover.", "Apply loss set-off and carry-forward."],
chapter=[
("st", "The tax surprise", "A trader earns ₹1.2 lakh on currency futures and expects to pay nothing. His accountant says, \"This is **business income**, taxed at your slab rate, and you may need a **tax audit**.\""),
("ul", ["**Accounting**: initial margin is shown as an asset (deposit); daily **MTM** profit or loss is booked in the profit and loss account; open positions at year-end are marked to market.", "**Tax**: income from currency derivatives is **non-speculative business income**, taxed at the **slab rate** under the new or old regime, reported in **ITR-3**. STT does not apply to currency derivatives.", "**Turnover** for audit = **absolute sum of profits and losses** (not contract value) on each trade, plus other items as per the tax rules; a **tax audit** is required above the specified limits or if profit falls short of the presumptive level.", "**Losses** are business losses: they may be set off against other income (except salary) and **carried forward 8 years**, if the return is filed on time.", "Expenses such as brokerage and internet are deductible."]),
("ex", "Turnover", "A trader has trades with profits of ₹40,000, ₹25,000 and losses of ₹30,000 and ₹15,000. Turnover = 40,000 + 25,000 + 30,000 + 15,000 = **₹1,10,000**, not the net ₹20,000 profit."),
("co", "warn", "Exam trap", "Turnover is the **sum of absolute profits and losses**. The income is **non-speculative business income**. No **STT** on currency derivatives."),
])

U10 = dict(n=10, title="Codes of conduct and investor protection measures", w=5,
overview="Honest, fair dealing: the code of conduct for members, risk disclosure, grievance redressal and investor protection funds.",
focus=["List the main conduct duties.", "Know the risk disclosure and grievance routes.", "Describe investor protection measures."],
chapter=[
("st", "The Monday complaint", "A client complains that his order was executed at the wrong price. The member follows the written grievance policy: acknowledge, investigate, reply. Riya watches and learns that process protects both client and firm."),
("ul", ["**Code of conduct**: act with honesty, integrity and diligence; give priority to client orders; avoid conflicts of interest; no front-running; no guarantee of returns; maintain records.", "**Risk disclosure document** and **client agreement** must be given before trading.", "**Contract notes**, margin statements and periodic reports must be sent on time.", "**Grievances**: member's investor-grievance cell → exchange arbitration/complaint → **SEBI SCORES** and online dispute resolution.", "**Investor Protection Fund** and **settlement guarantee** safeguard clients.", "Members must keep client money **segregated** from their own."]),
("co", "warn", "Exam trap", "A member **cannot guarantee returns** and must **segregate** client funds. Complaints can be escalated to the exchange and **SEBI**."),
])
