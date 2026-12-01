import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_xii, hooks
from xii_a import U1, U2, U3, U4, U5, U6
EX = copy.deepcopy(ex_xii.EX); old = {u["n"]: u for u in EX["units"]}; new = [U1, U2, U3, U4, U5, U6]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
hooks.H["nism-xii"] = hooks.H["nism-xii"][:6]
EX.update(
 blurb="The friendliest NISM exam: how securities markets work. Six units told through a first-time investor, with charts for compounding, SIPs, IPO quotas and option payoffs.",
 intro="NISM Series XII is the foundation exam for anyone starting out in the securities market. It has 100 one-mark questions in two hours; you need 60 to pass and there is no negative marking. This guide follows NISM's six units and is told through Aarav, a 20-year-old with ₹5,000, and his cousin Tara who works at a brokerage. Units 2 to 5 carry 20% each.",
 units=new,
 glance=[["Format", "Computer-based, multiple-choice questions"], ["Questions and marks", "100 questions, 1 mark each, 100 marks"], ["Duration", "2 hours"], ["Passing score", "60 marks (60%)"], ["Negative marking", "None"], ["Certificate validity", "Three years"], ["Exam fee", "About ₹1,003 from 1 June 2026 (check the NISM portal)"]],
 note="Weights follow NISM's syllabus outline for XII (Unit 1: 10%, 2: 20%, 3: 20%, 4: 20%, 5: 20%, 6: 10%). Tax and STT figures are for FY 2026-27 and are marked as examples. Check NISM and SEBI circulars before the exam.")
for k in ("qs","mins","pass","pass_","marks"): pass
EX["checklist"] = ["Units 2, 3, 4 and 5 carry 20% each (80% together). Revise them first.", "Redo every wrong answer from Mocks 1 to 4.", "Learn the IPO reservation split and the trading-hour timings.", "Revise the difference between each security type in one table.", "Take Mock 5 in one two-hour sitting."]
