# NISM X-B, modules 4-6 (units 4-6). Original explanations and stories written for UpperCrust Academy.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from xb_a import inr
R = lambda xs, f: [round(f(x), 2) for x in xs]
# post-tax comparison for a 30% slab investor (illustrative gross returns)
def post(g, kind):
    if kind == "fd": return g * (1 - .312)           # 30% + cess
    if kind == "debt": return g * (1 - .312)
    if kind == "equity_lt": return g - .125 * 1.04 * g   # long-term, ignoring ₹1.25L exemption
    if kind == "ppf": return g
PROD = ["Bank FD", "Debt fund", "Equity fund (long-term)", "PPF"]
GROSS_R = [7.0, 7.2, 12.0, 7.1]
POSTR = [round(post(7.0, "fd"), 2), round(post(7.2, "debt"), 2), round(post(12.0, "equity_lt"), 2), 7.1]
# risk profile score
CAP = 7; TOL = 4
# case 1 allocation
ALLOC = {"Young couple": [70, 20, 10], "Pre-retiree": [35, 55, 10], "Business owner": [55, 30, 15]}

U4 = dict(n=4, title="Estate planning", w=13,
overview="How wealth passes on: wills, intestate succession, nomination versus inheritance, trusts, gifts and powers of attorney, with the tax points an adviser must know.",
focus=["Explain a valid will and how to revoke it.", "Describe intestate succession.", "Distinguish nominee from legal heir.", "Compare trusts, gifts and joint holding."],
chapter=[
("st", "The cousin who showed up", "A year after Mr Mehta senior died without a will, his flat, shares and bank savings were claimed by three relatives. Karan spent two years on court visits. Meera: \"Estate planning is a gift to the people who will have to deal with your death. It costs a few thousand rupees and saves years.\""),
("h", "Chapter 14: Basics of estate planning"),
("p", "**Estate planning** is arranging, while alive, how assets will pass to the people you choose, with least delay, cost and dispute. It covers assets, liabilities, guardianship and tax. India has **no estate duty**, but transfers can attract tax and stamp duty."),
("fl", "The estate planning process", ["List assets and liabilities", "Choose beneficiaries", "Pick the tools: will, trust, gift, nomination", "Draft and execute documents", "Tell the executor; keep records", "Review after life events"]),
("h", "Succession in India"),
("tbl", [["Situation", "Governing law (general)"], ["Hindu, Buddhist, Jain, Sikh dying without a will (intestate)", "Hindu Succession Act, 1956: Class I heirs (spouse, children, mother) inherit first, equally; daughters have equal rights in ancestral property"], ["Muslim", "Personal (Sharia) law: fixed shares; a will is limited to one-third of the estate"], ["Christian, Parsi, others", "Indian Succession Act, 1925"], ["Any religion, with a will", "The will, within the limits above"]], [0.4, 0.6]),
("h", "A valid will"),
("ul", ["Made by an adult of **sound mind**, freely, **in writing**, and **signed** by the testator.", "**Attested by at least two witnesses**, each of whom saw the testator sign (they should not be beneficiaries).", "**Registration** is optional but strengthens evidence.", "The **testator** may change or **revoke** it at any time (by a later will or by destroying it).", "A **probate** (court seal) is compulsory in some places (such as Mumbai, Chennai, Kolkata for certain wills); an **executor** carries out the will.", "A will covers **self-acquired** property; **ancestral coparcenary** share follows its own rules, and **joint property** may pass by survivorship."]),
("co", "gold", "Nominee is not the owner", "A **nominee** (in a bank account, mutual fund, shares) receives the asset on death but is only a **trustee for the legal heirs**, unless the law says otherwise (for example, insurance nominees who are close relatives can be beneficiary nominees). A **will** decides who finally owns the asset."),
("h", "Chapter 15: Tools for estate planning"),
("tbl", [["Tool", "What it does", "Points to know"], ["Will", "Directs distribution on death", "Can be revoked; may need probate"], ["Trust", "Holds assets for beneficiaries; **revocable** or **irrevocable**; **discretionary** or specific", "Useful for minors, special-needs dependants, family businesses"], ["Gift", "Transfer in life; needs a registered deed for immovable property", "Gifts to specified relatives are tax-free; others above ₹50,000 in a year are taxed as income; clubbing may apply"], ["Joint holding with 'either or survivor'", "Passes on death to the survivor", "Not a substitute for a will"], ["HUF", "Family unit with its own PAN", "Splits income across members"], ["Power of attorney", "Authorises someone to act while you are alive", "Ends at death"], ["Life insurance", "Pays a nominee outside the estate in many cases", "Liquidity for heirs"]], [0.2, 0.44, 0.36]),
("ex", "Why a will helps", "Karan has a flat (₹90 lakh), shares (₹40 lakh), insurance (₹1 crore) and bank money (₹10 lakh). He wants his wife to have the flat and the daughter Anaya, a minor, to have the rest through a **trust** managed by his brother until she is 25. A will plus a trust achieves that; without them, his mother, wife and daughter would each inherit equal shares as Class I heirs and guardianship of Anaya's share would need a court."),
("co", "warn", "Exam trap", "A will needs **two witnesses**. A **nominee** is not automatically the **owner**. **Intestate** means dying without a will. India has **no estate duty**, but **stamp duty and gift rules** matter."),
])

U5 = dict(n=5, title="Behavioural finance", w=7,
overview="Why clients do what they do with money, and how an adviser helps them stick to a plan: biases, prospect theory and practical ways to counsel clients.",
focus=["Name the common biases.", "Explain prospect theory.", "Match each bias to a client behaviour.", "Use tools to counter bias."],
chapter=[
("st", "Karan's panic", "In a sharp market fall, Karan emails: *'Stop the SIPs. Sell everything.'* Meera calls, not emails. She does not argue. She asks, \"What did you say you needed this money for?\" Twenty minutes later Karan keeps the SIPs. The best advice in finance is often just a good question at the right time."),
("h", "Chapter 16: Basics of behavioural finance"),
("p", "Traditional finance assumes investors are **rational**. **Behavioural finance** shows we use **mental shortcuts (heuristics)** and are swayed by **emotion**, so we make **predictable errors**. **Prospect theory** says we judge gains and losses relative to a reference point and feel losses about twice as strongly as gains."),
("tbl", [["Bias", "What it is", "What it looks like in a client"], ["Loss aversion", "Losses hurt more than gains please", "Holds losers; sells in panic"], ["Disposition effect", "Sell winners early, keep losers", "Cashes a 15% gain, holds a −30% stock"], ["Anchoring", "Stuck on a reference number", "'I will sell when it gets back to my purchase price'"], ["Overconfidence", "Overrating own skill", "Frequent trading, concentrated bets"], ["Herding", "Following the crowd", "Buys at the peak because others did"], ["Mental accounting", "Treating money in separate boxes", "Spends a bonus freely; keeps cash while paying 14% on a loan"], ["Confirmation bias", "Seeking agreeing evidence", "Reads only bullish news"], ["Recency bias", "Over-weights recent events", "Chases last year's best fund"], ["Regret aversion", "Avoids decisions that may cause regret", "Does nothing"], ["Endowment effect", "Over-values what you own", "Refuses to sell inherited shares"], ["Status-quo bias", "Prefers existing choices", "Never rebalances"]], [0.2, 0.38, 0.42]),
("h", "Chapter 17: Behavioural finance in practice"),
("ul", ["**Know the client** through conversation, not only a questionnaire: past reactions to losses reveal real risk tolerance.", "**Agree rules in calm times**: written investment policy, rebalancing bands, a cooling-off period before big changes.", "**Automate**: SIPs and auto-rebalancing remove emotion.", "**Reframe**: show long-term probability of loss, not daily moves; show real returns after inflation.", "**Separate goals into buckets** (mental accounting used constructively).", "**Keep a decision journal** and review after a few months.", "**Educate on market history** and set expectations: volatility is the price of return."]),
("co", "warn", "Exam trap", "**Disposition effect** = sell winners early, hold losers. **Anchoring** = stuck on an irrelevant number. An adviser's duty is to **counsel**, not to follow a panicking client's order blindly. Behavioural bias is not a sign of stupidity."),
])

U6 = dict(n=6, title="Comprehensive financial advice", w=30,
overview="Everything put together: the regulations that govern advisers, risk profiling, comparing products across categories after tax, and three worked case studies in the style of the exam.",
focus=["State the key SEBI Investment Advisers rules.", "Build a risk profile from capacity and tolerance.", "Compare products on return, risk, liquidity and tax.", "Solve case studies step by step."],
chapter=[
("st", "Three families, one adviser", "On Monday Meera sees a **young couple** starting out, on Wednesday a **pre-retiree** worried about his corpus, on Friday a **business owner** with irregular income. \"The tools are the same,\" she tells her intern. \"The **answers** are different, because the people are different. That is what advice means.\""),
("h", "Regulation of investment advisers"),
("tbl", [["Topic", "Rule (SEBI Investment Advisers Regulations, 2013 as amended)"], ["Registration", "Individuals and firms offering investment advice for a fee must be registered with SEBI as investment advisers"], ["Qualification", "Professional qualification and NISM certification (X-A and X-B), plus experience as specified"], ["Fee modes", "**Fixed fee** or **assets under advice (AUA)** basis. For individual and HUF clients, the fee is capped (₹1.51 lakh per family per year for the fixed fee in the 2025 revision); AUA fees are capped at 2.5% of AUA; advisers may not charge both together"], ["Segregation", "Advisory and distribution services must be kept separate: an adviser cannot receive distribution fees from the same client's investments and a family must not be served by both arms"], ["Client agreement", "Written agreement; fees; no conflicts hidden; services listed"], ["Risk profiling and suitability", "Mandatory: advice must suit the client's risk profile, goals and needs"], ["Disclosure and records", "Disclose conflicts; keep records for 5 years"], ["Prohibited", "Assured returns, advice without risk profiling, front-running, sharing client data"]], [0.2, 0.8]),
("co", "warn", "Check the latest", "SEBI revised the fee caps, deposit and net-worth rules in 2025. Confirm the current numbers in SEBI's circular before advising."),
("h", "Risk profiling"),
("p", "**Risk capacity** is what the client **can afford to lose** (income stability, savings, dependants, time horizon, liabilities). **Risk tolerance** (willingness) is what the client **can stomach emotionally**. The **lower of the two** drives the portfolio. A questionnaire gives a score; the conversation tests it."),
("ex", "Mapping scores", f"Meera rates the business owner: capacity {CAP}/10 (strong cash flow but irregular income), tolerance {TOL}/10 (hated the 2020 fall). Risk profile is set at **{min(CAP, TOL)}/10**, a moderate profile, so the equity share must be moderate even though the owner could afford more risk."),
("h", "Comparing products across categories"),
("p", "Compare investments on **return, risk, liquidity, safety of capital, tax and cost**, always after tax and inflation."),
("ch", "Post-tax return for a 30% slab investor (% a year)", "bar", ["Bank FD", "Debt fund", "Equity fund (long-term)", "PPF"], [["Pre-tax return (%)", GROSS_R], ["Post-tax return (%)", POSTR]], "FD and debt-fund interest is taxed at 31.2% (30% plus cess); PPF returns are tax-free; long-term equity gains carry 12.5% plus cess (the ₹1.25 lakh yearly exemption is ignored here). Rates are illustrative; PPF rate resets quarterly.", "", "% a year"),
("tbl", [["Category", "Return", "Risk", "Liquidity", "Tax (summary)"], ["Savings, FD", "Low", "Low", "High", "Slab rate"], ["Government bonds, PPF", "Low to medium", "Low", "PPF locked 15 years", "PPF tax-free"], ["Debt funds", "Medium", "Interest-rate and credit risk", "T+1 or T+2", "Slab rate"], ["Equity funds", "High", "High", "T+2", "20% / 12.5%"], ["Gold", "Medium", "Medium", "High", "24-month rule"], ["Real estate", "Medium", "Medium", "Low", "24-month rule"], ["Insurance-linked", "Low to medium", "Varies", "Surrender penalty", "Check product rules"]], [0.22, 0.16, 0.24, 0.18, 0.2]),
("h", "Case study 1: the young couple"),
("p", "**Aman (28) and Zoya (27)**: combined income ₹14 lakh, expenses ₹6 lakh, ₹3 lakh in savings, no insurance, goal: a house in 7 years (₹30 lakh down payment) and a child in 3 years."),
("ul", ["**Step 1, protect**: ₹1 crore term cover each; ₹10 lakh family floater with a super top-up; emergency fund of 6 months' expenses (₹3 lakh).", "**Step 2, goals**: house down payment in 7 years needs **₹30 lakh**. At 11% a year the required SIP is about **₹23,700 a month**. Child's education starts later.", "**Step 3, asset allocation**: long horizon and young: **70% equity, 20% debt, 10% gold** for long-term savings; short-term goals in debt.", "**Step 4, tax**: compare regimes; likely new regime."]),
("h", "Case study 2: the pre-retiree"),
("p", "**Mr Shetty (57)**: corpus ₹1.8 crore, expenses ₹7 lakh a year, retire at 60, no health cover beyond office."),
("ul", [f"**Gap**: at 6% inflation expenses at 60 will be about ₹{inr(7e5*1.06**3)} a year. Paying them (rising 6%) for 30 years from a corpus earning 8% needs about **₹{inr(sum(7e5*1.06**3*1.06**k/1.08**k for k in range(30)))}**. His ₹1.8 crore grows at 8% to about **₹{inr(1.8e7*1.08**3)}** by 60, which meets the need only just, so there is no room for a big shock.", "**Buy personal health cover now** (retired cover costs far more, and claims after pre-existing disease waiting periods).", "**Shift towards safety**: 35% equity, ₹55% debt, 10% gold; keep **3 years of expenses** in safe assets (bucket approach).", "**Income plan**: SCSS (age 60+), SWP from debt/hybrid funds, NPS annuity as needed. Avoid a single annuity with all money.", "**Estate**: make a will and name nominees."]),
("h", "Case study 3: the business owner"),
("p", "**Rahul (42)**: irregular income, ₹40 lakh business loan, ₹25 lakh in investments, one dependent mother."),
("ul", ["**Big risks**: income irregularity and key-person risk. Build **12 months of emergency fund**; buy **term and critical illness** cover; a **personal accident** policy.", "**Allocation**: moderate: 55% equity, 30% debt, 15% gold. Keep business and personal money separate.", "**Debt**: a prepayment of the 14% loan beats a 9% investment: guaranteed return.", "**Tax**: business expenses and presumptive taxation options; keep records."]),
("ch", "Suggested asset allocations (%)", "bar", ["Equity", "Debt", "Gold"], [["Young couple", ALLOC["Young couple"]], ["Pre-retiree", ALLOC["Pre-retiree"]], ["Business owner", ALLOC["Business owner"]]], "The same tools, three answers. Allocation follows the horizon, capacity and tolerance, not a fashion.", "", "% of long-term portfolio"),
("h", "A six-step process you can recite"),
("fl", "The adviser's loop", ["Understand the client and agree scope", "Gather data and risk profile", "Analyse gaps", "Recommend a written plan", "Implement and document", "Monitor and review"]),
("co", "warn", "Exam trap", "**Risk profile = the lower of capacity and tolerance.** **Insurance first**, then goals. **Advisory and distribution** must be kept separate. Always compare returns **after tax and inflation**."),
])
