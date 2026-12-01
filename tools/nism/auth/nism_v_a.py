"""Hand-written V-A questions and cases. Figures are checked by asserts."""
assert (560 - 10) / 20 == 27.5 and 55000 / 27.5 == 2000 and 2000 * 27.5 == 55000
_u = 5000 / 25 + 5000 / 20 + 5000 / 40; assert _u == 575 and round(15000 / 575, 2) == 26.09 and round((25 + 20 + 40) / 3, 2) == 28.33
assert (325000 - 125000) * .125 == 25000 and 80000 * .2 == 16000
assert round(100000 * 1.5 / 100, 2) == 1500 and 10 * 5000 == 50000 and round(50000 * .005 / 100, 2) == 2.5
assert round(100000 / 12.5) == 8000 and round(8000 * 14.5) == 116000 and 116000 - 100000 == 16000 and 16000 / 100000 == .16
assert round(1.0 / 100 * 200000, 0) == 2000
assert round(((1 + .1) ** 2 - 1) * 100, 1) == 21.0

CASES = [
dict(u=7, lvl=1, text="A scheme holds investments worth ₹520 crore, cash of ₹30 crore and receivables of ₹10 crore. Its liabilities and accrued expenses total ₹10 crore. It has 20 crore units outstanding. Ravi invests ₹55,000 when the applicable NAV is the one computed from these figures.",
 qs=[("What is the NAV per unit?", "₹27.50", ["₹28.00", "₹26.00", "₹28.50"], "NAV = (total assets − liabilities) ÷ units = (560 − 10) ÷ 20 = ₹27.50."),
     ("How many units does Ravi get, ignoring charges?", "2,000", ["1,964", "2,200", "1,500"], "Units = 55,000 ÷ 27.50 = 2,000."),
     ("If the scheme later pays an expense of ₹2 crore from its assets, the NAV will", "Fall, because liabilities or expenses reduce net assets", ["Rise", "Stay the same", "Be reset to ₹10"], "Expenses are charged to the scheme, so net assets and NAV fall."),
     ("Ravi's investment value depends mainly on", "The number of units he holds and the NAV on the day", ["The face value of the units only", "The fund manager's salary", "The AMC's share price"], "Value = units × NAV.")]),
dict(u=9, lvl=2, text="Meera starts a SIP of ₹5,000 a month in an equity scheme. The NAVs on the three SIP dates are ₹25, ₹20 and ₹40.",
 qs=[("How many units does she own after three instalments?", "575", ["500", "600", "450"], "5,000 ÷ 25 = 200; 5,000 ÷ 20 = 250; 5,000 ÷ 40 = 125. Total = 575."),
     ("Her average cost per unit is about", "₹26.09", ["₹28.33", "₹25.00", "₹30.00"], "Total invested ₹15,000 ÷ 575 units = ₹26.09. The simple average of the NAVs (₹28.33) is higher."),
     ("This pattern shows", "Rupee cost averaging: more units are bought when the NAV is low", ["Market timing", "A guaranteed profit", "Compounding of dividends"], "Fixed amounts buy more units at low NAVs, so average cost falls below average NAV."),
     ("A SIP helps most with", "Discipline and averaging the purchase price, without removing market risk", ["Guaranteeing returns", "Avoiding all losses", "Avoiding taxes"], "SIP is a method of investing, not a guarantee.")]),
dict(u=8, lvl=3, text="Priya redeems units of an equity-oriented fund after 18 months, with a gain of ₹3,25,000. In the same year she also sells another equity-oriented fund after 8 months, with a gain of ₹80,000. Assume the current rates: short-term gains 20%, long-term gains 12.5% above ₹1.25 lakh a year. Ignore cess and indexation.",
 qs=[("The gain on the 18-month holding is", "Long-term", ["Short-term", "Exempt", "Treated as interest"], "Equity-oriented units held for more than 12 months give long-term gains."),
     ("The long-term capital gains tax is", "₹25,000", ["₹40,625", "₹65,000", "₹0"], "(3,25,000 − 1,25,000) × 12.5% = ₹25,000."),
     ("The tax on the 8-month holding is", "₹16,000", ["₹10,000", "₹8,000", "₹25,000"], "Short-term gains on equity-oriented funds are taxed at 20%: 80,000 × 20% = ₹16,000."),
     ("The total tax is", "₹41,000", ["₹66,000", "₹25,000", "₹16,000"], "25,000 + 16,000 = ₹41,000.")]),
dict(u=12, lvl=4, text="Mr Shah, 63, has retired with a lump sum and wants regular income, low risk and easy access to money. Ms Rao, 28, wants to build a retirement fund for 30 years and can tolerate large swings. Mr Iyer, 35, wants to save tax, has an equity risk appetite and is happy to lock money for a few years.",
 qs=[("The best match for Mr Shah is", "A conservative debt or hybrid scheme with a systematic withdrawal plan", ["A sectoral equity fund", "A small cap fund", "A thematic NFO"], "He needs income, low risk and liquidity, so debt or conservative hybrid funds with SWP fit."),
     ("The best match for Ms Rao is", "A diversified equity fund through a long-term SIP", ["A liquid fund only", "An overnight fund", "A fixed maturity plan"], "A long horizon and high risk tolerance suit equity SIPs."),
     ("The best match for Mr Iyer is", "An ELSS, which has a three-year lock-in", ["A liquid fund", "An index fund with no lock-in", "A gilt fund"], "ELSS is the tax-saving equity fund, with a lock-in of three years (under the old tax regime)."),
     ("Before recommending, the distributor must first", "Complete KYC and assess the client's risk profile and goals", ["Quote past returns", "Offer the highest-commission scheme", "Promise a minimum return"], "Suitability depends on the client's profile; guaranteeing returns is not allowed.")]),
dict(u=4, lvl=5, text="A distributor holds an ARN. He tells a client that a scheme will 'surely double in three years', recommends a regular plan though the client wants no advice and would be better served by direct, and does not disclose that he receives a higher trail commission on that scheme.",
 qs=[("The claim that the scheme will 'surely double' is", "A misrepresentation, since returns cannot be guaranteed", ["Acceptable if past returns were high", "Allowed in a sales pitch", "Allowed if the client asks"], "Mutual fund returns are market linked; promising a result misleads the investor."),
     ("The difference between regular and direct plans is", "The regular plan carries a distribution commission in its expense ratio, so it is costlier", ["The direct plan has a higher NAV because of commission", "Only regular plans may hold equity", "There is none"], "Direct plans have no distributor commission, so their expense ratio and cost are lower."),
     ("Disclosure of commission to the client", "Must be made, as distributors have to disclose the commission they earn", ["Is optional", "Is a matter for the AMC only", "Applies only to direct plans"], "The code of conduct requires fair dealing and disclosure of commissions."),
     ("Such conduct can lead to", "Action by SEBI and AMFI, including suspension or cancellation of the ARN", ["No consequence", "A tax refund for the client", "Higher returns"], "Mis-selling breaches the code of conduct and invites regulatory action.")]),
]
Q = [
(2, 1, "A mutual fund pools money from many investors and", "Invests it in securities, with returns shared in proportion to units held", ["Guarantees fixed returns to all investors", "Lends only to the sponsor", "Invests only in gold"], "Investors share gains and losses in proportion to their units."),
(7, 1, "NAV per unit is calculated as", "Net assets ÷ number of units outstanding", ["Total assets ÷ number of investors", "Net assets × units", "Units ÷ net assets"], "NAV is net assets divided by outstanding units."),
(3, 1, "A mutual fund in India is set up as", "A trust, under the Indian Trusts Act, registered with SEBI", ["A partnership firm", "A private limited bank", "A co-operative society"], "Sponsor creates a trust, which appoints the AMC and a custodian."),
(5, 1, "Which plan carries no distributor commission?", "Direct plan", ["Regular plan", "Both", "Neither"], "Direct plans are bought without an intermediary, so they have a lower expense ratio."),
(7, 2, "An investor invests ₹1,00,000 when the NAV is ₹12.50. The units allotted, ignoring charges, are", "8,000", ["12,500", "1,250", "80,000"], "1,00,000 ÷ 12.50 = 8,000."),
(5, 2, "A liquid fund invests in debt and money market securities with maturity up to", "91 days", ["30 days", "One year", "Three years"], "Under SEBI's categorisation, liquid funds hold securities maturing within 91 days."),
(5, 2, "An overnight fund invests in securities with a maturity of", "One day", ["91 days", "One year", "Seven years"], "Overnight funds invest in overnight securities."),
(9, 2, "The main feature of an ELSS is", "A mandatory lock-in of three years", ["No equity exposure", "Guaranteed returns", "A lock-in of 12 months"], "ELSS is an equity-linked saving scheme with a three-year lock-in."),
(10, 3, "Two funds earn the same return, but Fund A has a standard deviation of 12% and Fund B of 18%. Fund A is", "Less volatile, so it has the better risk-adjusted outcome", ["More volatile", "Guaranteed to beat B", "Identical in risk"], "Standard deviation measures volatility; for equal returns, lower is better."),
(7, 3, "The total expense ratio is expressed as", "A percentage of the scheme's average daily net assets", ["A percentage of the unit face value", "A fixed rupee amount", "A percentage of each investor's profit"], "TER covers management fees and other expenses charged to the scheme."),
(6, 3, "An investor wants to move money from a debt fund to an equity fund of the same AMC in instalments. The facility is", "A systematic transfer plan (STP)", ["A systematic withdrawal plan", "A dividend reinvestment plan", "A switch-out load"], "STP moves a fixed amount from one scheme to another at intervals."),
(8, 3, "Equity-oriented fund units sold after 14 months give", "Long-term capital gains", ["Short-term capital gains", "Interest income", "Business income"], "The holding period exceeds 12 months."),
(11, 4, "A fund returned 18% while its benchmark returned 15%. This suggests the fund", "Outperformed its benchmark by 3 percentage points, not necessarily adjusted for risk", ["Underperformed", "Matched the benchmark", "Had no risk"], "The excess return is 3 points; risk-adjusted measures are needed to judge skill."),
(10, 4, "A higher Sharpe ratio means", "More excess return per unit of total risk", ["Lower returns", "A higher expense ratio", "Greater credit risk"], "Sharpe = (return − risk-free rate) ÷ standard deviation."),
(4, 4, "Which body regulates mutual funds in India?", "SEBI", ["RBI", "IRDAI", "PFRDA"], "SEBI's Mutual Fund Regulations govern them."),
(1, 4, "Inflation risk means", "Returns may not keep pace with rising prices, eroding purchasing power", ["The fund may be wound up", "The NAV never changes", "Interest rates stay fixed"], "Real return is nominal return minus inflation."),
(12, 5, "A client with a five-year horizon, who would panic if his portfolio fell 20%, asks for equity only. The distributor should", "Recommend an asset mix matching his actual risk tolerance, such as equity with hybrid or debt funds", ["Put everything in equity because he asked", "Put everything in liquid funds without discussion", "Refuse to deal with him"], "Suitability means matching risk capacity and tolerance, not just the client's request."),
(10, 5, "A fund earns 10% in each of two years. The cumulative return over the two years is", "21%", ["20%", "22%", "19%"], "(1.10 × 1.10) − 1 = 21%."),
(7, 5, "If a fund's NAV falls on a day when the market is flat, one possible reason is", "The scheme has gone ex-dividend or paid out IDCW, reducing NAV by the payout", ["The AMC changed its logo", "SEBI cancelled the fund", "Units were bought by new investors"], "A payout reduces the NAV by the amount paid."),
(9, 5, "A nominee of a deceased investor", "Receives the units as per the nomination, as a trustee or beneficiary under the law, after documentation", ["Gets nothing", "Must pay exit load", "Becomes the AMC trustee"], "Nomination lets the units pass to the named person after the claim process."),
]
