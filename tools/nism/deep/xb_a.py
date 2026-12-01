# NISM X-B, modules 1-3 (units 1-3). Original explanations and stories written for UpperCrust Academy.
import math
R = lambda xs, f: [round(f(x), 2) for x in xs]
def inr(x):
    x = int(round(x)); s = str(abs(x)); h = s[-3:]; r = s[:-3]
    while r: h = r[-2:] + "," + h; r = r[:-2]
    return ("-" if x < 0 else "") + h
# ---- insurance need (income replacement) ----
def pv_annuity(c, g, r, n): return c * (1 - ((1 + g) / (1 + r)) ** n) / (r - g)
INCOME = 18e5; SHARE = .70; HLV = pv_annuity(INCOME * SHARE, .05, .08, 25)
LIAB = 40e5; GOALS = 60e5; ASSETS = 25e5
REPL = pv_annuity(8e5, .05, .08, 10)   # family living costs for 10 years
NEED = REPL + LIAB + GOALS - ASSETS      # needs-method cover
# ---- retirement ----
AGE0, RET, LIFE = 35, 60, 90
EXP0 = 6.0e5; INF = .06; PRE = .12; POST = .08
EXP_AT_RET = EXP0 * (1 + INF) ** (RET - AGE0)
CORP = sum(EXP_AT_RET * (1 + INF) ** k / (1 + POST) ** k for k in range(LIFE - RET))
i_ = PRE / 12; n_ = (RET - AGE0) * 12
SIP = CORP * i_ / (((1 + i_) ** n_ - 1) * (1 + i_))
# corpus run-down in retirement
def run():
    bal = CORP; out = []; w = EXP_AT_RET
    for k in range(LIFE - RET + 1):
        out.append(round(bal / 1e7, 2)); bal = (bal - w) * (1 + POST); w *= 1 + INF
        if bal < 0: bal = 0
    return out
RUN = run()
# ---- tax: new vs old regime, salaried 15 lakh ----
def new_tax(inc):
    sl = [(4e5, 0), (8e5, .05), (12e5, .10), (16e5, .15), (20e5, .20), (24e5, .25), (1e18, .30)]
    t = 0; lo = 0
    for hi, r in sl:
        if inc > lo: t += (min(inc, hi) - lo) * r
        lo = hi
    if inc <= 12e5: t = 0          # rebate keeps tax nil up to 12 lakh of taxable income
    return t * 1.04
def old_tax(inc):
    sl = [(2.5e5, 0), (5e5, .05), (10e5, .20), (1e18, .30)]
    t = 0; lo = 0
    for hi, r in sl:
        if inc > lo: t += (min(inc, hi) - lo) * r
        lo = hi
    if inc <= 5e5: t = 0
    return t * 1.04
GROSS = [8, 12, 15, 20, 30]
NEWT = [round(new_tax(g * 1e5 - 75000) / 1e5, 2) for g in GROSS]
OLDT = [round(old_tax(g * 1e5 - 50000 - 150000 - 25000 - 50000 - 200000 if g * 1e5 - 50000 - 425000 > 0 else 0) / 1e5, 2) for g in GROSS]

U1 = dict(n=1, title="Risk management and insurance planning", w=17,
overview="How an adviser finds, measures and transfers risk: the principles of insurance, how much life cover is needed, life and non-life products, and what to check before recommending a policy.",
focus=["Apply the principles of insurance.", "Estimate life cover with the human life value and needs methods.", "Compare term, endowment, ULIP and annuity.", "Compare health, motor, property and personal accident cover."],
chapter=[
("st", "The Mehtas, five years on", "Neha and Karan Mehta are back to see Meera. Anaya is now 8. Karan's business is growing; Neha's salary has doubled. Meera opens with a question that surprises them: \"If either of you were gone tomorrow, **who pays the EMI and the school fees**?\" They look at each other. The next two hours are about answering that."),
("h", "Chapter 1: Basics of insurance"),
("p", "**Risk management** has four steps: **identify** risks, **measure** them, **treat** them (avoid, reduce, retain or **transfer**) and **review**. Insurance is the transfer tool: a pool of people pay small premiums so that the few who suffer a loss are paid."),
("tbl", [["Principle", "Meaning", "Example"], ["Insurable interest", "You must stand to lose financially if the event occurs", "You cannot insure a stranger's life"], ["Utmost good faith", "Both sides disclose all material facts", "Hiding a heart condition can void the claim"], ["Indemnity", "Pay no more than the actual loss (non-life)", "A ₹4 lakh car is not paid ₹6 lakh"], ["Subrogation", "After paying, the insurer takes over the insured's rights against the one who caused the loss", "Insurer recovers from the other driver"], ["Contribution", "Two insurers share one loss", "Two health policies split a claim"], ["Proximate cause", "The nearest effective cause of loss decides coverage", "A fire after an earthquake: which is the cause?"]], [0.2, 0.45, 0.35]),
("co", "gold", "Life insurance is not indemnity", "A life cover is a **fixed sum on death**, not repayment of a loss. Life cover can be bought for a larger amount than the loss; **non-life** policies are indemnity contracts."),
("h", "How much life cover?"),
("p", "Two methods. **Human life value (HLV)**: the present value of the income your family would lose. **Needs analysis**: add up liabilities and future goals, then subtract existing assets."),
("ex", "Karan's cover", f"Karan earns ₹{inr(INCOME)} a year and spends 30% on himself, so his family relies on 70% = ₹{inr(INCOME*SHARE)}. Income grows 5% a year for 25 years; discount rate 8%. **HLV** = **₹{inr(HLV)}**. **Needs method**: family living cost ₹8 lakh a year for 10 years (present value ₹{inr(REPL)}) + home loan ₹{inr(LIAB)} + goals ₹{inr(GOALS)} − existing investments ₹{inr(ASSETS)} = **₹{inr(NEED)}**. The two methods bracket the answer (₹{NEED/1e7:.2f} crore to ₹{HLV/1e7:.2f} crore). Meera recommends a pure **term cover of ₹2 crore** now, bought while Karan is young and healthy, and a review every five years."),
("h", "Chapter 2: Features of life insurance products"),
("tbl", [["Product", "What it does", "Cost / return", "Suits"], ["Term plan", "Pays a sum only if death occurs within the term", "Lowest premium; no maturity benefit (unless return-of-premium)", "Income protection"], ["Whole life", "Cover for life", "Costlier", "Estate or legacy"], ["Endowment", "Death cover plus a maturity benefit", "Low returns, often 4% to 6%", "Disciplined savers"], ["Money-back", "Pays periodic survival benefits", "Low", "Cash-flow needs"], ["ULIP", "Insurance plus market-linked investment", "Charges on premium, fund management, mortality; 5-year lock-in", "Long-term investors who understand charges"], ["Annuity", "Pays regular income for life or a term", "Fixed pension", "Retirees"]], [0.15, 0.32, 0.31, 0.22]),
("ul", ["**Riders**: critical illness, accidental death, waiver of premium, at extra cost.", "A **free-look period** lets the buyer cancel within a set time of receiving the policy.", "**Surrender value** is paid if the policy is cancelled early; early surrender in the first years is heavily penalised.", "**Tax**: premiums may qualify for deduction under the old regime; the death benefit is generally tax-free; maturity proceeds are tax-free only if conditions (such as the premium-to-cover ratio and annual premium limits) are met. Check the current Income-tax Act 2025 provisions."]),
("h", "Chapter 3: Features of non-life insurance products"),
("tbl", [["Cover", "Key features"], ["Health", "Indemnity for hospital costs. Individual or **family floater**. **Super top-up** covers costs above a deductible cheaply. Watch **waiting periods**, **sub-limits**, **co-pay**, room-rent caps and **restoration**"], ["Critical illness", "Pays a **fixed sum** on diagnosis of listed illnesses; not indemnity"], ["Motor", "**Third-party** cover is compulsory by law; add **own-damage** and **no-claim bonus**"], ["Home / property", "Fire and allied perils on structure and contents"], ["Personal accident", "Lump sum for death, disability from an accident"], ["Travel, liability", "Trip risks; legal liability"]], [0.22, 0.78]),
("ul", ["IRDAI rules cap **pre-existing disease** waiting periods and set a **moratorium** (after which claims cannot be rejected for non-disclosure, except fraud); check the current limits, currently about 3 years and 5 years respectively.", "Do **not** buy health cover as an investment; buy it as a base-level protection, with a **super top-up** for catastrophe."]),
("ch", "Cover gap for the Mehtas (₹ lakh)", "bar", ["Life cover needed", "Life cover held", "Health cover needed", "Health cover held"], [["₹ lakh", [200, 50, 30, 10]]], "The Mehtas hold ₹50 lakh of endowment cover and ₹10 lakh of health cover. The gap is large and cheap to fix with a term plan and a super top-up.", "", "₹ lakh"),
("co", "warn", "Exam trap", "**Indemnity** applies to non-life; life cover pays a **fixed sum**. **Term** gives pure protection; **endowment and ULIP** mix insurance with saving and cost more. Buying more life cover than **insurable interest** supports is not allowed."),
])

U2 = dict(n=2, title="Retirement planning", w=20,
overview="Sizing the retirement corpus, saving towards it and paying out from it. Covers EPF, PPF, NPS (including the 2025 exit rules), annuities, withdrawals, longevity risk and the effect of inflation.",
focus=["Compute the retirement corpus and SIP needed.", "Compare EPF, PPF, NPS, annuity and SCSS.", "Apply the NPS exit rules.", "Plan withdrawals and manage longevity and healthcare risks."],
chapter=[
("st", "The 35-year-old who wants to stop at 60", f"Karan: \"I want to retire at 60 and travel.\" Meera does not ask for a number; she asks for a lifestyle. \"Today it costs ₹{inr(EXP0)} a year. At 6% inflation, in 25 years the same life costs **₹{inr(EXP_AT_RET)}** a year.\" Karan goes quiet."),
("h", "Chapter 4: Retirement planning basics"),
("fl", "The retirement plan", ["Years to retirement and retired years", "Today's expenses and inflation", "Expenses at retirement", "Corpus needed", "Savings (SIP) needed", "Review each year"]),
("p", "The **corpus** must fund expenses that **grow with inflation** for 25 to 30 or more years after retirement while the balance still earns something. Because inflation hurts retirees most, the plan uses **real return**: (1 + nominal) ÷ (1 + inflation) − 1."),
("ex", "Karan's corpus and SIP", f"Retire at {RET}, plan to age {LIFE} (30 years). Expenses at retirement ₹{inr(EXP_AT_RET)}, rising 6%; the corpus earns **{POST*100:.0f}%** after retirement. Corpus needed = present value of 30 years of growing withdrawals = **₹{CORP/1e7:.2f} crore**. To build it in 25 years at {PRE*100:.0f}%, the monthly SIP is **₹{inr(SIP)}**."),
("ch", "How the corpus runs down in retirement (₹ crore, no top-ups)", "line", list(range(len(RUN))), [["Corpus left at the start of each year", RUN]], f"Start with ₹{CORP/1e7:.1f} crore at 60. Withdrawals rise with inflation. It reaches zero at about age 90, exactly as planned. If returns are 2% lower, the money runs out years earlier.", "Years after retirement", "Corpus (₹ crore)"),
("h", "Chapter 5: Retirement products"),
("tbl", [["Product", "Features", "Note"], ["EPF", "Employer and employee contribute from salary; interest declared yearly; tax benefits within limits", "Compulsory for covered employees"], ["PPF", "15-year lock-in; 7.1% in Oct-Dec 2026 (rate reset quarterly); extend in blocks of 5 years", "Ceiling ₹1.5 lakh a year"], ["NPS", "Low-cost market-linked pension; Tier I locked till 60", "Equity, corporate bond, G-sec and alternative choices"], ["Annuity", "Insurer pays pension for life or a term in exchange for a lump sum", "Locks money; inflation erodes it"], ["SCSS", "For seniors (60+), 8.2% in Oct-Dec 2026 (reset quarterly); 5 years", "Limit applies"], ["Mutual funds (SWP)", "Systematic withdrawals from debt/hybrid funds", "No guarantee"]], [0.16, 0.54, 0.3]),
("co", "gold", "NPS exit rules (non-government subscribers)", "From December 2025, a **non-government** subscriber may take **up to 80% as a lump sum** and must put **at least 20% into an annuity**, when the corpus is more than ₹12 lakh (smaller corpora can be taken more freely). The exit age is raised to **85**. **Government** subscribers keep the earlier 60:40 rule. Check the PFRDA notice for the latest."),
("h", "Chapter 6: Miscellaneous aspects"),
("ul", ["**Longevity risk**: living longer than the money lasts. Plan to age 90 or beyond.", "**Healthcare costs** rise faster than general inflation; keep health cover for life.", "**Sequence risk**: a market fall early in retirement does lasting damage, so keep **2 to 3 years of expenses** in safe assets (the **bucket approach**: cash, income, growth).", "**Safe withdrawal rate**: withdrawing about 4% of the starting corpus (adjusted for inflation) is a rule of thumb for long horizons, but it needs to be tested for Indian inflation.", "**Reverse mortgage**: a senior borrows against the home and receives regular payments; the loan is repaid from the sale of the house after death.", "**Pension from the employer** and **Atal Pension Yojana** for the unorganised sector."]),
("co", "warn", "Exam trap", "A retirement plan must use **inflation-adjusted** expenses. **Annuity** provides lifelong income but is **not inflation-linked**. **NPS** money cannot be fully withdrawn at exit for non-government subscribers, **20% must be annuitised** (when corpus exceeds ₹12 lakh)."),
])

U3 = dict(n=3, title="Taxation", w=13,
overview="Income tax for the adviser: slabs under both regimes, the rebate, capital gains, tax on debt, equity and other products, and special cases. Figures reflect FY 2026-27 under the Income-tax Act, 2025.",
focus=["Compute tax under the new and old regimes.", "Apply capital gains rules.", "Tax debt, equity, gold and property returns.", "Handle special cases such as senior citizens and NRIs."],
chapter=[
("st", "Karan's bonus", "Karan gets a ₹5 lakh bonus and asks, \"How much do I keep?\" Meera: \"Tax is not a surprise bill. It is a **design choice**: which regime, which product, how long you hold. Choose well and you keep more of every rupee.\""),
("h", "Chapter 7: Concepts of taxation"),
("ul", ["**Heads of income**: salary, house property, business or profession, capital gains, other sources.", "**Residential status** (resident, non-resident, resident but not ordinarily resident) decides what is taxed in India.", "**Tax year**: the previous year's income is taxed in the following assessment year, now called the **tax year**.", "**Cess**: 4% on tax. Surcharge applies at high incomes."]),
("tbl", [["New regime slab (default)", "Rate"], ["Up to ₹4,00,000", "Nil"], ["₹4,00,001 to ₹8,00,000", "5%"], ["₹8,00,001 to ₹12,00,000", "10%"], ["₹12,00,001 to ₹16,00,000", "15%"], ["₹16,00,001 to ₹20,00,000", "20%"], ["₹20,00,001 to ₹24,00,000", "25%"], ["Above ₹24,00,000", "30%"]], [0.62, 0.38]),
("p", "Under the **new regime** a **rebate** makes tax nil up to taxable income of ₹12 lakh (for salaried people this means about ₹12.75 lakh with the ₹75,000 standard deduction). Most deductions are not allowed. The **old regime** has slabs of 0, 5%, 20% and 30% with deductions (80C up to ₹1.5 lakh, health insurance, NPS extra ₹50,000, home-loan interest up to ₹2 lakh)."),
("ch", "Tax payable (₹ lakh) at different gross salaries", "bar", ["₹8L", "₹12L", "₹15L", "₹20L", "₹30L"], [["New regime", NEWT], ["Old regime (with ₹4.25 lakh of deductions)", OLDT]], "For most salaried people the new regime now gives lower tax unless deductions are very large. The adviser should compute both each year.", "Gross salary", "Tax (₹ lakh)"),
("ex", "₹15 lakh salary", f"New regime: taxable = 15,00,000 − 75,000 = 14,25,000. Tax = 5% × 4,00,000 + 10% × 4,00,000 + 15% × 2,25,000 = 20,000 + 40,000 + 33,750 = 93,750; with cess ₹{inr(new_tax(14.25e5))}. Old regime with ₹1.5L (80C) + ₹25,000 (health) + ₹50,000 (NPS) + ₹2L (home-loan interest) deductions: taxable = 15,00,000 − 50,000 − 4,25,000 = 10,25,000; tax with cess ₹{inr(old_tax(10.25e5))}. **New regime wins by about ₹{inr(old_tax(10.25e5)-new_tax(14.25e5))}.**"),
("h", "Chapter 8: Capital gains"),
("tbl", [["Asset", "Short-term", "Long-term"], ["Listed equity, equity mutual funds", "Up to 12 months: **20%**", "More than 12 months: **12.5%** on gains above ₹1.25 lakh a year"], ["Unlisted shares, immovable property, gold", "Up to 24 months: taxed at slab rate", "More than 24 months: **12.5%**"], ["Debt mutual funds (bought after 1 April 2023) and market-linked debentures", "Taxed as per slab rate regardless of holding", "Not applicable"], ["Listed bonds", "Up to 12 months: slab rate", "More than 12 months: 12.5%"]], [0.38, 0.28, 0.34]),
("ul", ["**Loss set-off**: short-term loss can be set off against short- or long-term gain; long-term loss only against long-term gain; unused capital losses carry forward 8 years.", "**Exemptions** exist for reinvesting gains from a residential house in another house or in specified bonds, within limits.", "**Cost of acquisition** for shares bought before 31 January 2018 is the higher of cost and fair value on that date (grandfathering)."]),
("h", "Chapters 9 to 12: Income from other sources and products"),
("ul", ["**Interest** on savings, FDs, bonds and recurring deposits is taxed at the slab rate; **TDS** applies above thresholds (a Form 15G/15H can avoid it for those below the taxable limit).", "**Dividends** are taxed at the slab rate; TDS applies above ₹10,000 a year per company.", "**Gold**: physical gold and gold ETFs follow the 24-month rule; **sovereign gold bond** interest is taxable but redemption at maturity is tax-free for individuals.", "**Real estate**: rent is house-property income with a 30% standard deduction; sale is capital gain with holding period 24 months.", "**Insurance and pension**: see the product-specific rules; the NPS employer contribution gets a special deduction."]),
("h", "Chapter 13: Special cases"),
("ul", ["**Senior citizens** get higher basic exemption in the old regime and higher TDS thresholds on interest.", "**NRIs** are taxed only on income from India; TDS on capital gains is higher; **DTAA** may reduce tax.", "**HUF** is a separate taxpayer with its own limits.", "**Clubbing**: income from assets gifted to a spouse or minor child is added to the donor's income (with exceptions)."]),
("co", "warn", "Exam trap", "**Debt fund** gains bought after 1 April 2023 are taxed at **slab rate**. **Equity LTCG** has a **₹1.25 lakh** exemption each year. **STCG on equity is 20%**. Rates change with each Budget: confirm before advising."),
])
