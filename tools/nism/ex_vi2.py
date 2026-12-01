import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import copy, ex_vi, hooks
import vi_a as X, vi_b
EX = copy.deepcopy(ex_vi.EX); old = {u["n"]: u for u in EX["units"]}
new = [getattr(X, f"U{n}") for n in range(1, 14)]
MAP = {1:1,2:2,3:3,4:4,5:4,6:5,7:6,8:7,9:8,10:9,11:11,12:12,13:None}
for u in new:
    u['chapter'] = list(u['chapter']) + vi_b.EXTRA.get(u['n'], [])
    o = MAP[u["n"]]; u["facts"] = list(old[o]["facts"][:6]) if o else [
        ("Warehouse receipt", "Document or electronic record of commodity stored in an accredited warehouse", "Wheat stored in a licensed godown", "That it is a share certificate"),
        ("eNWR", "Electronic negotiable warehouse receipt issued via a repository", "Pledged for a loan without moving the grain", "That it is regulated by SEBI (it is WDRA)"),
        ("WDRA", "Warehousing Development and Regulatory Authority", "Regulates warehouses and repositories", "That depositories regulate it")]
    u.setdefault("visuals", [])
oh = hooks.H.get("nism-vi", [])
hooks.H["nism-vi"] = [oh[MAP[u["n"]]-1] if MAP[u["n"]] and MAP[u["n"]]-1 < len(oh) else ("Know the rule and the exam trap.", "Learn the one-line rule.") for u in new]
EX.update(
 blurb="The licence to run a demat account. Thirteen units told through Meera, her grandmother's paper shares and her first demat account, with charts for settlement, pledge and corporate actions.",
 intro="NISM Series VI is the mandatory certification for people working in depository participants. It has 100 questions in two hours, with 60 marks to pass and 25% negative marking. This guide follows NISM's thirteen-chapter outline and is told through Meera. Trading and settlement (unit 8, 13%), depository partners (3) and account opening (4) carry the most marks.",
 units=new,
 note="Chapter titles and weights are from NISM's published syllabus outline (w.e.f. 7 December 2019), the latest table NISM lists. NISM relaunched the exam on 1 Oct 2024 without publishing a new unit table we could verify; BSDA limits, charges, nomination rules and settlement details change by SEBI circular, so check the latest SEBI and depository circulars.")
