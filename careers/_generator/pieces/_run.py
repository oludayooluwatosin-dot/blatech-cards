"""Shared renderer for pieces (24 Dec 2026). render(name, pages, fonts, marks) writes
out/<name>/<mark>/pNN.png, carousel.pdf, sheet.png (full size) and small.png (each page at 390px wide)."""
import pathlib
from playwright.sync_api import sync_playwright
from PIL import Image

HERE = pathlib.Path(__file__).resolve().parent


def render(name, pages, fonts, marks=("personal", "blatech")):
    import sys
    sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
    from lib import doc
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for mark in marks:
            out = HERE / "out" / name / mark
            out.mkdir(parents=True, exist_ok=True)
            pg = b.new_page(viewport=dict(width=1080, height=1350))
            pg.set_content(doc([f(mark) for f in pages], fonts))
            pg.evaluate("document.fonts.ready")
            pg.wait_for_timeout(400)
            # overlap / overflow report: any .chk element whose box leaves the page or hits another .chk on the same page
            rep = pg.evaluate("""() => { const out=[]; document.querySelectorAll('section').forEach((s,i)=>{
                const sb=s.getBoundingClientRect(); const els=[...s.querySelectorAll('.chk')].map(e=>[e,e.getBoundingClientRect()]);
                els.forEach(([e,r])=>{ if(r.left<sb.left+40||r.right>sb.right-40||r.top<sb.top+30||r.bottom>sb.bottom-30) out.push('p'+(i+1)+' edge: '+e.textContent.slice(0,40)); });
                for(let a=0;a<els.length;a++)for(let c=a+1;c<els.length;c++){const [x,r]=els[a],[y,q]=els[c];
                  if(r.left<q.right&&q.left<r.right&&r.top<q.bottom&&q.top<r.bottom) out.push('p'+(i+1)+' overlap: '+x.textContent.slice(0,25)+' / '+y.textContent.slice(0,25));}
              }); return out; }""")
            for r in rep:
                print(mark, r)
            ims = []
            for i, s in enumerate(pg.query_selector_all("section"), 1):
                p = out / f"p{i:02d}.png"
                s.screenshot(path=str(p))
                ims.append(Image.open(p).convert("RGB"))
            ims[0].save(out / "carousel.pdf", save_all=True, append_images=ims[1:], resolution=72, quality=94)
            n = len(ims)
            W = Image.new("RGB", (1120 * min(n, 2) - 40, 1390 * ((n + 1) // 2) - 40), "#888")
            for i, im in enumerate(ims):
                W.paste(im, ((i % 2) * 1120, (i // 2) * 1390))
            W.save(out / "sheet.png")
            S = Image.new("RGB", (400 * n, 488), "#888")
            for i, im in enumerate(ims):
                S.paste(im.resize((390, 488), Image.LANCZOS), (i * 400, 0))
            S.save(out / "small.png")
        b.close()
