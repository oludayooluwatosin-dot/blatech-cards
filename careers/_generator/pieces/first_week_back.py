"""Soft skills (24 Dec 2026, personal Wed 30 Dec 12:00): the first week back, 4 to 8 January 2027, drawn as a calendar
that fills before you arrive; the script for turning a meeting into a written answer; the same week after.
Usage: python3 first_week_back.py"""
import sys, pathlib, datetime as dt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

BG, LINE, MUTE, PALEB = "#F6F4F0", "#D9D5CE", "#6B6760", "#DCE5F8"
F = face("young-serif", "Yng", [400]) + face("space-grotesk", "Spc", [400, 500, 700]) + face("newsreader", "News", [400], ("normal", "italic"))
DAYS = [dt.date(2027, 1, 4) + dt.timedelta(i) for i in range(5)]
assert DAYS[0].weekday() == 0
# made-up meetings: (day, start hour, length in hours, swap-for-a-written-answer?)
MEET = [(0, 9, 1, 0), (0, 10, 1.5, 1), (0, 13, 1, 1), (0, 14.5, 1, 0), (0, 16, 1, 1),
        (1, 9.5, 1, 1), (1, 11, 1, 0), (1, 12.5, .5, 1), (1, 14, 2, 0), (1, 16.5, .5, 1),
        (2, 9, 2, 0), (2, 11.5, 1, 1), (2, 14, 1, 1), (2, 15.5, 1, 0),
        (3, 9, 1, 1), (3, 10.5, 1.5, 0), (3, 13, 1, 1), (3, 14.5, 1, 1), (3, 16, 1, 0),
        (4, 9.5, 1, 1), (4, 11, 1, 0), (4, 13.5, 1.5, 1), (4, 15.5, 1, 0)]
BOOKED = sum(m[2] for m in MEET)
FREED = sum(m[2] for m in MEET if m[3])
HOURS = 5 * 8


def cal(top, height, after=False, labels=True):
    L, R = 150, 1000
    cw, hh = (R - L) / 5, height / 8
    o = []
    for h in range(9):
        y = top + h * hh
        o.append(f'<line x1="{L}" y1="{y:.1f}" x2="{R}" y2="{y:.1f}" stroke="{LINE}" stroke-width="2"/>')
        if labels and h < 8:
            o.append(f'<text x="{L-18}" y="{y+26:.1f}" text-anchor="end" fill="{MUTE}" font-family="Spc" font-size="24">{9+h}:00</text>')
    for d in range(6):
        x = L + d * cw
        o.append(f'<line x1="{x:.1f}" y1="{top}" x2="{x:.1f}" y2="{top+height}" stroke="{LINE}" stroke-width="2"/>')
    for d, day in enumerate(DAYS):
        o.append(f'<text x="{L+d*cw+12:.1f}" y="{top-20}" fill="{INK}" font-family="Spc" font-weight="500" font-size="27">{day:%a} {day.day}</text>')
    for d, s, ln, sw in MEET:
        x, y, w, hgt = L + d * cw + 5, top + (s - 9) * hh + 4, cw - 10, ln * hh - 8
        if after and sw:
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hgt:.1f}" fill="none" stroke="{BLUE}" stroke-width="2.5" stroke-dasharray="7 6"/>')
        else:
            o.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{hgt:.1f}" fill="{BLUE if not after else INK}"/>')
    return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{"".join(o)}</svg>'


def sign(mark, right=""):
    who = f'<span style="font:700 27px Spc">Oludayo Oluwatosin</span>' if mark == "personal" else logo(48)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{INK}">'
            f'{who}<span style="font:400 23px/1.35 Spc;text-align:right;color:{MUTE}">{right}</span></div>')


def p1(mark):
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:70px;width:940px;font:400 92px/1.04 Yng;letter-spacing:-.02em;color:{INK}">Your first week back is already booked.</h1>
    {cal(390, 700)}
    <p class="a chk" style="left:150px;top:1128px;width:850px;font:500 32px/1.3 Spc;color:{INK}"><span style="color:{BLUE}">{BOOKED:g} of {HOURS} hours</span> <br>in meetings before you’ve opened an email.</p>
    {sign(mark, "Made-up calendar")}''', BG)


def p2(mark):
    lines = [("Accept everything", "and spend the week catching up in the evenings."),
             ("“Sorry, I can’t make it.”", "Honest, but now they still need something from you and don’t know how to get it.")]
    r = "".join(f'<div style="border-top:2px solid {INK};padding:30px 0 50px"><div style="font:400 78px/1.06 Yng;letter-spacing:-.015em;color:{INK};text-decoration:line-through;text-decoration-color:{WINE};text-decoration-thickness:5px">{a}</div>'
                f'<div style="font:400 33px/1.4 Spc;color:#4A4741;margin-top:16px">{b}</div></div>' for a, b in lines)
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Spc;color:{WINE}">What most of us do</p>
    <div class="a" style="left:80px;right:80px;top:170px">{r}</div>
    <p class="a chk" style="left:80px;right:80px;top:740px;font:italic 400 64px/1.14 News;color:{INK}">Most invitations are a question in disguise. Answer the question and the meeting often goes away.</p>
    {sign(mark, "My reading")}''', BG)


def p3(mark):
    hi = f'background:linear-gradient(transparent 60%,{PALEB} 60%)'
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Spc;color:{BLUE}">A reply to try instead</p>
    <div class="a chk" style="left:80px;right:80px;top:170px;font:400 58px/1.32 Yng;letter-spacing:-.01em;color:{INK}">
      <p>Hi Sam, I can’t make Tuesday’s catch-up.</p>
      <p style="margin-top:30px"><span style="{hi}">What do you need from me?</span> If it’s a decision, send me the options and <span style="{hi}">I’ll reply by Wednesday noon.</span></p>
      <p style="margin-top:30px">If it still needs a call after that, I’ll find us 20 minutes.</p></div>
    <div class="a chk" style="left:80px;right:80px;top:950px;display:grid;grid-template-columns:1fr 1fr;gap:40px;border-top:2px solid {INK};padding-top:28px;font:400 31px/1.38 Spc;color:#4A4741">
      <div><b style="font-weight:700;color:{INK}">Ask for the question.</b><br>It keeps you useful without being in the room.</div>
      <div><b style="font-weight:700;color:{INK}">Give a time.</b><br>“I’ll reply by Wednesday noon” is a promise they can plan round.</div></div>
    {sign(mark, "Made-up names")}''', WHITE)


def p4(mark):
    return page("", f'''
    <h2 class="a chk" style="left:76px;top:70px;width:940px;font:400 80px/1.06 Yng;letter-spacing:-.02em;color:{INK}">The same week,<br><span style="color:{BLUE}">{FREED:g} hours</span> lighter</h2>
    {cal(330, 640)}
    <p class="a chk" style="left:150px;top:1000px;width:850px;font:400 30px/1.38 Spc;color:#4A4741">Dashed: meetings that could be a written answer.<br>Not all will go. Some will, and that’s the point.</p>
    <p class="a chk" style="left:80px;right:80px;top:1120px;font:italic 400 50px/1.2 News;color:{INK}">Which meeting would you swap for a reply?</p>
    {sign(mark)}''', BG).replace(cal(330, 640), cal(330, 640, after=True))


if __name__ == "__main__":
    print("booked", BOOKED, "freed", FREED)
    render("first_week_back", [p1, p2, p3, p4], F)
