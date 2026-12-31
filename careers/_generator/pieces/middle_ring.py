"""Careers insight (personal Wed 6 Jan 2027 14:00): the strength of moderately weak ties (Rajkumar et al., Science, 2022).
Idea: your network drawn as rings by how many connections you share with each person. Close people sit near you, strangers at the
edge. The study's peak for job moves, around ten mutual connections, is the middle ring.
Usage: python3 middle_ring.py"""
import sys, pathlib, math, random
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

PAP, PALEB, MUTE, SOFT = "#F6F5F2", "#DCE5F8", "#5F6370", "#B9BDC7"
F = face("libre-caslon-display", "Cas", [400]) + face("libre-caslon-text", "CasT", [400], ("normal", "italic")) + face("familjen-grotesk", "Fam", [400, 500, 600, 700])

random.seed(6)
# made-up network: (mutual connections, angle). Radius falls as mutual connections rise.
PEOPLE = [(random.choice([0, 1, 1, 2, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 11, 12, 13, 15, 18, 22, 26, 30]), random.uniform(0, 2 * math.pi)) for _ in range(74)]
def rad(m, R): return R * (1 - min(m, 32) / 38)
def lit(m): return 7 <= m <= 13


def network(cx, cy, R, show_lit=True, labels=True, dark=False):
    fg = "#fff" if dark else INK
    o = []
    r0, r1 = rad(13, R), rad(7, R)
    if show_lit:
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{(r0+r1)/2:.1f}" fill="none" stroke="{PALEB}" stroke-width="{r1-r0+24:.1f}"/>')
    for k in (0.25, 0.5, 0.75, 1.0):
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{R*k:.1f}" fill="none" stroke="{SOFT}" stroke-width="1.2" stroke-dasharray="3 7"/>')
    for m, a in PEOPLE:
        r = rad(m, R)
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        on = show_lit and lit(m)
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{x:.1f}" y2="{y:.1f}" stroke="{BLUE if on else SOFT}" stroke-width="{2.4 if on else 1.1}" opacity="{1 if on else .7}"/>')
        o.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{11 if on else 7}" fill="{BLUE if on else fg}"/>')
    o.append(f'<circle cx="{cx}" cy="{cy}" r="22" fill="{WINE}"/><text x="{cx}" y="{cy+64}" text-anchor="middle" fill="{WINE}" stroke="{PAP}" stroke-width="10" paint-order="stroke" font-family="Fam" font-weight="700" font-size="30">You</text>')
    return "".join(o)


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;color:{c}">'
            f'{who}<span style="font:400 22px/1.35 Fam;text-align:right;color:{MUTE}">{right}</span></div>')


def p1(mark):
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:66px;width:940px;font:400 100px/.98 Cas;letter-spacing:-.02em;color:{INK}">Your next job may be about <span style="color:{BLUE}">ten mutual connections</span> away.</h1>
    {svg(network(540, 810, 355))}
    {sign(mark, False, "Blue: people you share 7 to 13 connections with.<br>A made-up network. Study: Science, 2022")}''', PAP)


def p2(mark):
    stats = [("20 million", "LinkedIn members in randomised experiments, 2015 and 2019"),
             ("600,000", "new jobs taken by people in the experiments"),
             ("~10", "mutual connections: the point after which more in common made a job move less likely")]
    b = "".join(f'<div style="border-top:2px solid {INK};padding:24px 0 34px;display:grid;grid-template-columns:420px 1fr;gap:30px;align-items:baseline">'
                f'<div style="font:400 100px/.9 Cas;letter-spacing:-.025em;color:{BLUE}">{n}</div><div style="font:400 31px/1.38 Fam;color:{INK}">{t}</div></div>' for n, t in stats)
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:400 74px/1.04 Cas;letter-spacing:-.015em;color:{INK}">LinkedIn varied which people it suggested members connect with, then watched who moved jobs.</h2>
    <div class="a" style="left:80px;right:80px;top:420px">{b}</div>
    <p class="a chk" style="left:80px;top:1030px;width:920px;font:italic 400 38px/1.3 CasT;color:{INK}">Moderately weak ties beat close ones,<br>and beat near strangers.</p>
    {sign(mark, False, "Rajkumar, Saint-Jacques, Bojinov, Brynjolfsson and Aral,<br>A causal test of the strength of weak ties, Science 377 (2022)")}''', PAP)


def p3(mark):
    # schematic of the reported shape: rises to a peak around 10 mutual connections, then falls. Not the paper's values.
    x0, x1, y0 = 120, 980, 760
    pts = []
    for i in range(0, 101):
        m = i * 0.3
        v = (m / 10) * math.exp(1 - m / 10)
        pts.append((x0 + (x1 - x0) * m / 30, y0 - 340 * v))
    path = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)
    xm = x0 + (x1 - x0) * 10 / 30
    o = (f'<line x1="{x0}" y1="{y0}" x2="{x1}" y2="{y0}" stroke="{INK}" stroke-width="2.5"/>'
         f'<path d="{path}" fill="none" stroke="{BLUE}" stroke-width="7" stroke-linecap="round"/>'
         f'<line x1="{xm:.1f}" y1="{y0}" x2="{xm:.1f}" y2="{y0-395}" stroke="{BLUE}" stroke-width="2" stroke-dasharray="6 7"/>'
         f'<text x="{xm-16:.1f}" y="{y0-372}" text-anchor="end" fill="{BLUE}" font-family="Fam" font-weight="600" font-size="28">about 10</text>')
    for m in (0, 10, 20, 30):
        x = x0 + (x1 - x0) * m / 30
        o += f'<text x="{x:.1f}" y="{y0+40}" text-anchor="middle" fill="{MUTE}" font-family="Fam" font-size="25">{m}</text>'
    o += f'<text x="{(x0+x1)/2:.1f}" y="{y0+84}" text-anchor="middle" fill="{INK}" font-family="Fam" font-weight="500" font-size="27">connections you share with them</text>'
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:400 74px/1.04 Cas;letter-spacing:-.015em;color:{INK}">Weaker helps, up to a point.</h2>
    <p class="a chk" style="left:80px;top:180px;width:900px;font:400 30px/1.4 Fam;color:{MUTE}">Chance a new connection leads to a job at their company. The shape the paper reports; the line is mine, not its data.</p>
    {svg(o)}
    <div class="a chk" style="left:80px;top:930px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:44px;border-top:2px solid {INK};padding-top:26px;font:400 30px/1.4 Fam;color:{INK}">
      <div><b style="font-weight:600">Measured by messages</b> instead, the weakest ties helped most.</div>
      <div><b style="font-weight:600">In more digital industries</b> weak ties brought more applications. In less digital ones, strong ties did.</div></div>
    {sign(mark, False, "Science 377, 1304 to 1310 (2022). MIT News, 15 Sep 2022")}''', WHITE)


def p4(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;font:600 30px Fam;color:{BLUE}">My reading</p>
    <h2 class="a chk" style="left:76px;top:136px;width:940px;font:400 80px/1.04 Cas;letter-spacing:-.02em;color:{INK}">Your close colleagues know what you know. The middle ring hears about the jobs you don’t.</h2>
    <p class="a chk" style="left:80px;top:640px;width:900px;font:400 36px/1.45 Fam;color:#3D414C">This month, message three people from the middle ring. Ask what’s changing in their work. Listen for what’s opening up.</p>
    <p class="a chk" style="left:80px;top:1000px;width:920px;font:italic 400 60px/1.2 CasT;color:{INK}">Who’s in your middle ring?</p>
    {sign(mark)}''', PAP)


if __name__ == "__main__":
    render("middle_ring", [p1, p2, p3, p4], F, marks=("personal",))
