import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_xa
from xa_a import U1, U2, U3, U4
from xa_b import U5, U6, U7, U8
from xa_c import U9, U10, U11, U12
EX = copy.deepcopy(ex_xa.EX); old = {u["n"]: u for u in EX["units"]}; new = [U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
EX.update(
 blurb="The licence to give investment advice, Level 1. Twelve units told through one family's story, with charts for inflation, SIPs, tax and retirement, and every 2025-26 rule change.",
 intro="NISM Series X-A is the first of the two exams for SEBI-registered investment advisers. This guide follows NISM's twelve-unit outline and is told through one family, the Mehtas, and their adviser Meera. Every unit starts with a short story, then explains the concept with pictures, charts and worked sums. It also marks what changed recently: the Income-tax Act 2025, the NPS exit rules of December 2025, new SEBI adviser fee and deposit rules and the 2026 mutual fund regulations.",
 glance=[["Format", "Computer-based, multiple-choice questions"], ["Questions and marks", "100 questions, 1 mark each, 100 marks"], ["Duration", "2 hours"], ["Passing score", "60 marks (60%)"], ["Negative marking", "25% of a question's marks, so 0.25 per wrong answer"], ["Certificate validity", "Three years; renew through NISM"], ["Where it leads", "SEBI investment adviser registration (with Level 2, X-B)"]],
 units=new,
 note="Weights follow NISM's syllabus outline for X-A (Unit 1: 8%, 2: 10%, 3: 9%, 4: 12%, 5: 7%, 6: 7%, 7: 4%, 8: 5%, 9: 10%, 10: 10%, 11: 10%, 12: 8%). Tax figures reflect FY 2026-27 under the Income-tax Act, 2025. Small-savings rates are quoted only as examples and reset every quarter. Check NISM's current workbook and the latest SEBI and PFRDA circulars before the exam.")
