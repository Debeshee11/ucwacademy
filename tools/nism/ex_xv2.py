"""NISM XV with full chapters on the current 15-unit outline (w.e.f. 20 Jan 2026)."""
import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_xv
from xv_a import U1, U2, U3, U4
from xv_b import U5, U6, U7, U8
from xv_c import U9, U10, U11, U12
from xv_d import U13, U14, U15
EX = copy.deepcopy(ex_xv.EX)
old = {u["n"]: u for u in EX["units"]}
new = [U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12, U13, U14, U15]
for u in new:
    u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
EX.update(
 blurb="The licence to publish research in India. Fifteen units on NISM's January 2026 outline, written as full chapters with worked calculations, chart patterns and the SEBI research analyst rules.",
 intro="NISM Series XV is the mandatory certification for SEBI-registered research analysts and for the people who prepare their research. This guide follows the fifteen-unit outline effective 20 January 2026 and reads like a short book. Each unit is a full chapter with worked examples, then key terms, quick checks and a cheat sheet. Units 8, 10, 14 and 15 carry about half the marks, so they are the longest.",
 glance=[["Format", "80 multiple-choice questions plus 5 case studies of 4 questions each"], ["Questions and marks", "100 questions, 1 mark each, 100 marks"], ["Duration", "2 hours"], ["Passing score", "60 marks (60%)"], ["Negative marking", "25% of a question's marks, so 0.25 per wrong answer"], ["Certificate validity", "Three years; recertify before it expires"], ["Where it leads", "SEBI registration as a research analyst"]],
 checklist=["Redo the DuPont, ratio, DCF and WACC examples on paper until each takes under two minutes.", "Learn the RA rules cold: 30 days before and 5 days after, ₹1.51 lakh fee cap, one quarter advance, five-year records.", "Sketch every chart pattern with its target rule.", "Revise units 8, 10, 14 and 15 last; together about half of the marks.", "Take Mock 5 in one timed sitting with negative marking."],
 tips=["Negative marking applies. Guess only after eliminating two options.", "Write the formula before computing; examiners put the inverse in as a distractor.", "Case studies repeat one scenario across four questions. Read it once with a pen, note the numbers, then answer all four.", "For regulation questions, test every option against: is it disclosed, is it independent, is it allowed in the window?", "For chart questions, draw the pattern in the margin before reading the options."],
 note="Unit weights follow NISM's outline effective 20 January 2026. The exam format (80 questions plus 5 case studies of 4 questions each, 100 marks, 2 hours, 25% negative marking, 60% pass) and the 15 unit weights are confirmed on NISM's syllabus annexure for the January 2026 relaunch. SEBI revised the research analyst rules in 2024 and 2025 (fee cap, deposits, certification, disclosures); where a number may change again, the chapter says so.",
 units=new)
