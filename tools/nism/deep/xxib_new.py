# NISM XXI-B, units 12-21 (new theory and strategy units). Original text for UpperCrust Academy.
import math, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bond import price, mod, conv
R = lambda xs, f: [round(f(x), 2) for x in xs]

# --- numbers ---
# U15 two-asset
RA, SA, RB, SB = .12, .20, .07, .08
def prisk(w, rho): return math.sqrt((w * SA) ** 2 + ((1 - w) * SB) ** 2 + 2 * w * (1 - w) * rho * SA * SB)
def pret(w): return w * RA + (1 - w) * RB
RHO = .2
WMV = (SB ** 2 - RHO * SA * SB) / (SA ** 2 + SB ** 2 - 2 * RHO * SA * SB)
WS = [0, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1]
# U16
RF, RM = 6.5, 12.5
# U17 VaR
VAL = 100; VOL = .18; D1 = VOL / math.sqrt(250)
VAR = {c: z * D1 * VAL for c, z in ((90, 1.2816), (95, 1.6449), (99, 2.3263))}
# U18 DDM
D0, G, K = 5, .08, .12
GS = [0, .02, .04, .06, .08, .10]
# U19 barbell vs bullet
mb = mod(7, .07, 10); m3 = mod(7, .07, 3); m20 = mod(7, .07, 20)
wS = (m20 - mb) / (m20 - m3)       # weight in 3y (rest in 20y) to match duration
bar_c = lambda dy: wS * conv(7, .07, 3) + (1 - wS) * conv(7, .07, 20)
SH = [-200, -150, -100, -50, 0, 50, 100, 150, 200]
def chg(c, n, dbp): return (price(c, .07 + dbp / 1e4, n) / price(c, .07, n) - 1) * 100
bullet = [round(chg(7, 10, d), 2) for d in SH]
barbell = [round(wS * chg(7, 3, d) + (1 - wS) * chg(7, 20, d), 2) for d in SH]
# U21 drift
EQR = [.15, -.10, .20, .08, .12]; DBR = [.06] * 5
e, d = 60.0, 40.0; WE = [60.0]
for a, b in zip(EQR, DBR):
    e *= 1 + a; d *= 1 + b; WE.append(round(e / (e + d) * 100, 1))
# U14 prospect theory
v = lambda x: x ** .88 if x >= 0 else -2.25 * (-x) ** .88
PX = [-100, -75, -50, -25, 0, 25, 50, 75, 100]
# U20 Brinson (see text)

U12 = dict(n=12, title="Introduction to indices", w=5,
overview="How an index is built and why the method matters: price, equal and market-cap weights, free-float, price versus total return indices, reconstitution and the uses of indices for a portfolio manager.",
focus=["Compute an index value.", "Compare weighting methods.", "Distinguish price and total return indices.", "Use indices as benchmarks and for passive investing."],
chapter=[
("st", "Which index is 'the market'?", "A client asks Dev, \"The Nifty rose 6.5%. Why did my portfolio rise only 5%?\" Ms Rao: \"First, **which index**, built **how**? An index is a recipe. Change the recipe and the number changes.\""),
("h", "What an index is"),
("p", "An **index** is a number that tracks the combined value of a defined basket of securities, so that one figure shows how a market, sector or style is performing. It is calculated on a **base date and base value**: **Index = (current basket value ÷ base basket value) × base index value**."),
("h", "Weighting methods"),
("tbl", [["Method", "Weight of a stock", "Effect"], ["Price-weighted", "Its price", "A high-priced share dominates, whatever the company's size"], ["Equal-weighted", "Same for all", "Small companies matter as much as big ones; needs frequent rebalancing"], ["Market-cap weighted", "Its market capitalisation", "Large companies dominate; self-adjusting"], ["Free-float market-cap weighted", "Market cap of shares actually available to the public", "Used for the Nifty 50 and Sensex; excludes promoter holdings"]], [0.25, 0.3, 0.45]),
("ex", "Same stocks, different index", "Three stocks: A (market cap ₹500, up 5%), B (₹300, up 20%), C (₹200, down 10%). **Cap-weighted** return = 0.5 × 5 + 0.3 × 20 + 0.2 × (−10) = **6.5%**. **Equal-weighted** return = (5 + 20 − 10) ÷ 3 = **5.0%**. The recipe changed the answer."),
("ch", "One year, two recipes", "bar", ["Cap-weighted", "Equal-weighted"], [["Index return (%)", [6.5, 5.0]]], "Because the biggest stock (A) rose only 5% and the middle one (B) rose 20%, the weighting changes the result. Choose a benchmark whose recipe matches your portfolio.", "", "Return (%)"),
("h", "Price index versus total return index"),
("p", "A **price index** counts only price changes. A **total return index (TRI)** also assumes dividends are **reinvested**, so it is the fair benchmark for a portfolio that receives dividends. A TRI always rises a little faster than the matching price index."),
("h", "Construction and maintenance"),
("ul", ["**Selection criteria**: liquidity, low **impact cost**, free-float size, listing history and eligibility for derivatives.", "**Reconstitution**: the constituents are reviewed periodically (typically half-yearly) and stocks may enter or leave.", "**Rebalancing** resets weights; **corporate actions** such as splits and bonus issues are adjusted so the index does not jump."]),
("h", "Uses"),
("ul", ["**Benchmark** to judge managers.", "**Underlying** for index funds, ETFs, futures and options.", "**Barometer** of the market and asset-allocation reference.", "**Tracking error** measures how closely a passive product follows the index."]),
("co", "warn", "Exam trap", "**Free-float** excludes promoter and locked-in shares. A **price index ignores dividends**; use a TRI for fair comparison. **Equal weight** needs more rebalancing than **cap weight**."),
])

U13 = dict(n=13, title="Concept of informational efficiency", w=5,
overview="Whether prices already contain all information: the three forms of market efficiency, the evidence, the anomalies and what it all means for active and passive management.",
focus=["Define the weak, semi-strong and strong forms.", "Link each form to the strategies it rules out.", "List common anomalies.", "Explain the active versus passive debate."],
chapter=[
("st", "The tip that came too late", "A colleague tells Dev, \"I bought the stock the moment the results came out and still missed the jump.\" Ms Rao smiles. \"By the time you read it, thousands of computers had read it first. That is **informational efficiency**: prices move on news so fast that you rarely catch the gain.\""),
("h", "The idea"),
("p", "A market is **informationally efficient** when security prices **fully and quickly reflect available information**. Then no one can consistently earn **excess (risk-adjusted) returns** using that information. Prices change when news arrives, and news is random, so prices follow a **random walk**."),
("tbl", [["Form", "Prices reflect", "What no longer works"], ["Weak", "All past price and volume data", "Technical analysis (chart patterns)"], ["Semi-strong", "All public information", "Fundamental analysis of public data"], ["Strong", "All information including private (insider)", "Even insider information"]], [0.2, 0.42, 0.38]),
("ch", "Price reaction to good news at day 0 (illustrative)", "line", list(range(-5, 6)), [["Efficient market (jumps at once)", [0, 0, 0, 0, 0, 5, 5, 5, 5, 5, 5]], ["Slow-reacting market (drifts)", [0, 0, 0, 0, 0, 2, 3, 4, 4.5, 5, 5]]], "In an efficient market the whole gain is gained on day 0; afterwards a buyer earns nothing extra. In a slow market there is time to profit.", "Days around the news", "Cumulative return (%)"),
("h", "Evidence and anomalies"),
("ul", ["**Event studies** show most price adjustment is very fast, supporting semi-strong efficiency in liquid markets.", "Persistent **anomalies**: the **size effect** (small caps beat), **value effect**, **momentum**, **post-earnings drift**, calendar effects. Many weaken when they become well known or after costs.", "Insider trading profits show the **strong form** does not hold; that is why insider trading is illegal."]),
("h", "Three kinds of efficiency"),
("tbl", [["Kind", "Meaning"], ["Informational", "Prices reflect information"], ["Operational", "Low trading cost and fast execution"], ["Allocational", "Capital flows to the best uses"]], [0.3, 0.7]),
("h", "What it means for managers"),
("p", "The more efficient a market, the harder to beat it. This favours **passive** investing in liquid large-cap segments, while **active** management has more room in **less efficient** areas such as small caps. Active managers must earn their fee **after costs**."),
("co", "warn", "Exam trap", "**Weak form** efficiency rules out **technical** analysis only. **Semi-strong** also rules out fundamental analysis. Anomalies are evidence **against** efficiency; costs often remove them."),
])

U14 = dict(n=14, title="Behavioural finance", w=5,
overview="Why intelligent people make predictable mistakes: the main biases, prospect theory and how a manager designs a process to resist them.",
focus=["Name and recognise key biases.", "Explain prospect theory and loss aversion.", "Link biases to market anomalies.", "Design simple guardrails."],
chapter=[
("st", "The client who sold at the bottom", "In a sharp fall, a client orders Dev to sell everything. Three months later markets recover. \"Why did I do that?\" he asks. Ms Rao: \"Because a loss hurts about twice as much as a gain pleases. Classic finance assumes we are calculators. **Behavioural finance** studies how we really are.\""),
("h", "Prospect theory"),
("p", "Kahneman and Tversky found that people judge outcomes as **gains or losses from a reference point**, not by final wealth, and that **losses loom larger than gains** (loss aversion, roughly twice as strong)."),
("ch", "How a gain or loss 'feels' (value function, illustrative)", "line", PX, [["Felt value of a gain or loss", R(PX, v)]], "A loss of 50 feels about twice as bad as a gain of 50 feels good. The curve is steeper on the loss side.", "Change in wealth", "Felt value"),
("h", "Common biases"),
("tbl", [["Bias", "What happens", "Effect on portfolio"], ["Overconfidence", "Believing your skill is higher than it is", "Excess trading, concentrated bets"], ["Anchoring", "Fixing on an irrelevant number (purchase price)", "Waiting to 'get back to break-even'"], ["Loss aversion and disposition effect", "Sell winners early, hold losers", "Tax and return drag"], ["Mental accounting", "Treating money as separate pots", "Holding low-yield cash and expensive debt"], ["Herding", "Following the crowd", "Bubbles and panics"], ["Confirmation bias", "Seeking evidence that agrees with you", "Ignored warning signs"], ["Recency bias", "Over-weighting recent events", "Chasing last year's best fund"], ["Framing", "Choice changes with presentation", "Inconsistent decisions"], ["Regret aversion", "Avoiding actions that could cause regret", "Inaction"]], [0.25, 0.4, 0.35]),
("h", "Cognitive and emotional errors"),
("ul", ["**Cognitive errors** come from faulty thinking and can be reduced with better information or training.", "**Emotional biases** come from feelings and are harder to fix; the manager **adapts to them** (for example, by agreeing a rules-based plan)."]),
("h", "What a manager does about it"),
("ul", ["A written **investment policy statement** agreed in calm times.", "**Systematic rebalancing** instead of gut feelings.", "**Pre-set** exit and review rules; keep a decision journal.", "Educate clients about the volatility to expect."]),
("co", "warn", "Exam trap", "**Loss aversion** means a loss hurts **more** than an equal gain pleases. Behavioural finance **does not claim markets are always wrong**, only that people are not always rational."),
])

U15 = dict(n=15, title="Introduction to modern portfolio theory", w=5,
overview="Harry Markowitz's insight: risk depends on how holdings move together. Return, variance, covariance, correlation, the diversification effect and the efficient frontier.",
focus=["Compute portfolio return and risk for two assets.", "Explain correlation and diversification.", "Find the minimum-variance mix.", "Describe the efficient frontier."],
chapter=[
("st", "Two imperfect friends", f"Dev tests two assets: Equity E (return {RA*100:.0f}%, risk {SA*100:.0f}%) and Bonds B (return {RB*100:.0f}%, risk {SB*100:.0f}%). He expects a 50-50 mix to have risk of 14%, the average. It comes out lower. \"How?\" Ms Rao: \"They do not move together. When one falls the other often holds. **That gap is the free lunch.**\""),
("h", "Ingredients"),
("ul", ["**Expected return** of a portfolio = weighted average of asset returns: Rp = wA·RA + wB·RB.", "**Variance and standard deviation** measure how widely returns scatter.", "**Covariance** shows whether two returns move together; **correlation (ρ)** scales it from −1 to +1.", "**Portfolio variance** = wA²σA² + wB²σB² + 2·wA·wB·ρ·σA·σB."]),
("ex", "Risk of a 50-50 mix", f"w = 0.5 each, ρ = 0.2: variance = 0.25 × 0.04 + 0.25 × 0.0064 + 2 × 0.25 × 0.2 × 0.20 × 0.08 = {(.5*SA)**2+(.5*SB)**2+2*.25*.2*SA*SB:.5f}. Risk = **{prisk(.5, .2)*100:.2f}%**, well below the 14% average. Return = **{pret(.5)*100:.1f}%**."),
("ch", "Portfolio risk as the equity weight rises (three correlations)", "line", [int(w * 100) for w in WS], [["Correlation +1 (move together)", [round(prisk(w, 1) * 100, 2) for w in WS]], ["Correlation 0.2", [round(prisk(w, .2) * 100, 2) for w in WS]], ["Correlation −0.5", [round(prisk(w, -.5) * 100, 2) for w in WS]]], "With ρ = 1 risk is just the average; the lower the correlation the lower the curve. With low correlation a small equity share **reduces** risk below that of bonds alone.", "Equity weight (%)", "Portfolio risk (%)"),
("ex", "Minimum-variance mix", f"For ρ = 0.2, the minimum-risk weight in equity = (σB² − ρσAσB) ÷ (σA² + σB² − 2ρσAσB) = **{WMV*100:.1f}%**, giving risk of **{prisk(WMV,.2)*100:.2f}%**, below even the risk of bonds ({SB*100:.0f}%)."),
("h", "Efficient frontier"),
("p", "Plot every possible mix by risk and return. The **efficient frontier** is the upper edge: for each level of risk the **highest return**, or for each return the **lowest risk**. Portfolios below the frontier are **inefficient**. The investor picks the point on the frontier that matches his **risk tolerance**."),
("co", "warn", "Exam trap", "Diversification works when **correlation is below +1**. Portfolio risk is **not** the weighted average of risks unless ρ = +1. Only the **efficient frontier** is relevant for rational choice."),
])

U16 = dict(n=16, title="Introduction to capital market theory", w=5,
overview="From one portfolio to the whole market: the risk-free asset, capital market line, beta, the security market line, CAPM and multi-factor models.",
focus=["Explain CML and SML.", "Compute expected return with CAPM.", "Interpret beta and alpha.", "Describe APT and factor models."],
chapter=[
("st", "What return should this stock earn?", "Dev's analyst believes a stock will return 16%. \"Is that good?\" Ms Rao: \"Good **compared to what risk?** Ask what a stock with that risk **should** earn. If it earns more, it is cheap. If less, expensive.\" That 'should' is the **CAPM**."),
("h", "The capital market line"),
("p", "Add a **risk-free asset** and the best strategy becomes: hold the **market portfolio** (the tangency portfolio on the frontier) and mix it with the risk-free asset. The straight line is the **capital market line (CML)**. Its slope is the market's **Sharpe ratio**: (Rm − Rf) ÷ σm. Efficient portfolios lie on the CML."),
("h", "Beta and the SML"),
("p", "**Beta** measures a stock's sensitivity to the market: **β = Cov(stock, market) ÷ Var(market)**. Beta of 1.2 means the stock tends to move 1.2% for a 1% market move. Only **market (systematic) risk** is rewarded, since the rest can be diversified away."),
("p", "**CAPM: Expected return = Rf + β × (Rm − Rf).** Plotted against beta, this line is the **security market line (SML)**."),
("ex", "CAPM", f"Rf = {RF}%, Rm = {RM}%, so the market premium = {RM-RF:.1f}%. A stock with β = 1.3 should return {RF} + 1.3 × {RM-RF:.1f} = **{RF+1.3*(RM-RF):.1f}%**. If the analyst expects 16%, it earns **alpha** of {16-(RF+1.3*(RM-RF)):.1f}% and looks underpriced."),
("ch", "The security market line", "line", [0, .5, 1, 1.5, 2], [["Required return (%)", R([0, .5, 1, 1.5, 2], lambda b: RF + b * (RM - RF))]], "At beta 0 you earn the risk-free rate; at beta 1, the market return; the line rises by the market premium per unit of beta. A stock above the line is undervalued; below it, overvalued.", "Beta", "Required return (%)"),
("ul", ["**Portfolio beta** = weighted average of the betas.", "**CML** uses **total risk**; **SML** uses **beta**.", "CAPM assumptions include one-period investing, no taxes or costs and agreement on expectations. They are simplifications."]),
("h", "Beyond one factor"),
("p", "**Arbitrage pricing theory (APT)** says returns come from several risk factors (inflation, growth, interest rate changes). **Fama-French** models add **size** and **value** factors; others add **momentum** and **quality**. Factors let managers explain and target sources of return."),
("co", "warn", "Exam trap", "**CML** is for **efficient portfolios** (total risk); **SML** is for **individual securities** (beta). A stock **above** the SML is **undervalued**. Beta of the risk-free asset is **0**, of the market **1**."),
])

U17 = dict(n=17, title="Risk", w=10,
overview="Understanding and measuring portfolio risk: types of risk, standard deviation, downside measures, value at risk, stress tests, drawdown and risk budgeting.",
focus=["List and classify risks.", "Compute value at risk.", "Use stress tests and scenario analysis.", "Describe risk budgeting and limits."],
chapter=[
("st", "The Monday morning question", f"The client's wife asks Dev, \"How much can we lose in a bad month?\" 'Risk is volatility' is not an answer. Ms Rao teaches him to give a number: \"With 95% confidence, on a normal day you should not lose more than ₹{VAR[95]:.2f} crore on this ₹100 crore portfolio.\" That is **value at risk**."),
("h", "Types of risk"),
("tbl", [["Risk", "Meaning"], ["Systematic (market) risk", "Affects the whole market; cannot be diversified away"], ["Unsystematic risk", "Specific to a company or sector; diversifiable"], ["Credit risk", "Borrower fails to pay"], ["Liquidity risk", "Cannot trade without moving price"], ["Concentration risk", "Too much in one name, sector or factor"], ["Operational risk", "Failures in people, processes, systems"], ["Model risk", "A wrong or misused model"], ["Regulatory / compliance risk", "Breach of rules"]], [0.32, 0.68]),
("h", "Measures"),
("ul", ["**Standard deviation** is total risk; **beta** is market risk; **tracking error** is risk against a benchmark.", "**Downside deviation** and **semi-variance** count only below-target returns.", "**Maximum drawdown** is the largest fall from peak to trough.", "**Value at risk (VaR)** = the largest loss not expected to be exceeded at a stated **confidence** over a stated **period**."]),
("h", "Value at risk"),
("p", "**Parametric VaR** assumes normal returns: VaR = z × σ × portfolio value, where z is 1.645 for 95% and 2.326 for 99%. **Historical VaR** reads the loss from past returns. **Monte Carlo VaR** simulates thousands of scenarios. **Expected shortfall (CVaR)** is the average loss **when VaR is exceeded**."),
("ex", "One-day VaR", f"₹100 crore portfolio, annual volatility 18%. Daily volatility = 18% ÷ √250 = **{D1*100:.3f}%**. 95% one-day VaR = 1.645 × {D1*100:.3f}% × 100 = **₹{VAR[95]:.2f} crore**. 99% VaR = 2.326 × {D1*100:.3f}% × 100 = **₹{VAR[99]:.2f} crore**. For a 10-day VaR multiply by √10."),
("ch", "One-day VaR rises with confidence (₹ crore on ₹100 crore)", "bar", ["90%", "95%", "99%"], [["VaR (₹ crore)", [round(VAR[c], 2) for c in (90, 95, 99)]]], "Demanding more confidence needs a bigger buffer. VaR says nothing about how bad the loss is **beyond** the limit, which is why expected shortfall and stress tests are added.", "Confidence level", "₹ crore"),
("h", "Stress tests and scenarios"),
("p", "**Stress tests** apply extreme but plausible shocks (for example, a 20% market fall, a 2% rise in yields, a sector crisis) and measure the loss. **Scenario analysis** examines how the portfolio would behave in defined events such as 2008 or 2020. They cover the fat tails that VaR misses."),
("h", "Managing risk"),
("ul", ["**Risk budgeting**: allocate the total risk allowed among strategies and managers.", "**Limits**: position, sector, liquidity, drawdown, VaR limits with escalation.", "**Hedging** with derivatives and **diversification** across factors.", "**Independent risk function** and regular reporting to the board."]),
("co", "warn", "Exam trap", "VaR is a **threshold, not a maximum loss**. A longer horizon raises VaR by the **square root of time**. Diversification removes **unsystematic** risk only."),
])

U18 = dict(n=18, title="Equity portfolio management strategies", w=15,
overview="How an equity portfolio is built: passive and active styles, valuation with discounted dividends and multiples, factor and core-satellite approaches, construction, concentration and trading costs.",
focus=["Compare passive, active and factor strategies.", "Value a share with the dividend discount model.", "Explain construction, position sizing and costs.", "Match style to client need."],
chapter=[
("st", "Three portfolios, one client", "Mr Singhania asks Dev for three proposals: an **index copy** (cheap, no surprises), a **concentrated best-ideas** portfolio (high conviction) and a **blend**. \"Which is best?\" \"The one that fits **your** objective, your cost tolerance and your temperament,\" says Ms Rao."),
("h", "Passive, active and in between"),
("tbl", [["Approach", "Idea", "Cost", "Risk against benchmark"], ["Passive (indexing)", "Own the index; accept its return", "Lowest", "Tracking error near zero"], ["Enhanced indexing", "Index plus small tilts", "Low", "Small"], ["Core-satellite", "Index core plus active satellites", "Medium", "Moderate"], ["Factor / smart beta", "Rules-based tilt to value, quality, momentum, low volatility", "Low to medium", "Moderate"], ["Active (diversified)", "Stock selection across the market", "High", "Moderate to high"], ["Concentrated active", "15 to 25 high-conviction stocks", "High", "High"], ["Long-short", "Buy winners and short losers", "High", "Depends on net exposure"]], [0.2, 0.36, 0.14, 0.3]),
("p", "**Active share** measures how different the portfolio is from its benchmark; a high active share with low costs gives a manager a chance to beat it."),
("h", "Top-down and bottom-up"),
("p", "**Top-down** moves from the economy to sectors to stocks. **Bottom-up** picks the stock by company analysis, ignoring the cycle. Many managers combine them."),
("h", "Valuing a share"),
("p", "**Dividend discount model (Gordon growth)**: **Value = D1 ÷ (r − g)**, where D1 is next year's dividend, r the required return and g the steady growth rate (g must be below r). Justified **P/E = payout ratio ÷ (r − g)**."),
("ex", "Gordon growth", f"A share paid ₹{D0} last year; dividends grow {G*100:.0f}% a year; required return {K*100:.0f}%. D1 = {D0} × 1.08 = ₹{D0*(1+G):.2f}. Value = {D0*(1+G):.2f} ÷ ({K:.2f} − {G:.2f}) = **₹{D0*(1+G)/(K-G):.0f}**. If the market price is ₹110 the share looks cheap; at ₹160, expensive."),
("ch", "Share value is very sensitive to growth (required return 12%)", "line", [int(g * 100) for g in GS], [["Value (₹)", [round(D0 * (1 + g) / (K - g), 1) for g in GS]]], "A small change in assumed growth changes value sharply as g gets close to r. That is why analysts test several growth cases.", "Growth rate g (%)", "Value of the share (₹)"),
("ul", ["**Multiples**: P/E, P/B, EV/EBITDA, **PEG** (P/E ÷ growth), compared with peers and history.", "**Free cash flow** discounting for companies that do not pay dividends.", "**Screening and ranking** on quality, valuation and momentum, then deep research on the shortlist."]),
("h", "Construction and trading"),
("ul", ["**Position sizing**: equal weight, conviction weight or risk-based weight, with single-stock and sector caps.", "**Concentration** raises both potential return and risk of underperformance.", "**Turnover** brings brokerage, **impact cost** (the extra price paid for a large order in a thin stock) and tax; the manager must make the gain bigger than the cost.", "**Liquidity management** matters most in small caps."]),
("co", "warn", "Exam trap", "The Gordon model fails when **g ≥ r**. A **concentrated** portfolio has **higher** tracking error. **Passive** means low cost, not no risk."),
])

U19 = dict(n=19, title="Fixed income portfolio management strategies", w=15,
overview="Managing bonds in a portfolio: passive and active approaches, duration management, yield curve strategies (bullet, barbell, ladder), immunisation, cash-flow matching and credit strategies.",
focus=["Compare buy-and-hold, indexing and active bond strategies.", "Use duration to express an interest-rate view.", "Explain bullet, barbell and ladder.", "Describe immunisation and cash-flow matching."],
chapter=[
("st", "Matching the bills", f"A trust must pay ₹5 crore to scholarship students in exactly 7 years. Dev: \"We can buy a bond that matures in 7 years.\" Ms Rao: \"If rates fall, our coupons reinvest at less. If rates rise, our bond price falls. Is there a way to be **safe against both**?\" There is. It is called **immunisation**."),
("h", "Passive strategies"),
("ul", ["**Buy-and-hold**: buy bonds and keep them to maturity; no active views, low cost.", "**Indexing**: replicate a bond index (sampling, since many bonds are illiquid).", "**Laddering**: spread holdings across many maturities so some bonds mature each year."]),
("h", "Active strategies"),
("ul", ["**Interest-rate anticipation**: lengthen duration if you expect yields to **fall**; shorten if you expect them to **rise**.", "**Yield curve strategies**: use the shape of the curve (riding the curve, rolldown, steepener/flattener trades).", "**Credit and spread strategies**: buy bonds whose spread will narrow, avoid those at risk of downgrade.", "**Sector and security selection**: government versus corporate, bonds that are undervalued relative to peers."]),
("h", "Bullet, barbell and ladder"),
("tbl", [["Structure", "Holdings", "Behaviour"], ["Bullet", "Bonds clustered around one maturity", "Targets a specific horizon"], ["Barbell", "Short and long bonds, nothing in the middle", "Higher convexity at the same duration"], ["Ladder", "Equal amounts in each maturity", "Steady reinvestment, lower rate risk"]], [0.2, 0.42, 0.38]),
("ch", "Price change for a parallel yield shift: bullet versus duration-matched barbell", "line", SH, [["Bullet (10-year bond)", bullet], ["Barbell (3-year + 20-year)", barbell]], f"Both start with the same duration ({mb:.2f}). The barbell holds {wS*100:.0f}% in the 3-year and {(1-wS)*100:.0f}% in the 20-year. It has **more convexity**, so it gains more when yields fall and loses less when they rise, in parallel moves. The cost is lower yield or more risk if the curve twists.", "Change in yield (basis points)", "Change in portfolio value (%)"),
("h", "Immunisation and cash-flow matching"),
("p", "**Immunisation** sets the portfolio's **duration equal to the investment horizon**. If rates rise, reinvestment income rises and offsets the price fall; if rates fall, the price rise offsets weaker reinvestment. The target value is secured for **small, parallel shifts**, and the portfolio must be **rebalanced** as duration drifts. **Cash-flow matching (dedication)** buys bonds whose payments exactly match the liabilities, avoiding interest-rate risk but costing more."),
("ex", "Immunising a 7-year liability", "The trust needs money in 7 years. A bond portfolio with a **Macaulay duration of 7 years** is immunised even if its average maturity is longer. If duration were 9 years, a rate **rise** would hurt more (price falls outweigh reinvestment gains)."),
("ul", ["**Contingent immunisation**: manage actively as long as the portfolio stays above a **safety floor**; otherwise lock in immunisation.", "**Leverage and derivatives**: interest rate futures adjust duration quickly and cheaply.", "**Credit analysis** looks at business, financial ratios, structure and security."]),
("co", "warn", "Exam trap", "Immunisation matches **duration to the horizon**, not maturity to the horizon. A **barbell** has **more convexity** than a duration-matched bullet. If you expect rates to **fall**, **extend** duration."),
])

U20 = dict(n=20, title="Performance measurement and evaluation of portfolio managers", w=10,
overview="Measuring and explaining performance: time- and money-weighted returns, risk-adjusted ratios, attribution into allocation and selection, GIPS and valuation standards.",
focus=["Compute TWRR and risk-adjusted ratios.", "Perform a simple Brinson attribution.", "Explain GIPS composites and advertising guidelines.", "Describe valuation of securities by portfolio managers."],
chapter=[
("st", "Why did we beat the benchmark?", "The portfolio beat its benchmark by 0.8%. The client asks Dev: \"Was it **skill**, or was it just luck in picking the sector?\" Ms Rao draws a table. \"Attribution splits the gain into **where we put the money** and **what we bought there**.\""),
("h", "Returns"),
("ul", ["**Time-weighted rate of return (TWRR)** removes the effect of cash flows into and out of the portfolio and is used to judge **managers**.", "**Money-weighted rate of return (MWRR/IRR)** reflects the timing of cash flows and shows the **investor's** experience.", "**Annualise** returns for periods over a year; **report net of fees**."]),
("h", "Risk-adjusted measures"),
("tbl", [["Measure", "Formula", "Use"], ["Sharpe", "(Rp − Rf) ÷ σp", "Return per unit of total risk"], ["Treynor", "(Rp − Rf) ÷ βp", "Return per unit of market risk"], ["Jensen's alpha", "Rp − [Rf + βp(Rm − Rf)]", "Return above CAPM expectation"], ["Information ratio", "(Rp − Rb) ÷ tracking error", "Active return per unit of active risk"], ["Sortino", "(Rp − target) ÷ downside deviation", "Penalises only losses"], ["M-squared", "Rf + Sharpe × σm", "Portfolio return if it had the market's risk"]], [0.22, 0.4, 0.38]),
("ex", "Treynor versus Sharpe", "Portfolio return 14%, risk-free 6%, beta 1.1, standard deviation 16%. Sharpe = 8 ÷ 16 = **0.50**. Treynor = 8 ÷ 1.1 = **7.27**. Use Sharpe for a stand-alone portfolio; Treynor when it is one part of a diversified whole."),
("h", "Performance attribution (Brinson)"),
("p", "Split the **excess return** over the benchmark into: **Allocation** = (wp − wb) × (rb,i − Rb): effect of over- or under-weighting a sector; **Selection** = wb × (rp,i − rb,i): effect of picking better stocks within the sector; **Interaction** = (wp − wb) × (rp,i − rb,i): the combined effect."),
("tbl", [["Sector", "Portfolio weight", "Benchmark weight", "Portfolio return", "Benchmark return"], ["A", "60%", "50%", "12%", "10%"], ["B", "40%", "50%", "4%", "6%"], ["Total", "", "", "8.8%", "8.0%"]], [0.16, 0.2, 0.2, 0.22, 0.22]),
("ex", "Reading the table", "Benchmark return = 0.5 × 10 + 0.5 × 6 = 8.0%. Portfolio = 0.6 × 12 + 0.4 × 4 = 8.8%, excess **0.8%**. **Allocation**: A (0.6 − 0.5)(10 − 8) = 0.2; B (0.4 − 0.5)(6 − 8) = 0.2; total **0.4%**. **Selection**: A 0.5 × (12 − 10) = 1.0; B 0.5 × (4 − 6) = −1.0; total **0.0%**. **Interaction**: A 0.1 × 2 = 0.2; B (−0.1)(−2) = 0.2; total **0.4%**. Sum = 0.8%. The gain came from sector weights, not stock picking."),
("ch", "Where the 0.8% excess return came from", "bar", ["Allocation", "Selection", "Interaction", "Total"], [["Contribution (%)", [0.4, 0.0, 0.4, 0.8]]], "Allocation and interaction explain all of the gain; stock selection added nothing, so it earned no credit for stock-picking skill.", "", "Percentage points"),
("h", "GIPS and valuation"),
("ul", ["**GIPS** (Global Investment Performance Standards): a voluntary code requiring **firm-wide compliance**, **composites** (all similar discretionary portfolios grouped together, so no cherry-picking), time-weighted returns and fair presentation.", "**GIPS advertising guidelines** apply when firms advertise results and claim compliance: a required disclosure and balanced presentation.", "**Valuation by portfolio managers**: listed securities at exchange closing price; unlisted and illiquid securities at **fair value** under an approved policy, applied consistently, with independent review."]),
("co", "warn", "Exam trap", "**Allocation** is about **weights**; **selection** is about **picks within a sector**. **Treynor** uses beta; **Sharpe** uses standard deviation. **Composites** must include **all** similar portfolios."),
])

U21 = dict(n=21, title="Portfolio rebalancing", w=5,
overview="Why portfolios drift and how to bring them back: costs, calendar and threshold rules, and the difference between buy-and-hold, constant-mix and portfolio-insurance strategies.",
focus=["Explain why rebalancing is needed.", "Compare calendar, threshold and combined rules.", "Describe buy-and-hold, constant mix and CPPI.", "Weigh costs against benefits."],
chapter=[
("st", "The portfolio that grew too bold", f"Dev starts a client at 60% equity and 40% debt. After five years of good equity markets the portfolio is {WE[-1]:.0f}% equity. \"Nothing was wrong with any decision,\" says Ms Rao. \"But the portfolio is no longer the one the client agreed to. **Drift is silent risk.**\""),
("h", "Why portfolios drift"),
("ch", "Equity share of a portfolio that began at 60% (no rebalancing)", "line", [0, 1, 2, 3, 4, 5], [["Equity weight (%)", WE]], "Equity returns of +15%, −10%, +20%, +8%, +12% against 6% debt pushed the equity weight above the target in most years. Risk rose while no one was watching.", "Year", "Equity weight (%)"),
("h", "Costs and benefits"),
("ul", ["**Benefit**: keeps risk at the level the client agreed; sells high and buys low in a mean-reverting market.", "**Costs**: brokerage, impact cost, **taxes** on gains realised, and the risk of selling a winner too early in a trending market.", "**Difficulties**: illiquid holdings, lumpy investments, client cash flows to use first."]),
("h", "When to rebalance"),
("tbl", [["Policy", "Rule", "Pro", "Con"], ["Calendar", "At fixed dates (quarterly, annual)", "Simple, predictable", "May trade when not needed or miss big drift"], ["Threshold (percentage band)", "When a weight moves beyond a band (for example ±5%)", "Acts only when needed", "Needs frequent monitoring"], ["Combination", "Review on dates, trade only if outside the band", "Balances both", "More rules"]], [0.18, 0.34, 0.2, 0.28]),
("h", "Strategies compared"),
("tbl", [["Strategy", "How it works", "Behaviour"], ["Buy-and-hold", "Never trade; weights drift with markets", "Does well in strong trends; risk rises as equity grows"], ["Constant mix", "Rebalance to fixed weights (60:40)", "Sells winners, buys losers; does well in choppy markets"], ["CPPI (portfolio insurance)", "Equity = multiplier × (portfolio value − floor)", "Buys as markets rise, sells as they fall; protects a floor, suffers in whipsaws"]], [0.22, 0.4, 0.38]),
("ex", "CPPI", "Portfolio ₹100, floor ₹80, multiplier 4. **Cushion** = 100 − 80 = 20. Equity = 4 × 20 = **₹80**, rest in safe assets. If equity falls 10%, value = 100 − 8 = 92, cushion 12, equity target = 48: the manager **sells equity**. If equity rises 10%, value 108, cushion 28, equity target 112, limited to 108 with no leverage."),
("co", "warn", "Exam trap", "**Constant mix** is a **contrarian** strategy; **CPPI** is **momentum-like**. **Buy-and-hold** lets risk drift. Rebalancing is not free: **consider tax and costs**."),
])

F = {
12: [("Free-float market capitalisation", "Free-float market cap is the market value of only those shares available for public trading.", "A company with 40% promoter holding has 60% of its market cap counted.", "Free-float includes promoter shares."),
     ("Total return index", "A total return index assumes dividends are reinvested, so it captures price change plus income.", "A TRI rises faster than the price index of the same basket.", "A price index includes dividends."),
     ("Equal-weighted index", "An equal-weighted index gives every constituent the same weight.", "A small company moves the index as much as a large one.", "Equal weighting favours large companies."),
     ("Tracking error", "Tracking error is the standard deviation of the difference between portfolio and index returns.", "An index fund with tracking error of 0.1% follows the index closely.", "Tracking error measures total portfolio risk.")],
13: [("Weak-form efficiency", "Weak-form efficiency means prices already reflect all past price and volume information.", "Chart patterns cannot earn excess returns.", "Weak form rules out fundamental analysis."),
     ("Semi-strong efficiency", "Semi-strong efficiency means prices reflect all public information.", "Reading a published annual report gives no edge.", "Semi-strong includes insider information."),
     ("Strong-form efficiency", "Strong-form efficiency means prices reflect all information, public and private.", "Even insiders cannot earn excess returns.", "Evidence strongly supports the strong form."),
     ("Market anomaly", "An anomaly is a persistent pattern in returns that conflicts with efficiency.", "The size effect: small caps earned higher returns.", "Anomalies prove all investors can profit easily.")],
14: [("Loss aversion", "Loss aversion means a loss hurts more than an equal gain pleases.", "A client sells at the bottom to stop the pain.", "People feel gains and losses equally."),
     ("Prospect theory", "Prospect theory describes how people value gains and losses from a reference point.", "A ₹50 loss feels bigger than a ₹50 gain.", "People always maximise expected wealth."),
     ("Disposition effect", "The disposition effect is selling winners too early and holding losers too long.", "Selling a gaining stock and holding a falling one.", "It helps returns."),
     ("Anchoring", "Anchoring is relying too much on a reference number such as a past price.", "Refusing to sell until the stock regains the purchase price.", "Anchoring is a rational use of data.")],
15: [("Portfolio risk", "Portfolio risk depends on weights, individual risks and correlations.", "A 50-50 mix of two assets with correlation below 1 has risk below the weighted average.", "Portfolio risk equals the average of asset risks."),
     ("Correlation", "Correlation measures how two returns move together, from −1 to +1.", "A correlation of −1 offers the best diversification.", "Correlation can exceed +1."),
     ("Efficient frontier", "The efficient frontier shows portfolios with the highest return for each level of risk.", "A portfolio below the frontier is inefficient.", "Every portfolio on the frontier suits every investor."),
     ("Minimum variance portfolio", "The minimum variance portfolio has the lowest possible risk of all mixes.", "With low correlation it can have less risk than either asset.", "It is always the best portfolio.")],
16: [("CAPM", "CAPM states that expected return equals the risk-free rate plus beta times the market risk premium.", "Rf 6.5%, premium 6%, beta 1.3 gives 14.3%.", "CAPM rewards total risk."),
     ("Beta", "Beta measures sensitivity to market movements: covariance with the market divided by market variance.", "A beta of 1.2 means about 1.2% move for a 1% market move.", "Beta measures total risk."),
     ("Security market line", "The SML plots required return against beta for individual securities.", "A stock above the SML is undervalued.", "The SML is for efficient portfolios only."),
     ("Capital market line", "The CML plots return against total risk for efficient portfolios of the market and risk-free asset.", "Its slope is the market Sharpe ratio.", "The CML plots return against beta.")],
17: [("Value at risk", "VaR is the loss that is not expected to be exceeded at a given confidence over a given period.", "A 95% one-day VaR of ₹2 crore.", "VaR is the maximum possible loss."),
     ("Expected shortfall", "Expected shortfall is the average loss on days when VaR is exceeded.", "It captures tail risk beyond VaR.", "It is smaller than VaR."),
     ("Stress test", "A stress test measures portfolio loss under extreme but plausible shocks.", "A 20% market fall and a 2% yield rise.", "Stress tests use only normal conditions."),
     ("Systematic risk", "Systematic risk affects the whole market and cannot be diversified away.", "A recession hits all shares.", "Diversification eliminates systematic risk.")],
18: [("Dividend discount model", "The Gordon model values a share as next year's dividend divided by required return minus growth.", "D1 ₹5.40, r 12%, g 8% gives ₹135.", "The model works when growth exceeds the required return."),
     ("Active share", "Active share measures how much a portfolio differs from its benchmark.", "A high active share means many holdings differ from the index.", "Active share measures return."),
     ("Core-satellite", "Core-satellite combines a low-cost index core with smaller actively managed satellites.", "70% in an index fund, 30% in active managers.", "Core-satellite is fully active."),
     ("Impact cost", "Impact cost is the extra price paid or lost when executing a large order.", "A big buy order lifts the price in a thinly traded stock.", "Impact cost is brokerage.")],
19: [("Immunisation", "Immunisation sets portfolio duration equal to the investment horizon to protect against rate changes.", "A 7-year liability matched with a portfolio of duration 7.", "Immunisation matches maturity to the horizon."),
     ("Barbell", "A barbell holds short and long bonds with nothing in the middle.", "It has higher convexity than a bullet of the same duration.", "A barbell has lower convexity."),
     ("Bond ladder", "A ladder holds equal amounts in bonds of successive maturities.", "Bonds maturing each year are reinvested at the long end.", "A ladder holds one maturity only."),
     ("Cash-flow matching", "Cash-flow matching buys bonds whose payments match liability dates and amounts.", "Coupons and principal fund each year's payout.", "It leaves interest-rate risk fully open.")],
20: [("Brinson attribution", "Brinson attribution splits excess return into allocation, selection and interaction effects.", "A gain from overweighting a strong sector is allocation.", "Attribution measures risk."),
     ("Jensen's alpha", "Alpha is portfolio return minus the CAPM expected return for its beta.", "Return 16% against expected 13.2% gives alpha 2.8%.", "Alpha is the total return."),
     ("GIPS composite", "A composite groups all similar discretionary portfolios of a firm for performance reporting.", "A firm cannot omit its poor accounts.", "A composite may include only the best portfolios."),
     ("Fair value", "Illiquid or unlisted securities are valued at fair value under an approved, consistent policy.", "Valuing an unlisted holding by a documented method.", "Unlisted holdings are valued at cost forever.")],
21: [("Rebalancing", "Rebalancing returns a portfolio to its target weights after market moves.", "Selling equity that has risen above target and buying debt.", "Rebalancing is free."),
     ("Threshold rebalancing", "Threshold rebalancing trades only when a weight moves outside a set band.", "Rebalance if equity goes beyond 65% on a 60% target.", "It occurs on fixed dates."),
     ("Constant mix", "A constant-mix strategy rebalances to fixed weights and sells winners.", "It buys equities after a fall.", "It buys winners and sells losers."),
     ("CPPI", "CPPI sets equity exposure as a multiple of the cushion above a floor value.", "Floor 80, multiplier 4, portfolio 100 gives equity 80.", "CPPI buys more as markets fall.")],
}
