"""Soft skills, Blatech rebuild (31 Dec 2026, Blatech Thu 31 Dec 11:00) of the 16 Dec personal piece "the late change".
Idea: a "small" change is only small until you draw what it moves. Every page is the same made-up release plan,
redrawn for each answer, so the reader sees the cost before reading it.
Usage: python3 late_change.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

NIGHT, ICE, PAPB, MUTE, PALEW = "#0E1526", "#BFD3FF", "#F3F5FA", "#5E6678", "#F4DCE4"
F = (face("big-shoulders-display", "Big", [600, 800]) + face("familjen-grotesk", "Fam", [400, 500, 600, 700])
     + face("spline-sans-mono", "Mono", [400, 500]))
DAYS = ["Mon", "Tue", "Wed", "Thu", "Fri"]


def plan(x0, y0, w, fg, sub, rows, cols=DAYS, rowh=74, lab=190, go=3, go_c=None, extra=""):
    """A plan: day columns, rows of (label, start, end, colour, style). start/end in day units. go = go-live day index."""
    cw = (w - lab) / len(cols)
    X = lambda d: x0 + lab + d * cw
    o = []
    for i, c in enumerate(cols):
        o.append(f'<text x="{X(i)+10:.1f}" y="{y0-18}" fill="{sub}" font-family="Mono" font-size="24">{c}</text>')
    for i in range(len(cols) + 1):
        o.append(f'<line x1="{X(i):.1f}" y1="{y0}" x2="{X(i):.1f}" y2="{y0+rowh*len(rows)}" stroke="{sub}" stroke-width="1.4" opacity=".45"/>')
    for r, (name, s, e, col, sty) in enumerate(rows):
        y = y0 + r * rowh
        o.append(f'<line x1="{x0}" y1="{y+rowh}" x2="{x0+w}" y2="{y+rowh}" stroke="{sub}" stroke-width="1.4" opacity=".45"/>')
        o.append(f'<text x="{x0}" y="{y+rowh/2+9:.1f}" fill="{fg}" font-family="Fam" font-weight="500" font-size="27">{name}</text>')
        if s is None:
            continue
        bx, bw, by, bh = X(s) + 4, (e - s) * cw - 8, y + 16, rowh - 32
        if sty == "solid":
            o.append(f'<rect x="{bx:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" fill="{col}"/>')
        elif sty == "thin":
            o.append(f'<rect x="{bx:.1f}" y="{by+bh*.36:.1f}" width="{bw:.1f}" height="{bh*.28:.1f}" fill="{col}"/>')
        elif sty == "hatch":
            pid = f"h{abs(hash((x0, y0, r)))%99999}"
            o.append(f'<defs><pattern id="{pid}" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="12" stroke="{col}" stroke-width="4"/></pattern></defs>'
                     f'<rect x="{bx:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" fill="url(#{pid})" stroke="{col}" stroke-width="2.5"/>')
        elif sty == "dash":
            o.append(f'<rect x="{bx:.1f}" y="{by}" width="{bw:.1f}" height="{bh}" fill="none" stroke="{col}" stroke-width="2.5" stroke-dasharray="8 6"/>')
    if go is not None:
        gx, gy = X(go) + cw / 2, y0 + rowh * len(rows) + 44
        c = go_c or fg
        o.append(f'<line x1="{gx:.1f}" y1="{y0}" x2="{gx:.1f}" y2="{gy-22:.1f}" stroke="{c}" stroke-width="3"/>'
                 f'<path d="M{gx:.1f} {gy-22:.1f} l20 20 l-20 20 l-20 -20 z" fill="{c}"/>'
                 f'<text x="{gx+30:.1f}" y="{gy+8:.1f}" fill="{c}" font-family="Fam" font-weight="700" font-size="27">Go-live</text>')
    return "".join(o) + extra


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def sign(mark, dark, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Fam;text-align:right;color:{ICE if dark else MUTE}">{right}</span></div>')


BASE = [("Build", 0, 1, None, None), ("Test", 0, 2.5, None, None), ("Sign-off", 2.5, 3, None, None)]


def p1(mark):
    rows = [("Build", 0, .8, ICE, "solid"), ("Test", 0, 2.4, ICE, "solid"), ("Sign-off", 2.4, 3, ICE, "solid")]
    # the request: a small wine block dropping onto Wednesday afternoon
    lab, w, x0 = 190, 920, 80
    cw = (w - lab) / 5
    rx = x0 + lab + 2.55 * cw
    drop = (f'<rect x="{rx:.1f}" y="620" width="62" height="62" fill="{WINE}"/>'
            f'<line x1="{rx+31:.1f}" y1="686" x2="{rx+31:.1f}" y2="980" stroke="{WINE}" stroke-width="3" stroke-dasharray="5 7"/>'
            f'<text x="{rx+82:.1f}" y="662" fill="#fff" font-family="Fam" font-weight="500" font-size="30">“one small change”</text>')
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:78px;width:940px;font:800 128px/.9 Big;letter-spacing:-.005em;text-transform:uppercase;color:#fff">The day before go&#8209;live, a director asks for one small change.</h1>
    {svg(plan(80, 810, 920, "#fff", ICE, rows, rowh=96, go=3, go_c="#fff") + drop)}
    {sign(mark, True, "Made-up plan")}''', NIGHT)


def p2(mark):
    lab, w = 190, 920
    yes = [("Build", 0, .8, BLUE, "solid"), ("Test", 0, 2.4, BLUE, "solid"), ("Sign-off", 2.4, 3, BLUE, "solid"), ("The change", 2.5, 3, WINE, "hatch")]
    no = [("Build", 0, .8, BLUE, "solid"), ("Test", 0, 2.4, BLUE, "solid"), ("Sign-off", 2.4, 3, BLUE, "solid"), ("The change", None, None, WINE, "dash")]
    cw = (780 - lab) / 5
    # "no": the request sits outside the plan, outside the frame on the right
    out = (f'<rect x="900" y="1142" width="96" height="30" fill="none" stroke="{WINE}" stroke-width="2.5" stroke-dasharray="8 6"/>'
           f'<text x="948" y="1110" text-anchor="middle" fill="{WINE}" font-family="Fam" font-style="normal" font-weight="500" font-size="23">outside</text>')
    return page("", f'''
    <p class="a chk" style="left:80px;top:72px;font:600 30px Fam;color:{WINE}">What most of us say</p>
    <h2 class="a chk" style="left:78px;top:122px;font:800 96px/.92 Big;text-transform:uppercase;color:{INK}">“Sure, no problem.”</h2>
    <p class="a chk" style="left:80px;top:226px;width:900px;font:400 30px/1.38 Fam;color:#3F4656">It goes in untested, on top of sign-off. If it breaks, it’s your name on it.</p>
    <h2 class="a chk" style="left:78px;top:700px;font:800 96px/.92 Big;text-transform:uppercase;color:{INK}">“No, it’s too late.”</h2>
    <p class="a chk" style="left:80px;top:804px;width:900px;font:400 30px/1.38 Fam;color:#3F4656">Probably true. The plan is safe, and the director stops telling you things.</p>
    {svg(plan(80, 360, 920, INK, MUTE, yes, rowh=62) + plan(80, 940, 780, INK, MUTE, no, rowh=62) + out)}
    {sign(mark, False, "Hatched: untested. Dashed: left out.")}''', PAPB)


def p3(mark):
    lab, w = 190, 920
    a = [("Test", 0, 2.4, BLUE, "solid"), ("Sign-off", 2.4, 3, BLUE, "solid"), ("The change", 6, 7, WINE, "solid")]
    b = [("Test", 0, 3.4, BLUE, "solid"), ("Sign-off", 3.4, 4, BLUE, "solid"), ("The change", 2.5, 3.4, WINE, "solid")]
    cols = DAYS + ["Mon", "Tue"]
    return page("", f'''
    <h2 class="a chk" style="left:76px;top:70px;width:940px;font:800 112px/.9 Big;text-transform:uppercase;color:{INK}">Don’t say yes or no. <span style="color:{BLUE}">Say what it costs.</span></h2>
    <p class="a chk" style="left:80px;top:318px;font:600 32px Fam;color:{INK}">A. Keep the date</p>
    <p class="a chk" style="left:380px;top:320px;width:620px;font:400 28px/1.35 Fam;color:#3F4656">“We go live on Thursday,<br>and it joins the next release.”</p>
    <p class="a chk" style="left:80px;top:756px;font:600 32px Fam;color:{INK}">B. Keep the change</p>
    <p class="a chk" style="left:380px;top:758px;width:620px;font:400 28px/1.35 Fam;color:#3F4656">“If we add it today, testing moves,<br>so go-live moves to Friday.”</p>
    {svg(plan(80, 470, 920, INK, MUTE, a, cols=cols, rowh=60, go=3, go_c=BLUE) + plan(80, 908, 920, INK, MUTE, b, cols=cols, rowh=60, go=4, go_c=WINE))}
    {sign(mark, False, "Made-up plan. The script is my own.")}''', WHITE)


def p4(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;width:900px;font:500 34px/1.4 Fam;color:{ICE}">Then hand it back with one question:</p>
    <h2 class="a chk" style="left:76px;top:150px;width:940px;font:800 168px/.88 Big;text-transform:uppercase;color:#fff">“Which matters more to you: the date or the change?”</h2>
    <div class="a chk" style="left:80px;top:950px;width:920px;border-top:2px solid {ICE};padding-top:30px;font:400 34px/1.42 Fam;color:#fff">How I see it: pushing back well is a service. They get to choose, and they choose knowing the cost.</div>
    <p class="a chk" style="left:80px;top:1128px;width:920px;font:600 40px/1.3 Fam;color:#fff">What’s your line when a late change lands?</p>
    {sign(mark, True)}''', BLUE)


if __name__ == "__main__":
    render("late_change", [p1, p2, p3, p4], F, marks=("blatech",))
