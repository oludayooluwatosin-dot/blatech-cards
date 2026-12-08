"""Careers in the AI era: posts for 4-13 Dec 2026 (weekly run of 3 Dec 2026).
Renders personal and blatech versions of each post to careers/_generator/out/<slug>/<mark>/.
Usage: python3 week_2026_12_04.py [slug ...]
"""
import sys, pathlib, asyncio
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build
from build import CSS
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
SERIES = "Careers in the AI era"

# palette: bg, text, muted, accent (solid), number fill (gradient or solid), card bg, card border, mono bg, mono fg
P = {
 "midnight": dict(bg="#0B0D14", tx="#F5F5F7", mu="#9AA0AE", ac="#7FA8FF", num="linear-gradient(100deg,#7FA8FF,#B9CCFF 45%,#E7A3BC)", card="rgba(255,255,255,.06)", line="rgba(255,255,255,.12)", mb="#F5F5F7", mf="#0B0D14"),
 "paper":    dict(bg="#F5F5F7", tx="#1D1D1F", mu="#6E6E73", ac="#1B4FBF", num="#1B4FBF", card="#FFFFFF", line="rgba(0,0,0,.08)", mb="#1D1D1F", mf="#F5F5F7"),
 "ivory":    dict(bg="#F3EFE7", tx="#14213D", mu="#6B6A66", ac="#8E1F42", num="#8E1F42", card="#FBF9F4", line="rgba(20,33,61,.10)", mb="#14213D", mf="#F3EFE7"),
 "wine":     dict(bg="#2B0D19", tx="#F7EFEA", mu="#C9AEB6", ac="#F3C1CF", num="linear-gradient(100deg,#F3C1CF,#F7E3D3)", card="rgba(255,255,255,.06)", line="rgba(255,255,255,.12)", mb="#F7EFEA", mf="#2B0D19"),
 "blue":     dict(bg="#1B4FBF", tx="#FFFFFF", mu="#C9D8FA", ac="#BFD3FF", num="#FFFFFF", card="rgba(255,255,255,.10)", line="rgba(255,255,255,.18)", mb="#FFFFFF", mf="#1B4FBF"),
 "mist":     dict(bg="#EAF0FB", tx="#0E1A33", mu="#5B6780", ac="#1B4FBF", num="#1B4FBF", card="#FFFFFF", line="rgba(14,26,51,.08)", mb="#0E1A33", mf="#EAF0FB"),
 "gold":     dict(bg="#141416", tx="#F2EFE8", mu="#A3A09A", ac="#E9C77B", num="linear-gradient(100deg,#E9C77B,#F6E2B3)", card="rgba(255,255,255,.05)", line="rgba(255,255,255,.12)", mb="#F2EFE8", mf="#141416"),
}

EXTRA = """
.n{-webkit-background-clip:text;background-clip:text;color:transparent}
.chip{display:inline-block;padding:8px 18px;border-radius:999px;font-size:20px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.tbl{width:100%;border-collapse:collapse}
.tbl td,.tbl th{padding:16px 12px;font-size:25px;line-height:1.28;vertical-align:top;text-align:left}
.tbl th{font-size:21px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.tick{width:34px;height:34px;border-radius:10px;flex:none;margin-top:4px}
"""

def num_style(p):
    return f"background-image:{p['num']}" if p["num"].startswith("linear") else f"color:{p['num']}"

def N(p, txt, size, extra=""):
    cls = ' class="n"' if p["num"].startswith("linear") else ""
    return f'<span{cls} style="{num_style(p)};font-size:{size}px;font-weight:700;letter-spacing:-0.05em;line-height:.95;{extra}">{txt}</span>'

def kick(p, left, right):
    return f'<div class="pad kick" style="color:{p["mu"]}"><span>{left}</span><span>{right}</span></div>'

def foot(p, mark, swipe):
    if mark == "personal":
        left = f'<div class="mono" style="color:{p["tx"]}"><b style="background:{p["mb"]};color:{p["mf"]}">O.O.</b>Oludayo Oluwatosin</div>'
    else:
        left = f'<div class="logo"><span><img src="data:image/png;base64,{build.logo_b64}"></span></div>'
    right = f'<div class="swipe" style="color:{p["mu"]}">Swipe &rarr;</div>' if swipe else ""
    return f'<div class="pad foot">{left}{right}</div>'

def src(p, text, bottom=150):
    return f'<div class="pad src" style="bottom:{bottom}px;color:{p["mu"]}">{text}</div>'

def section(p, inner, mark, swipe=False):
    return f'<section class="s" style="background:{p["bg"]};color:{p["tx"]}">{inner}{foot(p, mark, swipe)}</section>'

def hl(p, t):
    return f'<span style="color:{p["ac"]}">{t}</span>'

# ---------------------------------------------------------------- Fri 4 Dec: AI this week, 6-slide carousel (Graphite & Gold)
def ai_this_week(mark):
    p = P["gold"]; T = 6
    def k(i): return kick(p, "AI this week", f"{i:02d} / {T:02d}")
    def item(i, tag, head, num, numt, more, job, source):
        return f'''{k(i)}
      <div class="pad" style="top:190px">
        <span class="chip" style="background:{p['card']};color:{p['ac']}">{tag}</span>
        <h2 style="font-size:64px;margin-top:26px">{head}</h2>
        <div style="margin-top:56px">{N(p, num, 150)}</div>
        <p style="font-size:34px;font-weight:600;line-height:1.3;margin-top:18px">{numt}</p>
        <p style="font-size:28px;font-weight:500;line-height:1.38;margin-top:26px;color:{p['mu']}">{more}</p>
        <div style="margin-top:44px;border-top:1px solid {p['line']};padding-top:30px;font-size:30px;font-weight:600;line-height:1.38"><span style="color:{p['ac']}">For your job:</span> {job}</div>
      </div>
      {src(p, source, 160)}'''
    S = []
    S.append(f'''{k(1)}
      <div class="pad" style="top:250px">
        {N(p, "4", 330)}
        <h1 style="font-size:86px;margin-top:30px">AI updates that<br>matter for your job.</h1>
        <p style="font-size:36px;font-weight:500;margin-top:44px;line-height:1.35;color:{p['mu']}">The week to 3 December 2026,<br>each checked against the original source.</p>
      </div>''')
    S.append(item(2, "3 Dec &middot; World Economic Forum", "A new jobs forecast:<br>more churn, not fewer jobs.",
        "89m", "net new jobs expected by 2032: 217m created, 128m displaced.",
        "Employers also expect 40% of workers' core skills to change by 2032. These are forecasts from 1,500+ employers, not outcomes.",
        "administrative assistants are among the biggest falls. Grow your skill in redesigning work, not just recording it.",
        "Source: World Economic Forum, Future of Jobs Report 2027 (3 Dec 2026), survey of 1,500+ employers."))
    S.append(item(3, "1 Dec &middot; OECD", "Little sign of AI-driven<br>job losses, yet.",
        "11%", "of AI-adopting employers cut headcount in the past year. 39% increased it.",
        "But of employers making AI-related cuts, 47% say early-career staff were more affected.",
        "protect the junior routes into your team: real tasks, shadowing and feedback.",
        "Source: OECD, The employment impact of AI: evidence from the 2026 OECD AI Surveys of Employers and Workers, 14 countries (1 Dec 2026)."))
    S.append(item(4, "30 Nov &middot; UK Prime Minister", "&ldquo;Humans must always<br>retain control over AI.&rdquo;",
        "&pound;500m", "in the Budget for testing frontier AI, AI cyber defences and protecting schools, hospitals and councils.",
        "Plus a new AI Cabinet Committee, and a call for guardrails so &ldquo;we can tell when it is going wrong and step in&rdquo;.",
        "design clear points where a person reviews, and can step in, on any AI-enabled process.",
        "Source: Prime Minister's Office, 10 Downing Street, gov.uk (30 Nov 2026). The &pound;500m adds to &pound;200m from the last Spending Review."))
    S.append(item(5, "30 Nov &middot; Nigeria, Ministry of Finance", "Foreign AI firms come<br>into Nigeria's tax net.",
        "4%", "minimum tax on Nigerian revenue not already withheld, from 1 Jan 2027.",
        "It covers non-resident firms earning &#8358;100m+ a year from Nigerian users, including AI, software and cloud providers.",
        "if you buy foreign AI tools in Nigeria, ask finance how 2027 contracts and prices may change.",
        "Source: Federal Ministry of Finance, Nigeria, Income Tax (Significant Economic Presence) Order 2026 announcement (30 Nov 2026)."))
    S.append(f'''{k(6)}
      <div class="pad" style="top:250px">
        <p style="font-size:30px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{p['ac']}">My take</p>
        <h1 style="font-size:80px;margin-top:30px">The jobs story is<br>slower than the headlines.</h1>
        <h1 class="n" style="font-size:80px;margin-top:24px;{num_style(p)}">The control story<br>is speeding up.</h1>
        <p style="font-size:32px;font-weight:500;margin-top:64px;line-height:1.4;color:{p['mu']}">Save this for your next team meeting.<br>Follow for AI updates that matter for your job.</p>
      </div>
      {src(p, "Sources: WEF, Future of Jobs Report 2027 (3 Dec 2026). OECD, The employment impact of AI (1 Dec 2026). Prime Minister's Office, gov.uk (30 Nov 2026). Federal Ministry of Finance, Nigeria (30 Nov 2026).", 160)}''')
    return [section(p, inner, mark, swipe=(i < len(S)-1)) for i, inner in enumerate(S)]

# ---------------------------------------------------------------- Sun 6 Dec: interview AI answer template (Blatech Blue)
def interview_ai_answer(mark):
    p = P["blue"]
    steps = [("1","The task","One real piece of work, and why it mattered."),
             ("2","How AI helped","What you asked it to do, and what you kept for yourself."),
             ("3","How you checked it","Where it was wrong and how you caught it. The part most people skip."),
             ("4","The result","Time saved, quality gained or a decision made. One number if you have it.")]
    boxes = "".join(f'''<div style="background:{p['card']};border-radius:26px;padding:24px 32px;display:flex;gap:28px;align-items:flex-start">
        <div style="font-size:54px;font-weight:700;line-height:1;width:44px;flex:none;color:{p['ac']}">{n}</div>
        <div><div style="font-size:34px;font-weight:700;letter-spacing:-0.02em">{a}</div>
        <div style="font-size:25px;font-weight:500;line-height:1.35;margin-top:6px;color:{p['mu']}">{b}</div></div></div>''' for n,a,b in steps)
    inner = f'''{kick(p, SERIES, "Save this")}
      <div class="pad" style="top:160px">
        <h2 style="font-size:64px">&ldquo;How do you use AI?&rdquo;<br>{hl(p, "Answer it in 4 parts.")}</h2>
        <div style="margin-top:34px;display:flex;flex-direction:column;gap:14px">{boxes}</div>
        <div style="margin-top:20px;background:#FFFFFF;color:#0E1A33;border-radius:26px;padding:22px 32px;font-size:25px;font-weight:600;line-height:1.38"><span style="color:#1B4FBF">Your move:</span> When I prepare for my next interview, I will write one 4-part AI story and say it aloud twice.</div>
        <div style="margin-top:22px;font-size:27px;font-weight:600;line-height:1.35"><span style="color:{p['ac']}">My take:</span> interviewers test your judgement, not your tools.</div>
      </div>
      {src(p, "My template. If-then plans help people follow through: Gollwitzer and Sheeran (2006), meta-analysis.", 146)}'''
    return [section(p, inner, mark)]

# ---------------------------------------------------------------- Tue 8 Dec: what senior really means (Editorial Ivory)
def what_senior_means(mark):
    p = P["ivory"]
    rows = [("Junior","SFIA 2&ndash;3","Own tasks, managed within deadlines","Defined boundaries, standard methods","Team discussions"),
            ("Mid","SFIA 4","Team objectives","Complex work in varied contexts","Projects and team objectives"),
            ("Senior","SFIA 5","Significant outcomes, from analysis to evaluation","Interprets complex situations, gives authoritative advice","Critical decisions in their domain"),
            ("Principal","SFIA 6","Organisation-wide; shapes policy","Highly complex: technical, financial, quality","Strategy and business plans")]
    trs = "".join(f'''<tr style="border-top:1px solid {p['line']}">
        <td style="width:170px"><div style="font-size:28px;font-weight:700;letter-spacing:-0.02em;color:{p['ac'] if i==3 else p['tx']}">{a}</div><div style="font-size:19px;font-weight:600;color:{p['mu']};margin-top:4px;letter-spacing:.04em">{l}</div></td>
        <td>{s}</td><td>{x}</td><td style="font-weight:600">{y}</td></tr>''' for i,(a,l,s,x,y) in enumerate(rows))
    inner = f'''{kick(p, SERIES, "Framework &middot; my reading")}
      <div class="pad" style="top:160px">
        <h2 style="font-size:60px">What &ldquo;senior&rdquo; really means.<br>{hl(p, "Scope, ambiguity, influence.")}</h2>
        <div style="margin-top:30px;background:{p['card']};border-radius:28px;padding:6px 20px">
          <table class="tbl">
            <tr><th style="color:{p['mu']}">Level</th><th style="color:{p['mu']}">Scope</th><th style="color:{p['mu']}">Ambiguity</th><th style="color:{p['ac']}">Influence</th></tr>
            {trs}
          </table>
        </div>
        <p style="font-size:29px;font-weight:600;margin-top:26px;line-height:1.3">Each step up widens what you own, the mess you can handle {hl(p, "and the decisions you shape.")}</p>
        <p style="font-size:25px;font-weight:600;margin-top:12px;line-height:1.38"><span style="color:{p['ac']}">My take:</span> <span>to get promoted, start working one row down.</span></p>
      </div>
      {src(p, "Framework: my reading of SFIA 9, levels of responsibility 2&ndash;6 (sfia-online.org). Column labels, job titles and condensed wording are mine; cell phrases follow SFIA's level statements.", 146)}'''
    return [section(p, inner, mark)]

# ---------------------------------------------------------------- Thu 10 Dec: AI maturity model carousel (Midnight + Paper + Blue)
def ai_maturity_model(mark):
    M, W, B = P["midnight"], P["paper"], P["blue"]
    T = 8
    def k(p, i): return kick(p, SERIES, f"{i:02d} / {T:02d}")
    MCK = "Source: McKinsey, The state of AI in 2026 (survey of 1,719 participants in 97 countries, May&ndash;June 2026)."
    MIT = "Source: MIT CISR Enterprise AI Maturity Model, MIT press release (19 Dec 2024). Survey of 721 companies (2022)."
    S = []
    S.append((M, f'''{k(M,1)}
      <div class="pad" style="top:260px">
        {N(M, "5 levels", 230)}
        <h1 style="font-size:86px;margin-top:50px">of AI maturity.<br>Where is your team?</h1>
        <p style="font-size:36px;font-weight:500;margin-top:44px;line-height:1.35;color:{M['mu']}">A self-check for tech teams. My model,<br>adapted from MIT CISR and Microsoft.</p>
      </div>'''))
    stats = [("9 in 10","say AI is used regularly in at least one business function"),
             ("44%","say AI is scaling across their enterprise"),
             ("6%","are what McKinsey calls AI high performers")]
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:200px">
        <h2 style="font-size:72px">Almost everyone uses AI.<br>{hl(W, "Few get outsized value.")}</h2>
        <div style="margin-top:80px;display:flex;flex-direction:column;gap:46px">
          {"".join(f'<div style="display:flex;align-items:center;gap:36px"><div style="width:340px;flex:none">{N(W if i==2 else dict(W, num=W["tx"]), n, 110)}</div><div style="font-size:33px;font-weight:500;line-height:1.3">{t}</div></div>' for i,(n,t) in enumerate(stats))}
        </div>
      </div>
      {src(W, MCK, 160)}'''))
    levels = [("1","Curious","People try AI on their own. No shared rules."),
              ("2","Piloting","The team runs pilots. Results live in slide decks."),
              ("3","Embedded","AI sits inside agreed workflows, with owners and checks."),
              ("4","Redesigned","Work is rebuilt around AI. Agents take whole steps; people review."),
              ("5","Future-ready","Agents run processes. People set direction and govern.")]
    S.append((W, f'''{k(W,3)}
      <div class="pad" style="top:180px">
        <span class="chip" style="background:#E6EEFC;color:{W['ac']}">Framework &middot; my synthesis</span>
        <h2 style="font-size:66px;margin-top:22px">The 5 levels,<br>{hl(W, "on one ladder.")}</h2>
        <div style="margin-top:48px;display:flex;flex-direction:column;gap:14px">
          {"".join(f'<div style="background:#fff;border-radius:24px;padding:22px 30px;display:flex;gap:28px;align-items:center;margin-left:{(int(n)-1)*0}px"><div style="font-size:56px;font-weight:700;color:{W["ac"]};width:40px;line-height:1">{n}</div><div><div style="font-size:33px;font-weight:700;letter-spacing:-0.02em">{a}</div><div style="font-size:25px;font-weight:500;color:{W["mu"]};margin-top:4px;line-height:1.3">{b}</div></div></div>' for n,a,b in levels)}
        </div>
      </div>
      {src(W, "My model, adapted from the MIT CISR Enterprise AI Maturity Model (4 stages) and the Microsoft Work Trend Index 2025 (3 phases of human-agent work).", 160)}'''))
    def level_slide(p, i, tag, title, stat_n, stat_t, signs, move, source):
        return (p, f'''{k(p,i)}
      <div class="pad" style="top:180px">
        <span class="chip" style="background:{p['card']};color:{p['ac']}">{tag}</span>
        <h2 style="font-size:64px;margin-top:24px">{title}</h2>
        <div style="margin-top:44px;display:flex;align-items:center;gap:30px">{N(p, stat_n, 120)}<div style="font-size:28px;font-weight:500;line-height:1.3;color:{p['mu']}">{stat_t}</div></div>
        <div style="margin-top:40px;font-size:22px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{p['mu']}">Signs you're here (my checklist)</div>
        <div style="margin-top:12px">{"".join(f'<div style="font-size:30px;font-weight:600;line-height:1.3;padding:14px 0;border-top:1px solid {p["line"]}">{s}</div>' for s in signs)}</div>
        <div style="margin-top:24px;font-size:30px;font-weight:600;line-height:1.35"><span style="color:{p['ac']}">Next move:</span> {move}</div>
      </div>
      {src(p, source, 160)}''')
    S.append(level_slide(M, 4, "Levels 1&ndash;2", "In MIT's survey, most<br>companies sat here.", "62%",
        "of companies were in MIT CISR's first two stages. Most of them performed below their industry average. (Derived: 28% + 34%.)",
        ["Everyone has a favourite tool", "Pilots with no success measure", "No one owns the data question"],
        "pick one workflow, one owner and one measure.", MIT))
    S.append(level_slide(W, 5, "Level 3", "Level 3 is where<br>the value shows.", "31%",
        "were at MIT CISR's stage 3, &ldquo;Develop AI ways of working&rdquo;. The biggest financial gain came from moving from stage 2 to 3.",
        ["Written rules on when to use AI, and when not", "A person reviews every high-risk output", "Results measured against the old way"],
        "redraw the process, not just the tool list.", "Sources: MIT CISR press release (19 Dec 2024; 721 companies, 2022 survey). MIT Sloan on MIT CISR's 2025 update (7 Oct 2025)."))
    S.append(level_slide(M, 6, "Levels 4&ndash;5", "Level 4 changes the work,<br>not just the tools.", "7%",
        "of companies had reached MIT CISR's top stage, &ldquo;Become AI future ready&rdquo;.",
        ["Process maps redrawn, not annotated", "Agents handle whole steps, within clear limits", "Roles and skills plans updated"],
        "decide where people set direction and where they step in.", MIT))
    S.append((B, f'''{k(B,7)}
      <div class="pad" style="top:220px">
        <p style="font-size:32px;font-weight:600;color:{B['mu']}">Among McKinsey's AI high performers</p>
        <h1 style="font-size:150px;letter-spacing:-0.05em;margin-top:30px">3 in 4</h1>
        <p style="font-size:38px;font-weight:600;line-height:1.3;margin-top:24px">report fundamentally redesigning workflows because of AI.<br><span style="color:{B['mu']}">Among everyone else: just 1 in 4.</span></p>
        <div style="height:1px;background:{B['line']};margin:60px 0 44px"></div>
        <p style="font-size:34px;font-weight:600;line-height:1.38"><span style="color:{B['ac']}">My take:</span> the jump from level 2 to level 4 is requirements, process and change work. That is a BA's home ground.</p>
      </div>
      {src(B, MCK, 160)}'''))
    S.append((W, f'''{k(W,8)}
      <div class="pad" style="top:230px">
        <h1 style="font-size:92px">Tools don't mature.<br>{hl(W, "Teams do.")}</h1>
        <div style="margin-top:64px;background:#1D1D1F;color:#F5F5F7;border-radius:28px;padding:30px 36px;font-size:30px;font-weight:600;line-height:1.4"><span style="color:#7FA8FF">Your move:</span> when my team next starts an AI pilot, I will ask which level we are aiming for, and how we will know.</div>
        <p style="font-size:30px;font-weight:500;margin-top:50px;line-height:1.4;color:{W['mu']}">Save this for your next AI kick-off.<br>Follow for more careers in the AI era.</p>
      </div>
      {src(W, "Sources: McKinsey, The state of AI in 2026 (Aug 2026). MIT CISR Enterprise AI Maturity Model, Weill, Woerner and Sebastian (Dec 2024), and 2025 update via MIT Sloan (Oct 2025). Microsoft Work Trend Index 2025 (Apr 2025). Five-level model: my synthesis.", 160)}'''))
    return [section(p, inner, mark, swipe=(i < len(S)-1)) for i,(p,inner) in enumerate(S)]

# ---------------------------------------------------------------- Fri 11 Dec: myth vs evidence, AI skills (Deep Wine)
def ai_skills_myth(mark):
    p = P["wine"]
    ev = [("51%","of job postings asking for AI skills in 2024 were outside IT and computer science.","Lightcast, 1.3bn+ postings"),
          ("65.8%","growth in UK &ldquo;AI user&rdquo; roles in 2025, against 21.6% for AI developer roles.","PwC, UK"),
          ("97.3%","of AI-skill roles in UK government and public sector are user roles, not developer roles.","PwC, UK")]
    rows = "".join(f'''<div style="display:flex;gap:30px;align-items:center;padding:20px 0;border-top:1px solid {p['line']}">
        <div style="width:250px;flex:none">{N(p, n, 84)}</div>
        <div style="font-size:27px;font-weight:500;line-height:1.32">{t}</div></div>''' for n,t,s in ev)
    inner = f'''{kick(p, SERIES, "Myth vs evidence")}
      <div class="pad" style="top:160px">
        <span class="chip" style="background:#4A1A2C;color:#F3C1CF">Myth</span>
        <h2 style="font-size:60px;margin-top:20px;color:{p['mu']};text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:#C2577A">&ldquo;AI skills only matter<br>if you work in tech.&rdquo;</h2>
        <div style="margin-top:40px"><span class="chip" style="background:{p['card']};color:{p['tx']}">Evidence</span></div>
        <div style="margin-top:16px">{rows}</div>
        <div style="border-top:1px solid {p['line']};padding-top:20px;font-size:25px;font-weight:500;line-height:1.38;color:{p['mu']}">The caveat: only 2.2% of UK job postings asked for AI skills in 2025. Growing fast, but not yet everywhere.</div>
        <div style="margin-top:22px;font-size:29px;font-weight:600;line-height:1.35"><span style="color:{p['ac']}">My take:</span> you don't need to build AI. You need to use it well in your own field.</div>
      </div>
      {src(p, "Sources: Lightcast, Beyond the Buzz (July 2025; geography not stated). PwC, 2026 AI Jobs Barometer, UK analysis (June 2026). User roles need AI literacy or applied AI skills.", 146)}'''
    return [section(p, inner, mark)]

# ---------------------------------------------------------------- Sun 13 Dec: BAs as connectors (Morning Mist, story post)
def bas_connectors(mark):
    p = P["mist"]
    jobs = [("Translate","the business need into what AI must, and must not, do."),
            ("Redesign","the workflow, not just the tool list."),
            ("Guard","the points where a person checks and can step in."),
            ("Measure","whether it actually helped, against the old way.")]
    grid = "".join(f'''<div style="background:#fff;border-radius:24px;padding:24px 28px;height:178px">
        <div style="font-size:33px;font-weight:700;letter-spacing:-0.02em;color:{p['ac']}">{a}</div>
        <div style="font-size:25px;font-weight:500;line-height:1.34;margin-top:8px">{b}</div></div>''' for a,b in jobs)
    inner = f'''{kick(p, SERIES, "My take")}
      <div class="pad" style="top:160px">
        <h2 style="font-size:66px">Why BAs are the<br>{hl(p, "connectors of the AI era.")}</h2>
        <div style="margin-top:40px;display:flex;align-items:center;gap:32px">{N(p, "~70%", 150)}
          <div style="font-size:28px;font-weight:500;line-height:1.32">of AI implementation challenges come from people and process. 20% from technology. Only 10% from algorithms.</div></div>
        <div style="margin-top:40px;font-size:22px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{p['mu']}">The connector's 4 jobs (my framework)</div>
        <div style="margin-top:14px;display:grid;grid-template-columns:1fr 1fr;gap:14px">{grid}</div>
        <div style="margin-top:28px;font-size:28px;font-weight:600;line-height:1.36"><span style="color:{p['ac']}">My take:</span> AI projects rarely stall on the model. They stall in the gaps between teams, and that is where BAs work.</div>
      </div>
      {src(p, "Source: BCG, Where's the Value in AI? (Oct 2024), survey of 1,000 CxOs and senior executives in 59 countries.", 146)}'''
    return [section(p, inner, mark)]

POSTS = {
 "2026-12-04-1700-ai-this-week": ai_this_week,
 "2026-12-06-1600-interview-ai-answer": interview_ai_answer,
 "2026-12-08-1600-what-senior-means": what_senior_means,
 "2026-12-10-1700-ai-maturity-model": ai_maturity_model,
 "2026-12-11-1700-ai-skills-myth": ai_skills_myth,
 "2026-12-13-1600-bas-connectors": bas_connectors,
}

async def render(slug, mark):
    secs = POSTS[slug](mark)
    out = ROOT / "out" / slug / mark
    out.mkdir(parents=True, exist_ok=True)
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{EXTRA}</style></head><body>{''.join(secs)}</body></html>"
    (out / "page.html").write_text(html)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.set_content(html)
        await pg.evaluate("document.fonts.ready")
        els = await pg.query_selector_all("section")
        # overflow check: any element whose bottom passes the source line / footer zone
        over = await pg.evaluate("""() => [...document.querySelectorAll('section')].map((s,i)=>{
            const r=s.getBoundingClientRect(); const pads=[...s.querySelectorAll('.pad:not(.kick):not(.foot):not(.src)')];
            const src=s.querySelector('.src'); const lim = src? src.getBoundingClientRect().top - 12 : r.bottom-150;
            let m=0; pads.forEach(p=>{p.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect().bottom; if(b>m)m=b;})});
            return {i:i+1, contentBottom:Math.round(m-r.top), limit:Math.round(lim-r.top)};})""")
        for o in over:
            flag = "OVERLAP" if o["contentBottom"] > o["limit"] else "ok"
            print(f"  {slug} {mark} slide {o['i']}: content ends {o['contentBottom']} / limit {o['limit']} {flag}")
        for i, s in enumerate(els, 1):
            await s.screenshot(path=str(out / f"slide-{i:02d}.png"))
        if len(els) > 1:
            # Build the PDF from the PNGs: Chrome's print path draws boxes round gradient (background-clip) text.
            from PIL import Image
            ims = [Image.open(out / f"slide-{i:02d}.png").convert("RGB") for i in range(1, len(els) + 1)]
            ims[0].save(out / "carousel.pdf", save_all=True, append_images=ims[1:], resolution=72, quality=92)
        await b.close()

if __name__ == "__main__":
    slugs = sys.argv[1:] or list(POSTS)
    for s in slugs:
        for m in ("personal", "blatech"):
            asyncio.run(render(s, m))
    print("done")
