"""Hand-written VIII (Equity Derivatives) questions and cases. Nifty lot 65 (2026). Figures asserted."""
LOT = 65
assert (24620 - 24500) * LOT * 2 == 15600
assert 150 * LOT == 9750 and 24500 + 150 == 24650 and (24800 - 24500 - 150) * LOT == 9750
assert (24500 + 24700 - 24500 + 0) and 150 - 60 == 90 and (24700 - 24500 - 90) * LOT == 7150 and 90 * LOT == 5850 and 24500 + 90 == 24590
assert 150 + 130 == 280 and 24500 - 280 == 24220 and 24500 + 280 == 24780
assert 25000 * LOT == 1625000 and 13000000 / 1625000 == 8 and round(1.2 * 13000000 / 1625000, 2) == 9.6
assert round(24500 * (1 + .07 / 12), 1) == 24642.9 and round(24642.9 - 24500, 1) == 142.9
assert round(1625000 * .12) == 195000
assert (24400 - 24500) * LOT == -6500 and 100 * LOT == 6500

CASES = [
dict(u=3, lvl=1, text="A trader buys 2 lots of Nifty futures at 24,500 and sells them at 24,620. One lot is 65 units. Ignore costs.",
 qs=[("What is the trader's gain per unit?", "₹120", ["₹65", "₹24,620", "₹240"], "Exit − entry = 24,620 − 24,500 = 120 points, worth ₹120 per unit."),
     ("What is the total profit?", "₹15,600", ["₹7,800", "₹8,580", "₹1,56,000"], "120 × 65 × 2 = ₹15,600."),
     ("If the index had instead closed at 24,400, the result would be", "A loss of ₹13,000", ["A loss of ₹6,500", "A profit of ₹13,000", "A loss of ₹100"], "(24,400 − 24,500) × 65 × 2 = −₹13,000."),
     ("Index futures are settled", "In cash, at the closing price of the index on expiry", ["By delivering all 50 shares", "By delivering a single share", "By physical delivery of gold"], "Index derivatives have no deliverable, so they are cash-settled.")]),
dict(u=4, lvl=2, text="A trader buys one lot (65 units) of a Nifty 24,500 call for a premium of ₹150 per unit. The index closes at 24,800 on expiry.",
 qs=[("The premium paid is", "₹9,750", ["₹150", "₹1,62,500", "₹24,500"], "150 × 65 = ₹9,750, the maximum loss."),
     ("The break-even index level at expiry is", "24,650", ["24,500", "24,350", "24,800"], "Strike + premium = 24,500 + 150 = 24,650."),
     ("The net profit at 24,800 is", "₹9,750", ["₹19,500", "₹0", "₹15,000"], "Intrinsic value 300 − premium 150 = 150 per unit; 150 × 65 = ₹9,750."),
     ("If the index closes at 24,300, the loss is", "₹9,750, the premium", ["₹13,000", "Unlimited", "₹0"], "The call expires worthless; the buyer loses only the premium.")]),
dict(u=5, lvl=3, text="A trader sets up a bull call spread on Nifty: buy the 24,500 call at ₹150 and sell the 24,700 call at ₹60. One lot is 65 units.",
 qs=[("The net premium paid per unit is", "₹90", ["₹210", "₹60", "₹150"], "150 paid − 60 received = ₹90."),
     ("The maximum profit per lot is", "₹7,150", ["₹13,000", "₹5,850", "Unlimited"], "Spread of 200 minus 90 = 110; 110 × 65 = ₹7,150."),
     ("The maximum loss per lot is", "₹5,850", ["₹9,750", "₹7,150", "Unlimited"], "Net debit 90 × 65 = ₹5,850."),
     ("The break-even index level is", "24,590", ["24,500", "24,650", "24,700"], "Lower strike + net premium = 24,500 + 90 = 24,590.")]),
dict(u=5, lvl=4, text="Before a major event, a trader buys a Nifty 24,500 call at ₹150 and a Nifty 24,500 put at ₹130 (a long straddle). Lot size is 65.",
 qs=[("The total premium per unit is", "₹280", ["₹20", "₹150", "₹130"], "150 + 130 = 280."),
     ("The break-even levels are", "24,220 and 24,780", ["24,500 only", "24,350 and 24,650", "24,000 and 25,000"], "Strike ± total premium = 24,500 ± 280."),
     ("The maximum loss per lot is", "₹18,200", ["₹9,750", "Unlimited", "₹8,450"], "280 × 65 = ₹18,200, if the index closes exactly at 24,500."),
     ("The trader expects", "A large move, up or down, but is unsure of direction", ["A flat market", "Only a rise", "Only a fall"], "A long straddle gains from large moves in either direction.")]),
dict(u=3, lvl=5, text="A fund manager holds a ₹1.3 crore diversified equity portfolio with a beta of 1.2. Nifty is at 25,000 and a lot is 65 units. She wants to hedge fully against a market fall using Nifty futures.",
 qs=[("The value of one Nifty futures lot is", "₹16,25,000", ["₹65,000", "₹1,30,000", "₹25,000"], "25,000 × 65 = ₹16,25,000."),
     ("Without adjusting for beta, the number of lots to sell is", "8", ["10", "13", "65"], "1.3 crore ÷ 16.25 lakh = 8."),
     ("Adjusting for the beta of 1.2, the number of lots is about", "9.6, so 10 lots", ["8 lots", "6.7 lots", "12 lots"], "Beta × portfolio ÷ lot value = 1.2 × 1.3 crore ÷ 16.25 lakh = 9.6, roughly 10."),
     ("After the hedge, if the market falls", "The loss on the portfolio is largely offset by the gain on the short futures", ["The portfolio gains twice", "Both lose", "Margin is refunded"], "A short futures position gains when the index falls, offsetting the portfolio loss, with basis and beta risk remaining.")]),
]
Q = [
(1, 1, "A derivative is a contract whose value", "Depends on the value of an underlying asset", ["Is fixed by SEBI daily", "Is independent of any asset", "Is always zero at start"], "The underlying may be a share, index, currency or commodity."),
(3, 1, "A futures contract differs from a forward contract because futures are", "Standardised and traded on an exchange with a clearing guarantee", ["Always settled by delivery", "Traded only OTC", "Free of margin"], "Futures are exchange-traded with margining and a clearing corporation."),
(4, 1, "The buyer of a call option has", "The right but not the obligation to buy at the strike price", ["The obligation to buy", "The obligation to sell", "The right to sell only"], "He pays a premium for the right."),
(2, 1, "The Nifty 50 index is weighted by", "Free-float market capitalisation", ["Face value", "Price only", "Equal weights"], "Index weights follow free-float market capitalisation."),
(4, 2, "A European option can be exercised", "Only on expiry", ["Any time before expiry", "Only on the first day", "Only with SEBI approval"], "Index options in India are European."),
(4, 2, "An option is in-the-money if a call has", "Spot above the strike", ["Spot below the strike", "Spot equal to the premium", "Zero premium"], "Intrinsic value is positive when spot is above strike for a call."),
(3, 2, "The basis in futures is", "Spot price − futures price", ["Futures price × lot", "Margin ÷ lot", "Premium − strike"], "Basis is conventionally spot minus futures, and it converges to zero at expiry."),
(7, 2, "Mark-to-market in futures means", "Gains and losses are settled daily", ["Settled only at expiry", "Never settled", "Settled monthly by cheque"], "Daily MTM prevents losses accumulating."),
(4, 3, "A trader sells a put at ₹80 premium and the strike is 24,000. The break-even at expiry is", "23,920", ["24,080", "24,000", "23,840"], "Strike − premium = 24,000 − 80 = 23,920."),
(5, 3, "A covered call involves", "Holding shares and selling a call against them", ["Buying a call and a put", "Selling a naked put", "Buying shares on margin"], "It earns premium but caps the upside."),
(3, 3, "If spot is 24,500 and the cost of carry is positive, the futures price will normally be", "Above spot", ["Below spot", "Equal to strike", "Zero"], "Futures carry interest, so they are priced above spot, ignoring dividends."),
(7, 3, "The clearing corporation acts as", "Counterparty to every trade through novation, guaranteeing settlement", ["An advisor", "A stock exchange", "An insurance company"], "Novation makes it the buyer to every seller and vice versa."),
(4, 4, "As expiry approaches, an out-of-the-money option loses value mainly because of", "Time decay", ["Higher volatility", "Dividend", "Lot size change"], "Time value shrinks to zero at expiry."),
(4, 4, "Delta of a deep in-the-money call is close to", "1", ["0", "0.5", "−1"], "It moves nearly one-for-one with the underlying."),
(8, 4, "A trading member in the equity derivatives segment must have its dealers", "Pass the prescribed NISM certification", ["Hold a CA degree", "Be employed by the exchange", "Be above 60"], "Approved users and sales personnel require NISM certification."),
(9, 4, "Income from equity derivatives trading is generally treated for tax as", "Non-speculative business income", ["Capital gains", "Exempt income", "Salary"], "Futures and options are business income, reported under profits and gains of business."),
(5, 5, "A trader expecting a sharp fall but wishing to limit loss buys", "A put or a bear put spread", ["A naked short put", "A covered call", "A long straddle only"], "A put gains as the index falls with limited loss."),
(3, 5, "A hedger who holds stocks fears a fall. The hedge in futures is to", "Sell index futures", ["Buy index futures", "Buy a call", "Sell a put"], "A short future gains when the market falls."),
(7, 5, "Margin on a futures position protects", "The clearing corporation against default by the trader", ["The trader against loss", "The exchange against inflation", "The broker's salary"], "Initial margin covers likely loss until the next settlement."),
(10, 5, "A client complaint against a broker that is not resolved can be taken to", "The exchange, through its investor grievance process, and SEBI SCORES", ["The RBI Governor only", "No one", "The company's AGM"], "Exchanges and SEBI SCORES handle investor grievances."),
]
