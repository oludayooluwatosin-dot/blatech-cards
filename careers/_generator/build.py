"""Careers-in-the-AI-era carousel: 2026-12-03 "39% of your skills".
Renders 1080x1350 slides to PNG + a combined PDF, for mark = personal | blatech.
"""
import sys, base64, pathlib, asyncio
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
LOGO = pathlib.Path("/mnt/user-data/uploads/Desktop/linkedin-content/public/brand/blatech-logo.png")
logo_b64 = base64.b64encode(LOGO.read_bytes()).decode()

SERIES = "Careers in the AI era"
TOTAL = 8
SOURCE = "Source: World Economic Forum, Future of Jobs Report 2025 (survey of 1,000+ employers, 14m+ workers, 55 economies)."

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
body{background:#000}
.s{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:'Inter Display','Inter',sans-serif;
   -webkit-font-smoothing:antialiased;letter-spacing:-0.01em}
.dark{background:#0B0D14;color:#F5F5F7}
.light{background:#F5F5F7;color:#1D1D1F}
.blue{background:#1B4FBF;color:#fff}
.pad{position:absolute;left:96px;right:96px}
.kick{top:88px;display:flex;justify-content:space-between;font-size:22px;font-weight:600;letter-spacing:.14em;text-transform:uppercase}
.dark .kick{color:#8E93A3}.light .kick{color:#86868B}.blue .kick{color:rgba(255,255,255,.7)}
.foot{bottom:72px;display:flex;justify-content:space-between;align-items:center;height:56px}
.mono{display:flex;align-items:center;gap:16px;font-size:24px;font-weight:600}
.mono b{width:56px;height:56px;border-radius:28px;display:flex;align-items:center;justify-content:center;font-size:19px;font-weight:800;letter-spacing:.02em}
.dark .mono b,.blue .mono b{background:#F5F5F7;color:#0B0D14}.light .mono b{background:#1D1D1F;color:#F5F5F7}
.logo{height:56px;display:flex;align-items:center}
.logo span{background:#fff;border-radius:14px;padding:8px 14px;display:flex}
.logo img{height:40px}
.swipe{font-size:22px;font-weight:600;letter-spacing:.04em}
.dark .swipe{color:#8E93A3}.light .swipe{color:#86868B}.blue .swipe{color:rgba(255,255,255,.75)}
h1{font-weight:700;letter-spacing:-0.035em;line-height:1.02}
h2{font-weight:700;letter-spacing:-0.03em;line-height:1.06;font-size:76px}
.grad{background:linear-gradient(100deg,#7FA8FF 0%,#B9CCFF 45%,#E7A3BC 100%);-webkit-background-clip:text;background-clip:text;color:transparent}
.accent{color:#1B4FBF}
.mut{color:#86868B}
.dark .mut{color:#9AA0AE}
.src{font-size:18px;line-height:1.45;font-weight:500}
.dark .src{color:#6E7485}.light .src{color:#86868B}.blue .src{color:rgba(255,255,255,.65)}
.rule{height:1px;background:currentColor;opacity:.14}
"""

def foot(mark, last=False):
    if mark == "personal":
        left = '<div class="mono"><b>O.O.</b>Oludayo Oluwatosin</div>'
    elif mark == "blatech":
        left = f'<div class="logo"><span><img src="data:image/png;base64,{logo_b64}"></span></div>'
    else:
        left = "<div></div>"
    right = '' if last else '<div class="swipe">Swipe &rarr;</div>'
    return f'<div class="pad foot">{left}{right}</div>'

def kick(n):
    return f'<div class="pad kick"><span>{SERIES}</span><span>{n:02d} / {TOTAL:02d}</span></div>'

def slides(mark):
    S = []
    # 1 cover
    S.append(("dark", f"""
      {kick(1)}
      <div class="pad" style="top:250px">
        <h1 class="grad" style="font-size:330px;letter-spacing:-0.06em;line-height:.9">39%</h1>
        <h1 style="font-size:82px;margin-top:40px">of your core skills<br>are expected to change<br>by 2030.</h1>
        <p class="mut" style="font-size:36px;font-weight:500;margin-top:44px;line-height:1.35">What employers say to build next,<br>in 2 minutes.</p>
      </div>"""))
    # 2 the scale
    S.append(("light", f"""
      {kick(2)}
      <div class="pad" style="top:210px">
        <h2>The job market isn't shrinking.<br><span class="accent">It's being reshuffled.</span></h2>
        <div style="margin-top:80px;display:flex;flex-direction:column;gap:34px">
          {"".join(f'''<div style="display:flex;align-items:center;gap:36px"><div style="font-size:120px;font-weight:700;letter-spacing:-0.05em;width:380px;color:{c}">{n}</div><div style="font-size:34px;font-weight:500;line-height:1.3">{t}</div></div>''' for n,t,c in [
              ("170m","new jobs created<br>by 2030","#1D1D1F"),
              ("92m","jobs displaced<br>in the same period","#86868B"),
              ("+78m","net new jobs,<br>but not the same ones","#1B4FBF")])}
        </div>
      </div>
      <div class="pad src" style="bottom:160px">{SOURCE}</div>"""))
    # 3 100 workers
    dots = []
    groups = [(41,"#D2D2D7"),(29,"#1B4FBF"),(19,"#7FA8FF"),(11,"#8E1F42")]
    for n,c in groups:
        dots += [c]*n
    grid = "".join(f'<i style="width:40px;height:40px;border-radius:20px;background:{c};display:block"></i>' for c in dots)
    legend = "".join(f'<div style="display:flex;align-items:center;gap:14px;font-size:26px;font-weight:500"><i style="width:22px;height:22px;border-radius:11px;background:{c};display:block"></i><b style="font-weight:700;width:44px">{n}</b>{t}</div>' for (n,c),t in zip(groups,[
        "won't need significant training","upskilled in their current role","reskilled and moved to a new role","need training but won't get it. Don't be one of them."]))
    S.append(("light", f"""
      {kick(3)}
      <div class="pad" style="top:176px">
        <h2 style="font-size:68px">Picture 100 workers.<br><span class="accent">59 will need training.</span></h2>
        <div style="margin-top:44px;display:grid;grid-template-columns:repeat(10,40px);gap:14px 14px">{grid}</div>
        <div style="margin-top:36px;display:flex;flex-direction:column;gap:10px">{legend}</div>
      </div>
      <div class="pad src" style="bottom:160px">Source: World Economic Forum, Future of Jobs Report 2025.</div>"""))
    # 4 tech skills
    S.append(("dark", f"""
      {kick(4)}
      <div class="pad" style="top:210px">
        <p class="mut" style="font-size:30px;font-weight:600;letter-spacing:.02em">The 3 fastest-growing skills to 2030</p>
        <div style="margin-top:70px;display:flex;flex-direction:column;gap:58px">
          {"".join(f'<div style="display:flex;gap:40px;align-items:baseline"><span class="grad" style="font-size:88px;font-weight:700;width:90px">{i}</span><span style="font-size:68px;font-weight:700;letter-spacing:-0.03em;line-height:1.05">{t}</span></div>' for i,t in [(1,"AI and big data"),(2,"Networks and<br>cybersecurity"),(3,"Technological<br>literacy")])}
        </div>
        <div class="rule" style="margin-top:90px"></div>
        <p style="font-size:34px;font-weight:500;line-height:1.4;margin-top:44px">You don't need to become an engineer.<br><span class="mut">You need to know how the tools in your field work, and where they fail.</span></p>
      </div>"""))
    # 5 human skills
    cards = [("Creative thinking","Framing problems AI hasn't been asked yet."),
             ("Resilience, flexibility, agility","Changing course without losing momentum."),
             ("Curiosity and lifelong learning","The habit that makes every other skill renewable."),
             ("Leadership and social influence","Getting people to act on a good idea.")]
    S.append(("light", f"""
      {kick(5)}
      <div class="pad" style="top:200px">
        <h2 style="font-size:70px">Rising just as fast:<br><span class="accent">the human skills.</span></h2>
        <div style="margin-top:64px;display:grid;grid-template-columns:1fr 1fr;gap:24px">
          {"".join(f'<div style="background:#fff;border-radius:28px;padding:40px 36px;height:290px;display:flex;flex-direction:column;justify-content:space-between"><div style="font-size:36px;font-weight:700;letter-spacing:-0.02em;line-height:1.12">{a}</div><div style="font-size:25px;font-weight:500;line-height:1.38;color:#6E6E73">{b}</div></div>' for a,b in cards)}
        </div>
      </div>
      <div class="pad src" style="bottom:160px">Skills named in the WEF 2025 top 10 fastest-growing list. Descriptions are my own reading.</div>"""))
    # 6 analytical thinking
    S.append(("blue", f"""
      {kick(6)}
      <div class="pad" style="top:250px">
        <p style="font-size:32px;font-weight:600;opacity:.8">The skill employers rate most essential today</p>
        <h1 style="font-size:132px;margin-top:40px;letter-spacing:-0.05em">Analytical<br>thinking.</h1>
        <div style="margin-top:80px;display:flex;align-items:baseline;gap:28px"><span style="font-size:150px;font-weight:700;letter-spacing:-0.05em">7 in 10</span></div>
        <p style="font-size:34px;font-weight:500;line-height:1.35;margin-top:10px;opacity:.9">employers call it essential.<br>AI gives you answers. This skill tells you<br>which ones to trust.</p>
      </div>
      <div class="pad src" style="bottom:160px">{SOURCE}</div>"""))
    # 7 30-day plan
    weeks = [("Week 1","Use AI on one real task every day. Note where it was wrong."),
             ("Week 2","Learn the data behind your role: where it comes from, who owns it."),
             ("Week 3","Write one decision memo: problem, options, your recommendation."),
             ("Week 4","Teach one thing you learned. Explaining is thinking out loud.")]
    S.append(("dark", f"""
      {kick(7)}
      <div class="pad" style="top:200px">
        <h2 style="font-size:70px">Start in 30 days.<br><span class="grad">One habit a week.</span></h2>
        <div style="margin-top:72px;display:flex;flex-direction:column">
          {"".join(f'<div style="display:flex;gap:40px;padding:34px 0;border-top:1px solid rgba(255,255,255,.12)"><div style="font-size:26px;font-weight:600;color:#7FA8FF;width:150px;padding-top:6px;letter-spacing:.02em">{w}</div><div style="font-size:36px;font-weight:600;line-height:1.3;letter-spacing:-0.015em;flex:1">{t}</div></div>' for w,t in weeks)}
        </div>
      </div>"""))
    # 8 closer
    S.append(("light", f"""
      {kick(8)}
      <div class="pad" style="top:300px">
        <h1 style="font-size:104px">The safest career<br>isn't a job title.</h1>
        <h1 class="accent" style="font-size:104px;margin-top:30px">It's a learning<br>habit.</h1>
        <p class="mut" style="font-size:34px;font-weight:500;margin-top:80px;line-height:1.4">Save this for your next 30 days.<br>Follow for one career insight every day.</p>
      </div>
      <div class="pad src" style="bottom:160px">{SOURCE}</div>"""))
    return S

def html(mark):
    body = ""
    S = slides(mark)
    for i,(cls,inner) in enumerate(S):
        body += f'<section class="s {cls}">{inner}{foot(mark, last=(i==len(S)-1))}</section>'
    return f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"

async def render(mark, outdir):
    outdir.mkdir(parents=True, exist_ok=True)
    page_html = html(mark)
    (outdir/"carousel.html").write_text(page_html)
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        await pg.set_content(page_html)
        await pg.evaluate("document.fonts.ready")
        secs = await pg.query_selector_all("section")
        for i,s in enumerate(secs,1):
            await s.screenshot(path=str(outdir/f"slide-{i:02d}.png"))
        await pg.pdf(path=str(outdir/"carousel.pdf"), width="1080px", height="1350px", print_background=True,
                     margin={"top":"0","bottom":"0","left":"0","right":"0"})
        await b.close()

if __name__ == "__main__":
    mark = sys.argv[1] if len(sys.argv)>1 else "personal"
    asyncio.run(render(mark, ROOT/"out"/mark))
    print("done", mark)
