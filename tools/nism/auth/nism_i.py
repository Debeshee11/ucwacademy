"""Hand-written NISM I (Currency Derivatives) questions and cases. Lot USD 1,000, tick Rs 0.0025. Figures asserted."""
assert 1000 * .0025 == 2.5 and round((85.50 - 85.00) * 1000 * 5) == 2500 and round((85.00 - 84.60) * 5000) == 2000
_f = 85 * (1 + .065 * .25) / (1 + .045 * .25); assert round(_f, 2) == 85.42 and round(_f - 85, 2) == 0.42
assert 250000 / 1000 == 250
assert round(1.08 * 85, 2) == 91.8
assert round((86.30 - 85.50) * 1000 * 10) == 8000 and round(.40 * 1000 * 10) == 4000
assert round(85.50 + .40, 2) == 85.90
assert 40 + 25 + 30 + 15 == 110 and 40 + 25 - 30 - 15 == 20
assert 20 * .0025 * 1000 == 50
CASES = [
dict(u=1, lvl=1, text="USD/INR is quoted at 84.98 / 85.02. EUR/USD is 1.08.",
 qs=[("You want to sell US dollars to the dealer. The rate you get is", "₹84.98", ["₹85.02", "₹85.00", "₹0.04"], "The dealer buys the base currency (USD) at the bid, 84.98."),
     ("The bid-ask spread is", "₹0.04", ["₹0.02", "₹84.98", "₹0.08"], "85.02 − 84.98 = 0.04."),
     ("EUR/INR, taking USD/INR as 85.00, is", "₹91.80", ["₹78.70", "₹85.00", "₹1.08"], "Cross rate = 1.08 × 85.00 = 91.80."),
     ("If USD/INR rises from 85 to 86, the rupee has", "Depreciated", ["Appreciated", "Stayed the same", "Been revalued by law"], "More rupees are needed to buy a dollar.")]),
dict(u=3, lvl=2, text="A trader buys 5 lots of USDINR futures (lot of USD 1,000) at ₹85.00. The contract is closed at ₹85.50.",
 qs=[("The profit is", "₹2,500", ["₹500", "₹5,000", "₹25,000"], "(85.50 − 85.00) × 1,000 × 5 = ₹2,500."),
     ("If the contract had closed at ₹84.60, the result would be", "A loss of ₹2,000", ["A profit of ₹2,000", "A loss of ₹400", "A loss of ₹20,000"], "(85.00 − 84.60) × 5,000 = ₹2,000 loss."),
     ("The value of one tick (₹0.0025) on one lot is", "₹2.50", ["₹0.25", "₹25", "₹1,000"], "0.0025 × 1,000 = ₹2.50."),
     ("USDINR futures on the exchange are settled", "In cash in rupees", ["By delivery of dollars", "By delivery of rupee notes", "In gold"], "No dollars change hands; settlement is in rupees.")]),
dict(u=2, lvl=3, text="USD/INR spot is ₹85.00. Interest rates for three months are 6.5% a year in India and 4.5% a year in the US. Use simple interest.",
 qs=[("The three-month forward rate is about", "₹85.42", ["₹85.50", "₹84.58", "₹86.70"], "85 × (1 + 0.065 × 0.25) ÷ (1 + 0.045 × 0.25) = 85.42."),
     ("The forward premium on the dollar is about", "₹0.42", ["₹0.50", "₹2.00", "Zero"], "85.42 − 85.00 = 0.42."),
     ("The dollar is at a forward premium because", "Rupee interest rates are higher than dollar rates", ["The RBI predicted a fall", "SEBI fixed the premium", "Dollar interest rates are higher"], "The currency with the higher interest rate trades at a forward discount, so the dollar is at a premium."),
     ("The forward premium is", "Not a forecast; it follows from the interest rate gap", ["A forecast of the future spot rate", "Fixed by the exchange", "Paid to the clearing corporation"], "Interest rate parity ties the forward to rates.")]),
dict(u=5, lvl=4, text="An Indian exporter will receive USD 250,000 in two months. An importer will pay USD 100,000 in two months. Each USDINR lot is USD 1,000.",
 qs=[("The exporter's hedge is to", "Sell 250 lots", ["Buy 250 lots", "Sell 25 lots", "Buy 25 lots"], "250,000 ÷ 1,000 = 250 lots. An exporter fears a weaker dollar, so sells."),
     ("The importer's hedge is to", "Buy 100 lots", ["Sell 100 lots", "Buy 10 lots", "Sell 10 lots"], "100,000 ÷ 1,000 = 100 lots. An importer fears a stronger dollar, so buys."),
     ("If the dollar rises after the exporter's hedge, the exporter", "Gains on the spot receipt in rupees but loses on the short future, so the net rate stays near the locked level", ["Gains with no offset", "Loses the whole receipt", "Pays no margin"], "A hedge locks in an effective rate and removes both the gain and the loss."),
     ("A way to keep the favourable move while capping the loss is", "Buying an option (a put for the exporter)", ["Selling a future", "Doing nothing", "Selling a call"], "An option costs a premium but leaves the upside open.")]),
dict(u=4, lvl=5, text="A trader buys 10 lots of the 85.50 call at ₹0.40 per dollar. At expiry the rate is ₹86.30. Lot is USD 1,000.",
 qs=[("The break-even rate is", "₹85.90", ["₹85.50", "₹85.10", "₹86.30"], "Strike + premium = 85.50 + 0.40."),
     ("The gross payoff is", "₹8,000", ["₹4,000", "₹800", "₹80,000"], "(86.30 − 85.50) × 1,000 × 10 = ₹8,000."),
     ("The premium paid is", "₹4,000", ["₹400", "₹40", "₹40,000"], "0.40 × 1,000 × 10 = ₹4,000."),
     ("The net profit is", "₹4,000", ["₹8,000", "₹12,000", "₹0"], "8,000 − 4,000 = ₹4,000.")]),
]
Q = [
(1, 1, "In the pair USD/INR, the base currency is", "US dollar", ["Rupee", "Euro", "Neither"], "The base is quoted first; the quote currency is the rupee."),
(1, 1, "A cross rate is", "A rate derived from two other rates, without using the home currency directly", ["A rate fixed by RBI", "A rate for gold", "An interest rate"], "EUR/INR = EUR/USD × USD/INR."),
(2, 1, "A forward contract is", "A customised OTC agreement to exchange currencies on a future date at a fixed rate", ["A standardised exchange contract", "A loan", "An equity share"], "Forwards are OTC with banks."),
(3, 1, "The lot size of USDINR futures on the exchange is", "USD 1,000", ["USD 100", "USD 10,000", "INR 1,000"], "NSE's USDINR contract is USD 1,000."),
(3, 2, "Currency futures trading hours are", "9:00 a.m. to 5:00 p.m., Monday to Friday", ["9:15 a.m. to 3:30 p.m.", "24 hours", "10 a.m. to 1 p.m."], "Trading runs for eight hours on weekdays."),
(7, 2, "The final settlement price of USDINR futures is based on", "The RBI reference rate on the expiry day", ["The previous week's average", "The NSE closing price of Nifty", "The foreign bank's quote"], "Final settlement is in rupees at the RBI reference rate."),
(4, 2, "Index and currency options on Indian exchanges are", "European and cash-settled", ["American and delivered", "Perpetual", "Settled in dollars"], "They are exercised only at expiry and settled in rupees."),
(3, 2, "An importer fearing a stronger dollar should", "Buy USDINR futures", ["Sell USDINR futures", "Sell a call", "Do nothing"], "A long future gains if USD/INR rises."),
(2, 3, "The currency with the higher interest rate trades at a forward", "Discount", ["Premium", "Par always", "Zero"], "Interest rate parity implies a higher-yield currency is at a forward discount."),
(3, 3, "The tick size of USDINR futures is", "₹0.0025", ["₹0.25", "₹0.01", "₹1"], "That is 0.25 paise."),
(4, 3, "The buyer of a USDINR put option expects", "The dollar to fall against the rupee", ["The dollar to rise", "No change", "Rupee to depreciate"], "A put gains when USD/INR falls."),
(7, 3, "Initial margin for currency futures is based on", "SPAN, a portfolio risk model, plus exposure margin", ["The client's salary", "The RBI repo rate", "Equal rupee amount for all"], "SPAN estimates the worst likely one-day loss."),
(5, 4, "A long straddle profits when", "The rate moves sharply in either direction", ["The rate stays flat", "Only the rupee falls", "Interest rates fall"], "It buys a call and a put at the same strike."),
(5, 4, "A calendar spread in currency futures involves", "Buying one expiry and selling another of the same pair", ["Buying USD and selling EUR spot", "Selling a call and put", "Holding a swap"], "It trades the gap between two expiries."),
(8, 4, "Foreign exchange in India is regulated under", "The Foreign Exchange Management Act, 1999 (RBI)", ["The Companies Act", "The Banking Act", "The Consumer Act"], "FEMA is the governing law for forex; SEBI regulates exchange-traded contracts."),
(9, 4, "Income from currency derivatives is taxed as", "Non-speculative business income", ["Capital gains", "Speculative income", "Exempt"], "Reported as business income, at slab rates."),
(9, 5, "A trader's trades produce profits of ₹40,000 and ₹25,000 and losses of ₹30,000 and ₹15,000. His turnover for audit is", "₹1,10,000", ["₹20,000", "₹95,000", "₹40,000"], "Turnover is the sum of absolute profits and losses."),
(3, 5, "On a day when you are long 10 lots and the settlement price rises by ₹0.15, your account is", "Credited ₹1,500", ["Debited ₹1,500", "Credited ₹150", "Credited ₹15,000"], "0.15 × 1,000 × 10 = ₹1,500."),
(10, 5, "A member must", "Segregate client funds from its own and not guarantee returns", ["Mix funds to earn interest", "Guarantee a minimum profit", "Skip contract notes"], "Honest dealing and segregation protect investors."),
(2, 5, "If the futures price trades well above its interest-rate-parity value, an arbitrageur would", "Sell the future and buy the currency, locking in a gain", ["Buy the future and sell the currency", "Do nothing", "Buy a call"], "The expensive leg is sold and the cheap one is bought."),
]
