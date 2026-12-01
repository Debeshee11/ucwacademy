# NISM XIX-A, 13 units. Original explanations and stories written for UpperCrust Academy.
import math
R = lambda xs, f: [round(f(x), 2) for x in xs]
def irr(cfs):
    f = lambda r: sum(c / (1 + r) ** t for t, c in cfs); lo, hi = -.9, 2.0
    for _ in range(200):
        m = (lo + hi) / 2
        if f(m) > 0: lo = m
        else: hi = m
    return m
# J-curve fund: ₹100 crore commitment (illustrative)
CF = [0, -20, -25, -25, -15, 5, 25, 40, 50, 40, 20]   # year 0..10, net to investor
CUM = []; s = 0
for c in CF: s += c; CUM.append(s)
PAID = -sum(c for c in CF if c < 0); DIST = sum(c for c in CF if c > 0)
FIRR = irr(list(enumerate(CF)))
# distribution waterfall: ₹100 cr invested, ₹250 cr returned after 5 years, 10% hurdle, 20% carry, full catch-up
INV, EXIT, H, CARRY, T = 100, 250, .10, .20, 5
PREF = INV * ((1 + H) ** T - 1); PROFIT = EXIT - INV
CATCH = PREF * CARRY / (1 - CARRY); REST = PROFIT - PREF - CATCH
LP_REST = REST * (1 - CARRY); GP_REST = REST * CARRY
GP_TOT = CATCH + GP_REST; LP_TOT = INV + PREF + LP_REST
# fee drag
MGMT = .02

U1 = dict(n=1, title="Overview of alternative investments", w=5,
overview="What 'alternative' means, the main alternative asset classes, why investors add them, and the difference between alpha and beta.",
focus=["Define alternative investments and list them.", "Explain why they are used in a portfolio.", "Distinguish alpha from beta.", "Know their limits: illiquidity, opacity, cost."],
chapter=[
("st", "The client who wants something different", "Veda is an AIF distributor. Her client **Mr Rao**, a textile exporter, has shares, bonds and property. \"I want something that does not fall when the market falls,\" he says. Veda: \"Then we look at **alternatives**: assets that behave differently, with a price in liquidity and effort.\""),
("h", "What counts as alternative"),
("p", "**Traditional** investments are listed shares, bonds and cash. **Alternative investments** are everything else: **private equity, venture capital, private credit, real estate, infrastructure, hedge-fund strategies, commodities** and some structured products. They are usually **less liquid**, **less transparent**, need **larger tickets** and rely heavily on **manager skill**."),
("tbl", [["Alternative", "What it is", "Return source"], ["Private equity", "Owning unlisted companies, often to improve and sell them", "Growth, operations, exit"], ["Venture capital", "Early-stage start-ups", "A few big winners"], ["Private credit", "Loans made outside banks", "Higher interest"], ["Real estate / infrastructure", "Buildings, roads, power", "Rent, toll, appreciation"], ["Hedge-fund strategies", "Long-short, arbitrage, event-driven", "Manager skill, market-neutral bets"]], [0.25, 0.45, 0.3]),
("h", "Why investors add them"),
("ul", ["**Diversification**: returns may not move with listed markets (low correlation).", "**Illiquidity premium**: extra return for locking money in.", "**Access** to businesses that are not listed.", "**Manager skill** (alpha) in less efficient markets."]),
("h", "Alpha and beta"),
("p", "**Beta** is the return you get from the market itself, cheap to buy through an index. **Alpha** is the extra return from the manager's skill, after adjusting for risk. Alternatives are sold on alpha, so investors should check that fees do not eat it."),
("co", "warn", "Exam trap", "**Alternative does not mean safe or high-return.** The usual trade is **higher potential return and diversification for lower liquidity, higher cost and less transparency**."),
])

U2 = dict(n=2, title="Alternative investment funds in India", w=5,
overview="How India defined AIFs: the 2012 regulations, the three categories and what each does, and how the industry has grown.",
focus=["Define an AIF under SEBI rules.", "Compare Category I, II and III.", "Know who invests and minimum amounts.", "Describe the growth since 2012."],
chapter=[
("st", "Why not just a mutual fund?", "Mr Rao: \"What makes an AIF different from a mutual fund?\" Veda draws a line. \"A mutual fund is **public**, regulated for small investors and diversified. An AIF is a **privately pooled** fund for **sophisticated, wealthy investors**, with more freedom and fewer rules, because it is not for everyone.\""),
("h", "What is an AIF?"),
("p", "An **Alternative Investment Fund** is a privately pooled investment vehicle that collects money from investors, Indian or foreign, to invest under a **defined policy** for their benefit. It must be **registered with SEBI** under the **SEBI (Alternative Investment Funds) Regulations, 2012**. Funds covered by other regulations (mutual funds, PMS, collective investment schemes) are excluded."),
("tbl", [["Category", "Types", "Nature", "Leverage"], ["I", "Venture capital funds, SME funds, social venture funds, infrastructure funds, angel funds", "Invests in sectors the government wishes to encourage; may get incentives", "Not allowed, except short-term borrowing for day-to-day operations"], ["II", "Private equity funds, debt funds, funds of funds", "Neither Category I nor III; no incentives", "Not allowed, except short-term borrowing for day-to-day operations"], ["III", "Hedge funds, PIPE funds", "Trades for short-term returns; open or close-ended", "Allowed, subject to limits"]], [0.1, 0.38, 0.28, 0.24]),
("h", "Who can invest"),
("ul", ["Minimum investment is **₹1 crore** per investor (₹25 lakh for angel funds and for employees or directors of the manager).", "A scheme can have up to **1,000 investors** (200 for angel funds). This cap applies to **non-accredited** schemes; **AI-only schemes and LVFs** have no investor cap.", "Minimum fund corpus: **₹20 crore** (₹5 crore for angel funds).", "**Accredited Investors only (AI-only) funds**: every investor (except sponsor, manager, their directors and employees) is an **accredited investor**; no minimum per investor, lighter rules, trustee duties handled by the manager, tenure extendable up to **5 years** (2 years for regular schemes). A **Large Value Fund (LVF)** is an AI-only fund where each investor commits at least **₹25 crore** (earlier ₹70 crore)."]),
("h", "Growth"),
("p", "The industry has grown quickly since 2012, with commitments raised rising from a few thousand crores to several lakh crores, led by **Category II** private-equity and credit funds, driven by wealthy investors seeking alternatives to listed markets and by start-up funding needs."),
("co", "warn", "Exam trap", "AIFs are **privately pooled** and **not for retail**. **Category I and II cannot use leverage** (except for day-to-day operations). **Category III** can."),
])

U3 = dict(n=3, title="Concepts in the alternative investment funds industry", w=5,
overview="The vocabulary of a private fund: commitments and drawdowns, general and limited partners, fees and carry, the J-curve and how returns are measured.",
focus=["Explain commitment, drawdown and distribution.", "Compute management fee and carried interest.", "Read a J-curve.", "Use IRR and multiples."],
chapter=[
("st", "The fund that did not take all the money at once", "Mr Rao commits ₹1 crore to a private equity fund. A week later he gets a call: *'Please transfer ₹20 lakh.'* \"Where is the rest?\" Veda explains: \"You **committed** ₹1 crore. The fund **draws down** the money in instalments as it finds deals.\""),
("h", "The cast"),
("tbl", [["Term", "Meaning"], ["Sponsor / manager (GP)", "Sets up and runs the fund, takes the investment decisions"], ["Investors (LPs)", "Provide the money; do not manage it"], ["Commitment", "The total amount an investor agrees to invest"], ["Drawdown (capital call)", "The portion of commitment the fund calls for each deal or expense"], ["Distribution", "Cash returned to investors from exits and income"], ["Vintage year", "The year the fund began investing"]], [0.3, 0.7]),
("h", "Fees: management fee and carry"),
("p", "The manager charges a **management fee** (commonly 1.5% to 2.5% a year of commitments or invested capital) to run the fund. It also earns **carried interest (carry)**, a share (commonly 20%) of profits, but **only after investors get back their capital and a minimum return, the hurdle rate (preferred return)**. **Catch-up** lets the manager receive a larger share once the hurdle is met until it has its full share of total profit."),
("ex", "A waterfall", f"Investors put in ₹{INV} crore; after {T} years the fund returns ₹{EXIT} crore. Hurdle {H*100:.0f}% a year, carry {CARRY*100:.0f}%, full catch-up. **Step 1**: return capital ₹{INV} crore to investors. **Step 2**: pay the preferred return ₹{PREF:.2f} crore to investors. **Step 3**: catch-up to the manager ₹{CATCH:.2f} crore. **Step 4**: split the remaining ₹{REST:.2f} crore 80:20, investors ₹{LP_REST:.2f}, manager ₹{GP_REST:.2f}. Manager total ₹{GP_TOT:.1f} crore = {GP_TOT/PROFIT*100:.0f}% of the ₹{PROFIT} crore profit. Investors get ₹{LP_TOT:.1f} crore."),
("ch", "Who gets what from ₹250 crore (₹100 crore invested)", "bar", ["Return of capital", "Preferred return", "Catch-up", "80:20 split"], [["Investors (₹ crore)", [INV, round(PREF, 1), 0, round(LP_REST, 1)]], ["Manager (₹ crore)", [0, 0, round(CATCH, 1), round(GP_REST, 1)]]], "The manager earns nothing until investors have their capital and a preferred return. After the catch-up, the manager holds 20% of all the profit.", "", "₹ crore"),
("h", "The J-curve"),
("ch", "Cumulative net cash of one fund (₹ crore, per ₹100 crore commitment)", "line", list(range(11)), [["Cumulative cash to the investor", CUM]], f"Early years show negative returns: fees and costs are paid before the investments mature. Cash turns positive in year 8. Only ₹{PAID} crore of the ₹100 crore commitment was drawn. Distributed ₹{DIST} crore: **TVPI about {DIST/PAID:.1f}x**, **IRR about {FIRR*100:.0f}%**.", "Year", "₹ crore"),
("h", "Measuring returns"),
("ul", ["**IRR** takes the timing of cash flows into account.", "**TVPI / MOIC (multiple)** = (distributions + remaining value) ÷ paid-in capital.", "**DPI** = cash actually returned ÷ paid-in capital: what is already in the pocket.", "**RVPI** = remaining value ÷ paid-in capital (not yet realised)."]),
("co", "warn", "Exam trap", "**Carry is paid only after the hurdle**. **Commitment is not drawn at once**. A high **TVPI with low DPI** means the gains are still on paper."),
])

U4 = dict(n=4, title="Regulatory framework: Indian context", w=10,
overview="The SEBI AIF Regulations, 2012: registration, general conditions, investment conditions for each category, fund tenure, manager commitment, disclosure and placement.",
focus=["List registration and eligibility rules.", "State key conditions for Category I and II.", "Know concentration, tenure and commitment rules.", "Describe the PPM and placement agents."],
chapter=[
("st", "The rulebook Mr Rao must trust", "Mr Rao asks, \"Who is watching these funds?\" Veda: \"**SEBI**, under the AIF Regulations, 2012. They set who can launch a fund, what it can buy, how long it lasts and what must be disclosed. Know the rules and you can tell a serious fund from a risky pitch.\""),
("h", "Registration and structure"),
("ul", ["Every AIF must be **registered with SEBI** in one of the three categories; its manager must meet **fit-and-proper** criteria.", "AIFs can be set up as a **trust, company, LLP or body corporate**; most are **trusts**.", "The fund must have a **placement memorandum (PPM)** with investment strategy, fees, risks and conflicts, filed with SEBI through a **merchant banker** before the scheme is launched.", "Each scheme must have a **minimum corpus ₹20 crore** and each investor **₹1 crore**."]),
("h", "General conditions"),
("tbl", [["Condition", "Rule"], ["Sponsor / manager commitment", "At least 2.5% of the corpus or ₹5 crore, whichever is lower (Category I and II); 5% or ₹10 crore for Category III"], ["Tenure (Category I and II)", "Close-ended with a minimum tenure of **3 years**; extension up to **2 years** with the consent of two-thirds by value of investors"], ["Concentration (Category I and II)", "No more than **25%** of investable funds in a single investee company"], ["Concentration (Category III)", "No more than **10%** in a single investee company"], ["Listing of units", "Allowed after the final close, in a minimum lot of ₹1 crore"], ["Investors in a scheme", "Maximum 1,000 (200 for angel funds)"]], [0.3, 0.7]),
("h", "Placement and distribution"),
("ul", ["Units are issued only by **private placement**; **no public offer**.", "A **placement agent or distributor** must hold the relevant NISM certificate and follow the code of conduct.", "**Fees and commission** paid to distributors must be disclosed to investors in the PPM, and a distributor must avoid conflicts.", "Investors who are **accredited** may be treated differently under SEBI's accredited investor framework."]),
("h", "Disclosure and reporting"),
("p", "AIFs must give investors **periodic reports** (generally quarterly), annual audited accounts, and prompt notice of material events. SEBI can inspect the fund and act against violations."),
("ex", "A case in miniature", "A Category II fund has a corpus of ₹300 crore. The most it can put into one company is 25% = **₹75 crore**. A Category III fund with the same corpus is limited to 10% = **₹30 crore**. An investor wishing to put in ₹60 lakh is **below the ₹1 crore minimum** and cannot be accepted unless an exemption applies (for example, a manager's employee or director at ₹25 lakh)."),
("co", "warn", "Exam trap", "Maximum investors per scheme is **1,000** (**200** for angel funds). **Concentration** is **25%** for Category I and II but **10%** for Category III. The minimum tenure is **3 years**."),
])

U5 = dict(n=5, title="Alternative investment fund structuring", w=10,
overview="How a fund is put together: pooling principles, the parties around it, the trust structure and templates such as feeder, side-car and fund of funds.",
focus=["Explain pooling.", "Name the parties to an AIF.", "Describe trust, LLP and company forms.", "Recognise common fund templates."],
chapter=[
("st", "The pizza shop's fund", "A friend of Mr Rao wants to raise ₹50 crore to buy five small restaurants. Veda: \"You must decide **how to pool**: who owns the money, who decides, who gets paid, and what happens if something fails.\""),
("h", "The principle of pooling"),
("p", "**Pooling** means gathering money from several investors into one vehicle managed under a common strategy. It lets investors share risk and access large deals, and lets the manager earn fees from scale. The structure must make **ownership, control, liability and tax** clear."),
("h", "Anatomy of an AIF"),
("tbl", [["Party", "Role"], ["Sponsor", "Sets up the fund and commits its own capital"], ["Investment manager", "Makes investment decisions and runs the fund"], ["Trustee (for a trust)", "Holds the fund property for the benefit of investors and oversees the manager"], ["Custodian", "Holds the securities (required for Category III and above a threshold)"], ["Administrator and auditor", "Accounts, valuation, annual audit"], ["Legal counsel", "Documents and compliance"]], [0.3, 0.7]),
("h", "Forms of structure"),
("tbl", [["Form", "Key features", "Used for"], ["Trust (most common)", "Trustee holds assets; manager invests; investors are beneficiaries", "Most Indian AIFs"], ["LLP", "Partners with limited liability, flexible profit-sharing", "Smaller funds"], ["Company", "Shareholders and directors; more compliance", "Rare"]], [0.25, 0.5, 0.25]),
("h", "Templates"),
("ul", ["**Fund of funds** invests in other funds.", "**Feeder and master**: an offshore feeder invests through an Indian master fund.", "**Side-car** and **co-investment** structures let some investors put extra money in a single deal.", "**Angel funds** pool early-stage investment by angel investors in start-ups."]),
("co", "warn", "Exam trap", "**Trust** is the most common AIF structure. The **manager** makes decisions; the **trustee** protects investors; investors are **beneficiaries**, not managers."),
])

U6 = dict(n=6, title="Risk and return: investor and fund perspective", w=10,
overview="What can go wrong for the investor and for the fund: illiquidity, valuation, concentration, key people, leverage and exit risk, with how returns are judged.",
focus=["List the main AIF risks.", "Explain the illiquidity premium.", "Compare returns using IRR and multiples.", "Judge whether returns justify the fees."],
chapter=[
("st", "The 14% that was not 14%", "A fund advertises '14% IRR'. Veda asks Mr Rao, \"Is that **net of fees**? **Realised** or **on paper**? What was the money-multiple?\" Mr Rao has never asked these before. By the end he asks them first."),
("h", "Risks"),
("tbl", [["Risk", "Meaning"], ["Liquidity risk", "Money is locked for years; early exit is hard or costly"], ["Valuation risk", "Unlisted holdings are valued by judgment, so reported NAV can be wrong"], ["Concentration risk", "A few investments decide the result"], ["Key-person risk", "The fund depends on one or two managers"], ["Leverage risk", "Borrowing magnifies losses (Category III)"], ["Exit risk", "Companies cannot be sold, or listing markets close"], ["Manager conduct and conflict risk", "Fees, related-party deals"], ["Regulatory and tax risk", "Rules can change"]], [0.3, 0.7]),
("h", "Return and fees"),
("p", "Private fund returns are **gross** (before fees) or **net** (after fees). Fees reduce returns substantially over a decade."),
("ch", "What a 2% yearly management fee costs a ₹100 investment (10 years, 15% gross)", "line", list(range(0, 11)), [["Before fee (15% a year)", [round(100 * 1.15 ** y, 1) for y in range(11)]], ["After 2% yearly fee (13% a year)", [round(100 * 1.13 ** y, 1) for y in range(11)]]], f"Two points of yearly fee leave about ₹{100*1.15**10-100*1.13**10:.0f} less after ten years, even before carry. Ask for **net** returns.", "Years", "Value (₹)"),
("ul", ["**Illiquidity premium**: investors should expect higher returns than listed markets to compensate for lock-in.", "**Dispersion**: the gap between top and bottom managers is large, so **manager selection** matters more than in listed funds.", "**Past performance** of earlier funds by the same team is a guide, not a guarantee."]),
("ex", "DPI and TVPI", "An investor paid in ₹80 lakh. He has received ₹32 lakh and the fund values his remaining stake at ₹96 lakh. **DPI** = 32 ÷ 80 = **0.40x**. **RVPI** = 96 ÷ 80 = **1.20x**. **TVPI** = 0.40 + 1.20 = **1.60x**. Most of the gain is still unrealised, so the headline multiple depends on the manager's valuation."),
("co", "warn", "Exam trap", "**Net** returns are after fees. **Unrealised** value is a manager's estimate. **Illiquidity premium** is extra return for lock-in, not a guaranteed return."),
])

U7 = dict(n=7, title="Investment process and governance of funds", w=10,
overview="How a fund picks and manages investments: sourcing, screening, due diligence, investment committee, term sheet, monitoring and governance.",
focus=["Describe the deal funnel.", "Explain due diligence on a company.", "Know the role of the investment committee.", "Describe fund governance."],
chapter=[
("st", "A hundred pitches, three deals", "Veda tours a fund's office. On the wall: *'100 pitches → 20 meetings → 8 due diligences → 3 investments.'* \"That funnel,\" the manager says, \"is where our fee is earned.\""),
("fl", "From idea to exit", ["Sourcing deals", "Screening against strategy", "Due diligence", "Investment committee approval", "Term sheet and closing", "Monitoring and value creation", "Exit"]),
("ul", ["**Sourcing**: networks, bankers, founders, proprietary research.", "**Screening**: fit with the fund's sector, size, stage and return targets.", "**Due diligence**: business, financial, legal, tax and management checks on the investee company.", "**Investment committee (IC)** approves deals using a written memo; conflicts are declared.", "**Term sheet**: valuation, stake, board seat, protective rights, exit terms.", "**Value creation**: the manager works with the investee to grow it."]),
("h", "Governance"),
("ul", ["Clear **investment policy** and limits in the PPM; deviations need investor approval.", "**Conflict of interest** policy and **related-party** rules.", "**Advisory or LP committee** representing investors for conflicts and valuation matters.", "**Independent audit** and valuation; regular reporting."]),
("co", "warn", "Exam trap", "**Due diligence** comes **before** committee approval. A **term sheet** is usually **not fully binding**; the final agreements bind."),
])

U8 = dict(n=8, title="Fund due diligence: investor perspective", w=15,
overview="How an investor (and the distributor advising them) checks a fund before committing: team, track record, strategy, alignment, terms, operations and references.",
focus=["List the areas of fund due diligence.", "Analyse a track record.", "Check alignment and fee terms.", "Spot red flags."],
chapter=[
("st", "Three funds, one cheque", "Mr Rao has three proposals on his desk. Veda: \"We do not pick the one with the best slide. We **investigate**: who they are, what they have done, whether their interests match yours, and whether they can run a fund.\""),
("h", "The due diligence checklist"),
("tbl", [["Area", "Questions"], ["People", "Experience, stability, key-person dependency, succession"], ["Track record", "Deal-by-deal returns, realised versus unrealised, loss ratio, results through market cycles"], ["Strategy", "Is it clear, repeatable and a fit for the size of the fund?"], ["Alignment", "How much of its own money does the manager invest? Fee structure, hurdle, clawback"], ["Terms", "Tenure, extension, key-person clause, removal rights, reporting"], ["Operations", "Valuation process, administrator, auditor, compliance, systems"], ["Legal and regulatory", "SEBI registration, disclosures, past action"], ["References", "Existing investors, investee founders"]], [0.2, 0.8]),
("h", "Reading a track record"),
("ul", ["Separate **realised** returns (cash back) from **unrealised** (estimates).", "Look at the **spread** of results across deals, not just the best ones.", "Check how many past funds **returned capital**.", "Compare with a **peer group** of the same vintage and strategy, not the listed market."]),
("h", "Alignment of interests"),
("p", "A manager who has **put in meaningful money**, gets paid mostly from **profits** (carry) and agrees to a **clawback** (returning carry if early profits later turn to losses) is more aligned than one earning fees regardless of results."),
("h", "Red flags"),
("ul", ["Returns without audited support, or only the best deals shown.", "High fee, low sponsor commitment.", "Key person leaving, or an overloaded team.", "Pressure to commit fast; vague strategy.", "Guarantee of returns, which is prohibited."]),
("h", "Scoring three funds"),
("tbl", [["Criterion (weight)", "Fund A", "Fund B", "Fund C"], ["Team and stability (25%)", "8", "6", "9"], ["Track record, net and realised (25%)", "7", "9", "5"], ["Strategy fit (15%)", "8", "7", "6"], ["Alignment and terms (20%)", "6", "5", "9"], ["Operations and compliance (15%)", "9", "7", "8"], ["Weighted score", "7.5", "6.85", "7.4"]], [0.4, 0.2, 0.2, 0.2]),
("p", "Score each fund out of 10 and weight the criteria. Fund B has the best track record but the weakest alignment; Fund A wins overall. The scorecard does not choose for the client, but it makes the trade-offs visible. Weighted score for A = 0.25×8 + 0.25×7 + 0.15×8 + 0.20×6 + 0.15×9 = **7.5**."),
("co", "warn", "Exam trap", "A **clawback** protects investors by returning excess carry. **Past returns** are not guaranteed. **Realised** returns count more than **paper** gains."),
])

U9 = dict(n=9, title="Legal documents and negotiations: investor perspective", w=10,
overview="The paperwork of an AIF investment: PPM, contribution agreement, trust deed, investment management agreement and side letter, and what an investor can negotiate.",
focus=["List the main AIF documents.", "Know what each contains.", "Describe side letters and MFN clauses.", "Identify key terms to negotiate."],
chapter=[
("st", "The thick folder", "Mr Rao receives a 200-page folder. Veda opens it page by page. \"These documents are the real product. What the salesperson says does not matter if it is not written here.\""),
("tbl", [["Document", "What it does"], ["Private placement memorandum (PPM)", "Describes strategy, risks, fees, terms; filed with SEBI"], ["Contribution agreement", "Investor's agreement to commit and fund capital calls; includes default consequences"], ["Trust deed", "Constitutes the fund as a trust"], ["Investment management agreement", "Appoints the manager and sets its duties and fees"], ["Side letter", "Special terms for a particular investor"], ["Subscription / KYC forms", "Investor identity and eligibility"]], [0.32, 0.68]),
("h", "Terms that matter"),
("ul", ["**Capital call default**: an investor who fails to fund can lose part of its stake.", "**Key-person clause**: if named people leave, new investments pause.", "**Removal and termination rights** (with or without cause).", "**Tenure and extension**; **distribution waterfall**; **clawback**; **fees and expenses cap**.", "**Information rights** and **LP advisory committee**.", "**Most-favoured-nation (MFN) clause**: lets an investor claim any better terms given to other investors of similar size."]),
("co", "warn", "Exam trap", "A **side letter** grants special terms to **one** investor; the **MFN** lets others **match** them. The **PPM is not** the binding contract; the **contribution agreement** is."),
])

U10 = dict(n=10, title="Fund monitoring, reporting and exit", w=5,
overview="Tracking a fund after investing: the reports investors should expect, how performance is monitored and the routes by which a fund exits its investments.",
focus=["List regulatory reporting requirements.", "Read capital account statements.", "Describe exit routes.", "Monitor key indicators."],
chapter=[
("st", "No news is not good news", "A year passes. Mr Rao hears nothing and starts worrying. Veda reads him the schedule in the PPM: **quarterly reports**, **annual audited accounts**, **capital account statements**. \"If a fund goes quiet, ask. It is your right.\""),
("ul", ["**Reports**: quarterly performance and portfolio reports, audited annual accounts, tax statements.", "**Capital account statement**: investor's commitment, drawn amount, distributions, fees and unrealised value.", "**Monitor**: valuation changes, portfolio concentration, fund-level cash, adherence to strategy, team changes."]),
("h", "Exit routes"),
("tbl", [["Route", "How it works"], ["IPO", "Company lists; fund sells over time"], ["Strategic sale", "Sold to another company"], ["Secondary sale", "Sold to another financial investor"], ["Buyback", "Promoter repurchases the stake"], ["Write-off", "Investment fails; capital lost"]], [0.3, 0.7]),
("co", "warn", "Exam trap", "**IPO exits** can take months because of **lock-in** and market conditions. A fund may **distribute in kind** (shares) if allowed."),
])

U11 = dict(n=11, title="Valuation", w=5,
overview="How unlisted holdings are valued: fair value, methods such as DCF and multiples, last-round price, independent valuers and why valuation matters for fees.",
focus=["Define fair value.", "Know common valuation methods.", "Explain why valuation is hard.", "Know valuation rules for AIFs."],
chapter=[
("st", "Valuing a company nobody trades", "Veda: \"Reliance trades every second, so its price is known. A start-up in our fund trades never. Yet we must report its value every quarter.\" Mr Rao: \"Who decides?\" \"That is exactly what we must understand.\""),
("ul", ["**Fair value**: the price at which an orderly transaction would take place between willing parties.", "**Discounted cash flow (DCF)**: present value of expected cash flows.", "**Comparable multiples**: apply market multiples (EV/EBITDA, P/E, EV/Revenue) of similar listed companies with a discount for illiquidity.", "**Last round price**: price in the most recent financing (useful for start-ups but can become stale).", "**Cost** is used only shortly after investing.", "Independent valuers and a documented policy are required; SEBI prescribes valuation norms and **independent valuation** of units."]),
("p", "Valuation matters because it drives **reported NAV, performance fees and redemptions or switching**. Optimistic valuation can mean the manager earns fees on gains that never arrive."),
("co", "warn", "Exam trap", "**Last-round price** may not reflect today's value. **Fair value** is not **cost**. The valuation policy must be **consistent and disclosed**."),
])

U12 = dict(n=12, title="Taxation: India specific", w=5,
overview="How AIFs and their investors are taxed: pass-through for Category I and II, tax at fund level for Category III, character of income, TDS and GST. Figures reflect FY 2026-27.",
focus=["Explain pass-through status.", "Know how each category is taxed.", "Apply capital gains rates.", "Know TDS and GST points."],
chapter=[
("st", "Who pays the tax: the fund or Mr Rao?", "Mr Rao's accountant asks which tax form to expect. Veda: \"For Category I and II funds, most income is **passed through** and taxed **in your hands**, as if you had earned it yourself. For Category III, the fund itself usually pays.\""),
("tbl", [["Category", "Tax treatment (general)"], ["I and II", "**Pass-through**: income (other than business income) is taxed in the investor's hands with its character retained (capital gains stay capital gains, dividends stay dividends). Business income is taxed at the fund level. Losses stay in the fund and are carried forward there"], ["III", "Taxed at the fund level in most cases (at maximum marginal rate on business income); the investor is not taxed again on the distribution"]], [0.18, 0.82]),
("ul", ["**Character retained**: listed equity short-term gains 20%, long-term 12.5% above ₹1.25 lakh; other assets follow their own rates (check the current year).", "**TDS** is deducted on income distributed to resident investors, and the fund provides a statement for tax filing.", "**GST at 18%** applies on management fees.", "Foreign investors have special rules through **tax treaties** and **FEMA**."]),
("co", "warn", "Exam trap", "**Pass-through** applies to **Category I and II**, **not** to Category III. **Business income** is taxed at the **fund** level even in a pass-through fund."),
])

U13 = dict(n=13, title="Good practices", w=5,
overview="How a distributor behaves: suitability, honest disclosure, no guaranteed returns, KYC and anti-money laundering, and managing conflicts.",
focus=["Apply suitability to AIF sales.", "List disclosures to investors.", "Know prohibited practices.", "Describe code of conduct."],
chapter=[
("st", "The pitch Veda did not make", "A competitor tells a client: *'This fund will give you 20% a year.'* Veda has lost clients for refusing to say such things. \"I lose some sales. I keep my licence and my name.\""),
("ul", ["**Suitability**: AIFs are high-risk, illiquid and for investors who can afford to lock in money and absorb losses. Check net worth, goals, horizon and experience.", "**Disclosure**: risks, fees, your own commission and any conflicts, **in writing**, before the sale.", "**No guaranteed or assured returns**; no misleading past-performance claims.", "**KYC and anti-money-laundering** checks; report suspicious activity.", "**Confidentiality** of investor information.", "Avoid **mis-selling** and pressure tactics; keep records.", "Keep the NISM certificate **valid**."]),
("co", "gold", "Rule of thumb", "If you would not be comfortable explaining the fee and risk to the investor's family, do not sell it."),
("co", "warn", "Exam trap", "A distributor must **disclose** commissions and conflicts. Promising returns, even verbally, is a **violation**."),
])
