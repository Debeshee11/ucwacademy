"""UpperCrust Academy NISM study-guide PDF engine, v2: matches the app (cream, ink, gold, chunky cards, Sarthi)."""
import os, io, re, math, random
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.utils import simpleSplit, ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table, TableStyle, PageBreak,
    NextPageTemplate, Flowable, KeepTogether, Image, CondPageBreak)
from fontTools.ttLib import TTFont as FT
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager

HERE = os.path.dirname(os.path.abspath(__file__)); FD = os.path.join(HERE, "fonts"); ART = os.path.join(HERE, "art")
for n, f in [("Fig", "figtree-R"), ("Fig-M", "figtree-M"), ("Fig-B", "figtree-B"), ("Fig-XB", "figtree-XB"), ("Bri", "bricolage-B"), ("Bri-XB", "bricolage-XB")]:
    pdfmetrics.registerFont(TTFont(n, os.path.join(FD, f + ".ttf"))); font_manager.fontManager.addfont(os.path.join(FD, f + ".ttf"))
pdfmetrics.registerFont(TTFont("Fb", "/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf"))
pdfmetrics.registerFontFamily("Fig", normal="Fig", bold="Fig-B", italic="Fig", boldItalic="Fig-B")
pdfmetrics.registerFontFamily("Bri", normal="Bri", bold="Bri-XB", italic="Bri", boldItalic="Bri-XB")
_FIG = set(FT(os.path.join(FD, "figtree-R.ttf")).getBestCmap()); _FB = set(FT("/usr/share/fonts/truetype/crosextra/Carlito-Regular.ttf").getBestCmap())
plt.rcParams["font.family"] = font_manager.FontProperties(fname=os.path.join(FD, "figtree-B.ttf")).get_name()

def C(h): return colors.HexColor(h)
CREAM, INK, GOLD, GOLDD, GOLDT, GOLDL = C("#FBF8F1"), C("#3B3224"), C("#F6B800"), C("#C98F00"), C("#FFF6D8"), C("#FFD458")
BLUE, BLUET, OK, OKT, BAD, BADT, MUTE, LINE, WHITE = C("#3D6A9E"), C("#E3EEFF"), C("#1FA45B"), C("#DDF6E8"), C("#E5484D"), C("#FFE3E4"), C("#7A6F5E"), C("#E6DFCE"), colors.white
W, H = A4; M = 16 * mm; FW = W - 2 * M

S = {}
def st(n, **k): S[n] = ParagraphStyle(n, **k); return S[n]
st("body", fontName="Fig", fontSize=10, leading=14.4, textColor=INK, spaceAfter=4)
st("small", parent=S["body"], fontSize=8.6, leading=11.8, textColor=MUTE)
st("lead", fontName="Fig-M", fontSize=11.6, leading=17, textColor=INK, spaceAfter=8)
st("h1", fontName="Bri-XB", fontSize=30, leading=33, textColor=INK, spaceAfter=6)
st("h2", fontName="Bri", fontSize=17, leading=21, textColor=INK, spaceBefore=10, spaceAfter=5)
st("h3", fontName="Fig-XB", fontSize=11, leading=14, textColor=INK, spaceBefore=6, spaceAfter=3)
st("eye", fontName="Fig-XB", fontSize=8.4, leading=10, textColor=GOLDD, spaceAfter=3)
st("term", fontName="Bri-XB", fontSize=13, leading=15.5, textColor=INK, spaceAfter=2)
st("card", fontName="Fig", fontSize=9.8, leading=13.6, textColor=INK)
st("cardx", fontName="Fig", fontSize=9.2, leading=12.8, textColor=INK)
st("tc", fontName="Fig", fontSize=8.8, leading=11.8, textColor=INK)
st("tch", fontName="Fig-XB", fontSize=8.4, leading=11, textColor=WHITE)
st("bul", parent=S["body"], leftIndent=0)
st("ctr", parent=S["body"], alignment=TA_CENTER)

def esc(t):
    t = str(t).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    return "".join(f"<font name='Fb'>{ch}</font>" if (ord(ch) not in _FIG and ord(ch) in _FB and ord(ch) > 255) else ch for ch in t)
def md(t):
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", esc(t))
def P(t, s="body", raw=False): return Paragraph(t if raw else esc(t), S[s])
def art(n, w):
    iw, ih = ImageReader(os.path.join(ART, n + ".png")).getSize(); return Image(os.path.join(ART, n + ".png"), width=w, height=w * ih / iw)

# ——— drawing helpers ———
def rr(c, x, y, w, h, r, fill=None, stroke=None, lw=1.3):
    c.setLineWidth(lw)
    if fill is not None: c.setFillColor(fill)
    if stroke is not None: c.setStrokeColor(stroke)
    c.roundRect(x, y, w, h, r, stroke=1 if stroke is not None else 0, fill=1 if fill is not None else 0)
def chunky(c, x, y, w, h, r, fill, sh=3.2, bc=INK, bw=1.4):
    rr(c, x + sh, y - sh, w, h, r, fill=INK); rr(c, x, y, w, h, r, fill=fill, stroke=bc, lw=bw)
def icon(c, kind, x, y, r=6):
    col = {"ok": OK, "x": BAD, "gold": GOLD}[kind]; c.setFillColor(col); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(x, y, r, 1, 1)
    c.setStrokeColor(WHITE if kind != "gold" else INK); c.setLineWidth(1.8); c.setLineCap(1)
    if kind == "ok": p = c.beginPath(); p.moveTo(x - r * .45, y); p.lineTo(x - r * .1, y - r * .38); p.lineTo(x + r * .5, y + r * .4); c.drawPath(p, 1, 0)
    elif kind == "x": c.line(x - r * .4, y - r * .4, x + r * .4, y + r * .4); c.line(x - r * .4, y + r * .4, x + r * .4, y - r * .4)
    else: c.line(x - r * .45, y, x + r * .45, y); c.line(x, y - r * .45, x, y + r * .45)

class Box(Flowable):
    """Chunky rounded card. content: flowables. Not splittable."""
    def __init__(s, content, w=None, bg=WHITE, bc=INK, bw=1.3, r=10, pad=10, padl=None, padt=None, sh=3, deco=None):
        super().__init__(); s.content = content if isinstance(content, list) else [content]; s.W = w; s.bg, s.bc, s.bw, s.r, s.pad, s.sh, s.deco = bg, bc, bw, r, pad, sh, deco
        s.padl = pad if padl is None else padl; s.padt = pad if padt is None else padt
    def wrap(s, aw, ah):
        s.w = s.W or aw; iw = s.w - s.sh - s.padl - s.pad; s.hs = []
        for f in s.content: fw, fh = f.wrap(iw, 10000); s.hs.append(fh)
        s.h = s.padt + sum(s.hs) + s.pad; return s.w, s.h + s.sh
    def draw(s):
        c = s.canv; bw_ = s.w - s.sh
        if s.sh: rr(c, s.sh, 0, bw_, s.h, s.r, fill=INK)
        rr(c, 0, s.sh, bw_, s.h, s.r, fill=s.bg, stroke=s.bc, lw=s.bw)
        y = s.sh + s.h - s.padt
        for f, fh in zip(s.content, s.hs): y -= fh; f.drawOn(c, s.padl, y)
        if s.deco: s.deco(c, bw_, s.h, s.sh)

class Band(Flowable):
    def __init__(s, w, h, draw): super().__init__(); s.w, s.h, s._d = w, h, draw
    def wrap(s, aw, ah): return s.w, s.h
    def draw(s): s._d(s.canv, s.w, s.h)

def says(text, who="happy_head", label="SARTHI SAYS", w=FW, aw=34, bg=WHITE):
    lab = Paragraph(f"<font name='Fig-XB' size='7.6' color='#C98F00'>{label}</font>", S["cardx"])
    def tail(c, bw_, h, sh):
        p = c.beginPath(); y = sh + h - 22; p.moveTo(0.6, y + 7); p.lineTo(-8, y); p.lineTo(0.6, y - 7); p.close(); c.setFillColor(bg); c.setStrokeColor(INK); c.setLineWidth(1.3); c.drawPath(p, 1, 1)
        c.setStrokeColor(bg); c.setLineWidth(2.6); c.line(0.9, y + 5.5, 0.9, y - 5.5)
    b = Box([lab, Spacer(1, 2), Paragraph(text, S["card"])], bg=bg, r=12, pad=9, deco=tail, sh=2.4)
    t = Table([[art(who, aw - 8), b]], colWidths=[aw, w - aw]); t.setStyle(TableStyle([("VALIGN", (0, 0), (0, 0), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t

def callout(title, text, kind="gold", width=None, raw=False):
    bg, bc = {"gold": (GOLDT, GOLDD), "warn": (BADT, BAD), "ok": (OKT, OK), "navy": (BLUET, BLUE), "navy_": (BLUET, BLUE)}[kind]
    col = {"gold": "#8A5F00", "warn": "#B3282D", "ok": "#138044", "navy": "#1F5FC8"}[kind]
    ic = {"gold": "gold", "warn": "x", "ok": "ok", "navy": "gold"}[kind]
    deco = lambda c, w_, h, sh: icon(c, ic, 14, sh + h - 15, 6.2)
    return Box([Paragraph(f"<font name='Fig-XB' size='8.6' color='{col}'>{esc(title.upper())}</font>", S["cardx"]), Spacer(1, 2), Paragraph(text if raw else esc(text), S["card"])],
               w=width or FW, bg=bg, bc=bc, bw=1.1, r=9, pad=9, padl=28, sh=0, deco=deco)

# ——— charts ———
def fig_png(fig, dpi=220):
    b = io.BytesIO(); fig.savefig(b, format="png", dpi=dpi, transparent=True, bbox_inches="tight", pad_inches=0.03); plt.close(fig); b.seek(0); return b
def weight_chart(units):
    fig, ax = plt.subplots(figsize=(7.1, 0.36 * len(units) + 0.3))
    names = [f"{u['n']}  {u['title']}" for u in units][::-1]; ws = [u["w"] for u in units][::-1]; mx = max(ws)
    ax.barh(names, ws, color=["#F6B800" if w == mx else "#FFD458" for w in ws], height=0.66, edgecolor="#3B3224", linewidth=1.3)
    for i, w in enumerate(ws): ax.text(w + mx * 0.02, i, f"{w}%", va="center", fontsize=10.5, color="#3B3224", fontweight="bold")
    ax.set_xlim(0, mx * 1.16); ax.tick_params(axis="y", labelsize=9.4, length=0, colors="#3B3224"); ax.set_xticks([])
    for s_ in ax.spines.values(): s_.set_visible(False)
    return fig_png(fig)

def tiles(items, width, dark=False):
    n = len(items); cw = width / n
    def d(c, w, h):
        for i, (v, l) in enumerate(items):
            x = i * cw + 2; ww = cw - 9
            chunky(c, x, 5, ww, h - 8, 10, GOLD if i % 2 == 0 else WHITE, sh=3)
            c.setFillColor(INK); c.setFont("Bri-XB", 19); c.drawCentredString(x + ww / 2, h / 2 + 2, str(v))
            c.setFont("Fig-B", 7.4); c.drawCentredString(x + ww / 2, 14, l.upper())
    return Band(width, 54, d)

def flow(steps, width, title=None):
    n = len(steps); gap = 14; bw = (width - gap * (n - 1) - 4) / n; hh = 58
    def d(c, w, h):
        for i, s_ in enumerate(steps):
            x = i * (bw + gap) + 1
            chunky(c, x, 6, bw, hh, 9, WHITE if i % 2 == 0 else GOLDT, sh=2.6, bw=1.2)
            c.setFillColor(GOLD); c.setStrokeColor(INK); c.setLineWidth(1); c.circle(x + 11, 6 + hh - 10, 6.2, 1, 1); c.setFillColor(INK); c.setFont("Fig-XB", 7.6); c.drawCentredString(x + 11, 6 + hh - 12.6, str(i + 1))
            c.setFillColor(INK); c.setFont("Fig-B", 8.4)
            lines = simpleSplit(s_, "Fig-B", 8.4, bw - 12)[:4]
            for k, ln in enumerate(lines): c.drawCentredString(x + bw / 2, 6 + hh - 27 - k * 10, ln)
            if i < n - 1:
                ax = x + bw + 3; c.setFillColor(INK); p = c.beginPath(); p.moveTo(ax, 6 + hh / 2 + 6); p.lineTo(ax + gap - 3, 6 + hh / 2); p.lineTo(ax, 6 + hh / 2 - 6); p.close(); c.drawPath(p, 0, 1)
    return ([P(title, "h3")] if title else []) + [Band(width, hh + 12, d), Spacer(1, 6)]

def table(rows, widths, head=True, hl=None):
    data = [[Paragraph(esc(c), S["tch"] if (head and r == 0) else S["tc"]) for c in row] for r, row in enumerate(rows)]
    t = Table(data, colWidths=widths, repeatRows=1 if head else 0)
    ts = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE), ("BOX", (0, 0), (-1, -1), 1.3, INK), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
          ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("BACKGROUND", (0, 0), (-1, -1), WHITE)]
    if head: ts += [("BACKGROUND", (0, 0), (-1, 0), INK)]
    ts += [("BACKGROUND", (0, r), (-1, r), GOLDT) for r in range(2 if head else 1, len(rows), 2)]
    t.setStyle(TableStyle(ts)); return t

# ——— content derivation ———
def first_sentence(d):
    s = re.split(r"(?<=[a-z0-9\)])\.\s+(?=[A-Z₹])", d.strip())[0].rstrip("."); return s + "."
def nwords(s): return len(s.split())
def quick_checks(u, k=5):
    fs = u["facts"]; idx = list(range(len(fs)))
    pick = idx if len(idx) <= k else [idx[int(i * len(idx) / k)] for i in range(k)]
    out = []; rnd = random.Random(u["n"] * 7 + len(fs))
    for j, i in enumerate(pick):
        term, d, ex_, mis = fs[i][:4]; fsent = first_sentence(d)
        make_true = (j % 2 == 1) and nwords(fsent) <= 32
        if make_true: out.append((fsent, True, "True. For example: " + lc1(ex_)))
        else: out.append((mis if mis.endswith(".") else mis + ".", False, "False. " + fsent))
    rnd.shuffle(out); return out

# ——— unit blocks ———
def opener(u, ex, fw):
    qn = max(1, round(u["w"] / 100 * ex["qs"])); title = u["title"]
    def d(c, w, h):
        chunky(c, 0, 4, w - 4, h - 6, 16, GOLD, sh=4, bw=1.8)
        c.saveState(); p = c.beginPath(); p.roundRect(0, 4, w - 4, h - 6, 16); c.clipPath(p, stroke=0, fill=0)
        c.setFillColor(GOLDL); c.circle(w - 60, h - 20, 78, 0, 1); c.setFillColor(C("#FFE9A0")); c.circle(w - 150, 6, 48, 0, 1)
        im = ImageReader(os.path.join(ART, "happy_bust.png")); iw, ih = im.getSize(); bh = h * 0.92; c.drawImage(im, w - 20 - bh * iw / ih, 4, width=bh * iw / ih, height=bh, mask="auto"); c.restoreState()
        rr(c, 0, 4, w - 4, h - 6, 16, stroke=INK, lw=1.8)
        rr(c, 18, h - 33, 64, 20, 10, fill=INK); c.setFillColor(GOLD); c.setFont("Fig-XB", 9); c.drawCentredString(50, h - 26.5, f"UNIT {u['n']:02d}")
        c.setFillColor(INK); fs_ = 23
        lines = simpleSplit(title, "Bri-XB", fs_, w - 200)
        while len(lines) > 3 and fs_ > 17: fs_ -= 2; lines = simpleSplit(title, "Bri-XB", fs_, w - 200)
        c.setFont("Bri-XB", fs_); y = h - 56
        for ln in lines[:3]: c.drawString(18, y, ln); y -= fs_ + 3
        c.setFont("Bri-XB", 30); c.drawString(18, 16, f"{u['w']}%"); sw = pdfmetrics.stringWidth(f"{u['w']}%", "Bri-XB", 30)
        c.setFont("Fig-B", 9); c.drawString(18 + sw + 7, 27, "of the exam marks"); c.setFont("Fig", 8.6); c.drawString(18 + sw + 7, 16, f"about {qn} question{'s' if qn != 1 else ''}")
    return Band(fw, 140, d)

def looks_for(items, fw):
    rows = []
    for t in items:
        ic = Band(14, 14, lambda c, w, h: icon(c, "ok", 7, 7, 6)); rows.append([ic, Paragraph(esc(t), S["card"])])
    t = Table(rows, colWidths=[18, fw - 18]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)])); return t

def concept_card(i, f, fw):
    term, d, s_, m = f[:4]; cw = (fw - 44 - 3 - 9 - 6) / 2
    mt = m if m.endswith(".") else m + "."
    ex_b = Box([Paragraph("<font name='Fig-XB' size='7.4' color='#8A5F00'>EXAMPLE</font>", S["cardx"]), Paragraph(esc(s_), S["cardx"])], w=cw, bg=GOLDT, bc=GOLDD, bw=1, r=8, pad=7, sh=0)
    tr_b = Box([Paragraph("<font name='Fig-XB' size='7.4' color='#B3282D'>EXAM TRAP</font>", S["cardx"]), Paragraph("Wrong idea: " + esc(lc1(mt)), S["cardx"])], w=cw, bg=BADT, bc=BAD, bw=1, r=8, pad=7, sh=0)
    two = Table([[ex_b, tr_b]], colWidths=[cw + 6, cw + 6]); two.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (0, 0), 6), ("RIGHTPADDING", (1, 0), (1, 0), 0), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    badge = lambda c, w_, h, sh: (c.setFillColor(GOLD), c.setStrokeColor(INK), c.setLineWidth(1.3), c.circle(22, sh + h - 20, 12.5, 1, 1), c.setFillColor(INK), c.setFont("Bri-XB", 10.5), c.drawCentredString(22, sh + h - 23.6, f"{i:02d}"))
    return KeepTogether([Box([P(term, "term"), Paragraph(esc(d), S["card"]), Spacer(1, 5), two], w=fw, r=12, pad=9, padl=44, deco=badge, sh=3), Spacer(1, 8)])

def quick_check_block(u, fw):
    qs = quick_checks(u)
    rows = []
    for j, (txt, tv, why) in enumerate(qs, 1):
        num = Band(20, 14, lambda c, w, h, j=j: (c.setFillColor(INK), c.circle(8, 6, 7, 0, 1), c.setFillColor(GOLD), c.setFont("Fig-XB", 8.4), c.drawCentredString(8, 3.2, str(j))))
        box = Band(78, 14, lambda c, w, h: ([rr(c, 0, 0, 36, 14, 7, fill=WHITE, stroke=INK, lw=1), rr(c, 40, 0, 36, 14, 7, fill=WHITE, stroke=INK, lw=1), c.setFillColor(INK), c.setFont("Fig-XB", 7.6), c.drawCentredString(18, 4.4, "TRUE"), c.drawCentredString(58, 4.4, "FALSE")]))
        rows.append([num, Paragraph(esc(txt), S["card"]), box])
    t = Table(rows, colWidths=[24, fw - 28 - 24 - 96, 96]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4), ("LINEBELOW", (0, 0), (-1, -2), 0.5, LINE)]))
    ans = "<br/>".join(f"<font name='Fig-XB' color='#C98F00'>{j}.</font> {esc(why)}" for j, (_, _, why) in enumerate(qs, 1))
    out = [Box([P("QUICK CHECK · TRUE OR FALSE?", "eye"), Paragraph("Cover the answers below. Mark each statement, then check yourself.", S["small"]), Spacer(1, 4), t], w=fw, bg=BLUET, bc=BLUE, r=12, pad=11, sh=3), Spacer(1, 7),
           Box([Paragraph("<font name='Fig-XB' size='8' color='#8A5F00'>ANSWERS · DON'T PEEK</font>", S["cardx"]), Spacer(1, 3), Paragraph(ans, S["small"])], w=fw, bg=WHITE, bc=INK, bw=1, r=9, pad=8, sh=0), Spacer(1, 8)]
    return KeepTogether(out)

def cheat_sheet(u, fw):
    rows = [[Paragraph(f"<font name='Fig-XB' color='#FFD458'>UNIT {u['n']} CHEAT SHEET · SCREENSHOT THIS</font>", S["tc"]), ""]]
    for f in u["facts"]:
        fs_ = first_sentence(f[1]); ws = fs_.split(); short = fs_ if len(ws) <= 22 else " ".join(ws[:20]).rstrip(",;") + "…"
        rows.append([Paragraph(f"<font name='Fig-XB'>{esc(f[0])}</font>", S["tc"]), Paragraph(esc(short), S["tc"])])
    t = Table(rows, colWidths=[fw * 0.27, fw * 0.73], repeatRows=1)
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("SPAN", (0, 0), (1, 0)), ("BACKGROUND", (0, 0), (-1, -1), GOLDT), ("BACKGROUND", (0, 0), (-1, 0), INK), ("LINEBELOW", (0, 1), (-1, -1), 0.5, GOLDD), ("BOX", (0, 0), (-1, -1), 1.4, INK),
        ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    return t


def lc1(t):
    return t if (len(t)>1 and t[1].isupper()) or t[:1] in "₹" else t[:1].lower()+t[1:]

def render_chapter(blocks, fw):
    out = []; first_h = True
    def mp(t, st_="body"): return Paragraph(md(t), S[st_])
    for b in blocks:
        k = b[0]
        if k == "h": out += ["__H__", mp(b[1], "h2")]
        elif k == "p": out += [mp(b[1])]
        elif k == "ul":
            rows = [[Band(12, 10, lambda c, w, h: (c.setFillColor(GOLD), c.setStrokeColor(INK), c.setLineWidth(1), c.circle(5, 5, 3.4, 1, 1))), mp(t, "card")] for t in b[1]]
            t = Table(rows, colWidths=[14, fw - 14]); t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2)])); out += [t, Spacer(1, 5)]
        elif k == "tbl":
            rows = b[1]; ws = [fw * x for x in b[2]] if len(b) > 2 else [fw / len(rows[0])] * len(rows[0])
            data = [[Paragraph(md(c), S["tch"] if r == 0 else S["tc"]) for c in row] for r, row in enumerate(rows)]
            t = Table(data, colWidths=ws, repeatRows=1)
            ts = [("VALIGN", (0, 0), (-1, -1), "TOP"), ("LINEBELOW", (0, 0), (-1, -1), 0.5, LINE), ("BOX", (0, 0), (-1, -1), 1.3, INK), ("TOPPADDING", (0, 0), (-1, -1), 5), ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 7), ("RIGHTPADDING", (0, 0), (-1, -1), 7), ("BACKGROUND", (0, 0), (-1, -1), WHITE), ("BACKGROUND", (0, 0), (-1, 0), INK)]
            ts += [("BACKGROUND", (0, r), (-1, r), GOLDT) for r in range(2, len(rows), 2)]; t.setStyle(TableStyle(ts)); out += [t, Spacer(1, 8)]
        elif k == "ex":
            deco = lambda c, w_, h, sh: (c.setFillColor(GOLD), c.setStrokeColor(INK), c.setLineWidth(1.2), c.circle(15, sh + h - 16, 8, 1, 1), c.setFillColor(INK), c.setFont("Bri-XB", 9), c.drawCentredString(15, sh + h - 19, "="))
            out += [Box([Paragraph("<font name='Fig-XB' size='8.2' color='#8A5F00'>WORKED EXAMPLE · " + esc(b[1].upper()) + "</font>", S["cardx"]), Spacer(1, 2), mp(b[2], "card")], w=fw, bg=GOLDT, bc=GOLDD, bw=1.1, r=10, pad=9, padl=32, sh=0, deco=deco), Spacer(1, 7)]
        elif k == "co": out += [callout(b[2], md(b[3]), b[1] if b[1] in ("gold", "warn", "ok", "navy") else "gold", fw, raw=True), Spacer(1, 7)]
        elif k == "fl": out += flow(b[2], fw, b[1])
        elif k == "ch":
            import charts; from reportlab.platypus import Image as RLImage
            p_ = charts.render(b[1:]); iw = fw; ih = iw * 3.3 / 7.4
            out += [KeepTogether([RLImage(p_, width=iw, height=ih)] + ([Paragraph("<i>" + esc(b[5]) + "</i>", S["cardx"])] if len(b) > 5 and b[5] else [])), Spacer(1, 8)]
        elif k == "st":
            def deco(c, w_, h, sh): c.drawImage(os.path.join(ART, "happy_head.png"), 6, sh + h - 40, width=30, height=30, mask="auto", preserveAspectRatio=True)
            out += [Box([Paragraph("<font name='Fig-XB' size='8.2' color='#3D6A9E'>STORY TIME · " + esc(b[1].upper()) + "</font>", S["cardx"]), Spacer(1, 2), mp(b[2], "card")], w=fw, bg=BLUET, bc=BLUE, bw=1.1, r=10, pad=9, padl=44, sh=0, deco=deco), Spacer(1, 7)]
    res = []; i = 0
    while i < len(out):
        if out[i] == "__H__" and i + 2 < len(out): res.append(KeepTogether([Spacer(1, 4), out[i + 1], out[i + 2]])); i += 3
        elif out[i] == "__H__": i += 1
        else: res.append(out[i]); i += 1
    return res

# ——— pages ———
def build_pdf(path, ex, hooks=None):
    code, title = ex["code"], ex["title"]; hooks = hooks or {}
    def cover(c, doc):
        c.saveState(); c.setFillColor(CREAM); c.rect(0, 0, W, H, 0, 1)
        c.setFillColor(GOLD); c.circle(W - 25 * mm, H - 35 * mm, 85 * mm, 0, 1); c.setFillColor(GOLDL); c.circle(W - 10 * mm, H - 100 * mm, 40 * mm, 0, 1); c.setFillColor(BLUET); c.circle(25 * mm, 18 * mm, 55 * mm, 0, 1)
        c.drawImage(os.path.join(ART, "mark.png"), M, H - 30 * mm, width=15 * mm, height=15 * mm * 0.74, mask="auto"); c.setFillColor(INK); c.setFont("Bri-XB", 15); c.drawString(M + 19 * mm, H - 24.5 * mm, "UpperCrust Academy")
        pill = "NISM STUDY GUIDE"; pw = pdfmetrics.stringWidth(pill, "Fig-XB", 10) + 24
        chunky(c, M, H - 70 * mm, pw, 20, 10, INK, sh=0); c.setFillColor(GOLD); c.setFont("Fig-XB", 10); c.drawString(M + 12, H - 70 * mm + 6.5, pill)
        c.setFillColor(INK); c.setFont("Bri", 15); c.drawString(M, H - 84 * mm, code)
        fs_ = 44; lines = simpleSplit(title, "Bri-XB", fs_, 150 * mm)
        while len(lines) > 4 and fs_ > 28: fs_ -= 3; lines = simpleSplit(title, "Bri-XB", fs_, 150 * mm)
        c.setFont("Bri-XB", fs_); y = H - 100 * mm
        for ln in lines: c.drawString(M, y, ln); y -= fs_ * 1.08
        c.setFillColor(GOLD); c.rect(M, y + fs_ * 0.4, 36 * mm, 2.4 * mm, 0, 1)
        c.setFillColor(INK); c.setFont("Fig-M", 12.5); yy = y - 9 * mm
        for ln in simpleSplit(ex["blurb"], "Fig-M", 12.5, 100 * mm)[:5]: c.drawString(M, yy, ln); yy -= 6.4 * mm
        im = ImageReader(os.path.join(ART, "cheer_full.png")); iw, ih = im.getSize(); hh = 118 * mm; c.drawImage(im, W - 28 * mm - hh * iw / ih, 14 * mm, width=hh * iw / ih, height=hh, mask="auto")
        items = [(ex["qs"], "Questions"), (f"{ex['mins']}", "Minutes"), (f"{ex['pass']}%", "To pass")]
        for i, (v, l) in enumerate(items):
            x = M + i * 36 * mm; chunky(c, x, 30 * mm, 32 * mm, 22 * mm, 10, GOLD if i == 1 else WHITE, sh=3.4)
            c.setFillColor(INK); c.setFont("Bri-XB", 20); c.drawCentredString(x + 16 * mm, 30 * mm + 11.5 * mm, str(v)); c.setFont("Fig-B", 7.6); c.drawCentredString(x + 16 * mm, 30 * mm + 4.6 * mm, l.upper())
        c.setFont("Fig-B", 8.6); c.setFillColor(INK); c.drawString(M, 18 * mm, f"{len(ex['units'])} UNITS  ·  ANIMATED VERSION IN THE APP  ·  ucwacademy.in/#/nism"); c.restoreState()
    def body(c, doc):
        c.saveState(); c.setFillColor(CREAM); c.rect(0, 0, W, H, 0, 1)
        c.setFillColor(GOLD); c.rect(0, H - 6 * mm, W, 6 * mm, 0, 1); c.setStrokeColor(INK); c.setLineWidth(1.4); c.line(0, H - 6 * mm, W, H - 6 * mm)
        c.drawImage(os.path.join(ART, "mark.png"), M, H - 13.5 * mm, width=8 * mm, height=8 * mm * 0.74, mask="auto"); c.setFillColor(INK); c.setFont("Bri-XB", 8.6); c.drawString(M + 10.5 * mm, H - 12 * mm, "UpperCrust Academy")
        c.setFont("Fig-B", 7.8); c.setFillColor(MUTE); c.drawRightString(W - M, H - 12 * mm, f"{code}  ·  {title}"[:90])
        c.setStrokeColor(LINE); c.setLineWidth(0.8); c.line(M, 14 * mm, W - M, 14 * mm)
        c.setFillColor(MUTE); c.setFont("Fig", 7.2); c.drawString(M, 9 * mm, "Study material for exam preparation. Not investment advice. Check the latest official NISM workbook and SEBI circulars.")
        c.setFillColor(GOLD); c.setStrokeColor(INK); c.setLineWidth(1.2); c.circle(W - M - 5, 10.5 * mm, 9, 1, 1); c.setFillColor(INK); c.setFont("Fig-XB", 8.6); c.drawCentredString(W - M - 5, 10.5 * mm - 3, str(doc.page)); c.restoreState()
    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=M, rightMargin=M, topMargin=22 * mm, bottomMargin=18 * mm, title=f"{code} {title} - UpperCrust Academy Study Guide", author="UpperCrust Academy")
    doc.addPageTemplates([PageTemplate("cover", [Frame(0, 0, 1, 1)], onPage=cover), PageTemplate("body", [Frame(M, 18 * mm, FW, H - 40 * mm, leftPadding=0, rightPadding=4, topPadding=0, bottomPadding=0)], onPage=body)])
    fw = FW - 4; units = ex["units"]; fl = [NextPageTemplate("body"), PageBreak()]
    # welcome
    fl += [P("WELCOME", "eye"), P("Hi, I'm Sarthi. Let's make this exam easy.", "h1"), Spacer(1, 4), says(esc(ex["intro"]), "joy_bust", "YOUR GUIDE", fw, 52), Spacer(1, 12)]
    fl += [tiles([(ex["qs"], "Questions"), (f"{ex['mins']} min", "Duration"), (f"{ex['pass']}%", "To pass"), (ex["neg"].replace(" of marks", ""), "Negative marks")], fw), Spacer(1, 10)]
    fl += [P("Who this exam is for", "h2"), P(ex["who"]), P("How every unit works", "h2")]
    fl += flow(["Hook: why it matters", "Cards: idea, example, trap", "Quick check: true or false", "Cheat sheet: screenshot it", "Mock test in the app"], fw)
    fl += [callout("Good to know", ex.get("note", "NISM updates its workbook and SEBI changes rules by circular. This guide follows the official unit structure and weightage. Check the latest workbook before your exam date."), "gold", fw), PageBreak()]
    # glance
    fl += [P("EXAM AT A GLANCE", "eye"), P("The rules of the game.", "h1")]
    g = ex["glance"]; cells = []
    for lab, val in g: cells.append(Box([Paragraph(f"<font name='Fig-XB' size='7.4' color='#8A5F00'>{esc(lab.upper())}</font>", S["cardx"]), Spacer(1, 2), Paragraph(esc(val), S["card"])], bg=WHITE, r=10, pad=9, sh=3))
    if len(cells) % 2: cells.append(Spacer(1, 1))
    gt = Table([[cells[i], cells[i + 1]] for i in range(0, len(cells), 2)], colWidths=[fw / 2, fw / 2]); gt.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 6), ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    fl += [gt, Spacer(1, 8), P("Where the marks are", "h2"), Image(weight_chart(units), width=fw, height=fw * (0.36 * len(units) + 0.3) / 7.1), Spacer(1, 6)]
    fl += [says("Units above 10% decide most results. Master those first, then pick up the small units for easy marks.", "think_bust", "READ THE CHART LIKE AN EXAMINER", fw, 38), PageBreak()]
    # plan
    days = ex.get("days", 28); tot = sum(u["w"] for u in units); dd = [max(1, round(u["w"] / tot * (days - 7))) for u in units]; mxd = max(dd)
    def plan(c, w, h):
        rh = 19; y = h - rh
        for u, d_ in zip(units, dd):
            c.setFillColor(INK); c.setFont("Fig-B", 8.8); t = f"{u['n']}. {u['title']}"
            while pdfmetrics.stringWidth(t, "Fig-B", 8.8) > w * 0.5 and len(t) > 8: t = t[:-2]
            c.drawString(0, y + 5, t + ("…" if t != f"{u['n']}. {u['title']}" else ""))
            bx = w * 0.53; bw_ = (w * 0.37) * d_ / mxd; rr(c, bx, y + 2, bw_, 12, 6, fill=GOLD, stroke=INK, lw=1.1)
            c.setFont("Fig-XB", 8.6); c.drawString(bx + bw_ + 6, y + 5, f"{d_} day{'s' if d_ != 1 else ''}  ·  {u['w']}%"); y -= rh
        c.setFillColor(INK); c.setFont("Fig-B", 8.8); c.drawString(0, y + 5, "Revision and five mocks"); rr(c, w * 0.53, y + 2, w * 0.37 * min(7, mxd) / mxd, 12, 6, fill=BLUET, stroke=BLUE, lw=1.1); c.setFont("Fig-XB", 8.6); c.drawString(w * 0.53 + w * 0.37 * min(7, mxd) / mxd + 6, y + 5, "7 days")
    fl += [P("YOUR STUDY PLAN", "eye"), P(f"{days} days. Time follows marks.", "h1"), P("Spend your hours in the same proportion as the marks. Bigger units get more days.", "lead"),
           Band(fw, 19 * (len(units) + 1) + 4, plan), Spacer(1, 10), P("The mock ladder", "h2")] + flow(["Mock 1 Foundation", "Mock 2 Core", "Mock 3 Applied", "Mock 4 Exam level", "Mock 5 Beyond exam"], fw)
    fl += [callout("Rule of thumb", "Take Mock 1 after your first pass through the guide. Move up a mock only when you score 15 marks above the pass mark. Every wrong answer in the app links back to its unit here.", "ok", fw), PageBreak()]
    # units
    for u in units:
        h = hooks.get(u["n"], {}); hook = h.get("hook") or first_sentence(u["overview"]); rem = h.get("remember")
        fl += [opener(u, ex, fw), Spacer(1, 12), says(esc(hook), "happy_head", "WHY THIS MATTERS", fw, 34), Spacer(1, 10), P(u["overview"], "lead")]
        if u.get("focus"): fl += [P("What the exam looks for", "h3"), looks_for(u["focus"], fw), Spacer(1, 4)]
        for v in u.get("visuals", []):
            if v[0] == "flow": fl += flow(v[2], fw, v[1])
            elif v[0] == "table": fl += [P(v[1], "h3"), table(v[2], v[3] if len(v) > 3 else [fw / len(v[2][0])] * len(v[2][0])), Spacer(1, 8)]
            elif v[0] == "formula": fl += [callout("Formula · " + v[1], v[2], "navy", fw), Spacer(1, 6)]
            elif v[0] == "keynums": fl += [Spacer(1, 4), tiles(v[1], fw), Spacer(1, 8)]
            elif v[0] == "note": fl += [callout(v[1], v[2], v[3] if len(v) > 3 and v[3] in ("gold", "warn", "ok", "navy") else "gold", fw), Spacer(1, 6)]
        if rem: fl += [Spacer(1, 4), says(esc(rem), "think_head", "REMEMBER IT LIKE THIS", fw, 34, bg=GOLDT)]
        if u.get("chapter"): fl += [CondPageBreak(50 * mm), Spacer(1, 6), P("THE CHAPTER", "eye"), P("Read this once, slowly.", "h1")] + render_chapter(u["chapter"], fw) + [CondPageBreak(60 * mm)]
        fl += [CondPageBreak(60 * mm), P(f"The {len(u['facts'])} key terms" if u.get("chapter") else f"The {len(u['facts'])} ideas to know", "h2"), Spacer(1, 3)]
        for i, f in enumerate(u["facts"], 1): fl += [concept_card(i, f, fw)]
        fl += [Spacer(1, 4), quick_check_block(u, fw), cheat_sheet(u, fw), PageBreak()]
    if ex.get("sheet"):
        fl += [P("QUICK REFERENCE", "eye"), P("Numbers and formulas.", "h1")]
        for h_, rows in ex["sheet"]: fl += [P(h_, "h2"), table(rows, [fw * 0.3, fw * 0.7] if len(rows[0]) == 2 else [fw / len(rows[0])] * len(rows[0])), Spacer(1, 6)]
        fl += [PageBreak()]
    fl += [P("GLOSSARY", "eye"), P("Every term, A to Z.", "h1")]
    seen = {}
    for u in units:
        for f in u["facts"]: seen.setdefault(f[0], (first_sentence(f[1]), u["n"]))
    rows = [["Term", "Meaning", "Unit"]] + [[k, v[0], str(v[1])] for k, v in sorted(seen.items(), key=lambda kv: kv[0].lower())]
    fl += [table(rows, [fw * 0.24, fw * 0.69, fw * 0.07]), PageBreak(), P("FINAL STRETCH", "eye"), P("The last seven days.", "h1"), P("Revision checklist", "h2")]
    for t in ex.get("checklist", ["Read every unit cheat sheet again.", "Redo every wrong answer from your mocks.", "Say each unit's big idea from memory.", "Take Mock 5 under timed conditions."]):
        row = Table([[Band(18, 14, lambda c, w, h: rr(c, 0, 1, 12, 12, 3, fill=WHITE, stroke=INK, lw=1.2)), Paragraph(esc(t), S["body"])]], colWidths=[20, fw - 20]); row.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("TOPPADDING", (0, 0), (-1, -1), 1), ("BOTTOMPADDING", (0, 0), (-1, -1), 1)])); fl += [row]
    fl += [P("Exam-day tips", "h2")] + [says(esc(t), "happy_head", "TIP", fw, 28) if i == 0 else Box([Paragraph(esc(t), S["card"])], w=fw, bg=GOLDT, bc=GOLDD, bw=1, r=9, pad=8, sh=0) for i, t in enumerate(ex.get("tips", []))]
    fl = [x for x in fl]
    out = []
    for x in fl:
        out.append(x)
        if isinstance(x, Box) and x.bg == GOLDT and x.sh == 0: out.append(Spacer(1, 5))
    out += [Spacer(1, 10), callout("Disclaimer", "This guide is independent exam-preparation material written by UpperCrust Academy against the published NISM syllabus outline. It is not NISM's workbook, not endorsed by NISM or SEBI, and not investment, tax or legal advice. Rules and figures change; confirm against the latest NISM workbook, SEBI circulars and exchange notices before relying on any number.", "warn", fw)]
    doc.build(out)
