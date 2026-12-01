import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import more_b, copy, ex_xb
from xb_a import U1, U2, U3
from xb_b import U4, U5, U6
EX = copy.deepcopy(ex_xb.EX); old = {u["n"]: u for u in EX["units"]}
new = [U1, U2, U3, U4, U5, U6]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
for _u in new: _u['chapter'] = list(_u['chapter']) + more_b.EXTRA.get(('xb', _u['n']), [])
EX.update(
 blurb="The advanced adviser licence, Level 2. Six modules from NISM's outline told through the Mehta family, with charts for insurance gaps, retirement run-down, tax by regime and three full case studies.",
 intro="NISM Series X-B is the second of the two exams for SEBI-registered investment advisers. It has 90 one-mark MCQs and 6 case studies of 5 two-mark questions, 150 marks in 3 hours, with 90 to pass and 25% negative marking. This guide follows NISM's six modules (insurance 25 marks, retirement 30, taxation 20, estate planning 20, behavioural finance 10 and comprehensive financial advice 45) and continues the Mehta family story from Level 1. Comprehensive advice, with its case studies, carries the most marks.",
 units=new,
 glance=[["Format", "Computer-based: 90 MCQs plus 6 case studies of 5 questions each"], ["Questions and marks", "120 questions: 90 at 1 mark and 30 at 2 marks, 150 marks"], ["Duration", "3 hours"], ["Passing score", "90 marks (60%)"], ["Negative marking", "25% of a question's marks"], ["Certificate validity", "Three years"], ["Exam fee", "₹3,000 (check the NISM portal)"]],
 note="Module marks follow NISM's Annexure I for X-B (insurance 25, retirement 30, taxation 20, estate planning 20, behavioural finance 10, comprehensive advice 45). Tax figures are for FY 2026-27 under the Income-tax Act, 2025; small-savings rates are quarterly examples; NPS exit rules are the December 2025 PFRDA changes; SEBI adviser fee caps were revised in 2025. Check the latest circulars before the exam.")
