# NISM XXI-A, units 7-12. Original explanations and stories written for UpperCrust Academy.
import math
R = lambda xs, f: [round(f(x), 2) for x in xs]
def irr(cfs, lo=-.9, hi=1.0):
    f = lambda r: sum(c / (1 + r) ** t for t, c in cfs)
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0: lo = m
        else: hi = m
    return m
# performance-fee example (Unit 8): 20% over high-water mark, no hurdle
NAV = [100, 120, 110, 130, 150]
def fee_run(navs, rate=.2, hurdle=0.0):
    hwm = navs[0]; fees = []
    for v in navs[1:]:
        gain = max(v - max(hwm, 0), 0)
        thr = hwm * hurdle if hurdle else 0
        fee = rate * max(v - hwm - thr, 0) if v > hwm else 0
        fees.append(round(fee, 2)); hwm = max(hwm, v)
    return fees
FEES = fee_run(NAV)
HW = []; h = NAV[0]
for v in NAV: h = max(h, v); HW.append(h)
# TWRR / MWRR example (Unit 10)
TW = (1.2 * 0.9) ** .5 - 1
MW = irr([(0, -100), (1, -100), (2, 198)])
# tax example (Unit 11)
def tax_ltcg(g): return max(g - 125000, 0) * .125
G = [1, 5, 10, 25, 50]
# drawdown path (Unit 10)
PATH = [100, 112, 125, 118, 96, 104, 131, 128]
DD = []; pk = 0
for v in PATH: pk = max(pk, v); DD.append(round((v / pk - 1) * 100, 1))

U7 = dict(n=7, title="Role of portfolio managers", w=10,
overview="What a portfolio manager is, the three kinds of PMS, who can invest, what a distributor does and what the investor is promised by regulation.",
focus=["Define PMS and its three types.", "State the ₹50 lakh minimum and accredited-investor exemptions.", "Explain how a distributor fits in.", "Describe direct onboarding and the investor charter."],
chapter=[
("st", "A tailor, not a shop", "Mr Mehra: \"What exactly do you sell me?\" Anita: \"A mutual fund is a ready-made suit. A **PMS is tailored**: a professional builds a portfolio only of shares, bonds or other securities, in **your** name, using a stated investment approach. I am the person who introduces you to the tailor and keeps you informed.\""),
("h", "What a portfolio manager does"),
("p", "A **portfolio manager (PM)** manages money for clients under a contract, through a portfolio of securities and other permitted assets. The PM must be **registered with SEBI** and works under the **SEBI (Portfolio Managers) Regulations, 2020**. Each client's securities are held in the client's own account, in the client's name, with a custodian or the PM's dealing arrangements. They are **never mixed** with the PM's own money."),
("tbl", [["Type", "Who decides", "Who executes", "Typical use"], ["Discretionary", "Portfolio manager, at its own discretion", "Portfolio manager", "Hands-off wealthy clients"], ["Non-discretionary", "Client approves each trade", "Portfolio manager, after approval", "Clients who want control"], ["Advisory", "Client takes decisions", "Client; the PM only advises", "Do-it-yourself clients with research help"]], [0.2, 0.3, 0.26, 0.24]),
("p", "Discretionary PMS is the most common and carries the highest responsibility for the PM. Non-discretionary and advisory services work only with the client's approval or own execution."),
("h", "Who can invest and how much"),
("ul", ["**Minimum investment**: ₹50 lakh per client, which may be in cash, in securities or both. An investor may use several PMS providers, subject to the minimum with each.", "**Accredited investors** (individuals/HUFs/family trusts with annual income of at least ₹2 crore, or net worth of at least ₹7.5 crore with ₹3.75 crore in financial assets, or income ₹1 crore plus net worth ₹5 crore with ₹2.5 crore financial assets; trusts and companies need net worth of ₹50 crore; certified by an accreditation agency) may be exempt from the minimum for PMS and can negotiate terms. **Large value accredited investors** get greater flexibility.", "The investor has a **right to quit**: withdraw part or all, subject to exit load if applicable."]),
("h", "Investment approach"),
("p", "A **portfolio manager's investment approach** is a defined style (for example large-cap quality, small-cap growth, multi-asset). The approach is described in the **disclosure document**, and the manager may run several approaches. The client chooses an approach, not a stock."),
("h", "What a distributor does"),
("ul", ["Introduces PMS to suitable clients and explains the disclosure document, fees and risks.", "Assists with the paperwork and **KYC** for onboarding.", "Is paid by the PM from the PM's own fee, **not** as an extra charge to the client, and the regulation bars **upfront commission**: the distributor's pay is **trail based** on assets under management.", "Is bound by a **code of conduct** and must hold a valid **NISM Series XXI-A** certificate."]),
("co", "gold", "Direct onboarding", "Every portfolio manager must offer clients the choice of **direct onboarding**, without a distributor, and the cost saving (no distribution fee) must pass to the client. The distributor must disclose this choice to the client."),
("h", "Investor charter and protection"),
("p", "SEBI's **Investor Charter for Portfolio Managers** sets out services investors can expect (timely reports, grievance redressal, transparent charges). Clients can complain to the PM, then on **SCORES** and through the **online dispute resolution** system. Whatever the route, assured or guaranteed returns are **not permitted**."),
("co", "warn", "Exam trap", "PMS is **not a pooled vehicle**; the client **owns the securities**. An advisory PMS lets the **client** take the decision. Distributors may **not** take upfront commission."),
])

U8 = dict(n=8, title="Operational aspects of portfolio managers", w=13,
overview="How the PMS actually runs: the agreement and disclosure document, the three fee models (fixed, return-based, hybrid), hurdle rates and high-water marks, exit loads, custody, reporting, withdrawals and conflicts of interest.",
focus=["Read a PMS agreement and disclosure document.", "Compute fixed, performance and hybrid fees.", "Apply hurdle rate and high-water mark.", "Explain custody, reporting and termination."],
chapter=[
("st", "The fine print", "Mr Mehra picks a manager. Anita hands him two documents: the **disclosure document** and the **portfolio management agreement**. \"The first tells you what they say they will do. The second is what they are legally bound to do. Read both before you sign anything.\""),
("h", "The documents"),
("ul", ["**Disclosure document**: a standard format that must contain the PM's background, investment approach, risk factors, fees, past performance, conflicts and client services. It is filed with SEBI and must be given to the client before the agreement is signed.", "**Portfolio management agreement**: the contract between PM and client. It covers authority, fees, term, reporting, termination and settlement of disputes. The client may **terminate at any time** on notice.", "**Client onboarding** needs **KYC**, a bank account, a demat account in the client's name and a risk profile."]),
("h", "Three fee models"),
("tbl", [["Model", "How it works", "Pro", "Con"], ["Fixed fee", "A set percentage of assets a year, regardless of return", "Simple; predictable", "Manager is paid even when the portfolio falls"], ["Return-based (performance) fee", "A share of returns above a hurdle, computed on a high-water mark", "Aligns manager and client", "Complex; can encourage risk-taking"], ["Hybrid", "Smaller fixed fee plus a performance fee", "Balance", "Needs careful reading"]], [0.2, 0.34, 0.2, 0.26]),
("p", "Fees may be charged to the client as **management fee**, **performance fee** and **brokerage, custody and other expenses**. The PM **cannot** guarantee or assure any return."),
("h", "Hurdle rate and high-water mark"),
("p", "A **hurdle rate** is the minimum return the PM must earn before any performance fee is charged. A **high-water mark (HWM)** is the highest value the portfolio has reached on which a performance fee was paid. Fees are charged only on gains **above the HWM**, so a client does not pay twice for recovering the same loss."),
("ex", "High-water mark in action", f"Portfolio value at year-end (starting ₹100): {', '.join(str(v) for v in NAV[1:])}. Performance fee 20% of new profits above the high-water mark, no hurdle. Year 1: HWM 100, value 120, fee 20% × 20 = **₹{FEES[0]:.0f}**, new HWM 120. Year 2: value 110 is below HWM 120, **fee ₹{FEES[1]:.0f}**. Year 3: value 130, only the part above 120 counts, fee 20% × 10 = **₹{FEES[2]:.0f}**, new HWM 130. Year 4: value 150, fee 20% × 20 = **₹{FEES[3]:.0f}**."),
("ch", "Portfolio value against its high-water mark", "line", [0, 1, 2, 3, 4], [["Portfolio value (₹)", NAV], ["High-water mark (₹)", HW]], "A fee is due only where the portfolio value goes above its previous peak. In year 2 the value is below the mark, so nothing is charged.", "Year", "Value (₹, start 100)"),
("ex", "Hurdle rate", "A manager earns 14% for the year. Hurdle 10%, performance fee 20% of returns **above** the hurdle (a 'hard' hurdle). Fee = 20% × (14% − 10%) = **0.8% of assets**. If the return is only 9%, the fee is **nil**. With a 'soft' hurdle the fee is 20% of the **whole** return once the hurdle is cleared (20% × 14% = 2.8%)."),
("h", "Other charges and rules"),
("ul", ["**Exit load**: a fee for withdrawing early. Under the 2020 regulations it is capped in the early years after investment (3%, 2% and 1% of the amount withdrawn in the first, second and third years respectively, and nil afterwards). Check the current regulation.", "**Brokerage and expenses** must be actual, disclosed and fair; the manager cannot charge a fee on the same service twice.", "**Contribution of securities**: the client may fund the PMS with securities instead of cash; they are valued at market price on the date they come in.", "**Withdrawals and termination**: the client may withdraw partially or fully; on termination the PM returns the client's securities and cash after settling dues."]),
("h", "Custody, reporting and audit"),
("ul", ["A **custodian**, independent of the PM, must hold the client's securities for discretionary services.", "Clients receive **periodic reports** (at least quarterly) with holdings, transactions, fees and performance, and an annual statement for tax.", "The PM is **audited** each year and files regular reports with SEBI."]),
("h", "Conflicts of interest"),
("p", "A **conflict of interest** exists when the PM's interest differs from the client's: trading with its own account, favouring one client over another or investing in its group company's securities. The PM must **disclose** conflicts, put clients' interests first and, where it deals with an associate, do so at a market price."),
("co", "warn", "Exam trap", "A **high-water mark prevents fees on recovered losses**. A **hurdle** protects the client by requiring a minimum return **before** performance fee starts. PMs may not promise or guarantee returns."),
])

U9 = dict(n=9, title="Portfolio management process", w=15,
overview="How a manager builds and runs a portfolio: objective, policy, constraints, asset allocation, top-down and bottom-up selection, active and passive styles, rebalancing, position sizing, risk limits and review.",
focus=["Describe the portfolio management process step by step.", "Compare strategic and tactical allocation.", "Contrast top-down with bottom-up and active with passive.", "Explain rebalancing, concentration and turnover."],
chapter=[
("st", "The recipe, not the dish", "Mr Mehra asks the manager, \"Which shares will you buy?\" The manager: \"First tell me what you need the money for, when and how much loss you can bear. **Stock picking is the last step**, not the first.\" Anita nods. She has seen clients who skipped the first steps and regretted it."),
("fl", "The portfolio management process", ["Know the client: objective, return need, risk", "Write the investment policy", "Choose asset allocation", "Select securities", "Implement and trade", "Monitor, rebalance, report"]),
("h", "Objective, policy and constraints"),
("ul", ["**Objective**: return needed and risk acceptable (for example grow ₹2 crore to ₹5 crore over 10 years, with a tolerance for a 20% fall).", "**Investment policy statement**: the written rulebook for universe, limits, benchmark and review frequency.", "**Constraints**: **time horizon**, **liquidity needs**, **tax**, **legal and regulatory** limits and the client's **unique** preferences (for example no tobacco stocks)."]),
("h", "Asset allocation"),
("p", "**Strategic asset allocation** sets long-term target weights (for example 70% equity, 25% debt, 5% gold). **Tactical asset allocation** tilts short-term around those targets using market views. Studies consistently show allocation explains more of a portfolio's long-term return variation than individual stock choice."),
("ch", "One portfolio's mix before and after a year of equity gains", "bar", ["Equity", "Debt", "Gold"], [["Target weight (%)", [60, 30, 10]], ["After equities rise 25%, others flat (%)", [65.2, 26.1, 8.7]]], "Start at 60/30/10 on ₹100. Equity becomes 75, debt 30, gold 10: total 115. Equity is now 65% of the whole. **Rebalancing** sells equity and buys debt and gold to return to the target.", "", ""),
("h", "Choosing securities"),
("tbl", [["Approach", "Starts with", "Example"], ["Top-down", "The economy, then sectors, then companies", "Rates will fall, so buy banks and housing"], ["Bottom-up", "The company, ignoring the cycle", "A business with strong returns and low debt"]], [0.2, 0.4, 0.4]),
("ul", ["**Active management** tries to beat the benchmark and charges more.", "**Passive management** copies an index with low cost.", "**Concentrated portfolios** hold few stocks (for example 15 to 25) for conviction; they have higher peaks and troughs.", "**Position sizing** limits any one stock to a share of the portfolio so no single mistake breaks the portfolio.", "**Portfolio turnover** (trading activity) raises brokerage and tax; a long-term approach turns the portfolio over slowly."]),
("h", "Risk controls"),
("ul", ["**Cash** in the portfolio is a deliberate choice: dry powder in expensive markets, safety in a fall.", "**Stop-loss and risk limits**: a stock-level exit price, a sector cap and a maximum portfolio drawdown.", "**Tax-aware management**: harvesting losses and avoiding needless short-term gains.", "**Review and monitoring**: compare performance to benchmark each quarter and to the client's goal each year."]),
("h", "Behavioural biases the manager must manage"),
("tbl", [["Bias", "Looks like", "Remedy"], ["Overconfidence", "Trading too much", "Rules-based process"], ["Loss aversion", "Holding losers, selling winners", "Pre-set exit rules"], ["Herding", "Chasing the crowd", "Written investment policy"], ["Recency bias", "Extrapolating last year", "Long data history"]], [0.22, 0.4, 0.38]),
("h", "Is PMS right for this client?"),
("p", "PMS suits clients with large investable surplus, a long horizon, ability to bear volatility and a wish for a tailored portfolio and full transparency. It does **not** suit a client who needs money soon, cannot accept swings or is investing the minimum with no other assets."),
("co", "warn", "Exam trap", "**Rebalancing sells what has risen**, which feels wrong but restores risk to target. **Asset allocation** is chosen **before** stock selection. A **concentrated** portfolio is riskier than a diversified one."),
])

U10 = dict(n=10, title="Performance measurement and evaluation of portfolio managers", w=10,
overview="How to tell whether a manager is any good: time-weighted and money-weighted returns, benchmarks, alpha, risk-adjusted ratios, drawdown, capture ratios and the GIPS standards.",
focus=["Compute TWRR and MWRR.", "Choose a fair benchmark and compute alpha.", "Use Sharpe, Sortino, information ratio and M-squared.", "Read drawdown and capture ratios."],
chapter=[
("st", "Who is the better manager?", f"Mr Mehra's friend shows two statements. Manager A returned 18%, manager B 12%. \"Obviously A.\" Anita asks three things: **against what benchmark? with how much risk? after what fees?** A's benchmark returned 20%, B's returned 8%. Suddenly B is the better manager."),
("h", "Time-weighted versus money-weighted returns"),
("p", "The **time-weighted rate of return (TWRR)** removes the effect of cash the client adds or withdraws, so it measures the **manager's skill**. The **money-weighted rate of return (MWRR, an internal rate of return)** includes the timing of cash flows, so it measures the **client's actual experience**."),
("ex", "Same portfolio, two returns", f"Invest ₹100. Year 1: +20%, value ₹120. The client adds ₹100, making ₹220. Year 2: −10%, ending ₹198. **TWRR**: (1.20 × 0.90) − 1 = 8% over two years = **{TW*100:.2f}% a year**. **MWRR**: solve for r in −100 − 100/(1 + r) + 198/(1 + r)² = 0, giving about **{MW*100:.2f}% a year**. The client added more money before the bad year, so his experience is worse than the manager's."),
("ul", ["Use **TWRR** to compare managers. SEBI prescribes a standard time-weighted method for reporting PMS returns so that figures can be compared.", "Returns over a year are **annualised** (CAGR = (end ÷ start)^(1/years) − 1); shorter periods are **not** annualised in reports to avoid exaggeration.", "Report **net of fees and expenses**: gross returns overstate what the client receives."]),
("h", "Benchmark and alpha"),
("p", "A good **benchmark** is **relevant** to the manager's approach (a small-cap index for a small-cap manager), **investable**, **transparent** and set in advance. **Alpha** is return above what the risk taken would predict. **Jensen's alpha = Rp − [Rf + β(Rm − Rf)]**."),
("ex", "Alpha", "Portfolio return 16%, risk-free rate 6%, market return 12%, beta 1.2. Expected return = 6 + 1.2 × (12 − 6) = 13.2%. Alpha = 16 − 13.2 = **2.8%**. Positive alpha means value added after adjusting for risk."),
("h", "Risk-adjusted measures"),
("tbl", [["Measure", "Formula", "Meaning"], ["Standard deviation", "Spread of returns around the average", "Total risk"], ["Beta", "Sensitivity to the market", "Market risk"], ["Sharpe ratio", "(Rp − Rf) ÷ standard deviation", "Return per unit of total risk"], ["Treynor ratio", "(Rp − Rf) ÷ beta", "Return per unit of market risk"], ["Sortino ratio", "(Rp − Rf) ÷ downside deviation", "Penalises only losses"], ["Information ratio", "(Rp − benchmark) ÷ tracking error", "Consistency of beating the benchmark"], ["Tracking error", "Standard deviation of the gap to benchmark", "How far the manager strays"], ["M-squared (M²)", "Portfolio return scaled to the benchmark's risk", "Return in percent, comparable across risk"]], [0.22, 0.4, 0.38]),
("ex", "Sharpe ratio", "Manager X: return 15%, standard deviation 20%. Manager Y: return 12%, standard deviation 12%. Risk-free rate 6%. Sharpe X = (15 − 6) ÷ 20 = **0.45**. Sharpe Y = (12 − 6) ÷ 12 = **0.50**. Y is better per unit of risk, although X earned more."),
("h", "Drawdown and capture ratios"),
("ch", "Drawdown: how far below the previous peak (%)", "line", list(range(len(PATH))), [["Drawdown from the peak (%)", DD]], f"The portfolio peaked at 125, fell to 96 and recovered. **Maximum drawdown** = {min(DD):.1f}%. A manager who loses less in a fall is easier for clients to hold on to.", "Period", "Drawdown (%)"),
("ul", ["**Maximum drawdown**: the biggest peak-to-trough fall.", "**Upside capture** above 100% and **downside capture** below 100% is the ideal: it means the manager gains more than the benchmark in rising markets and loses less in falling ones.", "**Consistency**: rolling returns over many windows reveal whether results come from one lucky year.", "**Style drift**: the manager moves away from the stated approach; check that actual holdings match the disclosure document."]),
("h", "GIPS and standard reporting"),
("p", "The **Global Investment Performance Standards (GIPS)** are voluntary global rules for presenting returns fairly: they require complete, consistent and comparable reporting using composites and time-weighted returns. In India the regulator also mandates standard performance disclosure for PMS."),
("co", "warn", "Exam trap", "**TWRR** measures the manager; **MWRR** measures the client. A high **Sharpe** is better; high **tracking error** means a bigger gap to benchmark, not better skill. Always compare **net** returns."),
])

U11 = dict(n=11, title="Taxation", w=5,
overview="Who pays tax on PMS gains, how short-term and long-term gains are taxed, dividends, losses and the treatment of fees. Figures are for FY 2026-27.",
focus=["Know that PMS income is taxed in the client's hands.", "Compute capital gains tax on equity.", "Explain loss set-off and carry-forward.", "Identify what appears in the tax statement."],
chapter=[
("st", "The tax statement arrives", "In April Mr Mehra gets a statement from his PMS provider: realised gains, dividends, fees. \"Why is tax my problem and not yours?\" Anita: \"Because the shares are **yours**. A PMS is not a separate taxpayer. Every sale the manager makes is a sale **you** made, and its gain is in your tax return.\""),
("h", "Tax is paid by the client"),
("p", "In a PMS the securities belong to the client, so each trade creates a taxable event for the client. The manager supplies a **capital gains statement**; the client reports it in the return. Churn in the portfolio therefore has a direct **tax cost**, which is why tax-aware management matters."),
("h", "Capital gains on listed equity (FY 2026-27)"),
("tbl", [["Gain type", "Holding period", "Tax rate"], ["Short-term capital gain (STCG)", "Up to 12 months", "20%"], ["Long-term capital gain (LTCG)", "More than 12 months", "12.5% on gains above ₹1.25 lakh in a year"]], [0.34, 0.28, 0.38]),
("p", "Securities transaction tax (STT) is paid on equity trades, and cess is added on top of tax. Rates change by Budget; check the current year."),
("ex", "LTCG on ₹10 lakh of long-term gain", f"Taxable = 10,00,000 − 1,25,000 = 8,75,000. Tax = 12.5% × 8,75,000 = **₹{tax_ltcg(1000000):,.0f}** (before cess). The same gain held under 12 months would be taxed at 20% = ₹2,00,000."),
("ch", "Tax on equity gains: long-term versus short-term (₹ lakh)", "bar", ["₹5L", "₹10L", "₹25L", "₹50L"], [["Long-term tax (12.5% above ₹1.25L)", [round(tax_ltcg(g * 100000) / 100000, 2) for g in (5, 10, 25, 50)]], ["Short-term tax (20%)", [round(g * .2, 2) for g in (5, 10, 25, 50)]]], "Holding for more than a year saves a lot of tax, so fast churn costs the client.", "Gain size", ""),
("h", "Other items on the statement"),
("ul", ["**Dividends** are taxed at the client's slab rate, and tax may be deducted at source.", "**Debt instruments** are taxed by their own rules; check the current treatment.", "**Losses**: short-term losses can be set off against both short-term and long-term gains; long-term losses only against long-term gains. Unused capital losses carry forward for 8 years if the return is filed on time.", "**Fees**: PMS fees attract **GST at 18%**. Whether a fee can reduce taxable income depends on the nature of the client's income; the client should check with a tax adviser.", "A PMS can use **speculative or business income** treatment only in special cases; most clients report capital gains."]),
("co", "warn", "Exam trap", "The **PMS is not taxed**; the **client** is. **Long-term** means more than **12 months** for listed equity. Distributors must not give tax advice, only general information."),
])

U12 = dict(n=12, title="Regulatory, governance and ethical aspects of portfolio managers", w=10,
overview="The rulebook and the ethics around PMS: the Portfolio Managers Regulations 2020, anti-fraud and insider-trading rules, anti-money laundering, soft-dollar benefits, client protection and a distributor's duties.",
focus=["State the key requirements of the 2020 Regulations.", "Explain PFUTP, insider trading and PMLA.", "Describe a distributor's conduct and disclosure duties.", "Describe grievance redressal and penalties."],
chapter=[
("st", "The call that crossed the line", "A manager friend tells Anita: *'My fund will buy this company tomorrow. Buy some for yourself.'* Anita stops him. \"That is **insider trading**. The law does not care that we only talked.\" She tells Mr Mehra later, as proof of why rules matter more than friendships."),
("h", "SEBI (Portfolio Managers) Regulations, 2020"),
("tbl", [["Requirement", "Rule"], ["Registration", "A PM must be registered with SEBI"], ["Net worth", "At least ₹5 crore, at all times"], ["Principal officer", "Must hold the relevant NISM certification"], ["Minimum client investment", "₹50 lakh per client (accredited investor exemptions)"], ["Assured returns", "**Prohibited**"], ["Client money", "Segregated from the PM's own money; securities in the client's name"], ["Pooling", "A PM cannot pool client funds"], ["Disclosure document", "Mandatory, in prescribed format, shared with every client"], ["Direct onboarding", "Mandatory option"], ["Distributor payment", "Trail only, from the PM's fee; no upfront commission"]], [0.3, 0.7]),
("h", "Fiduciary duty"),
("p", "A PM is a **fiduciary**: it must act in the client's best interest, with honesty and care, avoid conflicts and put client interest before its own. Giving a client's order priority over the PM's own, and treating all clients **fairly**, are core duties."),
("h", "Laws on fair markets"),
("tbl", [["Law", "What it prevents"], ["SEBI (Prohibition of Fraudulent and Unfair Trade Practices) Regulations, 2003 (PFUTP)", "Fraud, manipulation, front-running and misleading statements"], ["SEBI (Prohibition of Insider Trading) Regulations, 2015 (PIT)", "Trading on unpublished price-sensitive information (UPSI)"], ["Prevention of Money Laundering Act, 2002 (PMLA)", "Using the market to launder money. Requires KYC, record keeping and reporting of suspicious transactions to FIU-IND"]], [0.5, 0.5]),
("ul", ["**Front-running**: trading ahead of a client's large order to profit from the price move. It is a **fraud**.", "**Insider trading**: dealing on UPSI. Both the one who passes the tip and the one who trades on it can be liable.", "**Related-party dealing** must be disclosed and made at market prices.", "**Soft dollar benefits** (gifts, travel or services from brokers in return for business) must not influence broker choice; brokerage must be for best execution for the client."]),
("h", "Rules for distributors"),
("ul", ["Hold a valid **NISM XXI-A** certificate and be registered as the PM requires.", "Do **suitability** checks: match the client's risk profile and goals; never push PMS to someone who cannot bear the risk or the ₹50 lakh minimum.", "**Disclose** commission and all conflicts, and the existence of **direct onboarding**.", "Never **promise returns** or share only past returns without the disclaimers; present performance fairly.", "Keep client **information confidential** and keep **records**."]),
("h", "Grievance redressal and penalties"),
("fl", "Where a client can complain", ["The portfolio manager's compliance or investor desk", "SEBI's SCORES platform", "Online dispute resolution (ODR) platform", "Arbitration or court"]),
("p", "SEBI can **warn, fine, suspend or cancel registration** and bar individuals from the market. Criminal prosecution is possible for serious fraud."),
("co", "warn", "Exam trap", "A PM **cannot** guarantee returns, mix client funds or give distributors an **upfront** commission. Sharing a **tip** about a client trade is **insider trading or front-running**, not harmless chat."),
])
