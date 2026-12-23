import base64, pathlib
HERE=pathlib.Path(__file__).resolve().parent
REPO=HERE.parent.parent
BLUE,WINE,INK,PAPER,MID,WHITE="#1B4FBF","#8E1F42","#1D1D1F","#F5F5F7","#0B0D14","#FFFFFF"
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
LOGO=b64(REPO/"assets/blatech-logo.png"); LOGOW=b64(REPO/"assets/blatech-logo-white.png")
def face(pkg,name,weights,styles=("normal",)):
    out=""
    for w in weights:
        for st in styles:
            f=REPO/f"assets/fonts/{pkg}-latin-{w}-{st}.woff2"
            if f.exists(): out+=f"@font-face{{font-family:'{name}';font-weight:{w};font-style:{st};src:url(data:font/woff2;base64,{b64(f)})}}"
            else: print("missing",f.name)
    return out
def logo(h=64,white=False): return f'<img src="data:image/png;base64,{LOGOW if white else LOGO}" style="height:{h}px;display:block">'
def me(fg=INK,bg=WHITE,font="inherit",size=28):
    return f'<div style="display:flex;align-items:center;gap:14px;font-family:{font};font-size:{size}px;font-weight:600;color:{fg}"><span style="width:58px;height:58px;border-radius:50%;background:{fg};color:{bg};display:flex;align-items:center;justify-content:center;font-size:20px;font-weight:700">O.O.</span>Oludayo Oluwatosin</div>'
def page(css,body,bg): return f'<section style="background:{bg}"><style>{css}</style>{body}</section>'
def doc(sections,fonts): return f'<!doctype html><html lang="en-GB"><meta charset="utf-8"><style>{fonts}*{{margin:0;padding:0;box-sizing:border-box}}@page{{size:1080px 1350px;margin:0}}body{{width:1080px;-webkit-font-smoothing:antialiased}}section{{position:relative;width:1080px;height:1350px;overflow:hidden;break-after:page}}.a{{position:absolute}}</style><body>{"".join(sections)}</body></html>'
