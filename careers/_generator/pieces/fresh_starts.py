"""Careers carousel, New Year's Eve (personal Thu 31 Dec 2026 17:00): the fresh start effect.
Idea: midnight is the biggest fresh start of the year, but not the only one. 2027 is drawn as a strip of 365 days in which
each kind of landmark rises by the jump in goal contracts Dai, Milkman and Riis (2014) found for it: one tall New Year,
52 Mondays, 12 firsts of the month. Usage: python3 fresh_starts.py"""
import sys, pathlib, datetime as dt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

NAVY, ICE, PALE, PAP, MUTE = "#13234F", "#BFD3FF", "#8FA6D9", "#F4F3EF", "#5F6475"
F = face("instrument-serif", "Ins", [400], ("normal", "italic")) + face("familjen-grotesk", "Fam", [400, 500, 600, 700])
D0 = dt.date(2027, 1, 1)
DAYS = [D0 + dt.timedelta(i) for i in range(365)]
MON = [d for d in DAYS if d.weekday() == 0]
assert len(MON) == 52 and MON[0] == dt.date(2027, 1, 4) and MON[-1] == dt.date(2027, 12, 27)
YEAR, WEEK, MONTH = 145.3, 62.9, 23.6  # % rise in stickK commitment contracts, Dai, Milkman and Riis (2014), Study 3


def lift(d):
    if d == D0: return YEAR
    if d.weekday() == 0: return WEEK
    if d.day == 1: return MONTH
    return 0


def strip(x0, x1, base, k, fg, sub, labels=True, only_mon=False, fade_year=False):
    step = (x1 - x0) / 365
    o = []
    for i, d in enumerate(DAYS):
        x = x0 + (i + .5) * step
        v = lift(d)
        if only_mon and d.weekday() != 0: v = 0
        if v == 0:
            o.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base-8}" stroke="{sub}" stroke-width="1.3" opacity=".7"/>')
        else:
            w = 6 if v == YEAR else (3.4 if v == WEEK else 2.6)
            c = sub if (fade_year and v == YEAR) else fg
            o.append(f'<line x1="{x:.1f}" y1="{base}" x2="{x:.1f}" y2="{base - v*k:.1f}" stroke="{c}" stroke-width="{w}"/>')
    if labels:
        for m in range(1, 13):
            x = x0 + ((dt.date(2027, m, 1) - D0).days) * step
            o.append(f'<text x="{x+3:.1f}" y="{base+38}" fill="{sub}" font-family="Fam" font-size="23">{dt.date(2027, m, 1):%b}</text>')
    return "".join(o)


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def sign(mark, dark, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Fam;text-align:right;color:{PALE if dark else MUTE}">{right}</span></div>')


def p1(mark):
    base, k = 1030, 3.6
    x0, x1 = 84, 1000
    step = (x1 - x0) / 365
    xm = x0 + 3.5 * step  # 4 Jan, first Monday
    xf = x0 + (dt.date(2027, 2, 1) - D0).days * step + step / 2
    notes = (f'<text x="{x0+18}" y="{base-YEAR*k+26:.1f}" fill="#fff" font-family="Fam" font-weight="600" font-size="30">1 January</text>'
             f'<text x="{x0+18}" y="{base-YEAR*k+62:.1f}" fill="{ICE}" font-family="Fam" font-size="26">+145%</text>'
             f'<text x="{x0+250}" y="{base-WEEK*k-52:.1f}" fill="#fff" font-family="Fam" font-weight="600" font-size="30">every Monday</text>'
             f'<text x="{x0+250}" y="{base-WEEK*k-18:.1f}" fill="{ICE}" font-family="Fam" font-size="26">+63%</text>'
             f'<text x="{x1}" y="{base+96}" text-anchor="end" fill="#fff" font-family="Fam" font-weight="600" font-size="30">the shorter ones: the 1st of the month <tspan fill="{ICE}" font-weight="400" font-size="26">+24%</tspan></text>')
    return page("", f'''
    <h1 class="a chk" style="right:80px;top:70px;width:640px;text-align:right;font:400 118px/.98 Ins;letter-spacing:-.015em;color:#fff">Miss midnight. <i style="color:{ICE}">There are 52&nbsp;Mondays.</i></h1>
    {svg(strip(x0, x1, base, k, "#fff", PALE) + notes)}
    {sign(mark, True, "How much more often people signed up to a goal.<br>Dai, Milkman and Riis, Management Science, 2014")}''', NAVY)


def p2(mark):
    rows = [(YEAR, "at the start of a new year"), (WEEK, "at the start of a new week"), (MONTH, "at the start of a new month")]
    r = ""
    for v, t in rows:
        r += (f'<div style="border-top:2px solid {INK};padding:22px 0 30px;display:grid;grid-template-columns:330px 1fr;align-items:end;gap:30px">'
              f'<div style="font:400 112px/.9 Ins;letter-spacing:-.02em;color:{NAVY}">+{v}%</div>'
              f'<div><div style="height:16px;width:{v/YEAR*560:.0f}px;background:{NAVY};margin-bottom:18px"></div>'
              f'<div style="font:400 31px/1.3 Fam;color:{INK}">{t}</div></div></div>')
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:400 80px/1.02 Ins;letter-spacing:-.01em;color:{INK}">Researchers call it<br><i>the fresh start effect.</i></h2>
    <p class="a chk" style="left:80px;top:270px;width:900px;font:400 32px/1.42 Fam;color:#3D4150">Dates that feel like a new chapter make people start things. On one goal-setting site, 66,062 commitments showed the jump:</p>
    <div class="a" style="left:80px;right:80px;top:440px">{r}</div>
    <p class="a chk" style="left:80px;top:1040px;width:900px;font:italic 400 40px/1.25 Ins;color:{INK}">US Google searches for “diet” rose 82.1% at a new year.</p>
    {sign(mark, False, "Dai, Milkman and Riis (2014), Management Science 60(10).<br>stickK contracts 2010 to 2013; US Google searches 2004 to 2012")}''', PAP)


def p3(mark):
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:400 104px/.98 Ins;letter-spacing:-.015em;color:{INK}">The study counted starts, <i style="color:{WINE}">not finishes.</i></h2>
    <p class="a chk" style="left:80px;top:400px;width:880px;font:400 34px/1.45 Fam;color:#3D4150">It shows when people begin. It doesn’t test whether a plan made tonight outlasts one made on a wet Monday in March.</p>
    <p class="a chk" style="left:80px;top:610px;width:880px;font:400 34px/1.45 Fam;color:#3D4150">The authors make a kinder point: if the first try fails, another landmark is never far away.</p>
    <div class="a chk" style="left:80px;top:860px;width:920px;border-top:2px solid {INK};padding-top:30px">
      <p style="font:500 28px Fam;color:{WINE}">My reading</p>
      <p style="font:italic 400 58px/1.12 Ins;color:{INK};margin-top:14px">For a career goal, choose the Monday. Midnight chooses you.</p></div>
    {sign(mark, False, "Dai, Milkman and Riis (2014)")}''', PAP)


def p4(mark):
    base, k = 960, 4.4
    x0, x1 = 84, 1000
    step = (x1 - x0) / 365
    x4 = x0 + 3.5 * step
    ring = (f'<circle cx="{x4:.1f}" cy="{base - WEEK*k - 26:.1f}" r="15" fill="none" stroke="#fff" stroke-width="3"/>'
            f'<text x="{x4+28:.1f}" y="{base - WEEK*k - 16:.1f}" fill="#fff" font-family="Fam" font-weight="600" font-size="30">4 January</text>')
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:400 118px/.96 Ins;letter-spacing:-.015em;color:#fff">Which Monday<br>is yours?</h2>
    <p class="a chk" style="left:80px;top:330px;width:880px;font:400 34px/1.42 Fam;color:{ICE}">Pick one career goal small enough to start on a Monday morning. Then pick the Monday.</p>
    {svg(strip(x0, x1, base, k, "#fff", PALE, only_mon=True) + ring)}
    <p class="a chk" style="left:80px;top:1060px;width:900px;font:italic 400 46px/1.2 Ins;color:#fff">The first one is four days away.</p>
    {sign(mark, True, "The 52 Mondays of 2027")}''', NAVY)


if __name__ == "__main__":
    render("fresh_starts", [p1, p2, p3, p4], F, marks=("personal",))
