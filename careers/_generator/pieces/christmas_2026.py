"""Christmas Day 2026. (1) greeting: the real sky at 21:00 UTC on 25 Dec 2026, over Lagos (personal) and London (Blatech).
(2) three_christmases: the three dates kept in Bethlehem, on a day-by-day line. Needs: pip install ephem.
Star data: d3-celestial (BSD-3, sky_data/LICENSE); Moon and planets: ephem."""
import sys, math, json, random, pathlib, datetime as dt
HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent.parent.parent / "cards/_generator"))
from lib import *
import ephem
from PIL import Image
from playwright.sync_api import sync_playwright
HERE = pathlib.Path(__file__).resolve().parent
SKY = HERE / "sky_data"
F = face("libre-caslon-display","Cas",[400]) + face("libre-caslon-text","CasT",[400],("normal","italic")) + face("schibsted-grotesk","Sch",[400,500,600])
V = {"personal": dict(bg=WINE, sky="#64132D", tint="#E9B9C7", city="Lagos", lat="6.5244", lon="3.3792",
        line="This is the sky over Lagos at ten tonight.<br>London gets the same moon.", pale="#FBF7F8", ac=WINE),
     "blatech": dict(bg=BLUE, sky="#12367F", tint="#BCD0F7", city="London", lat="51.5074", lon="-0.1278",
        line="This is the sky over London at nine tonight.<br>Lagos gets the same moon.", pale="#F6F8FD", ac=BLUE)}
CX, CY, R = 540, 548, 478

def sign(mark, dark, right=""):
    who = '<span style="font:600 27px Sch">Oludayo Oluwatosin</span>' if mark == "personal" else logo(50, dark)
    return f'<div class="a" style="left:80px;right:80px;bottom:54px;display:flex;justify-content:space-between;align-items:center;color:{"#fff" if dark else INK}">{who}<span style="font:400 24px/1.35 Sch;text-align:right;opacity:.75">{right}</span></div>'

def greeting(mark):
    v = V[mark]; o = ephem.Observer(); o.lat, o.lon, o.date = v["lat"], v["lon"], "2026/12/25 21:00"; o.pressure = 0
    lst, la = float(o.sidereal_time()), float(o.lat)
    def altaz(ra, dec):
        h = lst - ra; sa = math.sin(dec)*math.sin(la) + math.cos(dec)*math.cos(la)*math.cos(h); alt = math.asin(max(-1, min(1, sa)))
        return alt, math.atan2(-math.cos(dec)*math.sin(h), math.sin(dec)*math.cos(la) - math.cos(dec)*math.sin(la)*math.cos(h))
    def xy(alt, az):  # stereographic, zenith at centre, looking up: north at top, east on the left
        r = R*math.tan((math.pi/2-alt)/2); return CX - r*math.sin(az), CY - r*math.cos(az)
    rad = math.radians; s = []
    # Milky Way as stipple: density falls away from the galactic plane, thicker towards the galactic centre
    rnd = random.Random(25); gra, gde = rad(192.859), rad(27.128); cra, cde = rad(266.405), rad(-28.936)
    for _ in range(60000):
        rr, th = math.sqrt(rnd.random()), rnd.random()*2*math.pi; alt = math.pi/2 - 2*math.atan(rr); az = th
        dec = math.asin(math.sin(alt)*math.sin(la)+math.cos(alt)*math.cos(la)*math.cos(az)); h = math.atan2(-math.sin(az)*math.cos(alt), math.sin(alt)*math.cos(la)-math.cos(alt)*math.sin(la)*math.cos(az)); ra = lst-h
        gb = math.degrees(math.asin(math.sin(dec)*math.sin(gde)+math.cos(dec)*math.cos(gde)*math.cos(ra-gra)))
        cc = math.sin(dec)*math.sin(cde)+math.cos(dec)*math.cos(cde)*math.cos(ra-cra)
        if rnd.random() < .3*(1+.4*cc)*math.exp(-(gb/7.5)**2):
            x, y = xy(alt, az); s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="1.3" fill="{v["tint"]}" opacity=".5"/>')
    for ft in json.loads((SKY/"constellations.lines.json").read_text())["features"]:
        for ln in ft["geometry"]["coordinates"]:
            for p, q in zip(ln, ln[1:]):
                a, b = altaz(*map(rad, p)), altaz(*map(rad, q))
                if a[0] < -.05 and b[0] < -.05: continue
                (x0, y0), (x1, y1) = xy(*a), xy(*b); L = math.hypot(x1-x0, y1-y0)
                if L < 16: continue
                g = 6/L; s.append(f'<line x1="{x0+(x1-x0)*g:.1f}" y1="{y0+(y1-y0)*g:.1f}" x2="{x1-(x1-x0)*g:.1f}" y2="{y1-(y1-y0)*g:.1f}" stroke="{v["tint"]}" stroke-width="1.5" opacity=".6"/>')
    def spark(x, y, k):
        P = " ".join(f"{x+(k if i%2==0 else k*.17)*math.sin(i*math.pi/4):.1f},{y-(k if i%2==0 else k*.17)*math.cos(i*math.pi/4):.1f}" for i in range(8))
        return f'<polygon points="{P}" fill="#fff"/><circle cx="{x:.1f}" cy="{y:.1f}" r="{k*.3:.1f}" fill="#fff"/>'
    n = 0
    for ft in json.loads((SKY/"stars.6.json").read_text())["features"]:
        alt, az = altaz(*map(rad, ft["geometry"]["coordinates"])); m = ft["properties"]["mag"]
        if alt < 0: continue
        n += 1; x, y = xy(alt, az)
        s.append(spark(x, y, 24-6*m) if m < 1.3 else f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{max(.9, 5.2-.85*m):.1f}" fill="#fff" opacity="{min(1, 1.25-.12*m):.2f}"/>')
    lab = []
    def label(x, y, t, dx=0, dy=0, anchor="start"): lab.append(f'<text x="{x+dx:.0f}" y="{y+dy:.0f}" text-anchor="{anchor}" font-family="CasT" font-style="italic" font-size="26" fill="#fff" stroke="{v["sky"]}" stroke-width="7" paint-order="stroke">{t}</text>')
    for pn in ("Jupiter", "Saturn"):
        b = getattr(ephem, pn)(o)
        if b.alt > 0.03: x, y = xy(float(b.alt), float(b.az)); s.append(spark(x, y, 26 if pn == "Jupiter" else 19)); label(x, y, pn, *( (30, 26) if pn == "Jupiter" else (24, 10)))
    x, y = xy(*altaz(rad(83.0), rad(0))); label(x, y, "Orion", 78, 14)
    si = ephem.star("Sirius", o); x, y = xy(float(si.alt), float(si.az)); label(x, y, "Sirius", *((36, 6)))
    mo = ephem.Moon(o); mx, my = xy(float(mo.alt), float(mo.az)); r = 33
    su = ephem.Sun(o); vec = lambda b: (math.cos(b.alt)*math.sin(b.az), math.cos(b.alt)*math.cos(b.az), math.sin(b.alt))
    m3, s3 = vec(mo), vec(su); q = [m+.02*t for m, t in zip(m3, s3)]; qn = math.sqrt(sum(t*t for t in q)); q = [t/qn for t in q]
    qx, qy = xy(math.asin(q[2]), math.atan2(q[0], q[1])); rot = math.degrees(math.atan2(qy-my, qx-mx))  # bright limb faces the Sun
    k = 2*mo.phase/100-1
    s.append(f'<circle cx="{mx:.1f}" cy="{my:.1f}" r="{r+9}" fill="{v["sky"]}"/><g transform="translate({mx:.1f} {my:.1f}) rotate({rot:.1f})"><circle r="{r}" fill="{v["tint"]}" opacity=".35"/><path d="M0 {-r}A{r} {r} 0 0 1 0 {r}A{r*k:.1f} {r} 0 0 1 0 {-r}Z" fill="#fff"/></g>')
    label(mx, my, "Moon", 0, 76, "middle")
    ticks = "".join(f'<line x1="{CX+(R+10)*math.sin(rad(i)):.1f}" y1="{CY-(R+10)*math.cos(rad(i)):.1f}" x2="{CX+(R+(26 if i%10==0 else 17))*math.sin(rad(i)):.1f}" y2="{CY-(R+(26 if i%10==0 else 17))*math.cos(rad(i)):.1f}" stroke="{v["tint"]}" stroke-width="1.6"/>' for i in range(0, 360, 2))
    print(mark, "stars above horizon:", n, "moon", mo.alt, mo.phase, (round(mx), round(my)))
    svg = f'<svg class="a" style="left:0;top:0" width="1080" height="1350"><defs><clipPath id="c{mark}"><circle cx="{CX}" cy="{CY}" r="{R}"/></clipPath></defs><circle cx="{CX}" cy="{CY}" r="{R}" fill="{v["sky"]}"/><g clip-path="url(#c{mark})">{"".join(s)}{"".join(lab)}</g>{ticks}</svg>'
    return page("", f'''{svg}<h1 class="a" style="left:0;right:0;top:1048px;text-align:center;font:400 146px/1 Cas;letter-spacing:-.025em;color:#fff">Merry Christmas</h1>
    {sign(mark, True, v["line"])}'''.replace("opacity:.75", "opacity:1"), v["bg"])

def star14(cx, cy, r, c, bg):
    """A 14-pointed star, engraved: each point has one solid and one hatched facet (the star in the Nativity grotto has 14 points)."""
    fine = r > 80
    o = "" if not fine else "".join(f'<line x1="{cx+r*.5*math.sin(t):.1f}" y1="{cy-r*.5*math.cos(t):.1f}" x2="{cx+r*(.98 if j%2 else .8)*math.sin(t):.1f}" y2="{cy-r*(.98 if j%2 else .8)*math.cos(t):.1f}" stroke="{c}" stroke-width="1.3" opacity=".6"/>' for i in range(14) for j in range(1, 4) for t in [2*math.pi*(i+j/4)/14]); n = 14; ri = r*.36
    for i in range(n):
        a = 2*math.pi*i/n; h = math.pi/n; rr = r
        T = (cx+rr*math.sin(a), cy-rr*math.cos(a)); A = (cx+ri*math.sin(a-h), cy-ri*math.cos(a-h)); B = (cx+ri*math.sin(a+h), cy-ri*math.cos(a+h)); O = (cx, cy)
        o += f'<polygon points="{T[0]:.1f},{T[1]:.1f} {B[0]:.1f},{B[1]:.1f} {O[0]:.1f},{O[1]:.1f}" fill="{c}"/>'
        o += f'<path d="M{O[0]:.1f} {O[1]:.1f}L{A[0]:.1f} {A[1]:.1f}L{T[0]:.1f} {T[1]:.1f}Z" fill="{bg}" stroke="{c}" stroke-width="1.6" stroke-linejoin="round"/>'
        for k in range(1, 6 if fine else 1):
            t = k/6; o += f'<line x1="{O[0]+(A[0]-O[0])*t:.1f}" y1="{O[1]+(A[1]-O[1])*t:.1f}" x2="{O[0]+(T[0]-O[0])*t:.1f}" y2="{O[1]+(T[1]-O[1])*t:.1f}" stroke="{c}" stroke-width="1.2"/>'
    return o

def three(mark):
    v = V[mark]; c, bg = "#fff", v["sky"]; X, Y0, K = 288, 456, 25.6; o = ""
    s0 = dt.date(2026, 12, 25)
    for i in range(26):
        y = Y0+K*i; key = i in (0, 13, 25)
        o += f'<line x1="80" x2="{146 if key else 112}" y1="{y:.1f}" y2="{y:.1f}" stroke="{c}" stroke-width="{4 if key else 2.4}"/>'
    rows = [(0, "25 December", "Catholic and Protestant churches,<br>on the calendar most of us use."),
            (13, "7 January", "Orthodox churches. On the old<br>Julian calendar, it is 25 December."),
            (25, "19 January", "The Armenian Church. It keeps<br>6 January, on the same old calendar.")]
    t = ""
    for i, d, w in rows:
        y = Y0+K*i; o += star14(X, y, 132, c, bg)
        t += f'<div class="a" style="left:446px;top:{y-90:.0f}px;width:600px"><div style="font:400 92px/1 Cas;letter-spacing:-.025em;color:{c}">{d}</div><p style="font:400 32px/1.36 Sch;color:{v["tint"]};margin-top:12px">{w}</p></div>'
    return page("", f'''<svg class="a" style="left:0;top:0" width="1080" height="1350">{o}</svg>
    <h1 class="a" style="left:78px;top:62px;font:400 104px/1 Cas;letter-spacing:-.025em;color:#fff">In Bethlehem, Christmas<br>comes three times.</h1>{t}
    {sign(mark, True, "One line on the left for every day.<br>The two calendars are 13 days apart.")}''', bg)

def nights(lat, lon):
    """Hours from sunset to sunrise for each night of 2026, by evening date (computed)."""
    out = []
    for i in range(365):
        d = dt.date(2026, 1, 1)+dt.timedelta(i); o = ephem.Observer(); o.lat, o.lon = lat, lon
        o.date = ephem.Date(dt.datetime(d.year, d.month, d.day, 12)) - float(lon)/360
        a = o.next_setting(ephem.Sun()); o.date = a; out.append((o.next_rising(ephem.Sun())-a)*24)
    return out

def july(mark):
    """Every night of the year, London above and the Blue Mountains below: Christmas weather comes in July."""
    v = V[mark]; bg = v["sky"]; up, dn = nights("51.5074", "-0.1278"), nights("-33.7125", "150.3119"); M, G, H = 560, 25, 13.6; o = ""
    X = lambda i: 81.5+i*2.52; xm, ju = 358, 205
    assert dt.date(2026,1,1)+dt.timedelta(xm) == dt.date(2026,12,25) and dt.date(2026,1,1)+dt.timedelta(ju) == dt.date(2026,7,25)
    for i in range(365):
        for h, sgn, key in ((up[i], -1, xm), (dn[i], 1, ju)):
            on = i == key; y0 = M+sgn*G
            o += f'<line x1="{X(i):.1f}" x2="{X(i):.1f}" y1="{y0}" y2="{y0+sgn*h*H:.1f}" stroke="{"#fff" if on else v["tint"]}" stroke-width="{4 if on else 1.25}" opacity="{1 if on else .8}"/>'
    for m in range(1, 13): o += f'<text x="{X((dt.date(2026,m,15)-dt.date(2026,1,1)).days):.0f}" y="{M+9}" text-anchor="middle" font-family="CasT" font-style="italic" font-size="26" fill="{v["tint"]}">{dt.date(2026,m,1):%b}</text>'
    yb = M+G+dn[ju]*H; yt = M-G-up[xm]*H
    o += f'<circle cx="{X(xm):.0f}" cy="{yt:.0f}" r="52" fill="{bg}"/><circle cx="{X(ju):.0f}" cy="{yb+10:.0f}" r="62" fill="{bg}"/>' + star14(X(xm), yt, 50, "#fff", bg) + star14(X(ju), yb+10, 60, "#fff", bg)
    t = lambda x, y, w, a="start", f="600", c="#fff": f'<text x="{x:.0f}" y="{y:.0f}" text-anchor="{a}" font-family="Sch" font-weight="{f}" font-size="27" fill="{c}">{w}</text>'
    o += t(X(171), yt+92, "Nights in London", "middle") + t(X(xm)-70, yt+2, "25 December", "end") + t(80, yb+30, "Nights in the Blue Mountains") + t(X(ju)+80, yb+26, "25 July")
    cols = [("How it started", "The story goes that in 1980, Irish guests at a Blue Mountains hotel missed a cold Christmas. So the hotel cooked them one in winter."),
            ("Cape Town does it too", "Christmas is still 25 December. But in July, some restaurants and wine farms serve a Christmas dinner, just for the fun of it.")]
    c = "".join(f'<div><div style="font:400 50px/1.05 Cas;letter-spacing:-.015em;color:#fff;border-top:2px solid {v["tint"]};padding-top:18px">{a}</div><p style="font:400 28px/1.38 Sch;color:{v["tint"]};margin-top:12px">{b}</p></div>' for a, b in cols)
    print(mark, "nights 25 Dec London %.1f, 25 Jul Katoomba %.1f, 25 Dec Katoomba %.1f" % (up[xm], dn[ju], dn[xm]))
    return page("", f'''<svg class="a" style="left:0;top:0" width="1080" height="1350">{o}</svg>
    <h1 class="a" style="left:78px;top:58px;font:400 98px/1.02 Cas;letter-spacing:-.025em;color:#fff">Did you know Australia<br>has a second Christmas?</h1>
    <p class="a" style="left:80px;right:60px;top:868px;font:italic 400 32px/1.38 CasT;color:#fff">December is midsummer there. So when the cold nights<br>come, some people do it all again. It isn’t an official holiday.</p>
    <div class="a" style="left:80px;right:80px;top:988px;display:grid;grid-template-columns:1fr 1fr;gap:44px">{c}</div>
    {sign(mark, True, "One line for every night of 2026.")}''', bg)

def moon(cx, cy, r, lit, v, key):
    """A waning moon as seen from the north (lit on the left). lit is 0..1. The seas are stippled, positions approximate."""
    k = 2*lit-1; o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{v["bg"]}" opacity=".55"/><circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{v["tint"]}" stroke-width="1.6"/>'
    if lit > .003:
        o += f'<path d="M{cx} {cy-r}A{r} {r} 0 0 0 {cx} {cy+r}A{abs(r*k):.2f} {r} 0 0 {0 if k > 0 else 1} {cx} {cy-r}Z" fill="#fff"/>'
        seas = [(-.32,-.42,.30,.24),(.18,-.38,.19,.17),(.34,-.12,.24,.19),(.66,-.28,.11,.14),(.56,.10,.13,.19),(-.62,-.05,.22,.42),(-.18,.36,.22,.17),(-.46,.38,.13,.12),(.34,.22,.13,.10)]
        rnd = random.Random(7); n = 0
        while n < 1000:
            x, y = rnd.uniform(-1, 1), rnd.uniform(-1, 1)
            if x*x+y*y > .93: continue
            d = max((1-((x-a)/w)**2-((y-b)/h)**2) for a, b, w, h in seas)
            if d <= 0 or rnd.random() > .35+d: continue
            n += 1
            if x < k*math.sqrt(1-y*y)-.03: o += f'<circle cx="{cx+x*r:.1f}" cy="{cy+y*r:.1f}" r="1.5" fill="{v["tint"]}" opacity=".62"/>'
    return o

def twice(mark):
    """25 December to 7 January is exactly fourteen days: the real moon on each, from just past full to new."""
    v = V[mark]; bg = v["sky"]; o = ""; r = 55; ph = []
    for i in range(14):
        d = dt.date(2026, 12, 25)+dt.timedelta(i); m = ephem.Moon(ephem.Date(dt.datetime(d.year, d.month, d.day, 18))); lit = m.phase/100; ph.append(round(m.phase, 1))
        x, y = 80+r+14+(i%7)*(920-2*r-28)/6, 446+(i//7)*206; key = i in (0, 13)
        o += star14(x, y, 74, "#fff", bg) if key else moon(round(x, 1), y, r-7, lit, v, key)
        o += f'<text x="{x:.0f}" y="{y+r+(50 if key else 38)}" text-anchor="middle" font-family="Sch" font-weight="{600 if key else 400}" font-size="{30 if key else 25}" fill="{"#fff" if key else v["tint"]}">{d.day} {d:%b}</text>'
        if key: o += f'<text x="{80 if i == 0 else 1000}" y="{y-94 if i == 0 else y+r+92}" text-anchor="{"start" if i == 0 else "end"}" font-family="CasT" font-style="italic" font-size="36" fill="#fff">{"Christmas Day" if i == 0 else "Christmas Day, again"}</text>'
    print(mark, "moon % lit at 18:00 UTC:", ph, "new moon", ephem.next_new_moon("2027/1/1"))
    cols = [("Belarus", "Catholic Christmas and Orthodox Christmas are both days off."), ("Moldova", "7 January was the holiday. 25 December was added in 2013."), ("Eritrea", "The same two dates, and both are public holidays.")]
    c = "".join(f'<div><div style="font:400 50px/1.05 Cas;letter-spacing:-.015em;color:#fff;border-top:2px solid {v["tint"]};padding-top:18px">{a}</div><p style="font:400 27px/1.38 Sch;color:{v["tint"]};margin-top:12px">{b}</p></div>' for a, b in cols)
    return page("", f'''<svg class="a" style="left:0;top:0" width="1080" height="1350">{o}</svg>
    <h1 class="a" style="left:78px;top:58px;font:400 104px/1 Cas;letter-spacing:-.025em;color:#fff">Some countries get<br>Christmas off twice.</h1>
    <p class="a" style="left:80px;right:60px;top:836px;font:400 31px/1.42 Sch;color:#fff">Some churches there celebrate on 25 December. Others follow<br>an older calendar, so their Christmas falls on 7 January.</p>
    <div class="a" style="left:80px;right:80px;top:972px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:38px">{c}</div>
    {sign(mark, True, "In between: 12 nights, with the real moon for each.")}''', bg)

if __name__ == "__main__":
    (HERE/"out").mkdir(exist_ok=True)
    with sync_playwright() as pw:
        b = pw.chromium.launch()
        for name, f in (("greeting", greeting), ("three", three), ("july", july), ("twice", twice)):
            for mark in V:
                pg = b.new_page(viewport=dict(width=1080, height=1350)); pg.set_content(doc([f(mark)], F)); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(300)
                pg.locator("section").screenshot(path=str(HERE/f"out/xmas-{name}-{mark}.png"))
        b.close()
    ims = [Image.open(HERE/f"out/xmas-{n}-{m}.png").convert("RGB") for n in ("greeting", "three", "july", "twice") for m in V]
    W = Image.new("RGB", (2200, 5520), "#888"); [W.paste(im, ((i%2)*1120, (i//2)*1390)) for i, im in enumerate(ims)]; W.save(HERE/"out/xmas-sheet.png")
