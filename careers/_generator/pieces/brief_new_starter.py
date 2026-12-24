"""AI at work (24 Dec 2026 rebuild of the 21 Dec piece): "Summarise this report." set as a proof with a new starter's
queries in the margin, then the same three words inside a proper brief. Blatech version is for Tue 29 Dec 11:00.
Usage: python3 brief_new_starter.py"""
import sys, pathlib, re
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

TINT, PALEB, PAPER2 = "#C9D8FA", "#E6EDFB", "#F5F5F7"
F = face("newsreader", "News", [400, 500], ("normal", "italic")) + face("familjen-grotesk", "Fam", [400, 500, 600])

BRIEF = [
    ("Who and why", "I’m briefing the steering group on Thursday. They will decide whether to extend the pilot to two more wards."),
    ("The task", "<b>Summarise this report</b> for them in under 200 words: the result, the cost and the biggest risk."),
    ("The shape", "Plain English. Short paragraphs, no tables."),
    ("What to flag", "If a figure is missing or you’re unsure, say so. Don’t fill the gap."),
]
WORDS = len(re.sub("<[^>]+>", "", " ".join(t for _, t in BRIEF)).split())


def sign(mark, dark, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam">Oludayo Oluwatosin</span>' if mark == "personal" else logo(48, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span class="chk" style="font:400 23px/1.35 Fam;text-align:right;color:{TINT if dark else "#5C6170"}">{right}</span></div>')


def p1(mark):
    def row(word, note, top):
        return (f'<div class="a" style="left:76px;right:80px;top:{top}px;display:flex;align-items:center;gap:34px">'
                f'<span class="chk" style="font:500 160px/1 News;letter-spacing:-.035em;color:#fff;white-space:nowrap">{word}</span>'
                f'<span class="chk" style="border-left:3px solid {TINT};padding:4px 0 6px 20px;font:italic 400 33px/1.25 News;color:{TINT};max-width:300px;white-space:nowrap">{note}</span></div>')
    return page("", f'''
    <p class="a chk" style="left:80px;top:78px;width:880px;font:500 38px/1.3 Fam;color:#fff">Three words you might send an AI tool, and what a new starter would ask before doing them.</p>
    {row("Summarise", "How short?", 300)}
    {row("this", "The draft, or the<br>version you sent<br>on Friday?", 520)}
    {row("report.", "For whom, and<br>to decide what?", 740)}
    <p class="a chk" style="left:80px;top:1010px;width:900px;font:400 33px/1.4 Fam;color:{TINT}">Anthropic’s advice is to brief its model the way you would brief that new starter.</p>
    {sign(mark, True)}''', BLUE)


def p2(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 34px/1.3 Fam;color:{BLUE}">How Anthropic tells people to think of its model, Claude:</p>
    <blockquote class="a chk" style="left:76px;right:90px;top:170px;font:italic 400 108px/1.04 News;letter-spacing:-.02em;color:{INK}">“a brilliant but new employee who lacks context on your norms and workflows”</blockquote>
    <div class="a" style="left:80px;right:80px;top:800px;border-top:2px solid {INK}"></div>
    <p class="a chk" style="left:80px;right:80px;top:836px;font:400 52px/1.26 News;color:{INK}">Their test: show your prompt to a colleague who knows little about the task. If they would be confused, <span style="color:{WINE}">so&nbsp;will&nbsp;the&nbsp;model.</span></p>
    {sign(mark, False, "Anthropic, Prompting best practices,<br>Claude Platform Docs. Opened 24 Dec 2026")}''', PAPER2)


def p3(mark):
    rows = "".join(
        f'<div style="display:grid;grid-template-columns:232px 1fr;gap:30px;border-top:2px solid #CBD3E6;padding:22px 0 26px">'
        f'<div style="font:italic 400 34px/1.2 News;color:{WINE};padding-top:2px">{k}</div>'
        f'<div style="font:400 34px/1.38 Fam;color:{INK}">{t}</div></div>' for k, t in BRIEF)
    rows = rows.replace("<b>", f'<b style="font-weight:600;color:{BLUE};background:linear-gradient(transparent 62%,{PALEB} 62%)">')
    return page("", f'''
    <h2 class="a chk" style="left:78px;top:72px;width:900px;font:500 76px/1.04 News;letter-spacing:-.025em;color:{INK}">The same three words, with a brief round them</h2>
    <div class="a" style="left:80px;right:80px;top:300px">{rows}</div>
    <div class="a chk" style="left:80px;top:1010px;display:flex;align-items:baseline;gap:26px;color:{BLUE}">
      <span style="font:500 150px/1 News;letter-spacing:-.04em">{WORDS}</span>
      <span style="font:400 36px/1.3 Fam;color:{INK}">words. The original<br>three are still in there.</span></div>
    {sign(mark, False, "Made-up example. The four parts are my<br>own layout, built on Anthropic’s guidance")}''', WHITE)


def p4(mark):
    qs = ["Who is it for?", "What exactly?", "What shape?", "What should it flag?"]
    ql = "".join(f'<div style="display:flex;align-items:baseline;gap:30px;border-top:2px solid rgba(255,255,255,.35);padding:20px 0 24px">'
                 f'<span style="font:500 30px Fam;color:{TINT};width:36px">{i}</span><span style="font:500 94px/1.02 News;letter-spacing:-.025em">{q}</span></div>'
                 for i, q in enumerate(qs, 1))
    return page("", f'''
    <p class="a chk" style="left:80px;top:80px;width:880px;font:500 38px/1.3 Fam;color:#fff">Before you send it, answer the new starter.</p>
    <div class="a" style="left:80px;right:80px;top:200px;color:#fff">{ql}</div>
    <p class="a chk" style="left:80px;right:80px;top:860px;font:400 36px/1.42 Fam;color:{TINT}">My reading: a good brief gets you a better first draft. Checking that draft is still your job.</p>
    <p class="a chk" style="left:80px;right:80px;top:1000px;font:italic 400 52px/1.22 News;color:#fff">Which three-word prompt do you<br>send most often?</p>
    {sign(mark, True)}''', BLUE)


if __name__ == "__main__":
    print("brief words:", WORDS)
    render("brief_new_starter", [p1, p2, p3, p4], F)
