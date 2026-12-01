# NISM X-A, units 9-12. Original explanations and stories written for UpperCrust Academy.
# ---- figures computed here so text and charts always agree ----
def hlv(income, share, g, r, n): c = income * share; return c * (1 - ((1 + g) / (1 + r)) ** n) / (r - g)
HLV = hlv(18e5, .7, .06, .09, 25)
EXP0, YRS_TO_RET, YRS_RET = 7.2e5, 29, 25
EXP_RET = EXP0 * 1.06 ** YRS_TO_RET
CORPUS = sum(EXP_RET * 1.06 ** k / 1.08 ** k for k in range(YRS_RET))
i_, n_ = .12 / 12, YRS_TO_RET * 12
SIP = CORPUS * i_ / (((1 + i_) ** n_ - 1) * (1 + i_))
def path():
    out = []; bal = 0.0
    for y in range(YRS_TO_RET + 1):
        out.append(round(bal / 1e7, 2)); bal = bal * 1.12 + SIP * 12 * (1 + .12 * 6.5 / 12) if False else bal * 1.12 + sip_year()
    return out
def sip_year(): return sum(SIP * (1 + i_) ** (12 - m) for m in range(12))
def life_path():
    pts, bal = [], 0.0
    for y in range(YRS_TO_RET): pts.append(round(bal / 1e7, 2)); bal = bal * 1.12 + sip_year()
    bal = CORPUS
    for k in range(YRS_RET + 1):
        pts.append(round(max(bal, 0) / 1e7, 2)); bal = (bal - EXP_RET * 1.06 ** k) * 1.08 if k < YRS_RET else 0
    return pts
LP = life_path(); AGES = [31 + k for k in range(len(LP))]
def taxd(g):
    ti = g - 75000; sl = [(4e5, 0), (8e5, .05), (12e5, .10), (16e5, .15), (20e5, .20), (24e5, .25), (1e12, .30)]; t = 0; prev = 0
    for up, rt in sl:
        if ti > prev: t += (min(ti, up) - prev) * rt
        prev = up
    t = 0 if ti <= 12e5 else min(t, ti - 12e5); return t * 1.04
SAL = [8, 12, 13, 15, 18, 20, 25, 30, 40]
f1 = lambda x: f"{x / 1e5:.1f}"

U9 = dict(n=9, title="Insurance planning", w=10,
overview="Insurance is the shield under every plan. Why a risk is insurable, the life and non-life products, ULIPs, and the two ways to decide how much life cover a family needs.",
focus=["List what makes a risk insurable.", "Compare term, endowment, whole life, money-back and ULIP.", "Know health, motor, home and personal accident cover.", "Compute cover using income replacement and need-based methods."],
chapter=[
("st", "The unplanned Tuesday", "Karan's friend, 38, had a heart attack. The family had a fixed deposit and a home loan. Meera does not tell the story to scare the Mehtas. \"Insurance has one job: **if the earner is gone or hospitalised, the plan keeps running**. It is not an investment. It is a **seat belt**.\""),
("h", "What makes a risk insurable?"),
("ul", ["**Many similar exposures** so the insurer can pool risk.", "**A definite, measurable loss** at a known time and place.", "**Accidental**: not planned or caused by the insured.", "**Not catastrophic** for the whole pool at once.", "**Affordable premium** relative to the loss.", "**Insurable interest**: you must stand to lose something if the event occurs."]),
("h", "Steps in insurance planning"),
("fl", "Plan the cover", ["Identify risks", "Measure the loss", "Choose cover and insurer", "Check exclusions and claims record", "Review every few years"]),
("h", "Life insurance products"),
("tbl", [["Product", "What you get", "Notes"], ["Term plan", "Sum assured on death during the term; nothing on survival (unless return-of-premium)", "Pure protection; cheapest per rupee of cover; the base of any plan"], ["Whole life", "Cover for the whole life", "Costlier; modest returns"], ["Endowment", "Sum assured on death or maturity, with bonuses", "Savings plus cover; low return"], ["Money-back", "Periodic payouts plus sum assured", "Cash flow at set times; low return"], ["ULIP", "Cover plus investment in funds of your choice", "Charges (premium allocation, fund management, mortality); 5-year lock-in; switches allowed"], ["Pension / annuity plan", "Regular income after retirement", "Locks money for a long time"]], [0.2, 0.42, 0.38]),
("ch", "Cover versus cost: why a term plan comes first (illustrative annual premium for a healthy 30-year-old, ₹1 crore cover)", "bar", ["Term plan", "Endowment-type plan (for similar cover)"], [["Annual premium (₹ thousand)", [11, 400]]], "Illustrative magnitudes only. Mixing cover with saving gives far less cover per rupee. Buy term for protection and invest the difference.", "", "₹ thousand a year"),
("p", "**Riders** add cover (accidental death, critical illness, waiver of premium) at a small cost. Policies carry a **free-look period** (30 days) to cancel after reading the terms. After three years an insurer generally cannot reject a claim on grounds of non-disclosure unless fraud is proved. **ULIP tax**: the maturity amount is exempt only if the total annual premium on such policies is within ₹2.5 lakh; the sum assured must also be at least 10 times the annual premium."),
("h", "Non-life insurance"),
("tbl", [["Cover", "Key points"], ["Health", "Indemnity cover for hospital costs: individual and **family floater**, **top-up and super top-up**, **critical illness** (lump sum on diagnosis). Watch **waiting periods**, sub-limits, co-pay, room-rent limits, pre-existing disease clauses."], ["Motor", "**Third-party liability** is compulsory; own-damage cover is optional"], ["Home", "Fire, theft and natural calamity cover for the building and contents"], ["Travel", "Medical emergencies, baggage and trip delays abroad"], ["Personal accident", "Lump sum or income on accidental death or disability"]], [0.2, 0.8]),
("p", "From **22 September 2025**, GST was removed from individual life and health insurance premiums. Check the latest rate before quoting premiums."),
("h", "How much life cover?"),
("p", "**Income replacement (human life value)**: the present value of the earner's future income that goes to the family, after personal expenses. **Need-based approach**: add up the family's actual needs and subtract what already exists."),
("ex", "Human life value", f"Karan earns ₹18 lakh a year, 25 working years left. He spends 30% on himself, so the family's share is ₹12.6 lakh. Income grows 6% a year and the discount rate is 9%. HLV = 12.6 × [1 − (1.06 ÷ 1.09)²⁵] ÷ (0.09 − 0.06) = about **₹{HLV / 1e7:.2f} crore**."),
("ex", "Need-based", "Loans ₹38 lakh + Anaya's education ₹40 lakh + family living expenses ₹120 lakh + final expenses ₹5 lakh = **₹203 lakh**. Existing resources: FD and funds ₹14 lakh + current cover ₹50 lakh = ₹64 lakh. **Additional cover needed ≈ ₹139 lakh**."),
("ch", "The protection gap (₹ lakh)", "bar", ["Family needs", "Resources and existing cover", "Gap to insure"], [["₹ lakh", [203, 64, 139]]], "A need-based calculation shows exactly how much new term cover to buy.", "", "₹ lakh"),
("co", "warn", "Exam trap", "A **ULIP is not a mutual fund**, and **endowment** is not 'insurance plus a better return'. Compare on **cover per rupee** and **net return after all charges**."),
])

U10 = dict(n=10, title="Retirement planning", w=10,
overview="Working backwards from the day work stops: estimating the corpus, the savings needed to build it, and the products (EPF, gratuity, NPS, PPF, annuities and more) that carry the money, including the December 2025 NPS exit changes.",
focus=["Explain the retirement planning process.", "Estimate a corpus by income replacement and expense methods.", "Know mandatory and voluntary retirement products.", "State the 2025 NPS exit rules for non-government subscribers."],
chapter=[
("st", "Neha at 60", "Neha says, \"I'll sort retirement later.\" Meera pulls out a calculator. \"At 60, you may live another 25 to 30 years with **no salary**. Every year you postpone, you must save more. Let's see the number.\""),
("fl", "Retirement planning process", ["Set retirement age and lifestyle", "Estimate future expenses", "Find the corpus needed", "Compare with existing savings", "Choose products and monthly saving", "Review every year"]),
("h", "Estimating the corpus"),
("ul", ["**Income replacement method**: assume you need a percentage (often 60% to 80%) of your last income.", "**Expense protection method**: estimate today's retirement expenses, inflate them to the retirement date, then work out how much capital funds them."]),
("ex", f"Neha's number", f"Couple's expenses today ₹7.2 lakh a year (₹60,000 a month). With 6% inflation and 29 years to go, the first year of retirement costs ₹7.2 lakh × 1.06²⁹ = **₹{EXP_RET / 1e5:.1f} lakh**. Funding 25 years of rising expenses while the corpus earns 8% needs about **₹{CORPUS / 1e7:.1f} crore**. Saving for 29 years at 12% requires about **₹{SIP:,.0f} a month**."),
("ch", "Build up, then draw down: the life of a retirement corpus (₹ crore)", "line", AGES, [["Corpus (₹ crore)", LP]], "Illustrative. The corpus rises while Neha saves, peaks at retirement (age 60), then falls as it pays inflation-linked expenses.", "Age", "Corpus (₹ crore)"),
("p", "The three levers: **save more**, **start earlier**, **earn more** (take appropriate equity risk while young). Inflation and longevity are the two enemies, so a plan should assume a **long life** and **rising costs**."),
("h", "Mandatory schemes"),
("tbl", [["Scheme", "Key points"], ["EPF", "Employee and employer each contribute 12% of basic pay; interest declared yearly (8.25% in recent years); tax benefits on contribution and maturity subject to limits"], ["Gratuity", "Paid by employer after 5 years of continuous service; tax-free up to ₹20 lakh"], ["EPS", "Pension from the employer's contribution after 10 years of service, from age 58"]], [0.2, 0.8]),
("h", "Voluntary schemes"),
("tbl", [["Product", "Key points"], ["NPS", "Market-linked pension account run by PFRDA. Tier I (retirement, restricted withdrawals) and Tier II (flexible). Choose asset mix (equity, corporate bonds, government securities) or auto-choice that reduces equity with age. Extra tax deduction of ₹50,000 (old regime); employer contribution deduction in both regimes."], ["PPF", "15-year, tax-free, government-backed; extendable in blocks of 5 years"], ["Mutual funds and SWP", "Build a corpus; withdraw regularly through an SWP"], ["Insurance pension plans", "Deferred or immediate annuity plans"], ["SCSS (age 60+)", "Quarterly interest, up to ₹30 lakh"], ["Reverse mortgage", "Age 60+ homeowner gets regular payments against the house; loan is repaid from the sale after death or when the owner leaves; the owner keeps living in the house"]], [0.24, 0.76]),
("h", "NPS exit rules (changed in December 2025)"),
("tbl", [["Subscriber", "At normal exit"], ["Non-government, corpus over ₹12 lakh", "Up to **80% lump sum**; **at least 20%** must buy an annuity (earlier 40%)"], ["Non-government, ₹8 to ₹12 lakh", "Up to ₹6 lakh lump sum, the rest through systematic withdrawal or annuity"], ["Non-government, up to ₹8 lakh", "100% lump sum allowed"], ["Government employees", "The earlier 60% lump sum and 40% annuity split continues"], ["Exit age", "Can defer exit up to 85 (earlier 75)"]], [0.4, 0.6]),
("h", "Annuities"),
("p", "An **annuity** converts a lump sum into regular income. Types include **life annuity** (stops at death), **annuity with return of purchase price** (the amount goes to the nominee), **joint life** (continues for the spouse) and **fixed-period annuity**. Annuity income is taxable at slab rate. The trade-off is income security against loss of flexibility and capital."),
("co", "warn", "Exam trap", "Gratuity needs **5 years** (with limited exceptions), and the NPS 80:20 rule applies to **non-government** subscribers only. Retirement planning uses **inflated** expenses, not today's."),
])

U11 = dict(n=11, title="Tax and estate planning", w=10,
overview="Tax in a client's plan: heads of income, the two regimes, the key deductions, capital gains and the set-off of losses; then passing wealth on: wills, nomination, trusts and why dying without a will is costly.",
focus=["Know the five heads of income and the assessee types.", "Compare the new and old tax regimes.", "Compute capital gains tax and set off losses.", "Understand the taxation of interest, dividends and mutual funds.", "Apply estate planning tools: will, nomination, gift, trust, POA."],
chapter=[
("st", "April panic", "Every March, Karan buys whatever 'saves tax'. Meera: \"**Tax planning follows the plan; it does not replace it.** A product that saves ₹30,000 of tax but locks your money for 15 years at a poor return is not a bargain.\""),
("h", "The framework"),
("p", "Income is taxed under five **heads**: **salary**, **income from house property**, **profits and gains of business or profession**, **capital gains** and **income from other sources** (interest, dividends, gifts above limits). Assessees include **individuals**, **HUFs**, firms and companies, and are classed as **resident or non-resident**. The **Income-tax Act, 2025** replaced the 1961 Act from **1 April 2026**; rates and slabs for individuals were unchanged. It refers to a single **tax year** and renumbers sections; NISM and most advisers still use the familiar numbers (80C, 80D) for benefits."),
("h", "New regime (default) for FY 2026-27"),
("tbl", [["Income slab", "Rate"], ["Up to ₹4 lakh", "Nil"], ["₹4 lakh to ₹8 lakh", "5%"], ["₹8 lakh to ₹12 lakh", "10%"], ["₹12 lakh to ₹16 lakh", "15%"], ["₹16 lakh to ₹20 lakh", "20%"], ["₹20 lakh to ₹24 lakh", "25%"], ["Above ₹24 lakh", "30%"]], [0.55, 0.45]),
("p", "A **rebate under section 87A** of up to ₹60,000 makes tax **nil for taxable income up to ₹12 lakh** (resident individuals), with relief for incomes slightly above. A **standard deduction of ₹75,000** applies to salaried people, so a salary up to ₹12.75 lakh is tax-free. Cess of 4% applies on tax."),
("ch", "Effective tax rate, new regime, salaried (before surcharge)", "line", SAL, [["Tax as % of gross salary", [round(taxd(s * 1e5) / (s * 1e5) * 100, 1) for s in SAL]]], "Nil up to ₹12.75 lakh, then a sharp climb; the average rate always stays well below the top slab.", "Gross salary (₹ lakh)", "Effective tax rate (%)"),
("tbl", [["", "New regime", "Old regime"], ["Slabs", "As above", "Nil to ₹2.5 lakh; 5% to ₹5 lakh; 20% to ₹10 lakh; 30% above"], ["Standard deduction (salaried)", "₹75,000", "₹50,000"], ["Rebate", "Up to ₹12 lakh taxable income", "Up to ₹5 lakh taxable income"], ["Deductions", "Very few (employer's NPS, family pension, etc.)", "Section 80C (₹1.5 lakh), 80D health insurance, 80CCD(1B) NPS ₹50,000, home loan interest, HRA, etc."]], [0.28, 0.32, 0.4]),
("p", "The old regime favours those who use many deductions; the new regime favours most others. A salaried person can switch each year; business owners have limits."),
("h", "Interest, dividends and capital gains"),
("tbl", [["Item", "Tax treatment"], ["Interest (FD, savings, bonds)", "Added to income, slab rate; TDS where applicable"], ["Dividends (shares and IDCW)", "Added to income, slab rate; TDS 10% above ₹10,000"], ["Listed equity and equity funds, up to 12 months", "Short-term gain at 20%"], ["Listed equity and equity funds, over 12 months", "Long-term gain above ₹1.25 lakh a year at 12.5%"], ["Property, gold, unlisted assets, over 24 months", "Long-term gain at 12.5% without indexation (a transitional option for land and buildings bought before 23 July 2024)"], ["Specified debt funds bought from 1 April 2023", "Gain at slab rate, whatever the period"]], [0.4, 0.6]),
("ex", "Capital gains", "You sell equity shares held for 18 months with a gain of ₹3,25,000. LTCG above the ₹1.25 lakh exemption = ₹2,00,000. Tax = 12.5% × 2,00,000 = **₹25,000** (plus cess)."),
("h", "Set-off and carry-forward"),
("ul", ["**Short-term capital loss** can be set off against **short-term and long-term** gains.", "**Long-term capital loss** can be set off only against **long-term** gains.", "Unabsorbed capital losses carry forward for **eight years**, if the return is filed on time.", "Capital losses cannot be set off against salary or other income."]),
("h", "Filing"),
("p", "Pay **advance tax** if the liability exceeds ₹10,000. Salaried taxpayers file by **31 July** (non-audit cases). Keep Form 16, Form 26AS and the Annual Information Statement (AIS) to match reported income."),
("h", "Estate planning"),
("p", "Your **estate** is all that you own at death. **Dying intestate** (without a will) means assets go by **personal succession law** (Hindu, Muslim, Christian or Parsi), which may not match your wishes and can cause delay and disputes. There is **no estate duty and no wealth tax** in India today."),
("tbl", [["Tool", "Key points"], ["Will", "Written declaration of who gets what; needs two witnesses; probate (court validation) is needed in some places such as Mumbai, Chennai and Kolkata; registration is optional but helpful; can be changed any time"], ["Nomination", "A nominee is generally the **custodian** who receives assets for the legal heirs; in insurance the nominee can be a beneficiary. It does not replace a will."], ["Gift", "Transfers during life; gifts from relatives are tax-free; from others above ₹50,000 a year are taxable"], ["Joint holding", "Survivor receives the asset ('either or survivor' vs 'jointly')"], ["Family settlement and trusts", "Private trust holds assets for named beneficiaries; useful for minors, special-needs dependants and control"], ["Power of attorney", "Lets someone act for you; it ends on your death"], ["Mutation", "Updating land or property records after transfer"]], [0.24, 0.76]),
("co", "warn", "Exam trap", "A **nominee is not automatically the owner** (except in insurance). A will, not nomination, decides inheritance. **Long-term** capital loss cannot be set off against **short-term** gain."),
])

U12 = dict(n=12, title="Regulatory environment and ethical issues", w=8,
overview="The rulebook for advisers: the SEBI Investment Advisers Regulations, who must register, how fees and records work, and the conduct, anti-money-laundering and complaint-redress rules that protect the client.",
focus=["Define an investment adviser and who must register.", "State qualification, deposit and fee rules.", "Know obligations and the code of conduct.", "Understand PMLA, SROs and complaint redressal."],
chapter=[
("st", "Trust is the product", "A client asks Meera, \"Can you guarantee 18% a year?\" She replies, \"No one can, and I am **not allowed** to promise it. What I can do is tell you my fees, my conflicts and my reasons, in writing.\" The client signs. **Rules exist so that this conversation is possible.**"),
("h", "Who is an investment adviser?"),
("p", "Under the **SEBI (Investment Advisers) Regulations, 2013**, an **investment adviser (IA)** is a person who gives **investment advice to clients for consideration** (a fee). Anyone doing so must be **registered with SEBI**. Individuals and firms can register; limited exemptions exist for certain professionals who give incidental advice."),
("h", "Qualification and capital"),
("ul", ["Appropriate **education** (such as a post-graduate degree or diploma in finance, accountancy, commerce, economics, capital markets, banking, insurance) or a professional qualification, plus **experience** where required.", "**NISM certification**: the Investment Adviser Level 1 (X-A) and Level 2 (X-B) examinations, kept valid by renewal.", "Instead of the old **net worth** test, an adviser keeps a **minimum deposit** in a bank in the manner SEBI prescribes; the amount ranges from ₹1 lakh to ₹10 lakh depending on the number of clients.", "**Non-individual** advisers appoint a **principal officer** and a **compliance officer** (who may be an independent qualified professional)."]),
("h", "Fees"),
("tbl", [["Mode", "Limit"], ["Fixed fee", "Up to ₹1,51,000 a year **per family** of a client (revised periodically)"], ["Assets under advice (AUA)", "Up to 2.5% of assets under advice a year per family"]], [0.4, 0.6]),
("ul", ["Fees must be agreed in writing, charged through banking channels, and not collected in advance beyond the permitted period.", "**No performance-linked or guaranteed-return** arrangements.", "An adviser can change the fee mode only as the rules allow."]),
("h", "Segregation of advice and distribution"),
("p", "To avoid conflicts, **investment advisory and distribution** (selling products for commission) must be kept apart. An adviser cannot also earn commission from the same client; the group or family of the adviser cannot distribute to a client who takes advice from the adviser. Advisers should recommend **direct plans** to advisory clients unless the client prefers otherwise."),
("h", "Obligations and code of conduct"),
("ul", ["**Know your client**, profile the **risk**, and recommend only **suitable** products, with documented reasons.", "Give a **risk profile report** and a written **investment advisory agreement** and terms.", "**Disclose** conflicts of interest and all fees; maintain **client confidentiality**.", "**Act in the client's interest**; honesty, fairness, diligence and competence.", "Do **not** guarantee returns, accept money for investing it, or trade on the client's behalf.", "Keep **records** (for at least five years) and cooperate with audits and inspections.", "Display registration details and avoid misleading advertisements."]),
("h", "The wider framework"),
("tbl", [["Body or law", "Role"], ["MoF, MCA, SEBI, RBI, IRDAI, PFRDA", "Regulate their own markets; advisers must respect each product's rules"], ["Self-regulatory organisations (SROs)", "Stock exchanges, AMFI and bodies set and enforce conduct standards within the law (AMFI: mutual fund distributors, ARN)"], ["PMLA, 2002", "Requires **KYC**, record-keeping and **reporting of suspicious transactions** to the Financial Intelligence Unit; no tipping-off the client"], ["Codes of conduct (SEBI, AMFI)", "Ethical standards for intermediaries"]], [0.34, 0.66]),
("h", "Complaint redressal"),
("ul", ["First complain to the **adviser**; they must respond within the time limit.", "Then **SCORES** (SEBI's online complaints portal) and **online dispute resolution (ODR)**.", "Other forums: **insurance ombudsman**, **banking ombudsman** (RBI), **consumer commissions**, courts."]),
("h", "Ethics in advice"),
("p", "Ethical issues arise from **conflicts**, **mis-selling**, **churning** (recommending needless switches for fees), **front running**, **misusing client information** and **overstating returns**. A sound test: *Would I be comfortable if my client read my reasons and my pay?*"),
("co", "warn", "Exam trap", "Fee limits are per **family** and for **individual and HUF** clients. Advisers **cannot** handle client money or guarantee returns. The segregation rule is at the **client level**."),
("co", "gold", "Remember", "**Register, certify, disclose, suit, record, keep separate.** If advice is paid for, SEBI registration is needed."),
])
