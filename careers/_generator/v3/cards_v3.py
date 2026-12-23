"""v3 cards for 23, 28 and 30 Dec 2026 (approved style, 23 Dec)."""
import asyncio, pathlib
from playwright.async_api import async_playwright
from samples import FONTS, ROUGH, dictionary

ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "v3"; OUT.mkdir(exist_ok=True)
LOGO = (ROOT / "blatech-logo.png").as_uri()

slm = dictionary.replace("Word of the day &middot; 23 December 2026", "23 December 2026")

# Retry with exponential backoff: the waits drawn to scale (Blatech, BA)
retry = f"""
<div class="page" style="background:#1B4FBF;color:#fff;font-family:Tight">
 <div style="position:absolute;left:84px;right:84px;top:76px;font-family:Mono;font-size:20px;letter-spacing:.16em;opacity:.8;display:flex;justify-content:space-between"><span>BA VOCABULARY</span><span>28.12.2026</span></div>
 <div style="position:absolute;left:84px;right:84px;top:150px;font-family:Archivo;font-size:118px;line-height:.92;letter-spacing:-.03em">Retry with<br>exponential<br>backoff</div>
 <div style="position:absolute;left:84px;right:84px;top:540px;font-family:Mono;font-size:19px;letter-spacing:.12em;opacity:.75">A FAILED PAYMENT CALL, MADE-UP EXAMPLE. WAITS DRAWN TO SCALE.</div>
 <div style="position:absolute;left:84px;top:590px;width:912px;height:250px">
  <div style="position:absolute;left:0;right:0;top:120px;height:3px;background:rgba(255,255,255,.35)"></div>
  {"".join(f'<div style="position:absolute;left:{x}px;top:40px;height:160px;border-left:4px solid #fff"><div style="font-family:Archivo;font-size:34px;margin-left:12px;white-space:nowrap">Try {n}</div></div>' for n,x in [(1,0),(2,120),(3,360),(4,840)])}
  {"".join(f'<div style="position:absolute;left:{x}px;width:{w}px;top:140px;text-align:center;font-family:Mono;font-size:22px">wait {t}</div>' for x,w,t in [(0,120,"1 s"),(120,240,"2 s"),(360,480,"4 s")])}
  <div style="position:absolute;left:852px;top:140px;font-family:Mono;font-size:20px;white-space:nowrap">then stop</div>
 </div>
 <div style="position:absolute;left:84px;right:84px;top:880px;font-family:Fraunces;font-size:36px;line-height:1.38">Trying a failed request again after a wait, and waiting longer after each further failure, so a struggling service has time to recover.</div>
 <div style="position:absolute;left:84px;right:84px;top:1110px;display:grid;grid-template-columns:230px 1fr;gap:26px;border-top:2px solid #fff;padding-top:22px">
  <div style="font-family:Mono;font-size:19px;letter-spacing:.12em">ASK THE TEAM</div>
  <div style="font-size:27px;line-height:1.35">Are retries safe to repeat, and is there a limit?</div>
 </div>
 <img src="{LOGO}" style="position:absolute;right:84px;bottom:56px;height:50px;background:#fff;padding:8px 14px">
</div>"""

# Overfitting and underfitting: the past paper and the new paper (Blatech, AI)
paper = lambda title, mark, note, rot, x: f"""
 <div style="position:absolute;left:{x}px;top:470px;width:410px;height:470px;background:#fff;transform:rotate({rot}deg);border:1px solid #D8D2C4;padding:34px 34px">
  <div style="font-family:Mono;font-size:18px;letter-spacing:.12em;color:#6E675A">{title}</div>
  {"".join('<div style="height:2px;background:#E6E1D5;margin-top:36px"></div>' for _ in range(6))}
  <div style="position:absolute;right:30px;top:90px;font-family:Hand;font-weight:700;font-size:96px;color:#8E1F42;transform:rotate(-8deg)">{mark}</div>
  <div style="position:absolute;left:34px;bottom:36px;right:30px;font-family:Hand;font-weight:700;font-size:38px;line-height:1.05;color:#8E1F42">{note}</div>
 </div>"""
overfit = f"""
<div class="page grain" style="background:#EFEAE0;color:#1C1B19;font-family:Fraunces">
 <div style="position:absolute;left:84px;right:84px;top:76px;font-family:Mono;font-size:20px;letter-spacing:.16em;color:#6E675A;display:flex;justify-content:space-between"><span>AI VOCABULARY</span><span>30.12.2026</span></div>
 <div style="position:absolute;left:84px;right:84px;top:140px;font-size:92px;line-height:1;letter-spacing:-.03em;font-weight:600">Overfitting</div>
 <div style="position:absolute;left:84px;right:84px;top:250px;font-size:38px;line-height:1.3"><i>It aced the questions it had seen. It failed the ones it hadn&#8217;t.</i></div>
 {paper("PAST PAPER &middot; TRAINING DATA","98","memorised, not learned",-3,90)}
 {paper("NEW PAPER &middot; UNSEEN DATA","54","same topic, new questions",2.5,560)}
 <div style="position:absolute;left:84px;right:84px;top:1000px;display:grid;grid-template-columns:1fr 1fr;gap:50px;font-size:25px;line-height:1.42">
  <p><b>Overfitting:</b> the model matches its training data so closely that it fails on new data.</p>
  <p><b>Underfitting:</b> the model is too simple to capture the real pattern, so it does badly on both.</p>
 </div>
 <div style="position:absolute;left:84px;right:84px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-family:Mono;font-size:18px;color:#6E675A">
  <span>Made-up marks. Ask for results on data the model never saw.</span>
  <img src="{LOGO}" style="height:46px">
 </div>
</div>"""

CARDS = {"2026-12-23-1700-small-language-model-personal-v3": slm,
         "2026-12-28-1100-retry-with-exponential-backoff-v3": retry,
         "2026-12-30-1100-overfitting-and-underfitting-v3": overfit}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for k, body in CARDS.items():
            f = OUT / f"{k}.html"
            f.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}</style></head><body>{body}</body></html>")
            await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            # overflow check: any element extending past the page
            bad = await pg.evaluate("""[...document.querySelectorAll('.page *')].filter(e=>{const r=e.getBoundingClientRect();return r.width&&(r.right>1081||r.bottom>1351||r.left<-1)}).map(e=>e.outerHTML.slice(0,80))""")
            print(k, "overflow:", bad[:3])
            await pg.screenshot(path=str(OUT / f"{k}.png"))
        await b.close()

if __name__ == "__main__":
    asyncio.run(main())
