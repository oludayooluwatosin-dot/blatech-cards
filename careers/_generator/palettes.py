import asyncio, pathlib
from playwright.async_api import async_playwright
from build import CSS
OUT=pathlib.Path("palettes"); OUT.mkdir(exist_ok=True)
# name, bg, text, muted, accent(number), accent2(for highlight word), mono bg, mono fg
P=[("Midnight Keynote","#0B0D14","#F5F5F7","#9AA0AE","linear-gradient(100deg,#7FA8FF,#B9CCFF 45%,#E7A3BC)","#7FA8FF","#F5F5F7","#0B0D14"),
   ("Editorial Ivory","#F3EFE7","#14213D","#6B6A66","#8E1F42","#8E1F42","#14213D","#F3EFE7"),
   ("Deep Wine","#2B0D19","#F7EFEA","#C9AEB6","linear-gradient(100deg,#F3C1CF,#F7E3D3)","#F3C1CF","#F7EFEA","#2B0D19"),
   ("Blatech Blue","#1B4FBF","#FFFFFF","#C9D8FA","#FFFFFF","#BFD3FF","#FFFFFF","#1B4FBF"),
   ("Morning Mist","#EAF0FB","#0E1A33","#5B6780","#1B4FBF","#1B4FBF","#0E1A33","#EAF0FB"),
   ("Graphite & Gold","#141416","#F2EFE8","#A3A09A","linear-gradient(100deg,#E9C77B,#F6E2B3)","#E9C77B","#F2EFE8","#141416")]
def card(name,bg,tx,mu,ac,ac2,mb,mf):
    num_style = f"background:{ac};-webkit-background-clip:text;background-clip:text;color:transparent" if ac.startswith("linear") else f"color:{ac}"
    return f'''<section class="s" style="background:{bg};color:{tx}">
 <div class="pad kick" style="color:{mu}"><span>Careers in the AI era</span><span>{name}</span></div>
 <div class="pad" style="top:300px">
  <h1 style="font-size:300px;letter-spacing:-0.06em;line-height:.9;{num_style}">86%</h1>
  <h1 style="font-size:66px;margin-top:50px;line-height:1.1">of employers expect AI to<br>transform their business<br>by <span style="color:{ac2}">2030.</span></h1>
  <div style="height:1px;background:{tx};opacity:.15;margin-top:70px"></div>
  <p style="font-size:34px;font-weight:500;line-height:1.4;margin-top:40px">If your employer is preparing,<br><span style="color:{mu}">you should be too.</span></p>
 </div>
 <div class="pad src" style="bottom:160px;color:{mu}">Source: World Economic Forum, Future of Jobs Report 2025.</div>
 <div class="pad foot"><div class="mono" style="color:{tx}"><b style="background:{mb};color:{mf}">O.O.</b>Oludayo Oluwatosin</div></div>
</section>'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg=await b.new_page(viewport={"width":1080,"height":1350})
        for i,x in enumerate(P,1):
            await pg.set_content(f"<html><head><style>{CSS}</style></head><body>{card(*x)}</body></html>")
            await pg.evaluate("document.fonts.ready")
            await (await pg.query_selector("section")).screenshot(path=str(OUT/f"{i}.png"))
        await b.close()
asyncio.run(main())
# contrast
def lum(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    c=[x/12.92 if x<=0.03928 else ((x+0.055)/1.055)**2.4 for x in c]; return 0.2126*c[0]+0.7152*c[1]+0.0722*c[2]
def cr(a,b):
    A,B=sorted([lum(a),lum(b)],reverse=True); return (A+0.05)/(B+0.05)
for n,bg,tx,mu,ac,ac2,*_ in P:
    acc = ac if not ac.startswith("linear") else ac2
    print(f"{n:18} text {cr(bg,tx):5.1f}  muted {cr(bg,mu):4.1f}  accent {cr(bg,acc):4.1f}")
