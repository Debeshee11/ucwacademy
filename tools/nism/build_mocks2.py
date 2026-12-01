"""Usage: build_mocks2.py ex_module numkey  -> rebuild mocks, cases, answer keys for one exam (units/PDF untouched)."""
import json, os, sys, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "deep"))
import nismq, authored
from num_specs import NUM
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"
KEYS = os.environ.get("UCW_KEYS", REPO + "../private-keys/")
os.makedirs(KEYS, exist_ok=True)
mod = sys.argv[1]; E = importlib.import_module(mod).EX
p = REPO + f"functions/content/nism/{E['id']}.json"; J = json.load(open(p))
E["negf"] = J["negf"]; E["marks"] = J["marks"]; E["passMarks"] = J["passMarks"]
num = NUM.get(E["id"], {})
mocks = nismq.build_mocks(E, num)
for m in mocks: assert len(m["qs"]) == E["qs"], (E["id"], m["n"], len(m["qs"]))
cases = authored.apply(E, mocks)
n2 = E.get("m2", 0)
if n2:
    for m in mocks:
        have = sum(1 for q in m["qs"] if q.get("m") == 2)
        idx = [i for i, q in enumerate(m["qs"]) if q.get("f") in ("scen", "num") and q.get("m") != 2]
        rest = [i for i in range(len(m["qs"])) if i not in idx]
        for i in (idx + [r for r in rest if m["qs"][r].get("m") != 2])[:max(0, n2 - have)]: m["qs"][i]["m"] = 2
        assert sum(q.get("m", 1) for q in m["qs"]) == E["marks"], (E["id"], sum(q.get("m", 1) for q in m["qs"]))
keys = dict(id=E["id"], negf=E["negf"], marks=E["marks"], passMarks=E["passMarks"], mocks=[dict(a=[q["a"] for q in m["qs"]], w=[q["w"] for q in m["qs"]], u=[q["u"] for q in m["qs"]], m=[q.get("m", 1) for q in m["qs"]]) for m in mocks])
json.dump(keys, open(KEYS + f"{E['id']}.json", "w"), ensure_ascii=False, separators=(",", ":"))
for k in ("tips", "checklist", "glance"):
    if k in E: J[k] = E[k]
J["mocks"] = [[{k: v for k, v in q.items() if k in ("u", "p", "o", "m", "c")} for q in m["qs"]] for m in mocks]
J.pop("cases", None)
if any(cases): J["cases"] = cases
json.dump(J, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
from collections import Counter
c = Counter(q.get("f") for m in mocks for q in m["qs"])
print(E["id"], "mocks", len(mocks), "forms", dict(c))
