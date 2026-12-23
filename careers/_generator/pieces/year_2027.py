"""Benchmark piece (23 Dec 2026): 2027 drawn as a dial, one stroke per real day. The drawing IS the data.
Usage: python3 year_2027.py  -> out/{personal,blatech}/p1..4.png + carousel.pdf"""
import sys, math, datetime as dt, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent  # lib also defines HERE
DEEP, TINT, PALE = "#8E1F42", "#E9B9C7", "#FBF7F8"
D0 = dt.date(2027, 1, 1)
DAYS = [D0 + dt.timedelta(i) for i in range(365)]
BH = {dt.date(2027, *t) for t in [(1,1),(3,26),(3,29),(5,3),(5,31),(8,30),(12,27),(12,28)]}  # England and Wales, gov.uk
TUES = [next(d for d in DAYS if d.month == m and d.weekday() == 1) for m in range(1, 13)]
assert sum(d.weekday() < 5 and d not in BH for d in DAYS) - 20 == 233 and not BH & set(TUES)
F = face("libre-caslon-display","Cas",[400]) + face("libre-caslon-text","CasT",[400],("normal","italic")) + face("schibsted-grotesk","Sch",[400,500,600])

def pt(cx, cy, r, a): return cx + r*math.sin(a), cy - r*math.cos(a)

def dial(cx, cy, r0, span, sw, pick=False, months=0):
    """Each working day is a stroke that lengthens Monday to Friday; weekends are dots; bank holidays are open circles."""
    o = []
    for i, d in enumerate(DAYS):
        a = 2*math.pi*(i+.5)/365
        if d in BH:
            x, y = pt(cx, cy, r0+span*.5, a); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{sw*2:.1f}" fill="none" stroke="#fff" stroke-width="{sw*.6:.1f}"/>'); continue
        if d.weekday() > 4:
            x, y = pt(cx, cy, r0+sw, a); o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{sw*.42:.1f}" fill="{TINT}"/>'); continue
        on = pick and d in TUES
        r1 = r0 + span*(.46 + .135*d.weekday()) if not on else r0 + span*1.42
        x0, y0 = pt(cx, cy, r0 if not on else r0-span*.34, a); x1, y1 = pt(cx, cy, r1, a)
        c, w, op = ("#fff", sw*2.3, 1) if on else (TINT, sw, .5 if pick else 1)
        o.append(f'<line x1="{x0:.1f}" y1="{y0:.1f}" x2="{x1:.1f}" y2="{y1:.1f}" stroke="{c}" stroke-width="{w:.1f}" opacity="{op}"/>')
        if on:
            x, y = pt(cx, cy, r0+span*1.42+34, a)
            o.append(f'<text x="{x:.1f}" y="{y+10:.1f}" text-anchor="middle" fill="#fff" font-family="Sch" font-weight="600" font-size="29">{d.day}</text>')
    if months:
        for m in range(1, 13):
            a = 2*math.pi*((dt.date(2027,m,15)-D0).days)/365; x, y = pt(cx, cy, months, a)
            o.append(f'<text x="{x:.1f}" y="{y+9:.1f}" text-anchor="middle" fill="{TINT}" font-family="CasT" font-style="italic" font-size="28">{dt.date(2027,m,1):%b}</text>')
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{"".join(o)}</svg>'

def sign(mark, dark, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Sch">Oludayo Oluwatosin</span>' if mark == "personal" else logo(50, dark)
    return f'<div class="a" style="left:80px;right:80px;bottom:58px;display:flex;justify-content:space-between;align-items:center;color:{c}">{who}<span style="font:400 24px Sch;text-align:right;color:{TINT if dark else "#6B5A60"}">{right}</span></div>'

def p1(mark):
    return page("", f'''{dial(790, 880, 342, 206, 4.3)}
    <h1 class="a" style="left:76px;top:66px;font:400 124px/.98 Cas;letter-spacing:-.02em;color:#fff">Next year has<br>365 days in it.</h1>
    <div class="a" style="left:490px;width:600px;top:718px;text-align:center;color:#fff"><div style="font:400 270px/.8 Cas;letter-spacing:-.045em">233</div>
    <div style="font:italic 400 39px/1.3 CasT;margin-top:44px">of them are work.</div></div>{sign(mark, True)}''', DEEP)

def p2(mark):
    def strokes(n, per, c, dot=False):
        rows = math.ceil(n/per); o = ""
        for i in range(n):
            x, y = 6+(i%per)*11.72, (i//per)*52
            fifth = i % 5
            o += f'<circle cx="{x:.1f}" cy="{y+26}" r="3" fill="{c}"/>' if dot else f'<line x1="{x:.1f}" x2="{x:.1f}" y1="{y+48}" y2="{y+26-6.2*fifth:.1f}" stroke="{c}" stroke-width="4.6"/>'
        return f'<svg width="920" height="{rows*52-2}" style="display:block">{o}</svg>'
    def rings(n): return f'<svg width="920" height="50" style="display:block">' + ''.join(f'<circle cx="{12+i*30}" cy="32" r="9" fill="none" stroke="{DEEP}" stroke-width="3"/>' for i in range(n)) + '</svg>'
    def row(n, label, svg, c):
        return f'<div style="border-top:2px solid {c};padding:18px 0 0;margin-bottom:30px;color:{c}"><div style="display:flex;align-items:baseline;gap:22px;margin-bottom:8px"><b style="font:400 82px/1 Cas;letter-spacing:-.03em">{n}</b><span style="font:400 32px/1.3 Sch;color:{INK}">{label}</span></div>{svg}</div>'
    return page("", f'''<h2 class="a" style="left:78px;top:70px;font:400 84px/1.02 Cas;letter-spacing:-.02em;color:{INK}">Where the other 132 go</h2>
    <div class="a" style="left:80px;right:80px;top:212px">
    {row(104, "Saturdays and Sundays", strokes(104, 78, DEEP, True), DEEP)}
    {row(20, "days of leave, wherever you choose to put them", strokes(20, 78, DEEP), DEEP)}
    {row(8, "bank holidays in England and Wales", rings(8), DEEP)}
    {row(233, "days somebody else will happily fill for you", strokes(233, 78, INK), INK)}</div>
    {sign(mark, False, "Five-day week, legal minimum leave of 28 days<br>including bank holidays. Dates: gov.uk")}''', PALE)

def p3(mark):
    return page("", f'''<h2 class="a" style="left:78px;top:66px;font:400 84px/1.02 Cas;letter-spacing:-.02em;color:#fff">Keep twelve.</h2>
    <p class="a" style="left:80px;top:176px;width:840px;font:400 34px/1.42 Sch;color:#fff">The first Tuesday of every month, for the career you want and never get round to.</p>
    {dial(540, 775, 236, 112, 3.3, pick=True, months=164)}
    <div class="a" style="left:0;right:0;top:724px;text-align:center;font:400 116px/.85 Cas;letter-spacing:-.03em;color:#fff">5%</div>
    <p class="a" style="right:80px;bottom:62px;text-align:right;font:italic 400 34px/1.35 CasT;color:#fff">Twelve out of 233. I’d ask for that.</p>{sign(mark, True)}''', DEEP)

def p4(mark):
    qs = [("Learn", "one thing properly, start to finish"), ("Make", "something other people can see"), ("Tell", "someone senior what you want next"), ("Look back", "and choose again")]
    b = ""
    for q, (v, t) in enumerate(qs):
        lines = "".join(f'<div style="display:flex;align-items:flex-end;gap:20px;height:62px"><span style="font:500 30px/1 Sch;width:104px;color:{DEEP}">{d.day} {d:%b}</span><span style="flex:1;border-bottom:2px solid #CDB8BF;height:46px"></span></div>' for d in TUES[q*3:q*3+3])
        b += f'<div style="display:grid;grid-template-columns:330px 1fr;gap:34px;margin-bottom:34px"><div><div style="font:400 66px/1 Cas;letter-spacing:-.02em;color:{INK};margin-top:10px">{v}</div><div style="font:400 29px/1.35 Sch;color:#4E4448;margin-top:12px">{t}</div></div><div>{lines}</div></div>'
    return page("", f'''<h2 class="a" style="left:78px;top:66px;font:400 84px/1.02 Cas;letter-spacing:-.02em;color:{DEEP}">Your twelve Tuesdays</h2>
    <div class="a" style="left:80px;right:80px;top:212px">{b}</div>
    <p class="a" style="left:80px;top:1140px;font:italic 400 38px/1.3 CasT;color:{INK}">What goes on the line for 5 January?</p>{sign(mark, False)}''', PALE)

if __name__ == "__main__":
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for mark in ("personal", "blatech"):
            out = HERE/"out"/mark; out.mkdir(parents=True, exist_ok=True)
            pg = b.new_page(viewport=dict(width=1080, height=1350)); pg.set_content(doc([f(mark) for f in (p1,p2,p3,p4)], F)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
            ims = []
            for i, s in enumerate(pg.query_selector_all("section"), 1):
                s.screenshot(path=str(out/f"p{i}.png")); ims.append(Image.open(out/f"p{i}.png").convert("RGB"))
            ims[0].save(out/"carousel.pdf", save_all=True, append_images=ims[1:], resolution=72, quality=94)
            W = Image.new("RGB", (2200, 2740), "#888"); [W.paste(im, ((i%2)*1120, (i//2)*1390)) for i, im in enumerate(ims)]; W.save(out/"sheet.png")
        b.close()
