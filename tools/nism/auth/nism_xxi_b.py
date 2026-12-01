"""Hand-written XXI-B (PMS Level 2) questions and cases. Figures asserted. Case questions carry 2 marks."""
import math
assert round(30 / 2, 2) == 15 and round(300 / 15, 1) == 20 and round(120 / 600 * 100, 1) == 20 and round(6 / 300 * 100, 1) == 2
_r = .6 * 12 + .4 * 8; _v = .6 ** 2 * 20 ** 2 + .4 ** 2 * 10 ** 2 + 2 * .6 * .4 * .5 * 20 * 10
assert round(_r, 1) == 10.4 and round(_v) == 208 and round(math.sqrt(_v), 2) == 14.42 and round(.6 * 20 + .4 * 10) == 16
assert round(7 + 1.2 * 5, 1) == 13.0 and 14 - 13 == 1
assert round((18 - 6) / 15, 2) == .8 and round((18 - 6) / 1.1, 2) == 10.91 and round(18 - (6 + 1.1 * 8), 1) == 3.2 and round(4 / 5, 1) == .8
assert 100 * .05 == 5
assert round(1_00_00_000 * .2 / 1, 0) == 20_00_000
CASES = [
dict(u=3, lvl=1, text="Alpha Ltd has net profit of ₹300 crore, 20 crore shares, equity of ₹1,500 crore, a share price of ₹300 and pays a dividend of ₹6 per share.",
 qs=[("Its EPS is", "₹15", ["₹300", "₹1,500", "₹6"], "300 crore ÷ 20 crore shares = ₹15."),
     ("Its P/E is", "20", ["15", "50", "2"], "300 ÷ 15 = 20."),
     ("Its ROE is", "20%", ["10%", "5%", "15%"], "300 ÷ 1,500 = 20%."),
     ("Its dividend yield is", "2%", ["5%", "20%", "0.5%"], "6 ÷ 300 = 2%.")]),
dict(u=15, lvl=2, text="A portfolio has 60% in Asset X (expected return 12%, standard deviation 20%) and 40% in Asset Y (expected return 8%, standard deviation 10%). The correlation between them is 0.5.",
 qs=[("The portfolio's expected return is", "10.4%", ["10%", "9.6%", "12%"], "0.6 × 12 + 0.4 × 8 = 10.4%."),
     ("The weighted average of the standard deviations is 16%. The portfolio's standard deviation is", "About 14.4%, which is lower than 16%", ["16%", "About 20%", "About 8%"], "Variance = 0.36×400 + 0.16×100 + 2×0.6×0.4×0.5×20×10 = 208; SD ≈ 14.4%."),
     ("The reduction in risk arises because", "The correlation is less than 1, so diversification helps", ["The returns are equal", "The weights are 50-50", "The assets are riskless"], "Imperfect correlation reduces portfolio risk below the weighted average."),
     ("If the correlation were +1, the standard deviation would be", "16%, with no diversification benefit", ["14.4%", "8%", "0%"], "At perfect correlation SD equals the weighted average.")]),
dict(u=16, lvl=3, text="The risk-free rate is 7%, the expected market return is 12% and a stock has a beta of 1.2. The stock is expected to return 14%.",
 qs=[("Its required return under the CAPM is", "13%", ["14%", "12%", "19%"], "7 + 1.2 × (12 − 7) = 13%."),
     ("The market risk premium is", "5%", ["12%", "7%", "1.2%"], "12 − 7."),
     ("The stock's alpha is", "+1%, so it earns more than required", ["−1%", "0%", "+2%"], "14 − 13 = +1%."),
     ("Beta measures", "Sensitivity to market (systematic) risk", ["Company-specific risk", "Dividend growth", "Liquidity"], "A beta above 1 amplifies market moves.")]),
dict(u=19, lvl=4, text="A bond fund has a modified duration of 5. Yields across the curve rise by 1 percentage point. The manager expects rates to rise further.",
 qs=[("The approximate change in the fund's value is", "A fall of about 5%", ["A rise of 5%", "A fall of 1%", "A fall of 50%"], "Change ≈ −modified duration × Δyield = −5 × 1% = −5%."),
     ("To protect against rising rates, the manager can", "Shorten duration, e.g. by moving to shorter-maturity bonds", ["Lengthen duration", "Buy long bonds only", "Ignore it"], "Shorter duration reduces sensitivity."),
     ("A barbell strategy holds", "Short and long maturities, with little in the middle", ["Only one maturity", "Only the middle maturity", "Only equity"], "It combines liquidity with yield."),
     ("Immunisation matches", "The portfolio duration to the investment horizon or liability", ["Equity to debt", "Fees to profit", "Coupons to inflation"], "It protects against interest rate moves.")]),
dict(u=20, lvl=5, text="A PMS portfolio returned 18% with a standard deviation of 15% and a beta of 1.1. The benchmark returned 14%. The risk-free rate is 6%. Tracking error is 5%.",
 qs=[("The Sharpe ratio is", "0.80", ["1.20", "0.27", "0.50"], "(18 − 6) ÷ 15 = 0.80."),
     ("The Treynor ratio is", "About 10.9", ["12", "0.8", "8"], "(18 − 6) ÷ 1.1 = 10.9."),
     ("Jensen's alpha, with a market return of 14%, is", "+3.2%", ["+4%", "+1.2%", "−3.2%"], "18 − [6 + 1.1 × (14 − 6)] = 18 − 14.8 = 3.2."),
     ("The information ratio is", "0.8", ["4", "1.25", "0.27"], "Excess return 4 ÷ tracking error 5 = 0.8.")]),
]
Q = [
(1, 1, "The time value of money means", "A rupee today is worth more than a rupee in future", ["Money loses value only in crises", "Future money is worth more", "It is a tax rule"], "Money can be invested to earn a return."),
(3, 1, "A share's P/B ratio compares", "Price with book value per share", ["Price with revenue", "Profit with sales", "Dividend with price"], "P/B = price ÷ book value per share."),
(4, 1, "A bond's coupon is", "The periodic interest payment on its face value", ["The issue price", "The redemption premium", "The tax"], "Coupon rate × face value."),
(7, 1, "A portfolio manager holds client assets", "In the client's name, as a fiduciary", ["In the manager's name", "In a pool with no records", "In a foreign account"], "Fiduciary duty applies."),
(9, 2, "The investment policy statement", "Records the client's objectives, constraints and risk profile", ["Lists only past returns", "Sets exchange hours", "Fixes the fee"], "It guides the portfolio."),
(12, 2, "A market-cap weighted index gives more weight to", "Larger companies by free-float market value", ["Smaller companies", "Equal weights", "Higher dividend payers only"], "Weights follow free-float market capitalisation."),
(13, 2, "Under the weak form of market efficiency", "Past prices cannot be used to earn abnormal returns", ["Insiders can always win", "Prices ignore news", "Markets are closed"], "Technical analysis should not give consistent excess return."),
(14, 2, "Loss aversion means", "Losses hurt more than equal gains please", ["Investors love losses", "Investors ignore losses", "Markets never fall"], "It is a behavioural bias."),
(15, 3, "Combining two assets with correlation below +1 produces", "Portfolio risk lower than the weighted average of the risks", ["Higher risk always", "No risk", "Equal risk"], "That is the basis of diversification."),
(16, 3, "In the CAPM, the required return is", "Risk-free rate + beta × market risk premium", ["Beta × risk-free rate", "Market return − risk-free", "Alpha + 1"], "The security market line."),
(17, 3, "Systematic risk is measured by", "Beta", ["Standard deviation of earnings", "Alpha", "Sharpe ratio"], "Beta measures sensitivity to the market."),
(18, 3, "A growth stock typically has", "A high P/E and lower dividend yield", ["A low P/E and high yield", "No earnings ever", "A fixed coupon"], "Investors pay for expected growth."),
(19, 4, "If yields rise, the price of a long-duration bond falls", "More than that of a short-duration bond", ["Less than", "Equally", "Not at all"], "Duration measures sensitivity."),
(20, 4, "The Sharpe ratio uses", "Total risk (standard deviation) in the denominator", ["Beta in the denominator", "Tracking error", "Dividend yield"], "Treynor uses beta."),
(21, 4, "Portfolio rebalancing is done to", "Bring weights back to the target after market moves", ["Maximise trading costs", "Avoid reporting", "Guarantee return"], "Drift changes risk."),
(10, 4, "Under current rules, long-term gains on listed equity above ₹1.25 lakh in a year are taxed at", "12.5%", ["10%", "20%", "30% flat"], "Held over 12 months."),
(11, 5, "A PMS manager received a client's securities and used them as collateral for his own loan. This is", "A serious breach of fiduciary duty and regulations", ["Permitted", "Standard", "Tax planning"], "Client assets must not be misused."),
(19, 5, "A bond's yield rises from 7% to 7.5% and its duration is 6. The price change is about", "−3%", ["+3%", "−0.5%", "−6%"], "−6 × 0.5% = −3%."),
(17, 5, "A beta of 0.8 means the stock", "Tends to move 0.8 times the market", ["Moves 8 times", "Moves opposite", "Has no risk"], "Lower sensitivity than the market."),
(20, 5, "A positive Jensen's alpha means the portfolio", "Earned more than CAPM predicted for its beta", ["Lost money", "Matched the market", "Has no risk"], "It is the excess over the required return."),
]
