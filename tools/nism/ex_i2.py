import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_i
import i_a as X, i_b
def _ext(u):
    u['chapter'] = list(u['chapter']) + i_b.EXTRA.get(u['n'], [])
EX = copy.deepcopy(ex_i.EX); old = {u["n"]: u for u in EX["units"]}
new = [getattr(X, f"U{n}") for n in range(1, 11)]
for u in new: _ext(u); u["facts"] = old[u["n"]]["facts"]; u.setdefault("visuals", [])
EX.update(
 blurb="The licence to deal in currency derivatives. Ten units told through an importer's coffee machine, with charts for forwards, futures and option payoffs, and the contract numbers you must know.",
 intro="NISM Series I is the mandatory certification for dealers, sales staff and compliance officers in exchange-traded currency derivatives. It has 100 questions in two hours, with 60 marks to pass and 25% negative marking. This guide follows NISM's ten units and is told through Riya, an importer's finance trainee. Currency futures (unit 3) and options (unit 4) carry 40% of the marks. Exchange rates and sample prices in the examples are teaching numbers, not live quotes.",
 units=new,
 note="Weights follow NISM's syllabus outline for I (10, 5, 20, 20, 10, 10, 10, 5, 5, 5). Contract specifications (lot sizes, expiry rules, trading hours) are from NSE's published specifications; exchanges revise limits by circular, so check the latest NSE and SEBI circulars before the exam.")
