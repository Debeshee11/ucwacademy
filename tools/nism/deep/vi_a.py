# NISM VI (Depository Operations), 13 units per 2019 outline. Original text for UpperCrust Academy.
W = [5, 10, 12, 12, 3, 5, 9, 13, 10, 7, 10, 2, 2]
def st(t, x): return ("st", t, x)
def trap(x): return ("co", "warn", "Exam trap", x)
def mk(n, title, overview, focus, chapter): return dict(n=n, title=title, w=W[n-1], overview=overview, focus=focus, chapter=chapter)

# bonus / split worked numbers
PRE = 400.0
BON = PRE / 2          # 1:1 bonus
SPL = PRE / 5          # 1:5 split

U1 = mk(1, "Introduction to the capital market", "Securities, primary and secondary markets, intermediaries and why paper certificates became a problem.",
["Define securities and the two markets.", "Name the main intermediaries.", "See why paper had to go."],
[st("Dadi's almirah", "Meera's grandmother keeps share certificates in a steel almirah. Some are torn, one is lost, and a transfer once took two months. \"In my day,\" she says, \"owning shares meant guarding paper.\" Meera is about to learn how that changed."),
("p", "The **capital market** is where long-term money is raised and traded. In the **primary market** companies issue securities (IPO, FPO, rights, debt). In the **secondary market** investors trade them on exchanges. **Securities** include shares, debentures, bonds, units of mutual funds and government securities."),
("tbl", [["Intermediary", "Role"], ["Stock broker", "Executes trades on the exchange"], ["Depository participant (DP)", "Agent of the depository; holds investors' securities in demat form"], ["Registrar and transfer agent (RTA)", "Maintains issuer's records, processes demat and corporate actions"], ["Clearing corporation", "Guarantees and settles trades"], ["SEBI", "Regulates the securities market"]], [0.34, 0.66]),
("h", "Problems of paper"),
("ul", ["**Bad delivery**: forged, torn, mismatched signatures.", "**Delay and cost**: physical transfer, stamp duty on transfer.", "**Loss, theft, forgery** and risk in transit.", "**Cannot scale** to millions of daily trades."]),
("p", "Hence India moved to **electronic book entries** through depositories; listed securities are traded in demat form."),
trap("Equity shares of listed companies are traded in **demat** form. SEBI is the regulator; the depositories do not trade, they only hold and transfer."),
])

U2 = mk(2, "Introduction to the depository", "The depository concept, what it does, Depositories Act, NSDL and CDSL, the benefits and key terms.",
["Define a depository and its functions.", "Know the Act and the two depositories.", "Explain benefits and the bank analogy."],
[st("The bank for shares", "Meera opens a bank account and puts cash in. No notes move when she pays someone; the bank changes entries. A **depository** is the same for securities: it keeps them in electronic accounts and moves them by entries."),
("p", "A **depository** is an organisation that holds securities of investors in **electronic form** and facilitates their transfer through book entry. India has two: **NSDL** (National Securities Depository Ltd, 1996, the first) and **CDSL** (Central Depository Services (India) Ltd, 1999). The framework is the **Depositories Act, 1996** and the **SEBI (Depositories and Participants) Regulations, 2018**."),
("tbl", [["Bank", "Depository"], ["Holds money", "Holds securities"], ["Account with a branch", "Demat account with a DP"], ["Transfers by entry", "Transfers by entry"], ["Cheque / transfer", "Delivery instruction slip (DIS) or e-instruction"]], [0.5, 0.5]),
("h", "Key terms"),
("ul", ["**Beneficial owner (BO)**: the investor, who has the benefits of ownership while the depository is the registered owner on the issuer's books.", "**Demat**: converting physical certificates to electronic form; **remat** is the reverse.", "**ISIN**: a 12-character International Securities Identification Number unique to each security.", "**Fungibility**: in a depository, securities lose their distinctive numbers and are interchangeable."]),
("h", "Benefits"),
("ul", ["No bad delivery, forgery or loss.", "Faster settlement, lower cost.", "No stamp duty on transfers in demat (stamp duty applies on issue/transfer rules as per Stamp Act).", "Easy corporate-action credit (dividend, bonus, splits).", "Nomination facility, pledge for loans, single statement."]),
trap("The **depository is the registered owner**, the **investor is the beneficial owner**. NSDL is the **first**, CDSL the second."),
])

U3 = mk(3, "Depository and its business partners", "Depository participants, issuers and RTAs, clearing corporations and how they fit together; eligibility and obligations of DPs.",
["Draw the depository ecosystem.", "Explain the DP's role and eligibility.", "State the role of RTAs, issuers and clearing members."],
[st("Four doors", "When Meera's bonus shares arrive, four organisations touch them: the company (issuer), its RTA, the depository and her DP. \"Each one,\" says her teacher, \"has one clear job. Know the job, know the exam.\""),
("fl", "The ecosystem", ["Investor (beneficial owner)", "Depository participant (DP)", "Depository (NSDL / CDSL)", "Issuer / RTA", "Clearing corporation and exchanges"]),
("tbl", [["Party", "Role"], ["Depository participant", "Agent of the depository; opens accounts, executes instructions; registered with SEBI through the depository"], ["Issuer", "Company that issues the securities; admits them to the depository"], ["RTA", "Records issuer's holdings, processes demat, corporate-action credits"], ["Clearing member / clearing corporation", "Settle exchange trades; pay-in and pay-out via depository accounts"]], [0.3, 0.7]),
("h", "Who can be a DP"),
("p", "Entities such as **banks, financial institutions, stock brokers, custodians** and others who meet SEBI's eligibility (including **net worth** and infrastructure) can be a DP. A DP must be registered with SEBI, enter an **agreement with the depository**, maintain records and follow the **Bye-laws** and **Business Rules** of the depository."),
("ul", ["A DP is an **agent** of the depository, not of the investor.", "A DP cannot do anything to a BO account without a valid instruction.", "DP keeps **client records for at least 5 years**, ensures client data confidentiality and maintains **segregation** of client and own accounts.", "**Compliance officer** and **internal audit** are required; the depository **inspects** DPs."]),
trap("The **DP is the depository's agent** for service delivery. **RTA** does demat processing for issuer; **clearing corporation** guarantees trades."),
])

U4 = mk(4, "Functions of DP: account opening", "Opening a demat account step by step: documents, KYC, agreement, BO ID, types of account, charges, closure and freezing.",
["Follow the account-opening sequence.", "Know the identifiers (DP ID, client ID, BO ID).", "Know account types.", "Know closure, freezing, and charges."],
[st("Meera opens her account", "At the DP's desk, Meera fills one form, shows PAN and Aadhaar, and signs the agreement. By evening she has a **16-digit number** that is her door into the market."),
("fl", "Opening steps", ["Fill account-opening form", "Complete KYC (PAN, address, ID, photo, bank details)", "Sign agreement and rights-and-obligations document", "DP verifies and activates account", "BO ID, delivery instruction slip book / online access"]),
("tbl", [["Depository", "BO ID format"], ["NSDL", "DP ID (2 letters + 6 digits, e.g. IN300xxx) + 8-digit client ID"], ["CDSL", "16-digit number: 8-digit DP ID + 8-digit client ID"]], [0.25, 0.75]),
("h", "Account types"),
("ul", ["**Individual**, **joint** (up to three holders), **minor** (through guardian), **HUF**, **corporate**, **trust**, **NRI** (repatriable / non-repatriable) and **FPI** accounts.", "**Basic Services Demat Account (BSDA)**: lower-cost account for small holders (see Unit 5)."]),
("p", "**PAN is mandatory** for all holders. Joint holders: PAN of each. Minor account: PAN of the minor, guardian signs; the account is **converted** when the minor turns 18 with fresh KYC. A person may hold **more than one account**, but a joint account must differ in holder order from the first (names in different order)."),
("h", "Charges, closure and freezing"),
("ul", ["DPs charge **account opening, annual maintenance (AMC), transaction and custody** fees, within SEBI-prescribed caps; **no charge for opening** the account is typical, **no custody charges for the investor** on holdings are levied by the depositories (they charge the issuer).", "**Closure**: BO submits a closure request; securities balance must be nil or transferred; DP closes within the specified time.", "**Freezing / suspension** of an account or ISIN can be done by BO request, or by the depository or DP as required by law, SEBI or courts."]),
trap("**PAN is mandatory**. An **NSDL** BO ID has IN + 14 digits; **CDSL** has a 16-digit number. A DP has the **right** to refuse an account for good reason but must **tell the applicant** why."),
])

U5 = mk(5, "Functions of DP: account operations", "BSDA, joint-account operations, and internet-based services of NSDL and CDSL.",
["State BSDA conditions and charges.", "Know how joint accounts operate.", "Name the NSDL and CDSL online services."],
[st("Small account, small cost", "Meera's brother has a few shares worth little. His AMC would equal his dividend. SEBI created a lower-cost account, the **BSDA**, for exactly this."),
("tbl", [["Value of holdings (debt and non-debt combined)", "Maximum AMC on a BSDA"], ["Up to ₹4 lakh", "Nil"], ["Above ₹4 lakh, up to ₹10 lakh", "₹100 a year"], ["Above ₹10 lakh", "Not a BSDA: regular charges apply"]], [0.6, 0.4]),
("ul", ["**BSDA** is for an individual who holds **only one demat account** as sole or first holder and no other BSDA across depositories. Since 1 September 2024 (SEBI circular of 28 June 2024) the ceiling is **₹10 lakh**, up from ₹2 lakh.", "If holdings cross ₹10 lakh the account is treated as a regular account from that date; other service charges on a BSDA cannot be higher than on a regular account."]),
("ul", ["**Joint account**: each holder has the **right to instruct**; operations as per the **mode of operation** (any one / all). **Death of a joint holder**: remaining holders continue; the deceased's name is deleted after proof.", "**NSDL**: **IDeAS** (view statements), **SPEED-e** (online delivery instructions), **SPICE**, **SIMPLE** (mobile instruction), mobile app, SMS alerts.", "**CDSL**: **Easi / Easiest** (view and instruct online), mobile app, SMS alerts, **TPIN and OTP** authorisation for sell instructions via the broker's portal (**eDIS**)."]),
trap("BSDA is for individuals only (**one per PAN**); services like **IDeAS** (NSDL) and **Easi** (CDSL) differ by depository, so do not mix them up."),
])

U6 = mk(6, "Functions of DP: transmission and nomination", "Moving securities after the holder's death, and how to nominate.",
["Define transmission and its steps.", "Understand nomination rules.", "Differentiate transmission from transfer."],
[st("When dadi's name changes", "After her grandfather died, the shares stayed in his name. The family needed **transmission**: shifting the securities from the dead holder to the legal heir or nominee, with paperwork and without paying for a sale."),
("p", "**Transmission** is the process of transferring securities by operation of law, such as **death**, insolvency or incapacity. It is different from **transfer**, which is a voluntary transaction like a sale."),
("fl", "Transmission on death", ["Claimant (nominee / legal heir) submits request", "Attach death certificate, ID/KYC, proof of relationship", "DP verifies, forwards if needed", "Securities credited to claimant's demat account", "Original account closed or name removed"]),
("ul", ["**Nomination**: the account holder names a person (**nominee**) to receive the securities on death. Nominations can be made at opening or later, **changed or cancelled any time**.", "Up to **three nominees** in a demat account, with **percentage shares**; **minors** can be nominees (through a guardian).", "Nomination is **not** a will; for some accounts, legal heirs may still have rights. Joint holders: nominee is relevant only when **all** holders have died.", "Investors who do not want to nominate must give an **opt-out declaration** (rules on these deadlines have been revised by SEBI)."]),
trap("**Transmission is not a sale** and does not attract market tax. Nomination in a **joint account** operates after **all** holders are gone."),
])

U7 = mk(7, "Functions of DP: dematerialisation and rematerialisation", "Converting paper to electronic and back: steps, timelines, rejections and special cases.",
["Walk through the demat steps.", "Know the rejection reasons.", "Describe remat and its consequence."],
[st("Meera's grandmother goes digital", "Grandma's certificates go to the DP with a form. Weeks later, her demat statement shows the shares. \"Same shares,\" says Meera, \"no paper, no worry.\""),
("fl", "Demat steps", ["Holder submits certificates and demat request form (DRF) to DP; certificates are marked 'Surrendered for dematerialisation'", "DP enters request in the depository system and sends certificates to issuer / RTA", "RTA verifies and confirms or rejects", "Depository credits the securities to the BO", "DP informs the investor"]),
("ul", ["Securities must be **eligible** (the issuer has admitted them to the depository and has an **ISIN**). The name on the certificate must match the demat account.", "Demat is to be **completed within 30 days** of the request (regulation timeline) and credit is the investor's right.", "Rejection reasons: **signature mismatch**, **forged or stolen certificate**, **court stay**, **name mismatch**, **lost certificates**, **disputed or incomplete documents**. The DP **gets the certificates back** and informs the BO.", "**Remat**: BO asks the DP to convert back to paper; the RTA prints certificates; the depository balance is reduced."]),
trap("Demat takes **up to 30 days** to credit; certificates are **surrendered**, not returned if accepted. After **remat**, the BO gets paper back and the demat balance falls."),
])

U8 = mk(8, "Functions of DP: trading and settlement", "How exchange trades settle through the depository: pay-in, pay-out, off-market transfers, and settlement cycles.",
["Describe on-market settlement.", "Describe off-market transfer.", "Explain pay-in and pay-out and the settlement cycle."],
[st("Sold on Monday, gone by Tuesday", "Meera sells 100 shares on Monday. By Tuesday morning the shares leave her account, the money arrives, and she did nothing but click. \"The depository did the rest.\""),
("p", "Equity trades on Indian exchanges settle on a **T+1** rolling cycle (the trade day plus one working day); an optional same-day (T+0) cycle exists for selected securities. **Securities** move through the depositories; **funds** move through the clearing corporation and banks."),
("fl", "On-market settlement (sell side)", ["Trade executed on exchange", "Seller's shares delivered (pay-in) to the clearing corporation account via depository", "Clearing corporation settles funds", "Buyer's shares credited (pay-out) to buyer's demat account"]),
("tbl", [["", "On-market", "Off-market"], ["Trade", "On exchange", "Outside exchange (gift, family transfer, sale to a known party)"], ["Settlement", "Through clearing corporation", "Direct between two BO accounts via DP"], ["Guarantee", "Clearing corporation guarantees", "None; parties' responsibility"], ["Instruction", "From the seller's account to the clearing member's account", "Delivery instruction (DIS / e-DIS) by the giver"]], [0.2, 0.36, 0.44]),
("ul", ["A **delivery instruction slip (DIS)** is the BO's authority for debits; a DP must check **signatures, ISIN, quantity**, and **account balance** before executing.", "**e-DIS / TPIN** lets the seller authorise sales without signing physical slips.", "**Failed delivery**: exchange auction or close-out.", "Securities blocked or **earmarked** for a pending transfer cannot be used elsewhere."]),
trap("**Securities** pay-in goes to the **clearing corporation**; **funds** move through banks. **Off-market** deals carry **no exchange guarantee**."),
])

U9 = mk(9, "Special services: pledge and hypothecation", "Using demat holdings as loan collateral: pledge, hypothecation, steps, margin pledge and invocation.",
["Differentiate pledge and hypothecation.", "Walk through pledge creation, confirmation, invocation and closure.", "Know margin pledge to brokers."],
[st("Meera borrows without selling", "Meera needs ₹1 lakh for a month but does not want to sell her shares. The bank accepts them as security. She keeps owning the shares while the bank holds a claim on them."),
("tbl", [["", "Pledge", "Hypothecation"], ["Possession", "Transferred to lender (securities locked)", "Stays with borrower"], ["Ownership", "With borrower", "With borrower"], ["Lender's right", "Sell on default", "Take possession on default"], ["In demat", "**Pledgor** creates; **pledgee** confirms; depositories block the shares", "Used for working-capital or borrowing arrangement"]], [0.24, 0.38, 0.38]),
("fl", "Pledge life cycle", ["Pledgor requests pledge via DP (with pledgee's DP ID, account)", "Shares locked ('pledged') in the pledgor's account", "Pledgee confirms (or rejects)", "Loan given; pledge stays", "Repaid: pledgee **closes** pledge; or default: **invocation** and sale"]),
("ul", ["**Pledgor**: owner who pledges. **Pledgee**: lender. Pledged shares remain in the pledgor's account but **cannot be sold or transferred**. Dividends and bonus remain with the pledgor (corporate benefits go to the BO).", "**Margin pledge** (post-2020): the client pledges securities to the **clearing member** to give margin for trades; shares stay in the client's name and **re-pledge** to the clearing corporation, with consent via OTP / TPIN.", "**Invocation** by the pledgee converts the pledge into a sale; **closure** releases it. Charges are per pledge action."]),
("ch", "Loan value of ₹1,00,000 of shares with different haircuts (illustrative)", "bar", ["10%", "20%", "30%", "40%", "50%"], [["Loan available (₹)", [90000, 80000, 70000, 60000, 50000]]], "A bigger haircut means a smaller loan on the same shares: the lender protects itself against a fall in price.", "Haircut", "Loan (₹)"),
trap("In a **pledge** the shares are **locked** in the pledgor's account; the **pledgee** confirms. **Hypothecation** leaves the shares unlocked, with a claim for the lender."),
])

# corporate action numbers
U10 = mk(10, "Functions of DP: corporate action and public issues", "Dividend, bonus, splits, rights; record date and ex-date; how allotment in public issues reaches the demat account.",
["Define record date and ex-date.", "Show the effect of bonus and split on price and holdings.", "Explain credit mechanics, including IPO allotment."],
[st("Meera's ex-date lesson", "Meera buys a stock the day it goes **ex-dividend**, expecting the dividend. It does not come. \"You were not on the **record date** list,\" says her teacher."),
("p", "A **corporate action** is an event by which an issuer gives benefits or changes its securities: **dividend, bonus, split, rights issue, buyback, merger or demerger**. The **record date** fixes who gets the benefit: holders on the issuer's books (depository records) on that date. The **ex-date** is the first day the share trades without the benefit; with T+1 settlement it is the **same as the record date**."),
("tbl", [["Action", "What changes", "Example"], ["Cash dividend", "Cash credited to the bank account linked to the demat", "₹5 per share on 100 shares = ₹500"], ["Bonus (1:1)", "More shares, price adjusts down", f"100 shares at ₹{PRE:.0f} become 200 shares at about ₹{BON:.0f}"], ["Split (₹10 to ₹2)", "Face value falls, shares multiply", f"100 shares at ₹{PRE:.0f} become 500 shares at about ₹{SPL:.0f}"], ["Rights", "Right to buy more at a set price", "1 for 4 at a discount"]], [0.2, 0.38, 0.42]),
("ch", "Value of holding stays the same after bonus 1:1 and split 1:5 (₹40,000)", "bar", ["Before", "After 1:1 bonus", "After 1:5 split"], [["Shares held", [100, 200, 500]], ["Price (₹)", [400, 200, 80]]], "The number of shares rises and the price falls in proportion, so the total value is unchanged on the day. Value changes only later, with the market.", "", ""),
("ul", ["Depositories pass **ISIN-level** instructions; the issuer/RTA gives the **corporate action file** and the depository credits the BOs' accounts automatically.", "**Dividend**: sent to the bank account in the master; **bonus / split**: credit to the demat account; **rights entitlements (REs)** are credited to demat and can be traded or applied for.", "Pledged shares: **benefits go to the pledgor** (BO), not the pledgee.", "Issuers may close their books on the **record date**; the depository supplies the **benpos** (beneficial position list) on that date."]),
("h", "Public issues"),
("ul", ["Applicants **must give a demat account**; shares for IPO are **allotted only in demat**.", "**Credit**: after basis of allotment, the RTA instructs the depository to credit the shares to the BO, normally on **T+2 of the issue closing (before listing on T+3)**. Refunds go back to the bank, or an **ASBA** block is released.", "Applicants must ensure the **name and PAN match** the demat account; a **mismatch** leads to rejection."]),
trap("Whoever's name is on the **record date** gets the benefit; **ex-date** now equals the **record date** under T+1. A bonus **does not change** the investor's total value on day one."),
])

U11 = mk(11, "Functions of DP: debt and government securities", "Demat of debt instruments and government securities: SGL, CSGL, Retail Direct and settlement.",
["Know debt-instrument demat.", "Explain G-sec holding routes.", "Know debt settlement."],
[st("Meera buys a government bond", "Meera wants a safe investment. The bank offers a government security and asks, \"SGL, demat or Retail Direct?\" Same bond, three ways to hold it."),
("h", "Debt and government securities"),
("ul", ["**Debentures and bonds**: issuers get ISINs and investors hold them in demat; **trading lots** and **face value** per issue; interest credited via the issuer.", "**Government securities (G-secs)** and **treasury bills**: held in an **SGL** (Subsidiary General Ledger) account with a bank, or in a **demat** account, or through the RBI's **Retail Direct** platform; the **CSGL** (Constituent SGL) is the account of a constituent with an SGL holder.", "**Debt market trades**: settled **on a T+1** basis through the clearing corporation and the depositories.", "**Commercial papers and certificates of deposit** are issued only in demat form."]),
trap("Allotment credit follows the **basis of allotment**; the investor's name on the application must **match** the demat account. **G-secs** can be held in **demat**, **SGL** or **Retail Direct**."),
])

U12 = mk(12, "Additional services: Foreign Portfolio Investors", "Foreign portfolio investor accounts, the designated depository participant and custody.",
["Know FPI account basics.", "Explain the role of the DDP."],
[st("A foreign fund in Indian shares", "A fund in Singapore wants Indian shares. It cannot walk into the market; it needs a **custodian**, a registered **FPI** status and a demat account."),
("ul", ["**FPIs** invest through a **designated depository participant (DDP)**, usually a custodian bank, that completes **KYC and registration**; SEBI **registers FPIs** through the DDP.", "FPIs hold securities in a **demat account (custody)** with a DP; investment limits and categories apply."]),
trap("FPIs register through a **DDP** (designated DP); SEBI grants the registration."),
])

U13 = mk(13, "Investor services", "Services DPs give investors: statements, e-voting, grievance redressal, transposition, freeze and unfreeze, and warehouse receipts.",
["List the main investor services.", "Know grievance routes.", "Know the DP's role in warehouse receipts."],
[st("Meera's complaint", "A transfer instruction of Meera's was delayed. She wrote to her DP, got a reply in time, and when she was not satisfied she took the matter to the depository and SEBI's complaint system. That ladder is the **investor service** framework."),
("ul", ["**Statements**: transaction and holding statements, and the **consolidated account statement (CAS)** across depositories and mutual funds.", "**e-voting** support for company resolutions.", "**Transposition**: change in the order of joint holders' names.", "**Freeze and unfreeze** of an account or ISIN on request.", "**Grievances**: DP's grievance cell, then the depository, then **SEBI SCORES** and online dispute resolution."]),
("h", "Warehouse receipts"),
("ul", ["An **electronic negotiable warehouse receipt (eNWR)** records commodity stored in an accredited warehouse and is issued through a **repository** regulated by the **WDRA**.", "DPs help with **settlement of trades in warehouse receipts**, and with **pledge** against them for finance."]),
trap("Warehouse receipts are regulated by the **WDRA**; depositories only help with **demat form and settlement** of trades in them. **Transposition** changes the order of names, not the holders."),
])
