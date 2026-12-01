"""Hand-written X-A (Investment Adviser Level 1) questions and cases. Figures asserted."""
_fv = 10000 * ((1 + .01) ** 120 - 1) / .01
assert round(100000 * 1.08 ** 5) == 146933 and round(100000 * 1.08 ** 5 - 100000) == 46933
assert round(((1.12 * 1.05) - 1) * 100, 1) == 17.6
assert round((12 - 6) / 10, 2) == .6 and round((15 - 6) / 20, 2) == .45
assert round(1_000_000 * 6 / 100) == 60000 and round(60000 / .04) == 1500000
assert 5e6 * .0 == 0 and round(100000 / 8 * 100) == 1250000
assert round(100000 * (1.06 ** 3), 0) == 119102
assert 20 * 12 * 40000 / 40000 == 240
assert round(25000 * 12 / .06) == 5000000
CASES = [
dict(u=6, lvl=1, text="Anil invests ₹1,00,000 in a fund that grows at 8% a year, compounded annually, for 5 years.",
 qs=[("The value after 5 years is about", "₹1,46,933", ["₹1,40,000", "₹1,08,000", "₹1,80,000"], "1,00,000 × 1.08^5 = ₹1,46,933."),
     ("The gain is about", "₹46,933", ["₹40,000", "₹8,000", "₹1,46,933"], "Value − principal."),
     ("Compound growth is higher than simple growth because", "Returns are earned on past returns too", ["Tax is lower", "The fund manager changes", "Risk disappears"], "Interest on interest accumulates."),
     ("The Rule of 72 estimates that 8% doubles money in about", "9 years", ["5 years", "12 years", "18 years"], "72 ÷ 8 = 9.")]),
dict(u=5, lvl=2, text="Fund A returned 12% with a standard deviation of 10%. Fund B returned 15% with a standard deviation of 20%. The risk-free rate is 6%.",
 qs=[("Fund A's Sharpe ratio is", "0.60", ["1.20", "0.30", "0.45"], "(12 − 6) ÷ 10 = 0.60."),
     ("Fund B's Sharpe ratio is", "0.45", ["0.75", "0.60", "0.30"], "(15 − 6) ÷ 20 = 0.45."),
     ("On a risk-adjusted basis,", "Fund A is better despite lower return", ["Fund B is better", "They are equal", "Neither can be assessed"], "A has more excess return per unit of risk."),
     ("Standard deviation measures", "Total volatility of returns", ["Only downside", "Inflation", "Tax"], "It is a measure of dispersion.")]),
dict(u=6, lvl=3, text="Meena earned 12% in year one and 5% in year two on her portfolio.",
 qs=[("The cumulative return over two years is", "17.6%", ["17%", "8.5%", "18%"], "1.12 × 1.05 − 1 = 17.6%."),
     ("The approximate annualised return (CAGR) is", "About 8.5%", ["8.6% simple average only", "17.6%", "5%"], "(1.176)^(1/2) − 1 ≈ 8.45%."),
     ("The simple average of 12% and 5% is", "8.5%, slightly above the true compound rate", ["10%", "6%", "17%"], "Arithmetic average overstates the compound return when returns vary."),
     ("The measure that is not affected by cash flows in and out is", "Time-weighted return", ["Money-weighted return", "Absolute rupee gain", "Yield"], "TWR removes the effect of the timing of investor flows.")]),
dict(u=10, lvl=4, text="Ramesh, 40, wants an annual retirement income of ₹6 lakh, in today's money, from a corpus that provides a 4% safe withdrawal in retirement.",
 qs=[("The corpus needed, ignoring inflation, is", "₹1.5 crore", ["₹60 lakh", "₹24 lakh", "₹15 crore"], "6 lakh ÷ 4% = ₹1.5 crore."),
     ("Inflation before retirement will", "Make the required rupee corpus larger", ["Reduce the need", "Not matter", "Cancel the tax"], "Costs in future rupees are higher."),
     ("The right way to save is", "Start early and invest regularly, with an appropriate equity share for a long horizon", ["Wait until 55", "Invest everything in one stock", "Keep all in savings account"], "Time and compounding do the heavy lifting."),
     ("A retirement plan should be reviewed", "Periodically and when circumstances change", ["Never", "Only at retirement", "Only if the market falls"], "Goals, income and markets change.")]),
dict(u=12, lvl=5, text="An investment adviser (registered) earns a fee from the client. A product company offers him extra payment to recommend its fund. The client is a retired teacher with low risk tolerance.",
 qs=[("Registered advisers earn fees from", "The client, and must not receive commission from products they recommend", ["The product provider as commission", "Both client and product provider", "SEBI"], "Advisory and distribution are kept separate to avoid conflicts."),
     ("The adviser should", "Recommend products suitable to the client's profile and disclose conflicts", ["Recommend the highest-paying product", "Hide the offer", "Guarantee returns"], "Suitability and disclosure come first."),
     ("The client's risk profile suggests", "A conservative allocation, mostly debt with limited equity", ["100% small caps", "Leverage", "Only derivatives"], "Low risk tolerance means lower equity exposure."),
     ("A risk profile should be", "Documented and updated, with the client's consent", ["Verbal only", "Guessed", "Fixed for life"], "Records are required and profiles change.")]),
]
Q = [
(1, 1, "The Reserve Bank of India is the", "Central bank, which regulates banks and conducts monetary policy", ["Stock exchange", "Mutual fund", "Insurance regulator"], "RBI regulates the banking system and money supply."),
(2, 1, "The secondary market is where", "Existing securities are traded among investors", ["IPOs are issued", "Banks give loans", "Taxes are paid"], "Exchanges form the secondary market."),
(3, 1, "NAV is", "Net asset value per unit of a mutual fund", ["Net annual valuation", "National account value", "New allotment value"], "It is computed per unit."),
(5, 1, "Diversification reduces", "Company-specific risk", ["All risk", "Inflation risk only", "Tax"], "Market risk cannot be diversified away."),
(4, 2, "Fixed deposits are exposed mainly to", "Inflation and reinvestment risk, with low credit risk for banks", ["Equity risk", "Currency risk", "No risk"], "Real returns can be low."),
(5, 2, "A conservative investor typically has", "A higher share of debt and low equity", ["100% equity", "Only derivatives", "Only unlisted shares"], "Allocation follows risk profile."),
(6, 2, "The absolute return on an investment that rises from ₹80 to ₹100 is", "25%", ["20%", "80%", "100%"], "(100 − 80) ÷ 80 = 25%."),
(7, 2, "The first step in financial planning is", "Understanding the client's goals, finances and risk profile", ["Choosing a fund", "Buying insurance", "Filing a tax return"], "Planning starts with the client."),
(8, 3, "Strategic asset allocation is", "A long-term target mix of asset classes based on the client's goals and risk", ["Daily market timing", "Buying only one asset", "A tax-saving trick"], "It is reviewed periodically and rebalanced."),
(9, 3, "A term insurance policy provides", "A death benefit with no maturity value", ["Guaranteed returns", "Equity growth", "Annual income"], "It is pure protection."),
(5, 3, "Systematic risk is", "Market-wide risk that cannot be removed by diversification", ["Company risk", "Management risk", "Risk of a typo"], "It affects all assets in the market."),
(11, 3, "Under the new tax regime, the standard deduction for salaried individuals is", "₹75,000", ["₹50,000", "₹1,00,000", "Nil"], "As used in the financial year 2025-26 for the new regime."),
(10, 4, "The rupee cost of retirement is raised mainly by", "Inflation, over a long period", ["Lower tax", "Shorter life", "Higher dividend"], "Costs grow with inflation."),
(12, 4, "An adviser's duty to the client includes", "Acting in the client's interest, disclosing conflicts and maintaining records", ["Maximising commission", "Guaranteeing returns", "Sharing client data freely"], "These are core code-of-conduct duties."),
(3, 4, "A scheme with a lower expense ratio, other things equal, gives investors", "A higher net return", ["A lower net return", "A guaranteed return", "No tax"], "Costs reduce returns."),
(6, 4, "Time-weighted return is best for", "Judging a manager, since it ignores investor cash flows", ["Judging an investor's timing", "Estimating tax", "Measuring dividend"], "Money-weighted return reflects investor timing."),
(8, 5, "A client says a bear market has made him nervous and wants to sell everything. The adviser should", "Revisit risk tolerance, explain long-term plans and avoid panic decisions, then act in line with his profile", ["Agree and sell all at once", "Tell him not to worry", "Borrow to invest more"], "Behavioural coaching is part of advice."),
(9, 5, "The need for life insurance for a young earner with dependants is best estimated by", "Human life value or a needs analysis", ["Past returns", "A friend's policy", "Credit score"], "Cover should match the income and obligations."),
(11, 5, "Equity mutual fund units sold after 14 months give", "Long-term capital gains, taxable at 12.5% above ₹1.25 lakh in a year", ["Short-term gains at 20%", "Tax-free gains", "Interest income"], "Equity-oriented funds held over 12 months qualify as long term."),
(2, 5, "A bond's price when market interest rates rise", "Falls", ["Rises", "Stays fixed", "Doubles"], "Price and yield move in opposite directions."),
]
