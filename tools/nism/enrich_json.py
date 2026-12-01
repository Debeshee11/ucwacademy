"""Adds the animated-guide fields (hook, remember, drill MCQs, true/false) to each exam's content JSON. Mocks and everything else are left untouched."""
import json, os, re, random, sys, zlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib, hooks
from specs import SPECS
REPO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..") + "/"
def first(d):
    s = re.split(r"(?<=[a-z0-9\)])\.\s+(?=[A-Z₹])", d.strip())[0].rstrip("."); return s + "."
def nw(s): return len(s.split())
def mask(d, term):
    base = re.sub(r"\s*\(.*?\)", "", term).strip()
    ac = re.findall(r"\(([A-Za-z0-9 &/-]{2,12})\)", term)
    for t in sorted({term, base, *ac}, key=len, reverse=True):
        if t: d = re.sub(r"\b" + re.escape(t) + r"\b", "____", d, flags=re.I)
    return d
def drill(eid, u):
    fs = u["facts"]; rnd = random.Random(zlib.crc32(f"{eid}{u['n']}".encode())); out = []
    if len(fs) < 4: return out
    ids = list(range(len(fs))); rnd.shuffle(ids)
    matched = 0
    for i in ids:
        term, d, ex_, mis = fs[i][:4]; fsent = first(d)
        if matched >= 2 or nw(fsent) > 34 or "____" not in mask(fsent, term) and len(term) > 3 and False: continue
        others = [fs[j][0] for j in ids if j != i and fs[j][0].lower() != term.lower()][:3]
        if len(others) < 3: continue
        opts = others + [term]; rnd.shuffle(opts)
        out.append({"q": "Which term fits this description? " + mask(fsent, term), "o": opts, "a": opts.index(term), "why": f"{term}. {fsent} For example: {(ex_ if len(ex_)>1 and ex_[1].isupper() else ex_[:1].lower()+ex_[1:])}"}); matched += 1
    spot = 0
    for i in ids:
        if spot >= 2: break
        term, d, ex_, mis = fs[i][:4]
        trues = [(fs[j][0], first(fs[j][1])) for j in ids if j != i and nw(first(fs[j][1])) <= 30][:3]
        if len(trues) < 3: continue
        m = mis if mis.endswith(".") else mis + "."
        opts = [t[1] for t in trues] + [m]; rnd.shuffle(opts)
        out.append({"q": "Spot the one that is FALSE.", "o": opts, "a": opts.index(m), "why": f"That is the exam trap about {term}. The correct idea: {first(d)}"}); spot += 1
    rnd.shuffle(out); return out
def tf(eid, u, k=5):
    fs = u["facts"]; pick = list(range(len(fs))) if len(fs) <= k else [int(i * len(fs) / k) for i in range(k)]; out = []
    for j, i in enumerate(pick):
        term, d, ex_, mis = fs[i][:4]; fsent = first(d)
        if j % 2 == 1 and nw(fsent) <= 32: out.append({"s": fsent, "a": True, "why": "True. For example: " + (ex_ if len(ex_)>1 and ex_[1].isupper() else ex_[:1].lower()+ex_[1:])})
        else: out.append({"s": mis if mis.endswith(".") else mis + ".", "a": False, "why": "False. " + fsent})
    random.Random(zlib.crc32(f"{eid}t{u['n']}".encode())).shuffle(out); return out
if __name__ == "__main__":
    n = 0
    for mod, _ in SPECS:
        E = importlib.import_module(mod).EX; p = REPO + f"functions/content/nism/{E['id']}.json"; J = json.load(open(p)); H = hooks.hooks_for(E["id"], E["units"])
        for u in J["units"]:
            h = H.get(u["n"], {}); u["hook"] = h.get("hook", ""); u["remember"] = h.get("remember", ""); u["drill"] = drill(E["id"], u); u["tf"] = tf(E["id"], u); n += len(u["drill"])
        json.dump(J, open(p, "w"), ensure_ascii=False, separators=(",", ":"))
    print("drill questions", n)
