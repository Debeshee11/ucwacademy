import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_viii
from viii_a import U1, U2, U3, U4, U5
from viii_b import U6, U7, U8, U9, U10
EX = copy.deepcopy(ex_viii.EX); old = {u["n"]: u for u in EX["units"]}; new = [U1, U2, U3, U4, U5, U6, U7, U8, U9, U10]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
EX.update(
 blurb="The licence to deal in equity derivatives. Ten units written as stories with payoff charts, worked examples and every 2026 change (STT, lot sizes, expiry days).",
 intro="NISM Series VIII is the mandatory certification for dealers, sales staff, advisers and compliance officers in equity derivatives. This guide follows NISM's current ten-unit outline and is built around one story: a trainee, her mentor and an anxious investor. Every concept comes with a picture, a payoff chart or a worked example. Units 3 and 4 carry half the marks, so they are the longest.",
 glance=[["Format", "Computer-based, multiple-choice questions"], ["Questions and marks", "100 questions, 1 mark each, 100 marks"], ["Duration", "2 hours"], ["Passing score", "60 marks (60%)"], ["Negative marking", "25% of a question's marks, so 0.25 per wrong answer"], ["Certificate validity", "Three years; renew through NISM"], ["Exam fee", "₹1,500 plus payment gateway charges (check cert.nism.ac.in)"]],
 units=new,
 note="Weights follow NISM's syllabus outline for the revised exam (launched 11 July 2023). Market numbers change often: STT rose on 1 April 2026 (futures 0.05%, options premium and exercise 0.15%); Nifty lot size is 65 from January 2026; NSE index expiries are on Tuesdays. Each such number is marked in the text. Check current NSE and SEBI circulars before the exam.")
