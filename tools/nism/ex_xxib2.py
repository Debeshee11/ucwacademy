import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import more_b, copy, ex_xxib, ex_xxia, hooks
import xxia_a as A, xxia_b as B, xxib_new as X, xxib_story as S
EX = copy.deepcopy(ex_xxib.EX)
oldA = {u["n"]: u for u in copy.deepcopy(ex_xxia.EX["units"])}
# (new n, xxia unit, weight, title)
MAP = [(1, A.U1, 3, "Investment landscape"), (2, A.U2, 2, "Introduction to securities markets"), (3, A.U3, 5, "Investing in stocks"), (4, A.U4, 5, "Investing in fixed income securities"), (5, A.U5, 5, "Derivatives"), (6, A.U6, 5, "Mutual funds"), (7, B.U7, 10, "Role of portfolio managers"), (8, B.U8, 10, "Operational aspects of portfolio managers"), (9, B.U9, 10, "Portfolio management process"), (10, B.U11, 5, "Taxation"), (11, B.U12, 10, "Regulatory, governance and ethical aspects of portfolio managers")]
srcn = {1: 1, 2: 2, 3: 3, 4: 4, 5: 5, 6: 6, 7: 7, 8: 8, 9: 9, 10: 11, 11: 12}
new = []
for n, u, w, t in MAP:
    v = S.layer(u, n, n, w, t); v["facts"] = oldA[srcn[n]]["facts"]; v["visuals"] = []; new.append(v)
for n in range(12, 22):
    v = getattr(X, f"U{n}"); v["facts"] = X.F[n]; v["visuals"] = []; new.append(v)
Hk = hooks.H
ha = Hk["nism-xxi-a"]
hooks.H["nism-xxi-b"] = ha[:9] + [ha[10], ha[11]] + [
 ("The Nifty rose 6.5% and your portfolio 5%. Which recipe built the index?", "Index = recipe; check weights, free-float and TRI."),
 ("Prices move on news before you read it.", "Weak: past prices; semi-strong: public; strong: all."),
 ("A loss hurts about twice as much as an equal gain pleases.", "Loss aversion; plan before the panic."),
 ("Two imperfect assets can make a safer pair.", "Correlation below +1 cuts portfolio risk."),
 ("What return should this stock earn for its risk?", "CAPM: Rf + beta × market premium."),
 ("Give the client a number for a bad day.", "VaR is a threshold, not a maximum loss."),
 ("Three portfolios for one client: copy, bet or blend.", "Fit the strategy to the objective, cost and temperament."),
 ("Match the bills with duration, not maturity.", "Immunise: duration = horizon."),
 ("Was it skill or the sector?", "Allocation = weights; selection = picks."),
 ("Drift is silent risk.", "Rebalance by calendar, band, or both.")]
for _u in new: _u['chapter'] = list(_u['chapter']) + more_b.EXTRA.get(('xxi-b', _u['n']), [])
EX.update(
 blurb="The licence for principal officers and fund managers at portfolio managers. Twenty-one units from the real NISM outline, with stories, charts for risk, frontier, SML, immunisation and attribution.",
 intro="NISM Series XXI-B is mandated by SEBI for principal officers and employees with decision-making authority in fund management at portfolio managers. This guide follows NISM's 21-unit outline: foundations (units 1 to 6), the PMS business and its rules (units 7 to 11), theory (units 12 to 16), risk and strategies (units 17 to 19), and performance and rebalancing (units 20 and 21). It is told through Dev, a junior portfolio manager, and his mentor Ms Rao. Equity and fixed income strategies carry 15 marks each.",
 units=new, qs=120, mins=180, marks=150, neg="25% of marks",
 glance=[["Format", "Computer-based: multiple-choice plus case-based questions"], ["Structure", "90 MCQs of 1 mark (90 marks) plus 6 caselets of 5 questions at 2 marks each (60 marks)"], ["Total", "120 questions, 150 marks"], ["Duration", "3 hours"], ["Passing score", "90 marks (60%)"], ["Negative marking", "25% of a question's marks"], ["Certificate validity", "Three years; revalidate through NISM's CPE programme"], ["Fee", "About ₹3,000 (check the NISM portal)"]],
 checklist=["Learn the unit weights: units 18 and 19 carry 15 each; units 7, 8, 9, 11, 17 and 20 carry 10 each.", "Redo CAPM, Sharpe, Treynor, alpha and VaR sums until fast.", "Redo the Brinson attribution table from scratch.", "Know duration, convexity and immunisation cold.", "Revise PMS rules: types, ₹50 lakh minimum, net worth, fees, disclosure.", "Practise caselets: tabulate the data first.", "Take a full timed 3-hour mock."],
 tips=["Caselets carry 2 marks per question and negative marking of 0.5: read the whole case before answering.", "Negative marking is 25%: guess only after removing two options.", "Match the strategy to the objective: passive, factor, core-satellite, immunisation.", "Know which measure uses total risk (Sharpe, CML) and which uses beta (Treynor, SML).", "Rules questions: learn limits and who they apply to.", "Write down formulas on the rough sheet at the start."],
 sheet=[("Key formulas", [["Measure", "Formula"], ["CAPM", "Rf + β (Rm − Rf)"], ["Sharpe", "(Rp − Rf) ÷ σp"], ["Treynor", "(Rp − Rf) ÷ β"], ["Jensen's alpha", "Rp − [Rf + β(Rm − Rf)]"], ["Parametric VaR", "z × σ × value (z = 1.645 at 95%, 2.326 at 99%)"], ["Gordon growth", "D1 ÷ (r − g)"], ["Futures hedge contracts", "β × portfolio value ÷ contract value"], ["CPPI exposure", "Multiplier × (value − floor)"]]), ("Efficiency at a glance", [["Form", "Prices reflect"], ["Weak", "Past prices"], ["Semi-strong", "All public information"], ["Strong", "All information"]])],
 note="Unit weights follow NISM's Annexure I for XXI-B (marks: 3, 2, 5, 5, 5, 5, 10, 10, 10, 5, 10, 5, 5, 5, 5, 5, 10, 15, 15, 10, 5). Unit 1 to 11 reuse the PMS rules from SEBI (Portfolio Managers) Regulations, 2020; check current circulars. Tax figures are for FY 2026-27.")
