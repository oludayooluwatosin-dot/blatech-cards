"""AI at work, Blatech rebuild (Blatech Tue 5 Jan 2027 11:00) of the 16 Dec 2026 personal piece "UK AI Playbook read by a BA".
Idea: a BA reads the government's ten principles with a highlighter; four light up, each becomes a question, and the
questions are tried on one made-up job: sorting housing repair requests into trays.
Usage: python3 ai_playbook.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

PALEB, PALEW, MUTE, FADE, PAPB = "#DCE5F8", "#F4DCE4", "#5E6576", "#A5ABB8", "#F4F6FA"
F = face("young-serif", "Yng", [400]) + face("schibsted-grotesk", "Sch", [400, 500, 600, 700])
# Section headings on gov.uk, opened 31 Dec 2026
P = ["You know what AI is and what its limitations are",
     "You use AI lawfully, ethically and responsibly",
     "You know how to use AI securely",
     "You have meaningful human control at the right stages",
     "You understand how to manage the full AI life cycle",
     "You use the right tool for the job",
     "You are open and collaborative",
     "You work with commercial colleagues from the start",
     "You have the skills and expertise needed to implement and use AI solutions",
     "You use these principles alongside your organisation’s policies and have the right assurance in place"]
BA = {1: "What happens when it is confidently wrong?", 4: "Where exactly does a person check, and can they stop it?",
      6: "Would a simpler fix, like a better form, do?", 8: "Who is talking to procurement this week?"}


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Sch;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;gap:30px;color:{c}">'
            f'{who}<span style="font:400 22px/1.35 Sch;text-align:right;color:{PALEB if dark else MUTE}">{right}</span></div>')


def p1(mark):
    rows = ""
    for i, t in enumerate(P, 1):
        on = i in BA
        txt = (f'<span style="background:linear-gradient(transparent 12%,{PALEB} 12%,{PALEB} 92%,transparent 92%);box-decoration-break:clone;-webkit-box-decoration-break:clone;padding:0 6px;margin-left:-6px">{t}</span>'
               if on else t)
        rows += (f'<div style="display:grid;grid-template-columns:62px 1fr;gap:10px;padding:14px 0;border-top:1.5px solid #E1E4EB;'
                 f'font:{"600" if on else "400"} 27px/1.32 Sch;color:{INK if on else FADE}">'
                 f'<span style="font:400 30px/1.2 Yng;color:{BLUE if on else FADE}">{i}</span><span>{txt}</span></div>')
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:70px;width:940px;font:400 96px/1.0 Yng;letter-spacing:-.02em;color:{INK}">Ten principles.<br><span style="color:{BLUE}">Four are a BA’s job.</span></h1>
    <p class="a chk" style="left:80px;top:290px;width:920px;font:400 30px/1.4 Sch;color:{MUTE}">The UK government’s AI Playbook, read by a business analyst.</p>
    <div class="a" style="left:80px;right:80px;top:380px">{rows}</div>
    {sign(mark, False, "AI Playbook for the UK Government, GDS, 10 Feb 2025.<br>Highlights are my reading.")}''', WHITE)


def p2(mark):
    b = ""
    for n, q in BA.items():
        b += (f'<div style="border-top:2px solid {INK};padding:30px 0 44px;display:grid;grid-template-columns:120px 1fr;gap:24px">'
              f'<div style="font:400 110px/.9 Yng;color:{BLUE}">{n}</div>'
              f'<div><div style="font:400 26px/1.35 Sch;color:{MUTE}">{P[n-1]}</div>'
              f'<div style="font:400 50px/1.12 Yng;color:{INK};margin-top:14px">{q}</div></div></div>')
    return page("", f'''
    <p class="a chk" style="left:80px;top:76px;font:600 30px Sch;color:{BLUE}">Each one, turned into the question a BA would ask</p>
    <div class="a" style="left:80px;right:80px;top:150px">{b}</div>
    {sign(mark, False, "Principle wording: gov.uk. The questions are mine.")}''', PAPB)


def tray(x, y, w, name, slips, hi=None):
    o = [f'<path d="M{x} {y} v210 h{w} v-210" fill="none" stroke="{INK}" stroke-width="3"/>',
         f'<text x="{x}" y="{y+254}" fill="{INK}" font-family="Sch" font-weight="600" font-size="30">{name}</text>']
    for i, s in enumerate(slips):
        sy = y + 178 - i * 46
        rot = (-1.5, 1.2, -.6, 1.8)[i % 4]
        stroke = WINE if s == hi else INK
        o.append(f'<g transform="rotate({rot} {x+w/2} {sy})"><rect x="{x+12}" y="{sy-19}" width="{w-24}" height="38" fill="#fff" stroke="{stroke}" stroke-width="{3 if s == hi else 1.8}"/>'
                 f'<text x="{x+24}" y="{sy+8}" fill="{stroke}" font-family="Sch" font-size="23">{s}</text></g>')
    return "".join(o)


def p3(mark):
    trays = (tray(80, 290, 280, "Urgent", ["No heating", "Gas smell", "Front door broken"])
             + tray(400, 290, 280, "Routine", ["Dripping tap", "Loose handrail", "Extractor fan"])
             + tray(720, 290, 280, "Cosmetic", ["Scuffed paint", "Mould, bedroom", "Cracked tile", "Faded lino"], hi="Mould, bedroom"))
    note = f'<text x="1000" y="262" text-anchor="end" fill="{WINE}" font-family="Sch" font-weight="600" font-size="26">mould in the wrong tray: damp is a health risk</text>'
    rows = [("1 Wrong?", "A mould report tagged “cosmetic” waits weeks."), ("4 Control", "A person checks everything tagged urgent or health-related, and can move it."),
            ("6 Tool", "Half the errors came from one free-text box. Fix the form first."), ("8 Buying", "Procurement joins at discovery, not at contract.")]
    r = "".join(f'<div style="display:grid;grid-template-columns:200px 1fr;gap:24px;border-top:1.5px solid #D5D9E2;padding:22px 0"><b style="font:600 30px/1.35 Sch;color:{BLUE}">{a}</b><span style="font:400 30px/1.35 Sch;color:{INK}">{b}</span></div>' for a, b in rows)
    return page("", f'''
    <h2 class="a chk" style="left:76px;top:70px;width:940px;font:400 64px/1.04 Yng;letter-spacing:-.015em;color:{INK}">A council wants AI to sort repair requests.</h2>
    <svg class="a" style="left:0;top:0" width="1080" height="1350">{trays}{note}</svg>
    <div class="a chk" style="left:80px;right:80px;top:640px">{r}</div>
    {sign(mark, False, "The council, requests and errors are made up.")}''', WHITE)


def p4(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;font:600 30px Sch;color:{PALEB}">How I see it</p>
    <h2 class="a chk" style="left:76px;top:136px;width:940px;font:400 94px/1.04 Yng;letter-spacing:-.025em;color:#fff">The Playbook isn’t only for engineers. Most of it is requirements, process and change.</h2>
    <p class="a chk" style="left:80px;top:1020px;width:920px;font:600 42px/1.3 Sch;color:#fff">Which of the ten do you see skipped most?</p>
    {sign(mark, True)}''', BLUE)


if __name__ == "__main__":
    render("ai_playbook", [p1, p2, p3, p4], F, marks=("blatech",))
