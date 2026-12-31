"""AI at work (personal Mon 4 Jan 2027 12:00): Gary Klein's premortem, run with an AI tool. A labelled worked example.
Idea: the AI writes the list of reasons the project failed; the person does the crossing out. The drawing is the check.
Usage: python3 premortem.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

PAP, LINE, MUTE, RED = "#F7F5F1", "#D8D3CB", "#666158", "#B0263E"
F = (face("newsreader", "News", [500, 600], ("normal", "italic")) + face("spline-sans-mono", "Mono", [400, 500])
     + face("caveat", "Hand", [500, 700]) + face("familjen-grotesk", "Fam", [400, 500, 600]))

# made-up AI answer: (reason, verdict) verdict: x = generic, crossed out; o = specific, circled; ? = check it
REASONS = [
    ("Poor communication between teams", "x"),
    ("Two forms still need a signature the new system can't take", "o"),
    ("Lack of stakeholder buy-in", "x"),
    ("Scope creep", "x"),
    ("The forms team is also covering the May elections", "o"),
    ("Residents without internet were not offered another route", "o"),
    ("Insufficient budget", "x"),
    ("The supplier's 2025 contract ends in March", "?"),
    ("Testing started too late", "x"),
    ("Nobody owned the old paper forms after go-live", "o"),
]


def sign(mark, dark=False, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam;white-space:nowrap">Oludayo Oluwatosin</span>' if mark == "personal" else logo(46, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Fam;text-align:right;color:{"#E9C9D1" if dark else MUTE}">{right}</span></div>')


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def p1(mark):
    # Jan to June: you are here (4 Jan); the plan ends in failure (30 Jun). Read from the right.
    x0, x1, y = 80, 1000, 1060
    o = [f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#fff" stroke-width="3"/>']
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun"]
    for i, m in enumerate(months):
        x = x0 + i * (x1 - x0) / 6
        o.append(f'<line x1="{x:.1f}" y1="{y}" x2="{x:.1f}" y2="{y-26}" stroke="#fff" stroke-width="2.5"/>'
                 f'<text x="{x+8:.1f}" y="{y+40}" fill="#E9C9D1" font-family="Fam" font-size="25">{m}</text>')
    xa = x0 + 3 / 181 * (x1 - x0)
    o.append(f'<circle cx="{xa:.1f}" cy="{y}" r="11" fill="#fff"/><text x="{xa:.1f}" y="{y-48}" fill="#fff" font-family="Fam" font-weight="600" font-size="27">You, today</text>')
    o.append(f'<path d="M{x1-16} {y-16} l32 32 M{x1+16} {y-16} l-32 32" stroke="#fff" stroke-width="5"/>'
             f'<text x="{x1}" y="{y-48}" text-anchor="end" fill="#fff" font-family="Fam" font-weight="600" font-size="27">30 June</text>')
    # the arrow of hindsight: from the failure back to today
    o.append(f'<path d="M{x1-20} {y-96} C {x1-120} {y-470} {xa+160:.1f} {y-470} {xa+22:.1f} {y-100}" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="8 9"/>'
             f'<path d="M{xa+22:.1f} {y-100} l-6 -34 M{xa+22:.1f} {y-100} l26 -22" stroke="#fff" stroke-width="3" fill="none"/>'
             f'<text x="{(x0+x1)/2:.1f}" y="{y-392}" text-anchor="middle" fill="#F4E3E8" font-family="News" font-style="italic" font-size="38">looking back from the end</text>')
    return page("", f'''
    <h1 class="a chk" style="left:76px;top:70px;width:950px;font:500 126px/.98 News;letter-spacing:-.025em;color:#fff">It’s 30 June. <i>Your project has&nbsp;failed.</i></h1>
    <p class="a chk" style="left:80px;top:430px;width:900px;font:400 36px/1.42 Fam;color:#F4E3E8">Ask an AI tool to explain why,<br>while there is still time to listen.</p>
    {svg("".join(o))}
    {sign(mark, True, "Gary Klein’s premortem.<br>A made-up project, a worked example to try.")}''', WINE)


def p2(mark):
    prompt = ("Our project: move 40 council forms online by 30 June.<br><br>"
              "Imagine it is 1 July and the project has failed. Write the 10 most likely reasons, "
              "specific to this project, most likely first.")
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:920px;font:500 78px/1.04 News;letter-spacing:-.02em;color:{INK}">Start from the failure, not the plan.</h2>
    <div class="a chk" style="left:80px;top:290px;width:920px;font:400 32px/1.45 Fam;color:#3E3A35">
      <p>Gary Klein’s premortem: the team is told the project <i>has</i> failed, and each person writes down why, alone, before anyone speaks.</p>
      <p style="margin-top:22px">He cites 1989 research by Mitchell, Russo and Pennington: imagining an event has already happened raised people’s ability to name the right reasons for it by 30%.</p></div>
    <div class="a chk" style="left:80px;right:80px;top:760px;border-top:3px solid {INK};padding-top:26px">
      <p style="font:500 26px Fam;color:{RED}">Try this prompt</p>
      <p style="font:400 33px/1.5 Mono;color:{INK};margin-top:16px">{prompt}</p></div>
    {sign(mark, False, "Klein, Performing a Project Premortem, HBR, Sept 2007.<br>The project is made up.")}''', PAP)


def p3(mark):
    rows = ""
    for i, (t, v) in enumerate(REASONS):
        style = f"text-decoration:line-through;text-decoration-color:{RED};text-decoration-thickness:3px;color:#8C877E" if v == "x" else f"color:{INK}"
        mark_ = ""
        if v == "o":
            mark_ = f'<span style="position:absolute;left:-58px;top:-4px;font:700 44px Hand;color:{RED}">&#10003;</span>'
        if v == "?":
            mark_ = f'<span style="position:absolute;left:-52px;top:-6px;font:700 46px Hand;color:{RED}">?</span>'
        rows += (f'<div style="position:relative;border-bottom:1.5px solid {LINE};padding:15px 0 13px;font:400 29px/1.3 Mono;{style}">'
                 f'{mark_}<span style="color:#A29C92;margin-right:14px">{i+1:>2}</span>{t}</div>')
    return page("", f'''
    <p class="a chk" style="left:80px;top:72px;font:500 26px Fam;color:{MUTE}">What came back (made-up, but typical)</p>
    <div class="a" style="left:136px;right:80px;top:128px">{rows}</div>
    <p class="a chk" style="left:96px;top:1000px;width:420px;transform:rotate(-2deg);font:500 44px/1.05 Hand;color:{RED}">crossed out: true of every project ever</p>
    <p class="a chk" style="left:560px;top:1000px;width:440px;transform:rotate(-1.5deg);font:500 44px/1.05 Hand;color:{RED}">8: sounds specific. Is it true? Check the contract.</p>
    {sign(mark, False, "Made-up answer")}''', WHITE)


def p4(mark):
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:940px;font:500 88px/1.02 News;letter-spacing:-.025em;color:{INK}">The AI writes the list.<br><span style="color:{RED}">You do the crossing out.</span></h2>
    <div class="a chk" style="left:80px;top:380px;width:920px;display:grid;grid-template-columns:1fr 1fr;gap:44px;font:400 31px/1.42 Fam;color:#3E3A35">
      <div><b style="font-weight:600;color:{INK}">Cross out</b> anything that is true of every project. It knows what usually sinks projects, not what will sink yours.</div>
      <div><b style="font-weight:600;color:{INK}">Check</b> anything that sounds specific. A confident detail can be made up.</div></div>
    <div class="a chk" style="left:80px;top:690px;width:920px;border-top:3px solid {INK};padding-top:28px">
      <p style="font:500 26px Fam;color:{RED}">How I see it</p>
      <p style="font:italic 500 50px/1.16 News;color:{INK};margin-top:12px">Then take the four you ticked to the team, and ask what they’d add that nobody wanted to say first.</p></div>
    <p class="a chk" style="left:80px;top:1080px;width:920px;font:600 38px/1.3 Fam;color:{INK}">Which plan of yours would you run this on?</p>
    {sign(mark)}''', PAP)


if __name__ == "__main__":
    render("premortem", [p1, p2, p3, p4], F, marks=("personal",))
