"""House style v2 kits for careers posts. The ONE rulebook is claude/voice-and-style-guide.md in the
"Blatech Tech+AI Vocabulary" project: if anything here disagrees with it, the guide wins.

  Workshop  - AI at work, interview, soft skills, frameworks
  Editorial - careers insight, careers carousel, AI this week ("The Connector" header; no issue numbers)
  BOTH KITS ARE A FALLBACK. First try to draw the idea itself: see careers/_generator/pieces/year_2027.py.
  Word cards are NOT built here: use cards/_generator/ (one idea per word). vocab_card_html below is retired.
Personal version: Tosin's name; Blatech version: the logo, small, and Blatech colours only.
No pill labels, rounded panels, gradients, "Word of the day" or "In practice" boxes, invented issue numbers or dates.

Usage:
  from house_style import Workshop, Editorial, render
  k = Workshop("personal")
  pages = [k.cover("Interview", "Tell me about a time..."), k.page("The weak answer", inner, source="...")]
  render("2026-12-28-1200-slug", pages, k)  -> out/<slug>/<mark>/slide-NN.png, carousel.pdf, overlap check
"""
import base64, pathlib, asyncio, html as _h

ROOT = pathlib.Path(__file__).resolve().parent
REPO = ROOT.parent.parent
FONTS = REPO / "assets" / "fonts"
LOGO = base64.b64encode((REPO / "assets" / "blatech-logo.png").read_bytes()).decode()

def _ff(fam, file, w, style="normal"):
    b = base64.b64encode((FONTS / file).read_bytes()).decode()
    return f"@font-face{{font-family:'{fam}';src:url(data:font/woff2;base64,{b}) format('woff2');font-weight:{w};font-style:{style}}}"

FONT_CSS = "".join([
    _ff("Serif", "instrument-serif-latin-400-normal.woff2", 400), _ff("Serif", "instrument-serif-latin-400-italic.woff2", 400, "italic"),
    _ff("Hand", "caveat-latin-500-normal.woff2", 500), _ff("Hand", "caveat-latin-700-normal.woff2", 700),
    _ff("Grot", "space-grotesk-latin-400-normal.woff2", 400), _ff("Grot", "space-grotesk-latin-500-normal.woff2", 500), _ff("Grot", "space-grotesk-latin-700-normal.woff2", 700),
    _ff("Brico", "bricolage-grotesque-latin-400-normal.woff2", 400), _ff("Brico", "bricolage-grotesque-latin-600-normal.woff2", 600), _ff("Brico", "bricolage-grotesque-latin-800-normal.woff2", 800),
    _ff("Mono", "jetbrains-mono-latin-400-normal.woff2", 400), _ff("Mono", "jetbrains-mono-latin-500-normal.woff2", 500)])

BASE_CSS = """*{margin:0;padding:0;box-sizing:border-box}body{-webkit-font-smoothing:antialiased}
section{width:1080px;height:1350px;position:relative;overflow:hidden}
.hd{position:absolute;top:64px;left:72px;right:72px;display:flex;justify-content:space-between;font-family:'Mono';font-size:19px;letter-spacing:.06em;text-transform:uppercase}
.body{position:absolute;top:170px;left:72px;right:72px}
.src{position:absolute;left:72px;right:72px;bottom:140px;font-family:'Grot';font-size:17px;line-height:1.4}
.ft{position:absolute;left:72px;right:72px;bottom:56px;display:flex;justify-content:space-between;align-items:center}
.chip{display:inline-flex;align-items:center;background:#fff;padding:8px 12px}.chip img{height:36px}
.mono{font-family:'Mono';letter-spacing:.06em;text-transform:uppercase}
"""

def esc(t):
    return _h.escape(t, quote=False)

class Kit:
    name = "kit"
    def __init__(self, mark="personal"):
        assert mark in ("personal", "blatech")
        self.mark = mark
        self.c = self.PAL[mark]
    def _page(self, label, inner, source, bg, fg, extra_cls=""):
        def build(n, total):
            last = n == total
            src = f'<div class="src" style="color:{self.c["mu"] if bg == self.c["bg"] else self.c.get("mu2", self.c["mu"])}">{source}</div>' if source else ""
            return (f'<section class="{self.name} {extra_cls}" style="background:{bg};color:{fg}">'
                    f'<div class="hd" style="color:{self.c["mu"]}"><span>{label}</span><span>{n:02d} / {total:02d}</span></div>'
                    f'<div class="body">{inner}</div>{src}{self.footer(last, bg, fg)}</section>')
        return build

# =============================================================== WORKSHOP (signature look)
class Workshop(Kit):
    name = "ws"
    PAL = {
        "personal": dict(bg="#FBFAF6", tx="#1C2433", mu="#5B6578", grid="#E6EAF2", ac="#E2553A", mark="#FFB4A2",
                         notes=["#FFE36E", "#A8E0FF", "#FFC9B8", "#C8F0C8"], dark="#1C2433", dark_ac="#A8E0FF"),
        "blatech":  dict(bg="#F5F5F7", tx="#1D1D1F", mu="#6E6E73", grid="#E3E6EE", ac="#8E1F42", mark="#C9D8FA",
                         notes=["#E8EEFB", "#FFFFFF", "#F4E6EB", "#E8EEFB"], dark="#1B4FBF", dark_ac="#FFFFFF"),
    }
    def css(self):
        c = self.c
        return f""".ws{{font-family:'Grot';background-image:linear-gradient({c['grid']} 1px,transparent 1px),linear-gradient(90deg,{c['grid']} 1px,transparent 1px)!important;background-size:54px 54px!important}}
.ws h1,.ws h2{{font-family:'Brico';font-weight:800;letter-spacing:-.035em;line-height:.98}}
.ws .hand{{font-family:'Hand';font-weight:700;color:{c['ac']}}}
.ws .mk{{background:linear-gradient(transparent 58%,{c['mark']} 58%,{c['mark']} 92%,transparent 92%)}}
.ws .note{{display:inline-block;padding:30px 34px;font-family:'Hand';font-weight:700;font-size:44px;line-height:1.08;box-shadow:0 10px 24px rgba(0,0,0,.12);color:#1C2433}}
.ws .card{{border:2px solid {c['tx']};border-radius:0;padding:30px 36px;font-size:30px;line-height:1.4;background:#fff}}
.ws .lab{{font-family:'Mono';font-size:18px;letter-spacing:.06em;text-transform:uppercase;margin-bottom:10px;color:{c['mu']}}}
.ws p{{font-size:30px;line-height:1.42}}
.ws .row{{display:flex;gap:26px;padding:18px 0;border-top:2px dashed {c['grid']}}}.ws .row b{{flex:none;font-family:'Brico';font-weight:800;color:{c['ac']}}}"""
    def footer(self, last, bg, fg):
        left = (f'<span style="font-size:22px;font-weight:500"><b>Oludayo Oluwatosin</b> &middot; Senior Business Analyst</span>' if self.mark == "personal"
                else f'<span class="chip"><img src="data:image/png;base64,{LOGO}"></span>')
        right = "" if last else '<span class="hand" style="font-size:38px;color:inherit">swipe &rarr;</span>'
        return f'<div class="ft">{left}{right}</div>'
    # components
    def h(self, t, size=96, mark_word=None):
        if mark_word: t = t.replace(mark_word, f'<span class="mk">{mark_word}</span>', 1)
        return f'<h1 style="font-size:{size}px">{t}</h1>'
    def p(self, t, size=30, top=28, muted=False):
        return f'<p style="font-size:{size}px;margin-top:{top}px;{"color:"+self.c["mu"] if muted else ""}">{t}</p>'
    def hand(self, t, size=44, rot=-3, top=24, left=0):
        return f'<div class="hand" style="font-size:{size}px;margin:{top}px 0 0 {left}px;transform:rotate({rot}deg);display:inline-block">{t}</div>'
    def notes(self, items, top=40, size=44):
        """items: list of (text, rotation_deg). Sticky notes in a flowing row."""
        rots = [-3, 2.5, -1.5, 3]
        out = "".join(f'<div class="note" style="background:{self.c["notes"][i % 4]};transform:rotate({r if r is not None else rots[i % 4]}deg);font-size:{size}px;max-width:440px">{t}</div>'
                      for i, (t, r) in enumerate(items))
        return f'<div style="display:flex;flex-wrap:wrap;gap:30px 34px;margin-top:{top}px;padding-left:12px">{out}</div>'
    def card(self, label, t, dark=False, top=26, rot=0, size=30):
        st = f'background:{self.c["dark"]};color:#fff;border-color:{self.c["dark"]}' if dark else ""
        lc = f'color:{self.c["dark_ac"]}' if dark else ""
        return f'<div class="card" style="margin-top:{top}px;transform:rotate({rot}deg);font-size:{size}px;{st}"><div class="lab" style="{lc}">{label}</div>{t}</div>'
    def rows(self, items, size=29, lead=200, top=28):
        return f'<div style="margin-top:{top}px">' + "".join(f'<div class="row" style="font-size:{size}px;line-height:1.36"><b style="width:{lead}px">{a}</b><span>{b}</span></div>' for a, b in items) + "</div>"
    def cover(self, label, title, sub=None, notes=None, hand=None, mark_word=None, size=104):
        inner = self.h(title, size, mark_word) + (self.p(sub, 32, 34, True) if sub else "")
        if hand: inner += self.hand(hand, 46, -3, 40, 380)
        if notes: inner += self.notes(notes, 36, 58)
        return self._page(label, inner, None, self.c["bg"], self.c["tx"])
    def page(self, label, inner, source=None):
        return self._page(label, inner, source, self.c["bg"], self.c["tx"])

# =============================================================== EDITORIAL ("The Connector")
class Editorial(Kit):
    name = "ed"
    PAL = {
        "personal": dict(bg="#FBF7F8", tx="#1D1D1F", mu="#6B5A60", ac="#8E1F42", alt="#8E1F42", alt_tx="#FFFFFF", alt_mu="#E9B9C7"),
        "blatech":  dict(bg="#F5F5F7", tx="#1D1D1F", mu="#6E6E73", ac="#8E1F42", alt="#0B0D14", alt_tx="#F5F5F7", alt_mu="#9AA0AE"),
    }
    def css(self):
        c = self.c
        return f""".ed{{font-family:'Grot'}}
.ed h1,.ed h2{{font-family:'Serif';font-weight:400;letter-spacing:-.02em;line-height:.94}}
.ed em{{font-style:italic;color:{c['ac']}}}
.ed.dk em{{color:inherit}}
.ed .rule{{border-top:2px solid currentColor}}
.ed p{{font-size:31px;line-height:1.44}}
.ed .drop::first-letter{{font-family:'Serif';float:left;font-size:148px;line-height:.8;padding:8px 14px 0 0;color:{c['ac']}}}
.ed .lab{{font-family:'Mono';font-size:18px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:12px}}
.ed .hd{{border-bottom:2px solid currentColor;padding-bottom:18px}}"""
    def footer(self, last, bg, fg):
        left = (f'<span style="font-family:Serif;font-style:italic;font-size:42px;color:{fg}">Oludayo Oluwatosin</span>' if self.mark == "personal"
                else f'<span class="chip"><img src="data:image/png;base64,{LOGO}"></span>')
        right = "" if last else f'<span class="mono" style="font-size:18px;color:{fg}">Turn the page &rarr;</span>'
        return f'<div class="ft" style="border-top:1px solid {fg};padding-top:18px;bottom:48px">{left}{right}</div>'
    def h(self, t, size=120, top=0):
        return f'<h1 style="font-size:{size}px;margin-top:{top}px">{t}</h1>'
    def p(self, t, size=31, top=28, drop=False, muted=False, maxw=None):
        return f'<p class="{"drop" if drop else ""}" style="font-size:{size}px;margin-top:{top}px;{"max-width:%dpx;" % maxw if maxw else ""}{"opacity:.75" if muted else ""}">{t}</p>'
    def pull(self, t, size=92, top=56):
        return f'<div style="margin-top:{top}px;border-left:6px solid {self.c["ac"]};padding-left:36px"><h2 style="font-size:{size}px">{t}</h2></div>'
    def cols(self, items, top=50, size=27):
        cells = "".join(f'<div><div class="lab" style="{"color:"+self.c["ac"] if i else ""}">{a}</div><div style="font-size:{size}px;line-height:1.42">{b}</div></div>' for i, (a, b) in enumerate(items))
        return f'<div style="display:grid;grid-template-columns:repeat({len(items)},1fr);gap:44px;margin-top:{top}px">{cells}</div>'
    def stat(self, num, t, top=40, size=150):
        return f'<div style="display:flex;gap:36px;align-items:center;margin-top:{top}px;border-top:1px solid currentColor;padding-top:30px"><h2 style="font-size:{size}px;color:{self.c["ac"]};flex:none">{num}</h2><div style="font-size:28px;line-height:1.4">{t}</div></div>'
    def dated(self, items, top=30, size=28):
        """News list: items (date, who, text)."""
        return f'<div style="margin-top:{top}px">' + "".join(
            f'<div style="display:grid;grid-template-columns:210px 1fr;gap:28px;padding:22px 0;border-top:1px solid currentColor"><div class="lab" style="margin:4px 0 0;color:{self.c["ac"]}">{d}<br><span style="opacity:.7">{w}</span></div><div style="font-size:{size}px;line-height:1.4">{t}</div></div>' for d, w, t in items) + "</div>"
    def cover(self, section, date, title_html, standfirst, size=148):
        """section: e.g. 'Careers'. date: the real month or date, or ''. Never an issue number."""
        inner = self.h(title_html, size, 40) + self.p(standfirst, 32, 54, maxw=760)
        return self._cover(f"The Connector &middot; {section}", date, inner)
    def _cover(self, l, r, inner):
        def build(n, total):
            c = self.c
            return (f'<section class="ed" style="background:{c["bg"]};color:{c["tx"]}"><div class="hd" style="color:{c["tx"]}"><span>{l}</span><span>{r}</span></div>'
                    f'<div class="body">{inner}</div>{self.footer(n == total, c["bg"], c["tx"])}</section>')
        return build
    def page(self, label, inner, source=None, dark=False):
        c = self.c
        if dark:
            def build(n, total):
                src = f'<div class="src" style="color:{c["alt_mu"]}">{source}</div>' if source else ""
                return (f'<section class="ed dk" style="background:{c["alt"]};color:{c["alt_tx"]}"><div class="hd" style="color:{c["alt_tx"]}"><span>The Connector &middot; {label}</span><span>{n:02d} / {total:02d}</span></div>'
                        f'<div class="body">{inner}</div>{src}{self.footer(n == total, c["alt"], c["alt_tx"])}</section>')
            return build
        def build(n, total):
            src = f'<div class="src" style="color:{c["mu"]}">{source}</div>' if source else ""
            return (f'<section class="ed" style="background:{c["bg"]};color:{c["tx"]}"><div class="hd" style="color:{c["tx"]}"><span>The Connector &middot; {label}</span><span>{n:02d} / {total:02d}</span></div>'
                    f'<div class="body">{inner}</div>{src}{self.footer(n == total, c["bg"], c["tx"])}</section>')
        return build

# =============================================================== POSTER
class Poster(Kit):
    name = "po"
    PAL = {
        "personal": dict(bg="#F4EEE3", tx="#120E0B", mu="#5E554C", ac="#FF5A1F", ink="#120E0B", hot="#FF5A1F", cream="#F4EEE3",
                         grounds=[("#120E0B", "#F4EEE3", "#FF5A1F"), ("#FF5A1F", "#120E0B", "#120E0B"), ("#F4EEE3", "#120E0B", "#FF5A1F")]),
        "blatech":  dict(bg="#F5F5F7", tx="#1D1D1F", mu="#6E6E73", ac="#1B4FBF", ink="#0B0D14", hot="#1B4FBF", cream="#F5F5F7",
                         grounds=[("#1B4FBF", "#FFFFFF", "#FFFFFF"), ("#0B0D14", "#FFFFFF", "#7FA8FF"), ("#8E1F42", "#FFFFFF", "#F3C1CF")]),
    }
    def css(self):
        return ".po{font-family:'Brico'}.po h1,.po h2{font-weight:800;letter-spacing:-.055em;line-height:.86}.po p{font-family:'Grot';font-size:30px;line-height:1.38}"
    def footer(self, last, bg, fg):
        left = (f'<span class="mono" style="font-size:20px;color:{fg}">Oludayo Oluwatosin</span>' if self.mark == "personal"
                else f'<span class="chip"><img src="data:image/png;base64,{LOGO}"></span>')
        right = "" if last else f'<span class="mono" style="font-size:20px;color:{fg}">Swipe &rarr;</span>'
        return f'<div class="ft">{left}{right}</div>'
    def page(self, label, inner, source=None, ground=None):
        bg, fg, _ = self.c["grounds"][ground] if ground is not None else (self.c["bg"], self.c["tx"], None)
        return self._page(label, inner, source, bg, fg)

# =============================================================== Poster vocabulary card (single image)
def vocab_card_html(c, visual_svg, mark="personal", ground=0):
    """RETIRED 23 Dec 2026 (voice-and-style-guide.md section 1): do not use for new cards; use cards/_generator/.
    c: dict(tag, word, definition, note, practice). visual_svg: the 936-wide SVG from gen_cards VISUALS.
    ground rotates 0..2. Returns a full HTML document for one 1080x1350 card."""
    k = Poster(mark); bg, fg, ac = k.c["grounds"][ground % 3]
    n = len(c["word"])
    longest = max(len(w) for w in c['word'].split())
    size = int(min(240, 930 / (max(longest, 1) * 0.56), 930 / (n * 0.56) if n <= 14 else 240))
    tag = esc(c["tag"]).upper()
    left = (f'<span class="mono" style="font-size:20px">Oludayo Oluwatosin</span>' if mark == "personal"
            else f'<span class="chip"><img src="data:image/png;base64,{LOGO}"></span>')
    right = '<span class="mono" style="font-size:18px;opacity:.8">Save it for later</span>' if mark == "personal" else '<span class="mono" style="font-size:18px;opacity:.85">People. Possibility. Technology.</span>'
    return f'''<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><style>{FONT_CSS}{BASE_CSS}{k.css()}</style></head><body>
<section class="po" style="background:{bg};color:{fg}">
 <div class="hd" style="color:{fg}"><span style="color:{ac}">{tag}</span><span>Word of the day</span></div>
 <div class="body" style="top:140px"><h1 style="font-size:{size}px;color:{ac};overflow-wrap:anywhere">{esc(c["word"])}</h1>
  <p style="font-size:40px;line-height:1.28;margin-top:34px;font-family:Grot;font-weight:500">{esc(c["definition"])}</p>
  <div style="margin-top:34px;background:#fff;color:#1D1D1F;border-radius:6px;padding:24px 0 16px;display:flex;flex-direction:column;align-items:center">{visual_svg}
   <div style="font-family:Grot;font-size:22px;font-weight:500;color:#6E6E73;padding:4px 28px 0;text-align:center">{esc(c["note"])}</div></div>
  <div style="margin-top:26px;border-top:3px solid {fg};padding-top:20px;font-family:Grot;font-size:28px;line-height:1.36"><span class="mono" style="font-size:18px;color:{ac};display:block;margin-bottom:8px">In practice</span>{esc(c["practice"])}</div>
 </div>
 <div class="ft" style="color:{fg}">{left}{right}</div>
</section></body></html>'''

# =============================================================== render + checks
async def _render(html, out, n):
    from playwright.async_api import async_playwright
    out.mkdir(parents=True, exist_ok=True)
    (out / "page.html").write_text(html)
    async with async_playwright() as pw:
        b = await pw.chromium.launch()
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.set_content(html); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
        res = await pg.evaluate("""() => [...document.querySelectorAll('section')].map((s,i)=>{
          const r=s.getBoundingClientRect(), body=s.querySelector('.body'), src=s.querySelector('.src'), ft=s.querySelector('.ft');
          let m=0; body.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect(); if(q.height>0 && q.bottom>m) m=q.bottom;});
          let wide=0; body.querySelectorAll('*').forEach(e=>{const q=e.getBoundingClientRect(); if(q.right>r.right-40+1) wide++;});
          const lim=(src? src.getBoundingClientRect().top-14 : ft.getBoundingClientRect().top-24);
          const srcClash = src && src.getBoundingClientRect().bottom > ft.getBoundingClientRect().top-6;
          return {i:i+1,bottom:Math.round(m-r.top),limit:Math.round(lim-r.top),wide,srcClash};})""")
        els = await pg.query_selector_all("section")
        for i, s in enumerate(els, 1):
            await s.screenshot(path=str(out / f"slide-{i:02d}.png"))
        await b.close()
    bad = 0
    for o in res:
        ok = o["bottom"] <= o["limit"] and not o["wide"] and not o["srcClash"]
        bad += not ok
        print(f"  {out.parent.name}/{out.name} p{o['i']}: ends {o['bottom']} / limit {o['limit']} wide {o['wide']} {'ok' if ok else 'OVERLAP'}")
    from PIL import Image
    ims = [Image.open(out / f"slide-{i:02d}.png").convert("RGB") for i in range(1, n + 1)]
    ims[0].save(out / "carousel.pdf", save_all=True, append_images=ims[1:], resolution=72, quality=92)
    return bad

def render(slug, pages, kit, outroot=None):
    """pages: list of builders from a kit's cover()/page(). Writes outroot/slug/mark/slide-NN.png + carousel.pdf."""
    outroot = pathlib.Path(outroot or ROOT / "out")
    secs = [b(i, len(pages)) for i, b in enumerate(pages, 1)]
    html = f"<!doctype html><html lang='en-GB'><head><meta charset='utf-8'><style>{FONT_CSS}{BASE_CSS}{kit.css()}</style></head><body>{''.join(secs)}</body></html>"
    return asyncio.run(_render(html, outroot / slug / kit.mark, len(secs)))

def render_card(html, path):
    """Render one vocabulary card document to a PNG."""
    p = pathlib.Path(path); tmp = p.parent / ("_" + p.stem)
    bad = asyncio.run(_render(html, tmp, 1))
    (tmp / "slide-01.png").replace(p)
    return bad
