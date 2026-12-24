"""AI at work, worked example (24 Dec 2026, personal Mon 28 Dec 12:00): the inbox you come back to on 4 January,
drawn as one stroke per unread email, then sorted by AI into two piles, with the quiet ones that still need a human.
Usage: python3 inbox_4_january.py"""
import sys, pathlib, random
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

N, NEED = 186, 17
QUIET = [23, 71, 128]          # indices in the "can wait" pile that a person should rescue
GREY, SOFT, BG = "#8C8F99", "#C9CBD2", "#F3F1EE"
F = face("instrument-serif", "Ins", [400], ("normal", "italic")) + face("schibsted-grotesk", "Sch", [400, 500, 600]) + face("jetbrains-mono", "Mono", [400, 500])
rnd = random.Random(4)
MAIL = [(rnd.randint(70, 150), rnd.randint(160, 330)) for _ in range(N)]   # sender width, subject width


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Sch">Oludayo Oluwatosin</span>' if mark == "personal" else logo(48, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Sch;text-align:right;color:#6A6D76">{right}</span></div>')


def stack(items, x, y, cols, colw, gap=9.2, sw=3.2, colour=None, ring=()):
    """One email = a dark sender stroke and a lighter subject stroke, like a collapsed inbox row."""
    o = []
    per = -(-len(items) // cols)
    for k, (s, t) in enumerate(items):
        cx, cy = x + (k // per) * colw, y + (k % per) * gap
        sc = colour or INK
        o.append(f'<line x1="{cx}" y1="{cy:.1f}" x2="{cx+s*.55:.1f}" y2="{cy:.1f}" stroke="{WINE if k in ring else sc}" stroke-width="{sw}"/>')
        o.append(f'<line x1="{cx+s*.55+10:.1f}" y1="{cy:.1f}" x2="{cx+s*.55+10+t*.85:.1f}" y2="{cy:.1f}" stroke="{SOFT if not colour else colour}" stroke-width="{sw}" opacity="{1 if not colour else .45}"/>')
        if k in ring:
            o.append(f'<ellipse cx="{cx+186:.1f}" cy="{cy:.1f}" rx="194" ry="12" fill="none" stroke="{WINE}" stroke-width="3.4"/>')
    return "".join(o)


def p1(mark):
    svg = stack(MAIL, 80, 520, 2, 470, gap=7.3, sw=3)
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:70px;font:400 132px/.95 Ins;letter-spacing:-.02em;color:{INK}">Monday,<br>4 January.</h1>
    <p class="a chk" style="left:80px;top:350px;width:860px;font:400 36px/1.35 Sch;color:{INK}">You open your laptop and this is waiting:<br><span style="color:{WINE}">{N} unread,</span> one line each.</p>
    <svg class="a" style="left:0;top:0" width="1080" height="1350">{svg}</svg>
    {sign(mark, right="Made-up inbox")}''', BG)


def p2(mark):
    prompt = ("Sort these emails into two lists: <b>needs me this week</b> and <b>can wait</b>. "
              "Give one line on why for each.<br><br>"
              "Anything from my manager, or with a deadline before 8 January, goes in the first list, whatever it says.<br><br>"
              "Don’t reply to anything. Don’t delete anything.")
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:900px;font:400 92px/1 Ins;letter-spacing:-.015em;color:{INK}">A prompt to try on the day</h2>
    <div class="a chk" style="left:80px;right:80px;top:270px;border-left:6px solid {INK};padding:6px 0 8px 40px;font:400 39px/1.46 Mono;color:{INK}">{prompt.replace("<b>", f'<b style="font-weight:500;color:{WINE}">')}</div>
    <p class="a chk" style="left:80px;right:80px;top:960px;font:italic 400 52px/1.16 Ins;text-wrap:balance;color:{INK}">The second paragraph is the one most people leave out. That’s where your own knowledge goes in.</p>
    {sign(mark, right="Worked example to try, not a case study")}''', BG)


def p3(mark):
    need, wait = MAIL[:NEED], MAIL[NEED:]
    svg = stack(need, 80, 330, 1, 470, gap=13, sw=4, colour=INK) + stack(wait, 80, 690, 2, 470, gap=5.9, sw=2.6, ring=QUIET)
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;font:400 92px/1 Ins;letter-spacing:-.015em;color:{INK}">What comes back</h2>
    <p class="a chk" style="left:80px;top:196px;width:900px;font:500 32px/1.3 Sch;color:{INK}"><span style="font:400 64px/1 Ins">{NEED}</span>&nbsp; need you this week</p>
    <p class="a chk" style="left:600px;top:326px;width:400px;font:400 31px/1.4 Sch;color:{INK}">Fast, tidy, and right about most of them.</p>
    <p class="a chk" style="left:600px;top:450px;width:400px;font:400 31px/1.4 Sch;color:{WINE}">Circled below: the ones I’d rescue by hand. A short email from someone senior can look unimportant.</p>
    <p class="a chk" style="left:80px;top:612px;width:420px;font:500 32px/1.3 Sch;color:{GREY}"><span style="font:400 64px/1 Ins">{N-NEED}</span>&nbsp; can wait</p>
    <svg class="a" style="left:0;top:0" width="1080" height="1350">{svg}</svg>
    {sign(mark, right="Made-up result")}''', BG)


def p4(mark):
    rules = [("Use the tool your employer has approved for work email.", "Not a personal account, however convenient."),
             ("Read the senders in the “can wait” pile, not the summaries.", "It takes a minute and catches the quiet ones.")]
    r = "".join(f'<div style="border-top:2px solid {INK};padding:28px 0 44px"><div style="font:400 76px/1.02 Ins;letter-spacing:-.01em;color:{INK}">{a}</div>'
                f'<div style="font:400 32px/1.4 Sch;color:#555A66;margin-top:14px">{b}</div></div>' for a, b in rules)
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;font:500 34px/1.3 Sch;color:{WINE}">Two things I’d do before trusting the sort</p>
    <div class="a" style="left:80px;right:80px;top:170px">{r}</div>
    <p class="a chk" style="left:80px;right:80px;top:900px;font:italic 400 66px/1.1 Ins;color:{INK}">How many unread do you think<br>you’ll come back to?</p>
    {sign(mark, right="My view, not a rule")}''', BG)


if __name__ == "__main__":
    render("inbox_4_january", [p1, p2, p3, p4], F)
