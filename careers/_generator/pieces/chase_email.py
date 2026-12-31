"""Soft skills (personal Wed 6 Jan 2027 12:00): chasing a reply that hasn't come.
Idea: people don't ignore your email, they can't find the question in it. Each email is drawn with real line numbers,
so the reader sees how far down the ask sits: line 9 in the usual chaser, line 1 in the rewrite.
Usage: python3 chase_email.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

NIGHT, ICE, PAP, MUTE, HL = "#0E1526", "#BFD3FF", "#F5F4F1", "#626772", "#FFE36E"  # Workshop note yellow, personal only
F = (face("bricolage-grotesque", "Bri", [500, 600, 800]) + face("spline-sans-mono", "Mono", [400, 500, 700])
     + face("familjen-grotesk", "Fam", [400, 500, 600]))

WEAK = ["Hi Sam,",
        "",
        "Hope you had a good break and a",
        "lovely new year! Just following up",
        "on my email from before Christmas,",
        "in case it got lost in the inbox.",
        "I know it's a busy week for everyone.",
        "",
        "Could you let me know if option B works?",
        "",
        "No rush at all, whenever you get a chance.",
        "",
        "Thanks so much,",
        "Ade"]
ASK_W = 8  # index of the question in WEAK (line 9)

STRONG = ["Sam, can we go with option B for the launch?",
          "",
          "If I don't hear by Friday 12:00,",
          "I'll go ahead with B.",
          "",
          "Why B: it keeps the 1 February date.",
          "The details are in my email of 18 Dec.",
          "",
          "Thanks,",
          "Ade"]


def email(lines, top, ask=(), dim=(), fg=INK, sub=MUTE, num=MUTE, size=31, lh=58, hl=HL, width=900):
    o = ""
    for i, t in enumerate(lines):
        y = top + i * lh
        on = i in ask
        txt = t or "&nbsp;"
        style = f"background:{hl};padding:2px 8px;margin-left:-8px;color:{INK};font-weight:700" if on else (f"color:{sub}" if i in dim else f"color:{fg}")
        o += (f'<div class="a" style="left:80px;top:{y}px;width:{width}px;display:grid;grid-template-columns:70px 1fr;font:400 {size}px/{lh}px Mono">'
              f'<span style="color:{num};font-size:{size-6}px">{i+1:>2}</span><span><span style="{style}">{txt}</span></span></div>')
    return o


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Fam;text-align:right;color:{ICE if dark else MUTE}">{right}</span></div>')


def p1(mark):
    dim = [i for i in range(len(WEAK)) if i != ASK_W]
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:68px;width:940px;font:800 104px/.95 Bri;letter-spacing:-.035em;color:#fff">Still no reply?<br>Your question<br>is on line&nbsp;9.</h1>
    {email(WEAK, 430, ask=(ASK_W,), dim=dim, fg="#fff", sub="#56607A", num="#56607A", size=29, lh=54)}
    {sign(mark, True, "Made-up email")}''', NIGHT)


def p2(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:72px;font:600 30px Fam;color:{WINE}">The usual chaser</p>
    {email(WEAK, 130, ask=(ASK_W,), size=30, lh=52)}
    <div class="a chk" style="left:80px;top:900px;width:920px;border-top:2px solid {INK};padding-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:40px;font:400 32px/1.4 Fam;color:#3F434C">
      <div><b style="font-weight:600;color:{INK}">Eight lines of warm-up</b> before the ask. On a phone, that’s a whole screen.</div>
      <div><b style="font-weight:600;color:{INK}">“No rush at all.”</b> Sam believes you, and it waits another week.</div></div>
    {sign(mark, False, "Made-up email. My reading.")}''', PAP)


def p3(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:72px;font:600 30px Fam;color:{BLUE}">A chaser that gets answered</p>
    <div class="a chk" style="left:80px;top:130px;width:920px;font:500 30px/1.3 Mono;color:{INK};border-bottom:2px solid {INK};padding-bottom:18px">Subject: <span style="background:{HL};padding:2px 8px">Option B? Yes or no by Friday</span></div>
    {email(STRONG, 240, ask=(0,), size=30, lh=56)}
    <div class="a chk" style="left:80px;top:900px;width:920px;border-top:2px solid {INK};padding-top:26px;display:grid;grid-template-columns:1fr 1fr;gap:40px;font:400 32px/1.4 Fam;color:#3F434C">
      <div><b style="font-weight:600;color:{INK}">The question first,</b> worded so one word answers it.</div>
      <div><b style="font-weight:600;color:{INK}">A default and a time.</b> Silence becomes a decision, and Sam knows which.</div></div>
    {sign(mark, False, "Made-up email. The script is my own.")}''', WHITE)


def p4(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;font:600 30px Fam;color:{ICE}">How I see it</p>
    <h2 class="a chk" style="left:76px;top:136px;width:940px;font:800 112px/.94 Bri;letter-spacing:-.035em;color:#fff">If they can answer it in a lift, from a phone, they will.</h2>
    <p class="a chk" style="left:80px;top:690px;width:900px;font:400 34px/1.45 Fam;color:{ICE}">Warm-up is polite. A buried question just costs them more time.</p>
    <p class="a chk" style="left:80px;top:1040px;width:920px;font:600 44px/1.25 Fam;color:#fff">Which reply are you still waiting for?</p>
    {sign(mark, True)}''', NIGHT)


if __name__ == "__main__":
    render("chase_email", [p1, p2, p3, p4], F, marks=("personal",))
