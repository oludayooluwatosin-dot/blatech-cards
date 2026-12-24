"""Interview (24 Dec 2026, personal Mon 28 Dec 14:00): "Where do you see yourself in five years?" drawn on a ruler of
the 60 real months from January 2027. The weak answer jumps to the far end; the strong one fills the near stretch.
Usage: python3 five_years.py"""
import sys, pathlib
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
from _run import render

NIGHT, ICE, PAP, MUTE = "#0E1526", "#BFD3FF", "#F4F5F8", "#6A7286"
F = face("bricolage-grotesque", "Bri", [500, 800]) + face("newsreader", "News", [400], ("normal", "italic")) + face("familjen-grotesk", "Fam", [400, 500, 600])
X0, X1 = 80, 1000
def mx(m): return X0 + (X1 - X0) * m / 60     # m = months from 1 Jan 2027


def ruler(y, fg, sub, hi=None, end_mark=False, k=1.0, pin=80):
    o = [f'<line x1="{X0}" y1="{y}" x2="{X1}" y2="{y}" stroke="{fg}" stroke-width="3"/>']
    for m in range(61):
        h = k*(46 if m % 12 == 0 else (24 if m % 6 == 0 else 13))
        c = fg if not hi or hi[0] <= m <= hi[1] else sub
        o.append(f'<line x1="{mx(m):.1f}" y1="{y}" x2="{mx(m):.1f}" y2="{y-h}" stroke="{c}" stroke-width="{(3 if m % 12 == 0 else 2.2)*(1+.25*(k-1))}"/>')
        if m % 12 == 0 and m < 60:
            o.append(f'<text x="{mx(m)+8:.1f}" y="{y+40}" fill="{sub}" font-family="Fam" font-weight="500" font-size="26">{2027 + m // 12}</text>')
    if end_mark:
        o.append(f'<circle cx="{X1}" cy="{y-pin}" r="{12*(1+.4*(k-1))}" fill="{fg}"/><line x1="{X1}" y1="{y}" x2="{X1}" y2="{y-pin}" stroke="{fg}" stroke-width="{3*(1+.25*(k-1))}"/>')
    return "".join(o)


def svg(inner): return f'<svg class="a" style="left:0;top:0" width="1080" height="1350">{inner}</svg>'


def sign(mark, dark, right=""):
    c = "#fff" if dark else INK
    who = f'<span style="font:600 27px Fam">Oludayo Oluwatosin</span>' if mark == "personal" else logo(48, dark)
    return (f'<div class="a" style="left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:flex-end;color:{c}">'
            f'{who}<span style="font:400 23px/1.35 Fam;text-align:right;color:{ICE if dark else MUTE}">{right}</span></div>')


def p1(mark):
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Fam;color:{ICE}">The interview question</p>
    <h1 class="a chk" style="left:76px;top:150px;width:930px;font:800 124px/.96 Bri;letter-spacing:-.035em;color:#fff">Where do you see yourself in five years?</h1>
    {svg(ruler(1060, "#fff", ICE, end_mark=True, k=4.4, pin=420))}
    <p class="a chk" style="left:80px;top:1138px;width:620px;font:400 30px/1.35 Fam;color:{ICE}">Sixty months, from the job you’re interviewing for to the one in the question.</p>
    {sign(mark, True)}''', NIGHT)


def p2(mark):
    br = f'<path d="M{mx(0)} 700 v-18 H{mx(24)} v18" fill="none" stroke="{WINE}" stroke-width="3"/>'
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Fam;color:{WINE}">The answer that skips the middle</p>
    <p class="a chk" style="left:80px;right:80px;top:150px;font:italic 400 76px/1.1 News;color:{INK}">“Honestly? Doing your job.”</p>
    <p class="a chk" style="left:80px;right:80px;top:250px;font:italic 400 76px/1.1 News;color:#9AA0AE">“Running my own company.”</p>
    {svg(ruler(880, INK, MUTE, hi=(58, 60), end_mark=True, k=2.2, pin=220) + br)}
    <p class="a chk" style="left:80px;top:530px;width:540px;font:500 31px/1.35 Fam;color:{WINE}">The next two years. The part they are hiring for, and the part both answers leave out.</p>
    <p class="a chk" style="right:110px;top:600px;width:240px;text-align:right;font:500 31px/1.35 Fam;color:{INK}">Both answers<br>live here</p>
    <p class="a chk" style="left:80px;right:80px;top:1000px;font:400 42px/1.34 News;text-wrap:balance;color:{INK}">How I read the question: will you stay, will you grow, and does this job help you get where you want to go?</p>
    {sign(mark, False, "Opinion, not research")}''', PAP)


def p3(mark):
    near = f'<rect x="{mx(0)}" y="480" width="{mx(24)-mx(0):.1f}" height="16" fill="{BLUE}"/>'
    far = f'<line x1="{mx(30)}" y1="488" x2="{mx(60)}" y2="488" stroke="{BLUE}" stroke-width="3" stroke-dasharray="4 10"/>'
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Fam;color:{BLUE}">An answer with the middle filled in</p>
    {svg(ruler(620, INK, MUTE, hi=(0, 24), k=2) + near + far)}
    <p class="a chk" style="left:80px;top:180px;width:440px;font:600 34px/1.3 Fam;color:{INK}">Near: specific</p>
    <p class="a chk" style="left:80px;top:232px;width:420px;font:400 30px/1.38 Fam;color:#3F4556">What you’ll get very good at, in this job, in the next two years.</p>
    <p class="a chk" style="left:600px;top:180px;width:400px;font:600 34px/1.3 Fam;color:{INK}">Far: a direction</p>
    <p class="a chk" style="left:600px;top:232px;width:400px;font:400 30px/1.38 Fam;color:#3F4556">What you want to be known for. Not a job title.</p>
    <blockquote class="a chk" style="left:80px;right:80px;top:760px;font:italic 400 48px/1.3 News;text-wrap:pretty;color:{INK}">“In two years I want to be very good at the requirements work this role is built on, and leading some of it. Further out, I’d like to be the person people bring messy problems to. I’d rather that happened here.”</blockquote>
    {sign(mark, False, "Made-up answer for a business analyst role")}''', WHITE)


def p4(mark):
    blank = f'<span style="display:inline-block;width:250px;margin-right:4px;border-bottom:3px solid {ICE};transform:translateY(-8px)"></span>'
    return page("", f'''
    <p class="a chk" style="left:80px;top:84px;font:500 32px Fam;color:{ICE}">Yours, with the blanks left in</p>
    <p class="a chk" style="left:80px;right:80px;top:170px;font:500 62px/1.42 Bri;letter-spacing:-.02em;color:#fff">In the next two years I want to get very good at {blank}, which is most of this role. Further out, I’d like to be known for {blank}. I’d rather that happened here.</p>
    <p class="a chk" style="left:80px;right:80px;top:900px;font:italic 400 60px/1.2 News;color:#fff">What goes in your first blank?</p>
    {sign(mark, True)}''', NIGHT)


if __name__ == "__main__":
    render("five_years", [p1, p2, p3, p4], F)
