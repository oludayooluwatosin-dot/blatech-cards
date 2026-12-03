"""Format samples for the Careers series. Reuses the CSS and footer from build.py."""
import asyncio, pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import build
from build import CSS
from playwright.async_api import async_playwright

OUT = pathlib.Path(__file__).parent / "formats"
MARK = "personal"

def kick(label, right=""):
    return f'<div class="pad kick"><span>{label}</span><span>{right}</span></div>'

def foot():
    return build.foot(MARK, last=True)

EXTRA = """
.tbl{width:100%;border-collapse:separate;border-spacing:0}
.tbl td,.tbl th{padding:22px 18px;font-size:25px;line-height:1.3;vertical-align:top;text-align:left}
.tbl th{font-size:24px;font-weight:700;letter-spacing:.02em}
.tbl tr+tr td{border-top:1px solid rgba(0,0,0,.08)}
.chip{display:inline-block;padding:8px 18px;border-radius:999px;font-size:20px;font-weight:700;letter-spacing:.08em;text-transform:uppercase}
.box{background:#fff;border-radius:28px;padding:36px 40px}
.tick{width:34px;height:34px;border-radius:10px;border:3px solid #1B4FBF;flex:none;margin-top:4px}
"""

samples = {}

# 1. Single stat card
samples["2-stat-card"] = ("dark", f"""
  {kick("Careers in the AI era", "Stat of the week")}
  <div class="pad" style="top:300px">
    <h1 class="grad" style="font-size:300px;letter-spacing:-0.06em;line-height:.9">86%</h1>
    <h1 style="font-size:66px;margin-top:50px;line-height:1.1">of employers expect AI to<br>transform their business<br>by 2030.</h1>
    <div class="rule" style="margin-top:70px"></div>
    <p style="font-size:34px;font-weight:500;line-height:1.4;margin-top:40px">If your employer is preparing,<br><span class="mut">you should be too.</span></p>
  </div>
  <div class="pad src" style="bottom:160px">Source: World Economic Forum, Future of Jobs Report 2025. "AI and information processing technologies."</div>""")

# 2. One-page explainer (framework)
qs = [("1","Is the answer checkable?","If you can't verify it, AI can't be trusted with it."),
      ("2","What does a mistake cost?","Low cost: let AI draft. High cost: you decide."),
      ("3","Is the data allowed to leave?","Client, health or HR data: check policy first."),
      ("4","Will I learn by doing it myself?","Early in a skill, struggle is the point.")]
samples["3-one-page-explainer"] = ("light", f"""
  {kick("Careers in the AI era", "Framework")}
  <div class="pad" style="top:160px">
    <span class="chip" style="background:#E6EEFC;color:#1B4FBF">The 4-question test</span>
    <h2 style="font-size:66px;margin-top:24px">Before you hand a task<br><span class="accent">to AI, ask this.</span></h2>
    <div style="margin-top:36px;display:flex;flex-direction:column;gap:14px">
      {"".join(f'<div class="box" style="display:flex;gap:30px;align-items:flex-start;padding:24px 32px"><div style="font-size:54px;font-weight:700;color:#1B4FBF;width:44px;line-height:1">{n}</div><div><div style="font-size:34px;font-weight:700;letter-spacing:-0.02em">{a}</div><div style="font-size:25px;font-weight:500;color:#6E6E73;margin-top:8px;line-height:1.35">{b}</div></div></div>' for n,a,b in qs)}
    </div>
    <div style="margin-top:22px;background:#1D1D1F;color:#F5F5F7;border-radius:28px;padding:24px 32px;font-size:25px;font-weight:600;line-height:1.4"><span style="color:#7FA8FF">Your move:</span> When you next open an AI tool at work, I will run these 4 questions first.</div>
  </div>
  <div class="pad src" style="bottom:150px">My framework. If-then plans: Gollwitzer and Sheeran (2006), meta-analysis of 94 tests.</div>""")

# 3. Comparison table
rows = [("What they do","Run your work today","Advise you on your growth","Speak for you when you're not in the room"),
        ("You get","Feedback and tasks","Perspective and skills","Opportunities and promotion"),
        ("Where to find","Assigned to you","Anyone a step ahead","Senior, and seen your work"),
        ("Ask them","“What does great look like?”","“What would you do?”","“Can you put me forward?”")]
samples["4-comparison-table"] = ("light", f"""
  {kick("Careers in the AI era", "Compare")}
  <div class="pad" style="top:180px">
    <h2 style="font-size:70px">Manager, mentor<br>or sponsor? <span class="accent">You need all 3.</span></h2>
    <div class="box" style="margin-top:56px;padding:20px 26px">
      <table class="tbl">
        <tr><th></th><th>Manager</th><th>Mentor</th><th style="color:#1B4FBF">Sponsor</th></tr>
        {"".join(f'<tr><td style="font-weight:700;color:#86868B;font-size:21px;letter-spacing:.06em;text-transform:uppercase;width:150px">{r[0]}</td><td>{r[1]}</td><td>{r[2]}</td><td style="font-weight:600">{r[3]}</td></tr>' for r in rows)}
      </table>
    </div>
    <p style="font-size:32px;font-weight:600;margin-top:46px;line-height:1.35">The takeaway: mentors talk <i>to</i> you.<br><span class="accent">Sponsors talk <i>about</i> you.</span></p>
  </div>
  <div class="pad src" style="bottom:150px">My reading of common career practice. Comparisons help people learn: Alfieri et al. (2013), meta-analysis.</div>""")

# 4. Checklist / template
items = ["Read the job description and circle 5 skills they repeat",
         "Write one 60-second story of proof for each skill",
         "Find one number for every story (time saved, cost, users)",
         "Prepare 2 questions that show you researched the team",
         "Practise aloud once, and record yourself",
         "Ask AI to play a tough interviewer, then check its feedback"]
samples["5-checklist-template"] = ("light", f"""
  {kick("Careers in the AI era", "Save this")}
  <div class="pad" style="top:180px">
    <h2 style="font-size:72px">The night-before<br><span class="accent">interview checklist.</span></h2>
    <div class="box" style="margin-top:56px;display:flex;flex-direction:column;gap:34px">
      {"".join(f'<div style="display:flex;gap:26px"><div class="tick"></div><div style="font-size:33px;font-weight:600;line-height:1.3;letter-spacing:-0.01em">{t}</div></div>' for t in items)}
    </div>
  </div>
  <div class="pad src" style="bottom:150px">My checklist. Save it, and tick it off the night before.</div>""")

# 5. Myth vs evidence
samples["6-myth-vs-evidence"] = ("dark", f"""
  {kick("Careers in the AI era", "Myth vs evidence")}
  <div class="pad" style="top:210px">
    <span class="chip" style="background:#3A1020;color:#F2A7BC">Myth</span>
    <h2 style="font-size:66px;margin-top:26px;color:#9AA0AE;text-decoration:line-through;text-decoration-thickness:4px;text-decoration-color:#8E1F42">“To stay relevant,<br>you must learn to code.”</h2>
    <div class="rule" style="margin:64px 0"></div>
    <span class="chip" style="background:#16264A;color:#9DBBFF">Evidence</span>
    <h2 style="font-size:58px;margin-top:26px;line-height:1.12">Employers rank <span class="grad">technological literacy</span> among the 3 fastest-growing skills. Alongside it: creative thinking, resilience and curiosity.</h2>
    <p class="mut" style="font-size:32px;font-weight:500;margin-top:44px;line-height:1.4">Literacy, not coding. Know how the tools work and where they fail.</p>
  </div>
  <div class="pad src" style="bottom:160px">Source: World Economic Forum, Future of Jobs Report 2025, Skills outlook.</div>""")

def page():
    body = "".join(f'<section class="s {cls}" id="{k}">{inner}{foot()}</section>' for k,(cls,inner) in samples.items())
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{EXTRA}</style></head><body>{body}</body></html>"

async def main():
    OUT.mkdir(exist_ok=True)
    html = page()
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(html); await pg.evaluate("document.fonts.ready")
        for k in samples:
            el = await pg.query_selector(f"[id='{k}']")
            await el.screenshot(path=str(OUT/f"{k}.png"))
        await b.close()

asyncio.run(main())
