import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_xxia
from xxia_a import U1, U2, U3, U4, U5, U6
from xxia_b import U7, U8, U9, U10, U11, U12
EX = copy.deepcopy(ex_xxia.EX); old = {u["n"]: u for u in EX["units"]}; new = [U1, U2, U3, U4, U5, U6, U7, U8, U9, U10, U11, U12]
for u in new: u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
EX.update(
 blurb="The licence to distribute portfolio management services. Twelve units told through one adviser and her wealthy client, with charts for compounding, fees, drawdown and tax.",
 intro="NISM Series XXI-A is the certification for distributors of portfolio management services (PMS). It has 100 questions in two hours with 60 marks to pass and 10% negative marking. This guide follows NISM's twelve units and is told through Anita, a distributor, and her client Mr Mehra, who has ₹2 crore to invest. Units 8 and 9 (operations, and the portfolio process) carry the most marks, then units 7, 10 and 12.",
 units=new,
 note="Unit weights follow NISM's outline for XXI-A (7, 5, 10, 5, 5, 5, 10, 13, 15, 10, 5, 10). Tax figures are for FY 2026-27 under the Income-tax Act, 2025. Rules such as the exit load cap and accredited investor exemptions come from the SEBI (Portfolio Managers) Regulations, 2020 and later circulars; check the latest SEBI circulars before the exam.")
