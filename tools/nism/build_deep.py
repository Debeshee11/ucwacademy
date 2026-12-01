"""Usage: build_deep.py ex_module  -> rebuild PDF + exam JSON (mocks untouched)."""
import json, os, sys, subprocess, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pdfgen, hooks, enrich_json as en
mod = importlib.import_module(sys.argv[1]); E = mod.EX; H = hooks.hooks_for(E["id"], E["units"])
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"
pdf = REPO + f"assets/nism/{E['id']}-study-guide.pdf"; pdfgen.build_pdf(pdf, E, H)
pages = int([l for l in subprocess.run(["pdfinfo", pdf], capture_output=True, text=True).stdout.splitlines() if l.startswith("Pages")][0].split()[1])
p = REPO + f"functions/content/nism/{E['id']}.json"; J = json.load(open(p))
J["blurb"] = E["blurb"]; J["sheet"] = E["sheet"]
for k in ("qs", "mins", "pass", "neg", "negf", "marks"):
    if k in E: J[k] = E[k]
units = []
for u in E["units"]:
    v = dict(n=u["n"], title=u["title"], w=u["w"], overview=u["overview"], focus=u["focus"], visuals=[], facts=u["facts"], chapter=[list(b) for b in u["chapter"]])
    h = H.get(u["n"], {}); v["hook"] = h.get("hook", ""); v["remember"] = h.get("remember", ""); v["drill"] = en.drill(E["id"], v); v["tf"] = en.tf(E["id"], v); units.append(v)
J["units"] = units; json.dump(J, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
ip = REPO + "functions/content/nism.json"; I = json.load(open(ip))
for e in I["exams"]:
    if e["id"] == E["id"]: e["pages"] = pages; e["blurb"] = E["blurb"]; e["units"] = len(units); e["facts"] = sum(len(u["facts"]) for u in units)
json.dump(I, open(ip, "w"), ensure_ascii=False, indent=1)
print("pages", pages, "units", len(units), "mcq", sum(len(u["drill"]) for u in units), "words", sum(len(" ".join(str(x) for b in u["chapter"] for x in b).split()) for u in E["units"]))
