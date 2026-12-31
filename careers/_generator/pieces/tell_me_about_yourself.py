"""Interview (personal Mon 4 Jan 2027 14:00): "Tell me about yourself."
Idea: the answer is a time budget. Each answer is drawn as 90 seconds, one tick a second, split by what the words are about,
so the reader sees where the interviewer's attention is spent before reading the words.
Usage: python3 tell_me_about_yourself.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

PAP, PALEB, MUTE, GREY = "#F3F5F9", "#DCE5F8", "#5E6576", "#B9BFCC"
F = (face("schibsted-grotesk", "Sch", [400, 500, 600, 700]) + face("libre-caslon-text", "CasT", [400], ("normal", "italic"))
     + face("jetbrains-mono", "Mono", [400, 500]))
X0, X1 = 80, 1000
def sx(s): return X0 + (X1 - X0) * s / 90


def ticks(y, segs, h=70, label=True, dark=False):
    """segs: list of (start, end, colour, name). One tick per second."""
    o = []
    for s in range(90):
        c = next(col for a, b, col, _ in segs if a <= s < b)
        x = sx(s) + (X1 - X0) / 180
        hh = h if s % 10 else h + 16
        o.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y-hh}" stroke="{c}" stroke-width="5"/>')
    if label:
        for s in (0, 30, 60, 90):
            o.append(f'<text x="{sx(s):.1f}" y="{y+40}" text-anchor="{"start" if s == 0 else ("end" if s == 90 else "middle")}" fill="{"#C9D3EA" if dark else MUTE}" font-family="Mono" font-size="24">{s}s</text>')
    return "".join(o)


def seglabels(y, segs, fg):
    o = []
    for a, b, col, name in segs:
        if name:
            o.append(f'<line x1="{sx(a)+3:.1f}" y1="{y}" x2="{sx(a)+3:.1f}" y2="{y+30}" stroke="{col}" stroke-width="2.5"/>'
                     f'<text x="{sx(a)+12:.1f}" y="{y+28}" fill="{fg}" font-family="Sch" font-weight="600" font-size="26">{name}</text>')
    return "".join(o)


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Sch;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Sch;text-align:right;color:{"#C9D3EA" if dark else MUTE}">{right}</span></div>')


WEAK = [(0, 35, GREY, "School, first job"), (35, 70, GREY, ""), (70, 84, INK, "Now"), (84, 90, BLUE, "")]
STRONG = [(0, 25, INK, "Now"), (25, 65, "#7E9BDB", "One proof"), (65, 90, BLUE, "Why this job")]


def p1(mark):
    return page("", f'''
    <h1 class="a chk" style="left:74px;top:80px;width:960px;font:700 132px/.94 Sch;letter-spacing:-.045em;color:#fff">“So, tell me about yourself.”</h1>
    <p class="a chk" style="left:80px;top:420px;width:860px;font:italic 400 46px/1.3 CasT;color:#DCE5F8">You have about ninety seconds.<br>It’s easy to spend them<br>in the wrong decade.</p>
    {svg(ticks(1110, [(0, 90, "#fff", "")], h=380, dark=True))}
    {sign(mark, True, "One tick a second")}''', BLUE)


def p2(mark):
    words = [("“I studied economics, then my first job was in a bank, then I moved into…”", GREY),
             ("“…and now I’m a business analyst.”", INK), ("“So that’s me.”", BLUE)]
    q = "".join(f'<p style="font:italic 400 36px/1.35 CasT;color:{c};margin-top:18px">{t}</p>' for t, c in words)
    return page("", f'''
    <p class="a chk" style="left:80px;top:76px;font:600 30px Sch;color:{WINE}">The usual answer: start at the beginning</p>
    <div class="a chk" style="left:80px;top:130px;width:920px">{q}</div>
    {svg(ticks(760, WEAK, h=260) + seglabels(810, WEAK, INK))}
    <div class="a chk" style="left:80px;top:930px;width:920px;border-top:2px solid {INK};padding-top:28px;display:grid;grid-template-columns:270px 1fr;gap:30px">
      <div style="font:700 104px/.9 Sch;letter-spacing:-.04em;color:{INK}">70s</div>
      <div style="font:400 32px/1.4 Sch;color:#3F4656">before you reach the job you do now.<br>Six seconds on why you want this one.</div></div>
    {sign(mark, False, "Made-up answer. My reading.")}''', PAP)


def p3(mark):
    parts = [("Now", INK, "“I’m a business analyst in housing repairs. I turn messy requests into things a team can build.”"),
             ("One proof", "#5F7EC4", "“Last year I mapped how a repair request moves. We cut it from 14 steps to 9.”"),
             ("Why this job", BLUE, "“I want to do that on a bigger service. That’s why this role caught my eye.”")]
    b = "".join(f'<div style="display:grid;grid-template-columns:210px 1fr;gap:26px;margin-bottom:30px"><div style="font:600 28px/1.35 Sch;color:{c}">{n}</div>'
                f'<div style="font:italic 400 35px/1.34 CasT;color:{INK}">{t}</div></div>' for n, c, t in parts)
    return page("", f'''
    <p class="a chk" style="left:80px;top:76px;font:600 30px Sch;color:{BLUE}">A stronger answer: start with now</p>
    {svg(ticks(360, STRONG, h=190) + seglabels(410, STRONG, INK))}
    <div class="a chk" style="left:80px;top:530px;width:920px">{b}</div>
    <p class="a chk" style="left:80px;top:1010px;width:920px;font:400 32px/1.4 Sch;color:#3F4656">The past gets one story,<br>chosen because it proves the thing you just said.</p>
    {sign(mark, False, "Made-up answer and numbers")}''', WHITE)


def p4(mark):
    rows = [("Now", "I’m a ________ who ________."), ("One proof", "Recently I ________, which ________."), ("Why this job", "Next, I want ______. That’s why ______.")]
    b = "".join(f'<div style="border-top:2px solid #fff;padding:26px 0 46px"><div style="font:600 27px Sch;color:#C9D3EA">{n}</div>'
                f'<div style="font:400 42px/1.25 CasT;color:#fff;margin-top:12px">{t}</div></div>' for n, t in rows)
    return page("", f'''
    <h2 class="a chk" style="left:76px;top:76px;width:940px;font:700 96px/.96 Sch;letter-spacing:-.04em;color:#fff">Your ninety seconds</h2>
    <div class="a chk" style="left:80px;right:80px;top:270px">{b}</div>
    <p class="a chk" style="left:80px;top:1000px;width:920px;font:600 44px/1.3 Sch;color:#fff">What would your first sentence be?</p>
    {sign(mark, True, "Now, proof, next: a common structure.<br>The wording is mine.")}''', BLUE)


if __name__ == "__main__":
    render("tell_me_about_yourself", [p1, p2, p3, p4], F, marks=("personal",))
