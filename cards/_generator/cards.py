"""One-idea word cards: every word gets its own layout. See README.md here and claude/voice-and-style-guide.md in the project.
Usage: python3 cards.py [name ...]  -> out/<name>.png, and prints edge/overlap warnings (deliberate ones: slm, retry, tight line heights)."""
import sys
from lib import *
from playwright.sync_api import sync_playwright
def slm(m):
    F=face("bricolage-grotesque","Bri",[400,500,600,800])
    b=f'''<div class="a" style="left:-22px;top:-34px;font:800 470px/0.75 Bri;letter-spacing:-.04em;color:{WHITE};white-space:nowrap;-webkit-text-stroke:18px {BLUE};paint-order:stroke fill">Large<br>language<br>model</div>
    <div class="a" style="left:0;right:0;bottom:0;height:338px;background:{WINE}"></div>
    <div class="a" style="left:56px;right:56px;bottom:52px;color:#fff;font-family:Bri">
      <div style="display:flex;justify-content:space-between;align-items:flex-end;gap:20px">
       <div style="width:610px"><div style="font:800 54px/1 Bri;letter-spacing:-.02em">Small language model</div>
       <p style="font:500 31px/1.32 Bri;margin-top:18px">Fits. Costs less, answers faster, can often run on modest hardware. Weaker on complex work, so give it a narrow job.</p></div>
       <div style="white-space:nowrap">{me(WHITE,WINE,"Bri",25)}</div></div></div>'''
    return doc([page("",b,BLUE)],F)
def grounding(m):
    F=face("newsreader","New",[400,500,600],("normal","italic"))
    sup=lambda n,c:f'<sup style="font-size:.5em;line-height:0;vertical-align:.62em;color:{c};font-weight:600;margin-left:3px">{n}</sup>'
    b=f'''<div class="a" style="left:84px;right:84px;top:76px;font-family:New;color:{INK}">
      <p style="font:italic 400 36px/1.3 New;color:#5B5B60">You ask the policy assistant: can I carry over my leave?</p>
      <p style="font:400 82px/1.18 New;letter-spacing:-.015em;margin-top:38px">You can carry over five days.{sup(1,BLUE)} Your line manager must agree it first.{sup(2,BLUE)} <span style="color:{WINE};text-decoration:underline;text-decoration-style:wavy;text-decoration-thickness:3px;text-underline-offset:12px">Anything left is paid in April.</span></p>
      <div style="width:230px;height:2px;background:{INK};margin:46px 0 26px"></div>
      <div style="font:400 37px/1.35 New;display:grid;grid-template-columns:42px 1fr;row-gap:10px">
        <span style="color:{BLUE};font-weight:600">1</span><span>Leave policy, section 4.2</span>
        <span style="color:{BLUE};font-weight:600">2</span><span>Leave policy, section 4.5</span>
        <span style="color:{WINE};font-weight:600">?</span><span style="color:{WINE}">No source given. Check before you book anything.</span></div></div>
    <div class="a" style="left:0;right:0;bottom:0;height:400px;background:{BLUE};color:#fff;padding:52px 84px">
      <h1 style="font:500 82px/1 New;letter-spacing:-.025em">Grounding and citations</h1>
      <p style="font:400 35px/1.34 New;margin-top:20px;width:880px">Tying an AI answer to sources you can open, and showing which source backs which claim.</p>
      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:34px">{me(WHITE,BLUE,"New",29)}<span style="font:italic 400 27px New">The policy is made up.</span></div></div>'''
    return doc([page("",b,WHITE)],F)
def observability(m):
    F=face("spline-sans-mono","Mono",[400,500,700])+face("nanum-pen-script","Pen",[400])
    bands="".join(f'<div class="a" style="left:78px;right:78px;top:{y}px;height:75px;background:#E4ECFA"></div>' for y in range(0,1350,150))
    holes="".join(f'<div class="a" style="{s}:24px;top:{y}px;width:30px;height:30px;border-radius:50%;background:#C9CDD6"></div>' for y in range(22,1350,75) for s in ("left","right"))
    perf="".join(f'<div class="a" style="{s}:77px;top:0;bottom:0;border-left:2px dashed #C3C7D1"></div>' for s in ("left","right"))
    log=[("09:14:02","permit form sent"),("09:14:02","applicant checked"),("09:14:03","address lookup: asked"),("09:14:43","address lookup: answered"),("09:14:44","fee worked out"),("09:14:45","application saved")]
    rows="".join(f'<div style="height:75px;line-height:75px;white-space:pre"><span style="color:#6A7080">{a}</span>  {t}</div>' for a,t in log)
    b=f'''{bands}{holes}{perf}
    <div class="a" style="left:116px;top:70px;font:700 126px/150px Mono;letter-spacing:-.075em;color:{INK}">Observability</div>
    <div class="a" style="left:122px;top:225px;width:830px;font:400 36px/50px Mono;letter-spacing:-.03em;color:{INK}">How well you can tell what is going on inside a running system from what it records.</div>
    <div class="a" style="left:122px;top:525px;font:500 40px Mono;letter-spacing:-.03em;color:{INK}">{rows}</div>
    <svg class="a" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="{WINE}" stroke-width="7" stroke-linecap="round" stroke-linejoin="round">
      <path d="M500 690 C300 672 94 680 92 752 C90 826 330 834 540 830 C780 826 962 822 960 752 C958 684 700 676 420 684"/><path d="M930 800 C968 860 940 930 880 978"/><path d="M924 976 L878 981 L882 934"/></svg>
    <div class="a" style="left:262px;top:1012px;font:400 104px/.8 Pen;color:{WINE};transform:rotate(-3deg);white-space:nowrap">40 seconds, waiting<br>for one address!</div>
    <div class="a" style="left:122px;top:450px;font:400 36px/75px Mono;letter-spacing:-.03em;color:{INK}">Users just said: “the form is slow”</div>
    <div class="a" style="left:122px;right:122px;bottom:46px;display:flex;justify-content:space-between;align-items:center">{me(INK,WHITE,"Mono",25)}<span style="font:400 23px Mono;letter-spacing:-.03em;color:#555B69">made-up log</span></div>'''
    return doc([page("",b,"#FBFCFE")],F)
def retry(m):
    F=face("young-serif","You",[400])+face("schibsted-grotesk","Sch",[400,500,600])
    ys=[205,335,595,1115]; w=["Try.","Try again.","Try again.","Try again."]
    t="".join(f'<div class="a" style="left:64px;top:{y-122}px;font:400 138px/138px You;letter-spacing:-.03em;color:#fff;white-space:nowrap">{s}</div>' for y,s in zip(ys,w))
    br=""
    for (a,c),l in zip([(205,335),(335,595),(595,1115)],["1 second","2 seconds","4 seconds"]):
        mid=(a+c)/2-44
        br+=f'<path d="M868 {a-30} H886 V{c-58} H868"/>'
        t+=f'<div class="a" style="left:904px;top:{mid-20}px;font:600 29px/40px Sch;color:#fff;white-space:nowrap">{l}</div>'
    b=f'''{t}<svg class="a" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="#fff" stroke-width="3">{br}</svg>
    <div class="a" style="left:70px;top:668px;width:730px;color:#fff;font-family:Sch">
      <h1 style="font:600 46px/1.1 Sch;letter-spacing:-.02em">Retry with exponential backoff</h1>
      <p style="font:400 36px/1.4 Sch;margin-top:18px">When a request fails, wait before trying again, and wait longer each time. A struggling service gets room to recover.</p></div>
    <div class="a" style="left:70px;right:64px;bottom:44px;display:flex;justify-content:space-between;align-items:flex-end;color:#fff"><p style="font:500 30px/1.35 Sch">“We couldn’t take your payment.<br>Please try later.”</p>{logo(62,True)}</div>'''
    return doc([page("",b,WINE)],F)
def overfit(m):
    F=face("familjen-grotesk","Fam",[400,500,600,700])
    def row(y,h,bg,fg,name,d,a,c):
        return f'''<div class="a" style="left:0;right:0;top:{y}px;height:{h}px;background:{bg};color:{fg}">
        <div class="a" style="left:60px;top:44px;width:400px"><div style="font:700 47px/1.05 Fam;letter-spacing:-.025em">{name}</div><p style="font:500 31px/1.3 Fam;margin-top:14px">{d}</p></div>
        <div class="a" style="left:440px;width:300px;top:50%;transform:translateY(-50%);text-align:center;font:700 236px/.8 Fam;letter-spacing:-.07em">{a}</div>
        <div class="a" style="left:770px;width:280px;top:50%;transform:translateY(-50%);text-align:center;font:700 236px/.8 Fam;letter-spacing:-.07em">{c}</div></div>'''
    b=f'''<div class="a" style="left:60px;top:58px;font:700 36px/1.1 Fam;color:{INK};width:380px">Three students,<br>marks out of 10</div>
    <div class="a" style="left:440px;width:300px;top:58px;text-align:center;font:700 36px/1.1 Fam;color:{INK}">Past<br>paper</div><div class="a" style="left:770px;width:280px;top:58px;text-align:center;font:700 36px/1.1 Fam;color:{INK}">New<br>paper</div>
    {row(172,270,"#DCE6FA",INK,"Underfitting","Too simple to catch the pattern.","4","4")}
    {row(442,270,BLUE,WHITE,"A good fit","Learned how it works.","8","8")}
    {row(712,370,WINE,WHITE,"Overfitting","Memorised the past papers. Lost when the questions change.","10","3")}
    <div class="a" style="left:60px;right:60px;top:1116px;color:{INK}"><p style="font:600 45px/1.16 Fam;letter-spacing:-.02em">When a supplier shows you a near-perfect AI model, ask for its marks on the new paper.</p></div>
    <div class="a" style="left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;align-items:center">{logo(60)}<span style="font:500 26px Fam;color:#5B5B60">Made-up marks</span></div>'''
    return doc([page("",b,WHITE)],F)
def failure(m):
    F=face("big-shoulders-display","Big",[500,600,800])+face("schibsted-grotesk","Sch",[400,500,600])
    wall="".join(['<span>Where’s my repair?</span>']*41)
    b=f'''<div class="a" style="left:0;right:0;top:0;height:592px;background:{WINE}"></div>
    <div class="a" style="left:60px;right:0;top:24px;height:550px;color:#fff;font:800 43px/39px Big;letter-spacing:0;white-space:nowrap;display:grid;grid-template-columns:repeat(3,1fr);align-content:start">{wall}</div>
    <div class="a" style="left:60px;right:60px;top:626px;color:{INK}">
      <p style="font:500 36px/1.36 Sch">Out of every 100 calls, 41 were people asking about a repair they had already reported.</p>
      <h1 style="font:800 172px/.9 Big;letter-spacing:-.015em;white-space:nowrap;margin-top:36px;color:{WINE}">Failure demand</h1>
      <p style="font:400 35px/1.4 Sch;margin-top:30px">Work that only exists because something wasn’t done, or wasn’t done right, the first time.</p>
      <p style="font:600 35px/1.4 Sch;margin-top:24px">More call handlers won’t fix it. A text confirming the appointment might.</p></div>
    <div class="a" style="left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;align-items:center">{logo(60)}<span style="font:400 24px/1.3 Sch;color:#5B5B60;text-align:right">Term: John Seddon. The calls are made up.</span></div>'''
    return doc([page("",b,WHITE)],F)
def corr(m):
    F=face("schibsted-grotesk","Sch",[400,500,600,700])+face("newsreader","New",[400,500],("normal","italic"))+face("spline-sans-mono","Mono",[400,500,700])
    X=590
    def strip(y,h,bg,fg,font,where,txt,code,extra=""):
        return f'''<div class="a" style="left:0;right:0;top:{y}px;height:{h}px;background:{bg};color:{fg};font-family:{font}">
        <div class="a" style="left:60px;top:42px;width:480px"><div style="font-size:29px;opacity:.75">{where}</div><p style="font-size:41px;line-height:1.22;margin-top:14px;{extra}">{txt}</p></div></div>'''
    codes="".join(f'<div class="a" style="left:{X}px;width:490px;top:{y}px;height:286px;display:flex;align-items:center;justify-content:center;font:{f};color:#fff">7F3A</div>' for y,f in [(0,"700 168px Sch"),(286,"500 166px New"),(572,"700 160px Mono")])
    b=f'''{strip(0,286,"#E9EEF9",INK,"Sch","The web form","Thanks, we’ve got your application.","")}
    {strip(286,286,WHITE,INK,"New","The application record","Received. Passed on for payment.","","font-style:italic;")}
    {strip(572,286,INK,WHITE,"Mono","The payment log","card payment FAILED","","letter-spacing:-.04em;")}
    <div class="a" style="left:{X}px;width:490px;top:0;height:858px;background:{BLUE}"></div>{codes}
    <div class="a" style="left:60px;right:60px;top:908px;color:{INK};font-family:Sch"><h1 style="font:700 112px/1 Sch;letter-spacing:-.045em">Correlation ID</h1>
      <p style="font:400 36px/1.38 Sch;margin-top:24px">One reference that follows a request through every system it touches. When something breaks, it’s the first thing to search for.</p></div>
    <div class="a" style="left:60px;right:60px;bottom:42px;display:flex;justify-content:space-between;align-items:center">{me(INK,WHITE,"Sch",26)}<span style="font:400 25px Sch;color:#5B5B60">Made-up reference</span></div>'''
    return doc([page("",b,PAPER)],F)
def play(m):
    F=face("libre-caslon-text","Cas",[400,700],("normal","italic"))+face("libre-caslon-display","CasD",[400])
    N=lambda s:f'<span style="font:700 27px Cas;letter-spacing:.09em;color:{BLUE}">{s}</span>'
    foot=lambda n,w=False:f'<div class="a" style="left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font:400 26px Cas;color:{WHITE if w else "#5B5B60"}">{logo(58,w)}<span>{n}</span></div>'
    note=lambda t,l,w,s="":f'<div class="a" style="left:716px;top:{t}px;width:300px;font:italic 400 33px/1.4 Cas;color:{WINE};{s}">{l}</div>'
    P=[]
    P.append(page("",f'''<div class="a" style="left:80px;right:60px;top:92px;color:#fff"><p style="font:italic 400 34px Cas">An interview, in two takes</p>
      <h1 style="font:400 182px/1.0 CasD;white-space:nowrap;letter-spacing:-.025em;margin-top:56px;text-indent:-.36em">“Tell me about<br>a time you<br>disagreed with<br>a stakeholder.”</h1></div>
      <p class="a" style="left:80px;bottom:150px;font:italic 400 36px Cas;color:#fff">(The room goes quiet.)</p>{foot("Swipe",True)}''',BLUE))
    line=lambda who,t:f'<div style="margin-top:56px">{N(who)}<p style="font:400 50px/1.36 Cas;margin-top:12px">{t}</p></div>'
    P.append(page("",f'''<div class="a" style="left:80px;top:88px;width:580px;color:{INK}"><h2 style="font:400 88px/1 CasD">Take one</h2>
      {line("INTERVIEWER","Tell me about a time you disagreed with a stakeholder.")}{line("YOU","I don’t really have conflicts. I get on with everyone.")}
      <p style="font:italic 400 46px/1.4 Cas;margin-top:64px;color:#5B5B60">(The interviewer nods, and writes nothing down.)</p></div>
      <div class="a" style="left:690px;top:574px;height:412px;border-left:3px solid {WINE}"></div>
      {note(574,"It sounds nice. But every analyst disagrees with someone, so it’s hard to believe. And they asked because they wanted to see your judgement.",300)}
      {foot("2")}''',WHITE))
    sp=lambda t:f'<p style="font:400 36px/1.45 Cas;margin-top:26px">{t}</p>'
    P.append(page("",f'''<div class="a" style="left:80px;top:88px;width:580px;color:{INK}"><h2 style="font:400 88px/1 CasD">Take two</h2><div style="margin-top:40px">{N("YOU")}</div>
      <div id="s1">{sp("Housing wanted the new repairs app live in December, without the address check. I owned the requirements, and I thought dropping it would cost us more than it saved.").replace("26px","8px",1)}</div>
      <div id="s2">{sp("So I asked why December. It was winter demand, which was fair.")}</div>
      <div id="s3">{sp("Then I showed them three months of failed visits to wrong addresses, and offered a lighter check instead.")}</div>
      <div id="s4">{sp("We went live on time with the lighter check, and agreed to review it after a month. We still work well together.")}</div></div>
      <div class="a n" data-for="s1">Straight to the disagreement.</div><div class="a n" data-for="s2">Their reason, before yours.</div><div class="a n" data-for="s3">Evidence, then a way out for both of you.</div><div class="a n" data-for="s4">Nobody had to lose.</div>
      <div class="a" style="left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font:400 26px Cas;color:#5B5B60">{logo(58)}<span style="font-style:italic">Made-up answer. Use a true one.</span><span>3</span></div>''',WHITE).replace("<style></style>",f"<style>.n{{left:706px;width:300px;font:italic 400 29px/1.4 Cas;color:{WINE};border-left:3px solid {WINE};padding-left:22px}}</style>"))
    bl=lambda w:f'<span style="display:inline-block;width:{w}px;border-bottom:3px solid {INK};height:1em;vertical-align:-6px"></span>'
    ql=lambda t:f'<p style="font:400 41px/1.75 Cas;margin-top:20px">{t}</p>'
    P.append(page("",f'''<div class="a" style="left:80px;right:80px;top:88px;color:{INK}"><h2 style="font:400 88px/1 CasD">Your lines</h2><div style="margin-top:36px">{N("YOU")}</div>
      {ql(f"They wanted {bl(620)}<br>because {bl(700)}.")}{ql(f"I was worried that {bl(520)}.")}{ql(f"So I showed them {bl(530)}<br>and offered {bl(620)}.")}{ql(f"In the end {bl(660)},<br>and we {bl(730)}.")}</div>
      <div class="a" style="left:80px;right:80px;bottom:150px;font:italic 400 36px/1.45 Cas;color:{WINE}">(Fill it in with something that really happened. Say it out loud twice before the interview.)</div>
      <div class="a" style="left:80px;right:80px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font:400 24px Cas;color:#5B5B60">{logo(58)}<span>Structure: STAR method, DDI, 1974</span><span>4</span></div>''',WHITE))
    return doc(P,F)

def cot(m):
    F=face("space-grotesk","SG",[400,500,700])+face("instrument-serif","IS",[400],("normal","italic"))
    T=["#E4ECFA","#C3D3F2","#8FAAE6",BLUE]
    def step(i,x,y,h,fg,n,label,calc,res):
        return f'''<div class="a" style="left:{x}px;right:0;top:{y}px;height:{h}px;background:{T[i]};color:{fg}">
        <div class="a" style="left:34px;top:0;bottom:0;display:flex;align-items:center;font:400 130px/1 IS;font-style:italic;letter-spacing:-.02em">{n}</div>
        <div class="a" style="left:116px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"><div style="font:500 30px/1.2 SG;opacity:.8">{label}</div><div style="font:700 56px/1.1 SG;letter-spacing:-.03em;margin-top:6px;white-space:nowrap">{calc}<span style="margin:0 .25em">=</span>{res}</div></div></div>'''
    H=178; y0=250
    b=f'''<div class="a" style="left:60px;right:60px;top:52px;color:{INK}"><div style="font:500 27px/1 SG;color:#5B5B60;letter-spacing:.02em">A made-up question</div>
      <p style="font:500 45px/1.2 SG;letter-spacing:-.025em;margin-top:14px">Four cinema tickets at £8.50 and two drinks at £3. How much change from £50?</p></div>
    {step(0,0,y0,H,INK,1,"Tickets","4 × £8.50","£34")}
    {step(1,190,y0+H,H,INK,2,"Drinks","2 × £3","£6")}
    {step(2,380,y0+2*H,H,INK,3,"Total","£34 + £6","£40")}
    <div class="a" style="left:570px;right:0;top:{y0+3*H}px;height:{H}px;background:{BLUE};color:#fff">
        <div class="a" style="left:34px;top:0;bottom:0;display:flex;align-items:center;font:italic 400 130px/1 IS">4</div>
        <div class="a" style="left:116px;top:0;bottom:0;display:flex;flex-direction:column;justify-content:center"><div style="font:500 30px/1.2 SG;opacity:.85">Change: £50 − £40</div><div style="font:700 112px/.95 SG;letter-spacing:-.05em;margin-top:2px">£10</div></div></div>
    <div class="a" style="left:60px;top:{y0+3*H+22}px;width:480px;color:{WINE}"><div style="font:italic 400 38px/1.2 IS;color:{WINE}">Straight to the answer</div><div style="font:700 104px/1 SG;letter-spacing:-.02em;margin-top:4px;">£15?</div></div>
    <svg class="a" style="left:0;top:0" width="1080" height="1350" fill="none" stroke="{WINE}" stroke-width="9" stroke-linecap="round"><path d="M52 950 C150 925 250 892 352 858"/></svg>
    <div class="a" style="left:60px;top:{y0+2*H+30}px;width:300px;font:italic 400 34px/1.3 IS;color:{INK}">Without the steps, calculations and logic often go wrong.</div>
    <div class="a" style="left:0;right:0;bottom:0;height:{1350-(y0+4*H)}px;background:{INK};color:#fff">
      <h1 class="a" style="left:60px;top:34px;font:400 104px/.92 IS;letter-spacing:-.02em;white-space:nowrap">Chain-of-thought<br>prompting</h1>
      <p class="a" style="left:60px;top:250px;width:640px;font:400 32px/1.36 SG">Asking an AI model to write out its steps before it gives the final answer.</p>
      <div class="a" style="left:690px;right:60px;bottom:46px;display:flex;justify-content:flex-end">{me("#fff",INK,"SG",25)}</div></div>'''
    return doc([page("",b,PAPER)],F)

def slm2(m):
    F=face("libre-caslon-display","CasD",[400])+face("schibsted-grotesk","Sch",[400,500,600,700])
    W="#fff"
    b=f'''<div class="a" style="left:0;top:0;width:1080px;height:900px;background:{BLUE}"></div>
    <div class="a" style="left:0;top:440px;width:520px;height:460px;background:{WINE}"></div>
    <div class="a" style="left:60px;top:54px;font:400 76px/1 CasD;color:{W};letter-spacing:-.01em">Large language model</div>
    <div class="a" style="left:60px;top:148px;width:520px;font:500 30px/1.3 Sch;color:#DCE6FA">Copes with the complex, many-step jobs. Costs more to run.</div>
    <div class="a" style="left:380px;top:290px;width:640px;height:400px;border:5px dashed {W}"></div>
    <div class="a" style="left:566px;top:322px;width:410px;font:600 38px/1.15 Sch;color:{W}">A complex job<span style="display:block;font:400 30px/1.3 Sch;margin-top:10px;color:#DCE6FA">Bigger than the small model can take on.</span></div>
    <div class="a" style="left:48px;top:476px;width:320px;font:400 54px/1.02 CasD;color:{W}">Small<br>language model</div>
    <div class="a" style="left:48px;top:726px;width:170px;height:130px;border:5px solid {W}"></div>
    <div class="a" style="left:244px;top:728px;width:250px;font:600 32px/1.2 Sch;color:{W}">Sorting support tickets<span style="display:block;font:400 28px/1.3 Sch;margin-top:8px;color:#F3D3DD">Fits nicely.</span></div>
    <div class="a" style="left:60px;right:60px;top:950px;color:{INK}">
      <p style="font:600 46px/1.2 Sch;letter-spacing:-.02em;width:960px">A language model much smaller than a large one: cheaper and faster to run, often on modest hardware.</p>
      <p style="font:400 37px/1.38 Sch;margin-top:20px;width:900px;color:#3A3A3F">The catch is the hard jobs. Give it a narrow one.</p></div>
    <div class="a" style="left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;align-items:center">{logo(60)}<span style="font:400 24px Sch;color:#5B5B60">Shapes are made up, not to scale.</span></div>'''
    return doc([page("",b,PAPER)],F)

def breaker(m):
    F=face("bricolage-grotesque","Bri",[500,600,800])+face("jetbrains-mono","JB",[400,500])
    # made-up calls: (label, seconds waited, kind)
    calls=[("answered, 1 second",1,"ok")]+[("answered",1,"ok")]*2+[("no reply, 10 seconds",10,"bad")]+[("no reply",10,"bad")]*4+[("stopped at once",0.12,"stop")]*5+[("test call",1,"test"),("answered",1,"ok"),("answered",1,"ok")]
    x0,top,rh=150,150,44; scale=58
    rows=""; 
    for i,(lab,sec,k) in enumerate(calls):
        y=top+i*rh
        col={"ok":BLUE,"bad":WINE,"stop":INK,"test":BLUE}[k]
        w=max(sec*scale,7)
        st=f"background:{col}" if k!="test" else f"background:repeating-linear-gradient(90deg,{BLUE} 0 6px,#fff 6px 12px)"
        rows+=f'<div class="a" style="left:60px;top:{y}px;width:70px;font:500 25px/{rh-8}px JB;color:#5B5B60;text-align:right">{i+1}</div>'
        rows+=f'<div class="a" style="left:{x0}px;top:{y}px;width:{w}px;height:{rh-8}px;{st}"></div>'
        lx=x0+w+16
        rows+=f'<div class="a" style="left:{lx}px;top:{y}px;font:400 25px/{rh-8}px JB;color:{col if k!="test" else BLUE};white-space:nowrap">{lab}</div>'
    # threshold and bracket annotations
    y_open=top+8*rh-4
    b=f'''<div class="a" style="left:60px;top:44px;width:960px;font:500 25px/1.3 JB;color:#5B5B60">Made-up calls to an address lookup. Bar length: how long the form waited.</div>
    {rows}
    <div class="a" style="left:0;right:0;top:{y_open}px;height:0;border-top:4px solid {WINE}"></div>
    <div class="a" style="left:{x0+390}px;top:{top-2}px;width:560px;font:600 36px/1.12 Bri;color:{WINE};letter-spacing:-.01em">Five failures in a row.<br>The breaker trips.</div>
    <div class="a" style="left:{x0+400}px;top:{top+8*rh+16}px;width:500px;font:600 31px/1.2 Bri;color:{INK}">No call is made. The form lets people type the address instead.</div>
    <div class="a" style="left:{x0+400}px;top:{top+13*rh+2}px;width:500px;font:600 29px/1.2 Bri;color:{BLUE}">One test, then back to normal.</div>
    <div class="a" style="left:60px;right:60px;top:{top+16*rh+44}px;color:{INK}">
      <h1 style="font:800 128px/.9 Bri;letter-spacing:-.04em">Circuit breaker</h1>
      <p style="font:500 35px/1.34 Bri;margin-top:22px;width:900px">Stop calling a failing service once it keeps failing, give an answer straight away, and test now and then to see if it has recovered.</p></div>
    <div class="a" style="left:60px;right:60px;bottom:40px;display:flex;justify-content:space-between;align-items:center">{logo(60)}<span style="font:400 24px JB;color:#5B5B60">Numbers are made up.</span></div>'''
    return doc([page("",b,WHITE)],F)

def ticks(m):
    F=face("instrument-serif","IS",[400],("normal","italic"))+face("space-grotesk","SG",[400,500,700])
    X0,X1=60,1020; n=64; step=(X1-X0)/n
    dense="".join(f'<div class="a" style="left:{X0+i*step+2:.1f}px;top:0;width:{step-4:.1f}px;height:100%;background:{WINE}"></div>' for i in range(n))
    at=[0,1,3,7,15,31,63]
    sparse="".join(f'<div class="a" style="left:{X0+t*step+2:.1f}px;top:0;width:{step-4:.1f}px;height:100%;background:{BLUE}"></div>' for t in at)
    gaps=""
    for a,c,l in [(0,1,"1"),(1,3,"2"),(3,7,"4"),(7,15,"8"),(15,31,"16"),(31,63,"32")]:
        mid=X0+(a+c)/2*step+step/2
        gaps+=f'<div class="a" style="left:{mid-30:.1f}px;width:60px;top:8px;text-align:center;font:500 29px/1 SG;color:{BLUE}">{l}</div>'
    ruler="".join(f'<div class="a" style="left:{X0+t*step+step/2-1:.1f}px;top:0;height:{14 if t%16 else 24}px;border-left:2px solid {INK}"></div>' for t in range(0,64,4))
    lab="".join(f'<div class="a" style="left:{X0+t*step+step/2-30:.1f}px;width:60px;text-align:center;top:30px;font:500 25px/1 SG;color:{INK}">{t}</div>' for t in (0,16,32,48,63))
    b=f'''<div class="a" style="left:60px;top:46px;width:960px;font:italic 400 40px/1.2 IS;color:#5B5B60">A payment fails. The app tries again. Here are the next 64 seconds, tries marked in colour.</div>
    <div class="a" style="left:0;right:0;top:150px;height:350px">{dense}</div>
    <div class="a" style="left:60px;top:516px;font:700 120px/1 SG;letter-spacing:-.05em;color:{WINE}">64 tries</div>
    <div class="a" style="left:60px;top:650px;font:500 33px/1.2 SG;color:{INK}">Straight away, every second.</div>
    <div class="a" style="left:0;right:0;top:760px;height:190px;background:#EEF1F8">{sparse}</div>
    <div class="a" style="left:0;right:0;top:760px;height:0">{gaps.replace("top:8px","top:-34px")}</div>
    <div class="a" style="left:0;right:0;top:958px;height:60px">{ruler}{lab}</div>
    <div class="a" style="left:60px;top:1034px;font:700 120px/1 SG;letter-spacing:-.05em;color:{BLUE}">7 tries</div>
    <div class="a" style="left:430px;top:1058px;width:590px;font:500 31px/1.25 SG;color:{INK}">Each wait twice as long as the last. The service gets room to recover.</div>
    <div class="a" style="left:60px;top:1176px;font:italic 400 70px/1 IS;color:{INK}">Retry with exponential backoff</div>
    <div class="a" style="left:60px;right:60px;bottom:30px;display:flex;justify-content:space-between;align-items:center">{me(INK,WHITE,"SG",24)}<span style="font:400 23px SG;color:#5B5B60">Seconds are made up.</span></div>'''
    return doc([page("",b,WHITE)],F)
ALL=dict(breaker=breaker,ticks=ticks,slm2=slm2,cot=cot,slm=slm,grounding=grounding,observability=observability,retry=retry,overfit=overfit,failure=failure,corr=corr,play=play)
if __name__=="__main__":
    want=sys.argv[1:] or list(ALL)
    with sync_playwright() as p:
        br=p.chromium.launch(executable_path="/usr/bin/google-chrome",args=["--no-sandbox"])
        for k in want:
            pg=br.new_page(viewport={"width":1080,"height":1350}); (HERE/"out").mkdir(exist_ok=True); h=HERE/f"out/{k}.html"; h.write_text(ALL[k](None)); pg.goto(f"file://{h}"); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(400)
            pg.evaluate("()=>document.querySelectorAll('[data-for]').forEach(n=>{const s=n.closest('section').getBoundingClientRect().top;const r=document.getElementById(n.dataset.for).lastElementChild.getBoundingClientRect();n.style.top=(r.top-s+6)+'px'})")
            bad=pg.evaluate("()=>{const o=[];document.querySelectorAll('section').forEach((s,i)=>{const b=s.getBoundingClientRect();const w=document.createTreeWalker(s,NodeFilter.SHOW_TEXT);const R=[];while(w.nextNode()){const n=w.currentNode;if(!n.data.trim()||n.parentElement.tagName=='STYLE')continue;const r=document.createRange();r.selectNodeContents(n);const q=r.getBoundingClientRect();if(q.left<b.left+20||q.right>b.right-20||q.bottom>b.bottom-20)o.push(i+' edge '+n.data.trim().slice(0,30)+' '+Math.round(q.right)+','+Math.round(q.bottom-b.top));R.push([n.data.trim().slice(0,24),q])}R.forEach(([a,x],k)=>R.slice(k+1).forEach(([c,y])=>{const ox=Math.min(x.right,y.right)-Math.max(x.left,y.left),oy=Math.min(x.bottom,y.bottom)-Math.max(x.top,y.top);if(ox>6&&oy>14)o.push(i+' overlap '+a+' / '+c)}))});return o}")
            print(k,bad[:8]); secs=pg.query_selector_all("section")
            for i,s in enumerate(secs,1): s.screenshot(path=str(HERE/f"out/{k}{'-p%02d'%i if len(secs)>1 else ''}.png"))
            if len(secs)>1: pg.pdf(path=str(HERE/f"out/{k}.pdf"),width="1080px",height="1350px",print_background=True)
            pg.close()
        br.close()
