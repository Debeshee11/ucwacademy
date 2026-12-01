# NISM XXI-A, units 1-6. Original explanations and stories written for UpperCrust Academy.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bond import price
R = lambda xs, f: [round(f(x), 2) for x in xs]
YR = [0, 5, 10, 15, 20]

U1 = dict(n=1, title="Investments", w=7,
overview="The foundation under every portfolio: asset classes, risk and return, the time value of money, inflation and the idea that diversification is the only free lunch.",
focus=["Compare asset classes on risk, return and liquidity.", "Use compounding, present value and real return.", "Name investment risks and how diversification helps.", "Link horizon and risk profile to the portfolio."],
chapter=[
("st", "Mr Mehra's ₹2 crore question", "Anita is a mutual fund distributor who wants to add PMS to her services. Her new client, **Mr Mehra**, sold a business and has ₹2 crore idle in a savings account. \"I just want the best return,\" he says. Anita smiles. \"Best return for **what risk**, over **how many years**, for **which goal**? Answer those, and the product picks itself.\""),
("h", "Asset classes"),
("tbl", [["Asset class", "Return comes from", "Risk", "Liquidity"], ["Equity", "Earnings growth, dividends", "High; prices swing", "High for listed shares"], ["Fixed income", "Coupon and price change", "Lower; credit and interest rate risk", "Varies"], ["Gold and commodities", "Price change", "Medium to high; no income", "Good for gold"], ["Real estate", "Rent and price change", "Medium; illiquid", "Low"], ["Cash and equivalents", "Interest", "Very low; inflation erodes it", "Highest"]], [0.2, 0.28, 0.3, 0.22]),
("p", "**Risk and return go together.** Higher expected return is the payment for accepting higher risk. If an offer promises high return with no risk, it is wrong or dishonest."),
("h", "Time value of money"),
("p", "A rupee today is worth more than a rupee tomorrow because it can be invested. **Future value = Present value × (1 + r)^n.** Working backwards, **present value = Future value ÷ (1 + r)^n**. Compounding means interest earns interest, so time is the most powerful ingredient."),
("ch", "₹2 crore left to grow at 6% versus 12% a year", "line", YR, [["12% a year", [round(2 * 1.12 ** y, 2) for y in YR]], ["6% a year", [round(2 * 1.06 ** y, 2) for y in YR]]], "After 20 years the 12% investor has about ₹19.3 crore; the 6% investor about ₹6.4 crore. Doubling the rate triples the outcome.", "Years", "Value (₹ crore)"),
("h", "Inflation and real return"),
("p", "**Real return = (1 + nominal) ÷ (1 + inflation) − 1**, roughly nominal minus inflation. A 7% return with 5% inflation is a real return of only about **1.9%**."),
("ex", "Real return", f"Mr Mehra's deposit pays 6.5% while inflation runs at 5%. Real return = 1.065 ÷ 1.05 − 1 = **{(1.065/1.05-1)*100:.2f}%**. His money barely grows in purchasing power, and after tax it may shrink."),
("h", "Types of investment risk"),
("ul", ["**Market risk**: the whole market falls.", "**Interest rate risk**: bond prices fall when rates rise.", "**Credit risk**: the issuer does not repay.", "**Liquidity risk**: cannot sell quickly at a fair price.", "**Concentration risk**: too much in one stock or sector.", "**Inflation risk** and **reinvestment risk**: returns do not keep up, or maturing money must be reinvested at lower rates."]),
("h", "Diversification"),
("p", "Holding many different investments lowers **specific (unsystematic) risk**, the risk tied to one company. It cannot remove **market (systematic) risk**, which hits everything."),
("ch", "Risk falls as you add stocks, then flattens (illustrative)", "line", [1, 2, 4, 8, 16, 32], [["Portfolio risk (% a year)", R([1, 2, 4, 8, 16, 32], lambda n: math.sqrt(18 ** 2 + 30 ** 2 / n))]], "Assume market risk 18% and company-specific risk 30%. One stock carries about 35% risk; thirty-two carry about 19%. The last stocks add little: the market risk floor remains.", "Number of stocks", "Risk (std deviation, %)"),
("h", "From profile to portfolio"),
("p", "A client's **risk capacity** (can afford to lose) and **risk tolerance** (can stomach losing) together set a **risk profile**. The **investment horizon** matters: money needed in two years should not be in small caps. A PMS typically suits those who can accept volatility for a long horizon."),
("co", "warn", "Exam trap", "Diversification reduces **unsystematic** risk only. **Real** return is what matters, not nominal."),
])

U2 = dict(n=2, title="Introduction to securities markets", w=5,
overview="How money flows: primary and secondary markets, exchanges, depositories, how a trade settles, and who regulates what.",
focus=["Describe primary and secondary markets.", "Explain trading and the T+1 settlement cycle.", "Know the roles of depositories and the clearing corporation.", "Match regulators to their fields."],
chapter=[
("st", "Where Mr Mehra's money will actually live", "Mr Mehra asks, \"If I give you ₹2 crore, where does it sit? In your account?\" Anita: \"Never mine. The shares sit in a **demat account in your name**, the cash in a bank account in your name. A portfolio manager gets permission to trade, not to own.\""),
("h", "Primary and secondary markets"),
("p", "In the **primary market** companies sell new securities to raise money (IPO, FPO, rights issue, private placement); the company receives the money. In the **secondary market** investors trade existing securities among themselves on an exchange; the company gets nothing."),
("fl", "Life of a share trade", ["Order placed through broker", "Exchange matches buyer and seller", "Clearing corporation nets and guarantees", "Next working day (T+1): shares and money move", "Demat and bank account updated"]),
("p", "Indian equity trades settle on **T+1**: the trade day plus one working day. **Depositories** (NSDL and CDSL) hold securities electronically through **depository participants**. The **clearing corporation** guarantees settlement, so a buyer or seller default does not break the chain."),
("h", "Exchanges, indices and instruments"),
("ul", ["**Exchanges**: NSE and BSE provide trading platforms with price-time priority.", "**Index**: a basket that shows market direction, such as the Nifty 50 or Sensex, weighted by free-float market capitalisation.", "**Instruments**: shares, bonds, mutual fund units, ETFs, derivatives, AIF units.", "**Corporate actions** (dividend, bonus, split, rights, buyback) change the share count or price but a bonus or split does not change total wealth."]),
("h", "Who regulates whom"),
("tbl", [["Regulator", "Field"], ["SEBI", "Securities market, mutual funds, portfolio managers, brokers, AIFs, advisers"], ["RBI", "Banks, money market, government securities market, forex"], ["IRDAI", "Insurance"], ["PFRDA", "Pension (NPS)"], ["MCA / ROC", "Company law"]], [0.25, 0.75]),
("co", "gold", "Why it matters for PMS", "Portfolio managers are regulated by **SEBI** under the **SEBI (Portfolio Managers) Regulations, 2020**. The client's assets stay in the client's own name; the manager has a **power of attorney**-style authority to trade."),
("co", "warn", "Exam trap", "The **clearing corporation**, not the exchange or broker, guarantees trade settlement. Settlement is **T+1** for equity."),
])

U3 = dict(n=3, title="Investing in stocks", w=10,
overview="How to look at a share: what you own, how companies are valued, the main investing styles and the equity-specific risks a PMS client must understand.",
focus=["Compute P/E, P/B, ROE and dividend yield.", "Compare growth, value and quality styles.", "Classify large, mid and small caps.", "Spot equity risks and governance red flags."],
chapter=[
("st", "The two pizzas", "Anita draws two pizza shops. Shop A earns ₹10 lakh and a buyer pays ₹2 crore. Shop B also earns ₹10 lakh but is priced at ₹1 crore. \"Which is cheaper?\" Mr Mehra: \"B.\" \"Unless A's profit will triple and B's will vanish. **Price only means something against what the business earns and where it is going.**\""),
("h", "What a share is"),
("p", "An equity share is a **part-ownership** in a company. Shareholders have a claim on profits (dividends and growth) after lenders are paid, with limited liability: you can lose what you invested but no more."),
("h", "Valuation ratios"),
("tbl", [["Ratio", "Formula", "Reads as"], ["Price-to-earnings (P/E)", "Price ÷ earnings per share", "Rupees paid for ₹1 of annual profit"], ["Price-to-book (P/B)", "Price ÷ book value per share", "Price against the net assets"], ["Return on equity (ROE)", "Net profit ÷ shareholders' equity", "Profit earned on owners' money"], ["Dividend yield", "Dividend per share ÷ price", "Cash income as % of price"], ["Earnings yield", "EPS ÷ price (inverse of P/E)", "Compare directly with bond yield"]], [0.26, 0.34, 0.4]),
("ex", "Reading a P/E", "A share trades at ₹500 with EPS ₹25. P/E = **20**. Earnings yield = 25 ÷ 500 = **5%**. If a government bond pays 7%, buying at 20 times earnings needs the profit to grow."),
("ch", "Two companies, same price, different growth (EPS in ₹)", "line", [0, 1, 2, 3, 4, 5], [["Fast grower (20% a year)", [round(10 * 1.2 ** i, 1) for i in range(6)]], ["Slow grower (5% a year)", [round(10 * 1.05 ** i, 1) for i in range(6)]]], "Start with ₹10 EPS each. After five years the fast grower earns ₹24.9 and the slow one ₹12.8. A higher P/E can be fair if growth is higher.", "Year", "EPS (₹)"),
("h", "Investing styles"),
("tbl", [["Style", "Looks for", "Main risk"], ["Growth", "Fast-growing earnings, willing to pay a high multiple", "Overpaying; growth disappoints"], ["Value", "Cheap versus earnings or assets", "Cheap for a reason (value trap)"], ["Quality", "High ROE, low debt, steady cash flow, honest management", "Quality is often already priced in"], ["Momentum", "Prices that have been rising", "Sharp reversals"]], [0.2, 0.45, 0.35]),
("h", "Size classes"),
("p", "SEBI's classification by market capitalisation, updated by AMFI twice a year: **large cap** = top 100 companies, **mid cap** = ranks 101 to 250, **small cap** = rank 251 onwards. Small caps can grow fastest and fall hardest and are less liquid."),
("h", "Equity risks and governance"),
("ul", ["**Market risk** and **sector concentration risk**: too much in banks or technology.", "**Liquidity risk** in small stocks: a large order moves the price.", "**Business risk**: the company's own earnings can disappoint.", "**Governance red flags**: related-party transactions, frequent auditor change, pledged promoter shares, opaque accounting."]),
("co", "warn", "Exam trap", "A **low P/E is not automatically cheap** and a **high P/E is not automatically expensive**. ROE falls if equity grows faster than profit."),
])

U4 = dict(n=4, title="Investing in fixed income securities", w=5,
overview="Bonds as the stabiliser of a portfolio: coupons, yield, duration, credit ratings and money-market instruments.",
focus=["Explain coupon, yield and the price-yield link.", "Use duration as a measure of rate risk.", "Read credit ratings.", "List money-market instruments."],
chapter=[
("st", "The 'safe' bond that fell", "Mr Mehra: \"I bought a bond fund last year and it fell 3% when everyone said bonds are safe.\" Anita: \"Safe from **default**, not from **rate changes**. When rates rise, old bonds with lower coupons lose price. The longer the bond, the bigger the fall.\""),
("h", "The parts of a bond"),
("p", "A bond is a loan. The issuer pays a **coupon** (interest) at intervals and repays the **face value** at **maturity**. **Yield to maturity (YTM)** is the annual return if the bond is held to maturity. **Current yield** = annual coupon ÷ price."),
("h", "Price and yield move in opposite directions"),
("ch", "A 7% bond: a 5-year and a 15-year, price at different yields", "line", [4, 5, 6, 7, 8, 9, 10], [["5-year bond", R([4, 5, 6, 7, 8, 9, 10], lambda y: price(7, y / 100, 5))], ["15-year bond", R([4, 5, 6, 7, 8, 9, 10], lambda y: price(7, y / 100, 15))]], "Yields rising from 7% to 9% cuts the 5-year bond by about 7.9% but the 15-year by about 16%. The longer bond is more sensitive. That sensitivity is **duration**.", "Yield (% a year)", "Price (₹ per ₹100 face)"),
("ul", ["**Duration** is roughly the percentage price change for a 1% change in yield; a duration of 5 means about −5% if yield rises 1%.", "Longer maturity, lower coupon means higher duration.", "A manager expecting **rates to fall** extends duration; expecting rates to rise shortens it."]),
("h", "Credit risk and ratings"),
("p", "**Credit ratings** from agencies such as CRISIL, ICRA, CARE and India Ratings show repayment ability: **AAA** is the highest, **BBB** the lowest 'investment grade', and below that is speculative. The **credit spread** is the extra yield over a government security for taking credit risk. A downgrade drops the price."),
("tbl", [["Instrument", "Issuer", "Tenor", "Note"], ["Treasury bill", "Government", "91, 182, 364 days", "Zero-coupon, sold at a discount"], ["Government security", "Centre / states", "Up to 40 years", "No credit risk"], ["Commercial paper", "Companies", "Up to 1 year", "Unsecured"], ["Certificate of deposit", "Banks", "Up to 1 year", "Bank deposits"], ["Corporate bond", "Companies", "1 to 30 years", "Rated; credit spread"]], [0.28, 0.2, 0.22, 0.3]),
("co", "warn", "Exam trap", "Government securities have **no credit risk but still have interest-rate risk**. A **higher yield** on a bond usually signals **higher risk**."),
])

U5 = dict(n=5, title="Derivatives", w=5,
overview="Futures and options in a few pages: what they are, how they are used for hedging and why leverage cuts both ways. A PMS manager uses them with care.",
focus=["Define derivatives, futures and options.", "Show how a hedge works.", "Explain leverage risk."],
chapter=[
("st", "Umbrella versus bet", "Mr Mehra says, \"I read that derivatives destroy people.\" Anita: \"A derivative is a tool. Used to **hedge**, like an umbrella, it protects. Used to **bet** with borrowed money, it can ruin you. The rules for a PMS exist to keep it an umbrella.\""),
("h", "The basics"),
("p", "A **derivative** is a contract whose value depends on an underlying such as a share, index, currency or bond. **Futures** are standardised contracts to buy or sell at a fixed price on a future date, settled daily. **Options** give the **buyer** the right, not the obligation, to buy (call) or sell (put) at a strike price by expiry, for a **premium**. The **seller** has the obligation."),
("ch", "A protective put on a share bought at ₹100 (put strike ₹95, premium ₹2)", "payoff", list(range(80, 125, 5)), [["Share + put", R(list(range(80, 125, 5)), lambda s: (s - 100) + max(95 - s, 0) - 2)], ["Share alone", R(list(range(80, 125, 5)), lambda s: s - 100)]], "The put caps the loss at ₹7 (₹5 gap + ₹2 premium) while the upside stays open.", "Price at expiry (₹)", "Profit or loss per share (₹)"),
("h", "Uses and risks"),
("ul", ["**Hedging**: sell index futures against a stock portfolio to cut market risk.", "**Speculation and arbitrage** are other uses but not the PMS client's goal.", "**Leverage risk**: a small margin controls a large position, so losses can exceed the deposit.", "**Counterparty and liquidity risk** are lower on exchange-traded contracts guaranteed by a clearing corporation."]),
("co", "warn", "Exam trap", "An option **buyer's loss is limited to the premium**; the **seller's loss can be unlimited** (for a call). Futures have **obligations on both sides**."),
])

U6 = dict(n=6, title="Collective investment vehicles", w=5,
overview="The three ways to pool money: mutual funds and ETFs, alternative investment funds, and PMS. How they differ in structure, minimum ticket, cost and transparency.",
focus=["Compare mutual funds, AIFs and PMS.", "Explain NAV and units.", "Separate expense ratio from PMS fee."],
chapter=[
("st", "Three doors, one wealthy client", "Mr Mehra: \"Why PMS, when I could buy a mutual fund?\" Anita draws three doors. **Mutual fund**: your money mixes in a pool and you hold units. **AIF**: also a pool, for larger tickets, for alternative strategies. **PMS**: *your* shares in *your* demat account, managed for you."),
("tbl", [["Feature", "Mutual fund", "PMS", "AIF"], ["Structure", "Pool; you hold units", "Individual portfolio in your name", "Pooled (trust or LLP)"], ["Minimum", "From ₹100 to ₹500", "₹50 lakh", "₹1 crore"], ["Regulation", "SEBI MF Regulations", "SEBI PM Regulations, 2020", "SEBI AIF Regulations"], ["Customisation", "None", "Some (within approach)", "Limited"], ["Reporting", "NAV daily", "Client-level reports", "Quarterly NAV"], ["Cost", "Expense ratio (TER)", "Management and performance fees", "Management and performance fees"], ["Transparency", "Portfolio disclosed monthly", "Full holdings known to client", "Reports to investors"]], [0.2, 0.26, 0.27, 0.27]),
("h", "NAV and units"),
("p", "A mutual fund or AIF issues **units** priced at **NAV = (assets − liabilities) ÷ units**. In a PMS there are no units; the client simply owns a portfolio, and the manager reports its value and return."),
("h", "Costs are different"),
("ul", ["Mutual funds charge a **total expense ratio** from the fund every day, built into NAV.", "PMS charges are **separate** and billed to the client: management fee, performance fee, brokerage and custody costs.", "ETFs trade on exchanges like shares and track an index with low cost."]),
("co", "warn", "Exam trap", "PMS is **not** a pooled product: in an ordinary PMS, **securities are in the client's own name**. The minimum PMS investment is **₹50 lakh** per client (subject to the accredited investor rules)."),
])
