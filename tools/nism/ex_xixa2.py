import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import more_b, copy, ex_xixa, xixa_a as X
EX = copy.deepcopy(ex_xixa.EX); old = {u["n"]: u for u in EX["units"]}
new = [getattr(X, f"U{n}") for n in range(1, 14)]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
for _u in new: _u['chapter'] = list(_u['chapter']) + more_b.EXTRA.get(('xix-a', _u['n']), [])
EX.update(
 blurb="The licence to distribute Category I and II alternative investment funds. Thirteen units told through a distributor and her client, with a J-curve, a fee waterfall and a due-diligence scorecard.",
 intro="NISM Series XIX-A is for distributors and placement agents of Category I and II alternative investment funds (AIFs). It has 100 questions: 80 multiple-choice plus 5 case studies of 4 questions each, in two hours. You need 60 to pass, with 10% negative marking since April 2025. This guide follows NISM's thirteen units and is told through Veda, a distributor, and her client Mr Rao. Fund due diligence (unit 8) carries the most marks.",
 units=new, neg="10% of marks",
 glance=[["Format", "Computer-based: 80 MCQs plus 5 case studies of 4 questions each"], ["Questions and marks", "100 questions, 1 mark each, 100 marks"], ["Duration", "2 hours"], ["Passing score", "60 marks (60%)"], ["Negative marking", "10% of a question's marks (reduced from 25% from 1 April 2025)"], ["Certificate validity", "Three years"], ["Exam fee", "About ₹1,770 including GST (check the NISM portal)"]],
 note="Weights follow NISM's syllabus outline for XIX-A (5, 5, 5, 10, 10, 10, 10, 15, 10, 5, 5, 5, 5). AIF limits (minimum investment, corpus, concentration, tenure) are from the SEBI (AIF) Regulations, 2012 and later amendments; check current SEBI circulars. Tax figures are for FY 2026-27.")
