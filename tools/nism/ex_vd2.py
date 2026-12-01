import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_vd, ex_va2, ex_viii2, hooks
import va_a, va_b, va_c, viii_a, vd_irf, vd_story as S
EX = copy.deepcopy(ex_vd.EX)
VA = [va_a.U1, va_a.U2, va_a.U3, va_a.U4, va_b.U5, va_b.U6, va_b.U7, va_b.U8, va_c.U9, va_c.U10, va_c.U11, va_c.U12]
W1 = [5, 4, 3, 7, 7, 4, 5, 3, 10, 5, 5, 10]
oldA = {u["n"]: u for u in copy.deepcopy(ex_va2.EX["units"])}; oldV = {u["n"]: u for u in copy.deepcopy(ex_viii2.EX["units"])}
new = []
for i, u in enumerate(VA, 1):
    v = S.layer(copy.deepcopy(u), i, i, W1[i - 1]); v["facts"] = oldA[i]["facts"]; v["visuals"] = []; new.append(v)
W2 = [10, 5, 15, 13, 9]
for j, u in enumerate([viii_a.U1, viii_a.U2, viii_a.U3, viii_a.U4, viii_a.U5], 1):
    v = copy.deepcopy(u); v["n"] = 12 + j; v["w"] = W2[j - 1]; v["facts"] = oldV[j]["facts"]; v["visuals"] = []
    if j == 3: v["title"] = "Introduction to equity futures and forwards"
    if j == 4: v["title"] = "Introduction to equity options"
    if j == 5:
        v["title"] = "Strategies using equity futures and equity options"; ch = list(v["chapter"]); k = len(ch) - 1 if ch[-1][0] == "co" else len(ch); ch[k:k] = S.EXTRA17; v["chapter"] = ch
    new.append(v)
for n in (18, 19, 20, 21, 22):
    v = getattr(vd_irf, f"U{n}"); v["facts"] = vd_irf.F[n]; v["visuals"] = []; new.append(v)
# hooks for the 22 units
Hk = hooks.H
hooks.H["nism-v-d"] = Hk["nism-v-a"][:12] + Hk["nism-viii"][:5] + [
 ("A bond that pays 7% looks bad the day the market pays 8%, so its price must fall.", "Yield up, bond price down."),
 ("A bank worries about rates, so it uses a contract instead of selling bonds.", "Derivative = protect or bet without touching the bond."),
 ("One lot of the future is ₹2 lakh of a government bond. Price down, short wins.", "Lot ₹2 lakh = 2,000 units; tick ₹0.0025 = ₹5."),
 ("A future is a promise; an option is a choice you pay a premium for.", "Put on a bond = bet that yields rise."),
 ("Measure the exposure, then divide by the PVBP of one lot.", "Holder of bonds sells futures; lots = portfolio PVBP ÷ lot PVBP.")]
EX.update(
 blurb="The new combined licence for mutual fund and SIF distributors. Twenty-two chapters in three modules, told as stories with charts: mutual funds, equity derivatives and interest rate derivatives.",
 intro="NISM Series V-D is the common certification for distributors who sell mutual funds and Specialized Investment Funds, available from 22 July 2026. It has 150 questions in three hours, with 90 marks to pass. This guide follows NISM's 22 chapters exactly: Module 1 mutual fund distribution (chapters 1 to 12, 68 marks), Module 2 equity derivatives (chapters 13 to 17, 52 marks) and Module 3 interest rate derivatives (chapters 18 to 22, 30 marks). Each chapter opens with a story, then explains with charts and worked examples. SIF rules are not a separate chapter in NISM's test objectives, so they appear as context inside the derivatives strategies chapter.",
 glance=[["Format", "Computer-based, multiple-choice questions"], ["Questions and marks", "150 questions, 1 mark each, 150 marks"], ["Duration", "3 hours"], ["Passing score", "90 marks (60%)"], ["Negative marking", "10% of a question's marks, so 0.1 per wrong answer"], ["Certificate validity", "Three years; pass again before expiry"], ["Module weights", "Mutual funds 68, equity derivatives 52, interest rate derivatives 30"], ["Fee", "₹3,000 plus taxes (check the NISM portal)"]],
 units=new,
 note="Chapter weights follow NISM's Annexure I for V-D (marks: 5, 4, 3, 7, 7, 4, 5, 3, 10, 5, 5, 10 | 10, 5, 15, 13, 9 | 6, 2, 10, 6, 6). Tax, STT, lot size and contract lists change; the numbers in this guide are marked as examples. Check NSE circulars for the current interest rate futures list, and NISM for the latest syllabus.")
EX["checklist"] = ["Revise Module 1 first: it is 68 marks and the most scoring (chapters 9 and 12 carry 10 each).", "Redo futures and option payoffs on paper until you can draw them without thinking.", "Learn bond basics cold: price-yield link, duration, PVBP, convexity.", "Practise the hedge ratio and cost-of-carry calculations with fresh numbers.", "Learn the IRF contract facts: lot ₹2 lakh, tick ₹0.0025, cash-settled.", "Take a full timed 3-hour mock."]
EX["tips"] = ["Negative marking is 0.1 per wrong answer, so guess only after removing at least two options.", "Derivatives carry 82 of 150 marks. Do not treat them as an add-on.", "Bond price and yield move in opposite directions. Re-check every answer against this.", "For payoff questions, draw the profit line before reading the options.", "A holder of bonds sells futures to hedge; someone who will buy later buys futures.", "Read 'NOT correct' questions slowly."]
