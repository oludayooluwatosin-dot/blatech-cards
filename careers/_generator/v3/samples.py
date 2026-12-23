"""Redesign samples: six distinct art directions, each on a real, already fact-checked post."""
import asyncio, pathlib
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
F = (ROOT / "node_modules/@fontsource").as_uri()
OUT = ROOT / "out"; OUT.mkdir(exist_ok=True)

FONTS = f"""
@font-face{{font-family:Fraunces;font-weight:400;font-style:normal;src:url({F}/fraunces/files/fraunces-latin-400-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:400;font-style:italic;src:url({F}/fraunces/files/fraunces-latin-400-italic.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;font-style:normal;src:url({F}/fraunces/files/fraunces-latin-600-normal.woff2)}}
@font-face{{font-family:Fraunces;font-weight:600;font-style:italic;src:url({F}/fraunces/files/fraunces-latin-600-italic.woff2)}}
@font-face{{font-family:Fraunces;font-weight:900;font-style:normal;src:url({F}/fraunces/files/fraunces-latin-900-normal.woff2)}}
@font-face{{font-family:Instrument;font-weight:400;font-style:normal;src:url({F}/instrument-serif/files/instrument-serif-latin-400-normal.woff2)}}
@font-face{{font-family:Instrument;font-weight:400;font-style:italic;src:url({F}/instrument-serif/files/instrument-serif-latin-400-italic.woff2)}}
@font-face{{font-family:DMSerif;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-normal.woff2)}}
@font-face{{font-family:DMSerif;font-style:italic;src:url({F}/dm-serif-display/files/dm-serif-display-latin-400-italic.woff2)}}
@font-face{{font-family:Grotesk;font-weight:500;src:url({F}/space-grotesk/files/space-grotesk-latin-500-normal.woff2)}}
@font-face{{font-family:Grotesk;font-weight:700;src:url({F}/space-grotesk/files/space-grotesk-latin-700-normal.woff2)}}
@font-face{{font-family:Mono;font-weight:400;src:url({F}/ibm-plex-mono/files/ibm-plex-mono-latin-400-normal.woff2)}}
@font-face{{font-family:Mono;font-weight:500;src:url({F}/ibm-plex-mono/files/ibm-plex-mono-latin-500-normal.woff2)}}
@font-face{{font-family:Hand;font-weight:500;src:url({F}/caveat/files/caveat-latin-500-normal.woff2)}}
@font-face{{font-family:Hand;font-weight:700;src:url({F}/caveat/files/caveat-latin-700-normal.woff2)}}
@font-face{{font-family:Tight;font-weight:500;src:url({F}/inter-tight/files/inter-tight-latin-500-normal.woff2)}}
@font-face{{font-family:Tight;font-weight:700;src:url({F}/inter-tight/files/inter-tight-latin-700-normal.woff2)}}
@font-face{{font-family:Tight;font-weight:900;src:url({F}/inter-tight/files/inter-tight-latin-900-normal.woff2)}}
@font-face{{font-family:Archivo;src:url({F}/archivo-black/files/archivo-black-latin-400-normal.woff2)}}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1080px;height:1350px;overflow:hidden;-webkit-font-smoothing:antialiased}}
.grain::after{{content:"";position:absolute;inset:0;pointer-events:none;opacity:.22;mix-blend-mode:multiply;
 background-image:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' width='300' height='300'%3E%3Cfilter id='n'%3E%3CfeTurbulence type='fractalNoise' baseFrequency='.85' numOctaves='3' stitchTiles='stitch'/%3E%3CfeColorMatrix values='0 0 0 0 .45 0 0 0 0 .4 0 0 0 0 .35 0 0 0 .55 0'/%3E%3C/filter%3E%3Crect width='100%25' height='100%25' filter='url(%23n)'/%3E%3C/svg%3E")}}
.page{{width:1080px;height:1350px;position:relative;overflow:hidden}}
"""

ROUGH = (ROOT / "node_modules/roughjs/bundled/rough.js").as_uri()

# ---------------------------------------------------------------- 1 Editorial
editorial = """
<div class="page grain" style="background:#F2ECE1;color:#1B1A2E;font-family:Fraunces">
 <div style="position:absolute;left:84px;right:84px;top:70px;bottom:190px;display:flex;flex-direction:column">
  <div style="display:flex;justify-content:space-between;align-items:baseline;border-bottom:2px solid #1B1A2E;padding-bottom:18px">
   <span style="font-family:Grotesk;font-weight:700;font-size:22px;letter-spacing:.22em">CAREER NOTES</span>
   <span style="font-family:Instrument;font-style:italic;font-size:28px">No. 22 &middot; on getting promoted</span>
  </div>
  <div style="border-bottom:1px solid #1B1A2E;height:6px"></div>
  <div style="margin-top:80px;font-size:92px;line-height:1.04;letter-spacing:-.035em;white-space:nowrap">Mentors talk <i style="color:#8E1F42">to</i> you.<br>Sponsors talk <i style="color:#8E1F42">about</i> you.</div>
  <div style="margin-top:64px;display:grid;grid-template-columns:1fr 1fr;gap:56px;font-size:27px;line-height:1.5">
   <p><span style="float:left;font-size:112px;line-height:.82;font-weight:900;margin:8px 14px 0 0;color:#8E1F42">A</span>mentor is a sounding board: someone who helps you think, grow and recover. Sylvia Ann Hewlett&#8217;s point is that this alone is <i>not your ticket to the top.</i></p>
   <p>A sponsor is senior, has seen your work, and spends their own credibility putting your name forward for the role, the raise or the stretch project. Stanford Medicine calls it <i>episodic</i>: tied to specific opportunities.</p>
  </div>
  <div style="margin-top:auto;border-top:1px solid #1B1A2E;border-bottom:1px solid #1B1A2E;padding:30px 0;display:flex;gap:34px;align-items:center">
   <div style="font-family:Grotesk;font-weight:700;font-size:20px;letter-spacing:.18em;color:#8E1F42;width:150px;flex:none">MY TAKE</div>
   <div style="font-family:Instrument;font-style:italic;font-size:42px;line-height:1.18">You don&#8217;t ask someone to be your sponsor. You give them work worth vouching for.</div>
  </div>
 </div>
 <div style="position:absolute;left:84px;right:84px;bottom:66px;display:flex;justify-content:space-between;align-items:flex-end;font-family:Grotesk;font-size:17px;color:#55536A">
  <div style="max-width:560px;line-height:1.45">Sources: S. A. Hewlett, <i>Forget a Mentor, Find a Sponsor</i> (HBR Press, 2013); Stanford Medicine Faculty Development, &#8220;Sponsorship&#8221;.</div>
  <div style="text-align:right;color:#1B1A2E;white-space:nowrap"><div style="font-family:Instrument;font-style:italic;font-size:44px;line-height:1">Oludayo Oluwatosin</div><div style="letter-spacing:.16em;font-size:15px;margin-top:8px">SWIPE FOR THE WORKED EXAMPLE &rarr;</div></div>
 </div>
</div>"""

# ---------------------------------------------------------------- 2 Red pen
redpen = f"""
<div class="page grain" style="background:#FBFAF6;font-family:Mono;color:#22222A">
 <div style="position:absolute;inset:0;background:repeating-linear-gradient(#FBFAF6 0 57px,#D9E3F0 57px 59px)"></div>
 <div style="position:absolute;left:120px;top:0;bottom:0;width:2px;background:#E7A8A8"></div>
 <div style="position:absolute;left:170px;right:80px;top:76px">
  <div style="font-family:Grotesk;font-weight:700;font-size:20px;letter-spacing:.2em;color:#6B6B78">INTERVIEW &middot; THE QUESTION</div>
  <div style="font-family:Fraunces;font-size:68px;line-height:1.05;letter-spacing:-.02em;margin-top:22px;color:#14213D">&#8220;Tell me about a time you got something wrong.&#8221;</div>
 </div>
 <div style="position:absolute;left:170px;right:110px;top:410px">
  <div style="font-size:20px;letter-spacing:.14em;color:#6B6B78">WHAT MOST PEOPLE SAY</div>
  <div style="font-size:36px;line-height:59px;margin-top:4px"><span id="weak">&#8220;I&#8217;m a perfectionist,</span><br><span id="weak2">so I sometimes work too hard.&#8221;</span></div>
 </div>
 <div id="n_weak" style="position:absolute;width:300px;transform:rotate(-5deg);font-family:Hand;font-weight:700;font-size:40px;line-height:1.05;color:#C8102E">Not a mistake. A humble-brag.</div>
 <div style="position:absolute;left:170px;right:90px;top:640px">
  <div style="font-size:20px;letter-spacing:.14em;color:#6B6B78">THE REWRITE &middot; MADE-UP EXAMPLE</div>
  <div style="font-size:26px;line-height:59px;margin-top:0">
   I assumed &#8220;customer&#8221; meant the same<br>
   thing to both teams. It didn&#8217;t.<br>
   <span id="own">I owned it the same day,</span> ran a joint<br>
   session and rewrote six stories.<br>
   <span id="habit">Now I write a glossary at every kick-off.</span>
  </div>
 </div>
 <div id="n_own" style="position:absolute;font-family:Hand;font-weight:700;font-size:38px;color:#C8102E;transform:rotate(-3deg);white-space:nowrap">&larr; owned, no excuses</div>
 <div id="n_habit" style="position:absolute;font-family:Hand;font-weight:700;font-size:38px;color:#C8102E;transform:rotate(-2deg);white-space:nowrap">the habit is the point &uarr;</div>
 <div style="position:absolute;left:170px;right:80px;bottom:150px;font-family:Grotesk;font-size:26px;line-height:1.4;color:#14213D"><b>Formula:</b> the mistake &rarr; owning it &rarr; the fix &rarr; what you do differently now.</div>
 <div style="position:absolute;left:170px;right:80px;bottom:62px;display:flex;justify-content:space-between;align-items:center;font-family:Grotesk;font-size:16px;color:#6B6B78">
  <span>Structure after DDI&#8217;s STAR method (1974). The example is made up.</span>
  <span style="font-family:Hand;font-weight:700;font-size:38px;color:#14213D">&mdash; Oludayo O.</span>
 </div>
 <svg id="ink" style="position:absolute;inset:0" width="1080" height="1350"></svg>
</div>
<script src="{ROUGH}"></script>
<script>
 const svg=document.getElementById('ink'), rc=rough.svg(svg);
 const box=id=>{{const r=document.getElementById(id).getBoundingClientRect();return r}};
 const place=(id,x,y)=>{{const e=document.getElementById(id);e.style.left=x+'px';e.style.top=y+'px'}};
 for(const id of ['weak','weak2']){{const w=box(id);
  svg.appendChild(rc.line(w.left-6,w.top+w.height*0.55,w.right+6,w.top+w.height*0.5,{{stroke:'#C8102E',strokeWidth:4.5,roughness:2.2,bowing:2}}));}}
 const w2=box('weak2'); place('n_weak', Math.min(w2.right+30, 1080-300-50), w2.top-80);
 const o=box('own'); place('n_own', 0,0); svg.appendChild(rc.ellipse((o.left+o.right)/2,(o.top+o.bottom)/2,o.width+40,o.height+18,{{stroke:'#C8102E',strokeWidth:3.5,roughness:2}}));
 const h=box('habit'); svg.appendChild(rc.line(h.left,h.bottom+4,h.right,h.bottom+2,{{stroke:'#C8102E',strokeWidth:4,roughness:1.8}}));
 svg.appendChild(rc.line(h.left,h.bottom+12,h.right-20,h.bottom+11,{{stroke:'#C8102E',strokeWidth:3,roughness:2}}));
 const r4=document.getElementById('own').parentElement.getBoundingClientRect();
 place('n_own', r4.right-250, o.top-12); document.getElementById('n_own').style.left=(Math.max(r4.right-260, 640))+'px';
 place('n_habit', h.left+300, h.bottom+18);
</script>"""

# ---------------------------------------------------------------- 3 Briefing / newspaper
stories = [
 ("01","OpenAI","A model that keeps working for hours","GPT-6.3 Astra can work on one request independently for hours, and reads audio and video directly.","Learn to brief a long task the way you would brief a colleague."),
 ("02","Anthropic","Productivity is up most where AI reaches","Labour productivity in AI-exposed US industries rose over 20% since late 2022, against 3% elsewhere. AI is likely not the only cause.","Know which tasks in your role are exposed, and lead on them."),
 ("03","UK Government","Four guardrails for &#8220;Trusted AI&#8221;","Human control, transparency, independent verification and AI as a force for good.","Expect &#8220;how will a human catch errors?&#8221; in every UK public-sector AI plan."),
 ("04","Anthropic, Meta, OpenAI","A fake job scheme, disrupted","Job seekers were lured with driver and technician roles and recruited into Russia&#8217;s armed forces.","A one-off fee or an app from outside the store is a red flag."),
]
cols = "".join(f"""
 <div style="padding:26px 0 0;border-top:3px solid #111">
  <div style="display:flex;justify-content:space-between;font-family:Grotesk;font-weight:700;font-size:17px;letter-spacing:.14em"><span style="color:#C8102E">{n}</span><span>{who.upper()}</span></div>
  <div style="font-family:DMSerif;font-size:44px;line-height:1.02;margin-top:14px;letter-spacing:-.01em">{h}</div>
  <div style="font-family:Fraunces;font-size:22px;line-height:1.45;margin-top:14px;color:#2A2A2A">{body}</div>
  <div style="font-family:Grotesk;font-size:20px;line-height:1.35;margin-top:16px;padding-left:16px;border-left:4px solid #C8102E"><b>For your job:</b> {job}</div>
 </div>""" for n,who,h,body,job in stories)
briefing = f"""
<div class="page grain" style="background:#F4F1EA;color:#111">
 <div style="position:absolute;left:70px;right:70px;top:58px;text-align:center">
  <div style="font-family:Grotesk;font-weight:500;font-size:18px;letter-spacing:.3em;display:flex;justify-content:space-between;border-bottom:1px solid #111;padding-bottom:12px"><span>WEEK TO 17 DEC 2026</span><span>EVERY STORY CHECKED AT SOURCE</span></div>
  <div style="font-family:DMSerif;font-size:132px;line-height:1;letter-spacing:-.02em;margin-top:22px">The Week in <i>AI</i></div>
  <div style="border-top:5px double #111;margin-top:18px"></div>
 </div>
 <div style="position:absolute;left:70px;right:70px;top:330px;display:grid;grid-template-columns:1fr 1fr;column-gap:52px;row-gap:34px">{cols}</div>
 <div style="position:absolute;left:70px;right:70px;bottom:60px;display:flex;justify-content:space-between;align-items:flex-end;border-top:1px solid #111;padding-top:14px;font-family:Grotesk;font-size:15px;color:#444">
  <span style="max-width:700px;line-height:1.4">Sources: openai.com (11 Dec); anthropic.com Economic Index (15 Dec); gov.uk, Prime Minister&#8217;s Office (15 Dec); anthropic.com (15 Dec). &#8220;For your job&#8221; lines are my reading.</span>
  <span style="font-family:DMSerif;font-style:italic;font-size:30px;color:#111;white-space:nowrap">ed. Oludayo Oluwatosin</span>
 </div>
</div>"""

# ---------------------------------------------------------------- 4 Notebook / workshop wall
notebook = f"""
<div class="page" style="background:#F7F5EF;background-image:radial-gradient(#C9C4B6 1.6px,transparent 1.6px);background-size:36px 36px;font-family:Grotesk;color:#1F2430">
 <div style="position:absolute;left:80px;right:80px;top:70px">
  <div style="font-family:Hand;font-weight:700;font-size:40px;color:#1B4FBF;transform:rotate(-2deg);display:inline-block">AI at work &mdash; try this</div>
  <div style="font-weight:700;font-size:74px;line-height:1.02;letter-spacing:-.03em;margin-top:8px">From a messy workshop<br>to user stories by Friday.</div>
 </div>
 <div id="n1" style="position:absolute;left:86px;top:400px;width:300px;height:190px;background:#FFE58A;transform:rotate(-3deg);padding:26px;font-family:Hand;font-weight:500;font-size:33px;line-height:1.08;box-shadow:0 10px 18px rgba(0,0,0,.12)">&#8220;Tenants ring three times before anyone tells them when we&#8217;re coming.&#8221;</div>
 <div style="position:absolute;left:96px;top:625px;width:290px;height:150px;background:#FFD1DC;transform:rotate(2.5deg);padding:24px;font-family:Hand;font-weight:500;font-size:32px;line-height:1.08;box-shadow:0 10px 18px rgba(0,0,0,.12)">&#8220;Surveyors need photos before they leave.&#8221;</div>
 <div style="position:absolute;left:80px;top:808px;width:300px;height:150px;background:#CDEBD9;transform:rotate(-1.5deg);padding:24px;font-family:Hand;font-weight:500;font-size:32px;line-height:1.08;box-shadow:0 10px 18px rgba(0,0,0,.12)">&#8220;Stop booking jobs at the wrong address!&#8221;</div>
 <div style="position:absolute;left:418px;top:520px;font-family:Hand;font-weight:700;font-size:34px;color:#1B4FBF;width:170px;text-align:center;line-height:1">the brief &darr;<br>to the AI</div>
 <div id="card" style="position:absolute;left:600px;top:400px;width:400px;background:#fff;border:2px solid #1F2430;border-radius:6px;padding:30px;box-shadow:8px 8px 0 #1F2430">
  <div style="font-family:Mono;font-size:16px;letter-spacing:.12em;color:#8E1F42">USER STORY #1 &middot; DRAFT</div>
  <div style="font-size:30px;line-height:1.3;margin-top:14px;font-weight:500">As a <b>tenant</b>, I want <b>a text with my visit time</b>, so that <b>I don&#8217;t have to keep calling</b>.</div>
  <div style="font-family:Mono;font-size:16px;margin-top:16px;color:#6B6B78">source: &#8220;Tenants ring three times&#8230;&#8221;</div>
 </div>
 <div style="position:absolute;left:600px;top:760px;width:400px;font-family:Mono;font-size:21px;line-height:1.5;background:#1F2430;color:#F7F5EF;border-radius:6px;padding:26px 28px">From this transcript, draft user stories. Quote the line each came from. List open questions separately. Use only what was said.</div>
 <div style="position:absolute;left:80px;right:80px;top:1020px;display:flex;gap:22px">
  <div style="flex:1;border:2px dashed #8E1F42;border-radius:10px;padding:20px 24px;font-size:22px;line-height:1.35"><span style="font-family:Hand;font-weight:700;font-size:32px;color:#8E1F42">You still check:</span><br>is every story really in the transcript?</div>
  <div style="flex:1;border:2px dashed #8E1F42;border-radius:10px;padding:20px 24px;font-size:22px;line-height:1.35"><span style="font-family:Hand;font-weight:700;font-size:32px;color:#8E1F42">Where it fails:</span><br>it fills gaps with confident guesses.</div>
 </div>
 <div style="position:absolute;left:80px;right:80px;bottom:56px;display:flex;justify-content:space-between;align-items:center;font-size:16px;color:#6B6B78">
  <span>Made-up worked example, not a documented case.</span>
  <span style="background:#1F2430;color:#fff;font-family:Hand;font-weight:700;font-size:30px;padding:4px 18px;transform:rotate(-2deg);display:inline-block">Oludayo Oluwatosin</span>
 </div>
 <svg id="ink" style="position:absolute;inset:0;pointer-events:none" width="1080" height="1350"></svg>
</div>
<script src="{ROUGH}"></script>
<script>
 const svg=document.getElementById('ink'), rc=rough.svg(svg);
 svg.appendChild(rc.curve([[395,500],[470,470],[560,470],[595,470]],{{stroke:'#1B4FBF',strokeWidth:3.5,roughness:1.6}}));
 svg.appendChild(rc.linearPath([[575,455],[597,470],[577,490]],{{stroke:'#1B4FBF',strokeWidth:3.5,roughness:1.2}}));
 svg.appendChild(rc.curve([[395,700],[470,690],[520,660],[595,640]],{{stroke:'#1B4FBF',strokeWidth:3,roughness:1.8}}));
 svg.appendChild(rc.curve([[390,880],[480,860],[540,820],[595,790]],{{stroke:'#1B4FBF',strokeWidth:3,roughness:1.8}}));
</script>"""

# ---------------------------------------------------------------- 5 Dictionary entry (vocab)
dictionary = """
<div class="page grain" style="background:#EFE9DC;color:#1C1B19;font-family:Fraunces">
 <div style="position:absolute;left:96px;right:96px;top:84px;display:flex;justify-content:space-between;font-family:Grotesk;font-size:19px;letter-spacing:.2em;color:#6E675A;border-bottom:1px solid #1C1B19;padding-bottom:14px">
  <span>THE WORKING DICTIONARY OF AI</span><span>S</span>
 </div>
 <div style="position:absolute;left:96px;right:96px;top:200px">
  <div style="font-size:112px;font-weight:600;letter-spacing:-.03em;line-height:.95">small language model</div>
  <div style="font-family:Instrument;font-size:38px;margin-top:20px;color:#6E675A"><i>noun</i> &nbsp;&middot;&nbsp; abbr. <span style="font-variant:small-caps;letter-spacing:.05em">slm</span> &nbsp;&middot;&nbsp; /sm&#596;&#720;l &#712;l&#230;&#331;&#609;w&#618;d&#658; &#712;m&#594;dl/</div>
 </div>
 <div style="position:absolute;left:96px;right:96px;top:530px;font-size:34px;line-height:1.42">
  <p><b>1.</b> A language model much smaller than a large one: cheaper and faster to run, often on modest hardware, but less capable on complex tasks.</p>
  <p style="margin-top:26px"><b>2.</b> <i>In practice:</i> the right choice for a narrow, repeated job, such as sorting support tickets, especially when data must stay in-house.</p>
 </div>
 <svg style="position:absolute;left:96px;top:900px" width="888" height="200" viewBox="0 0 888 200" fill="none" stroke="#1C1B19" stroke-width="3" stroke-linecap="round" stroke-linejoin="round">
  <rect x="10" y="40" width="330" height="110" rx="6"/><path d="M340 70h70l40 40v40h-110z"/><circle cx="80" cy="160" r="22" fill="#EFE9DC"/><circle cx="140" cy="160" r="22" fill="#EFE9DC"/><circle cx="390" cy="160" r="22" fill="#EFE9DC"/>
  <text x="10" y="22" font-family="Grotesk" font-size="20" fill="#6E675A" stroke="none" letter-spacing="2">LARGE MODEL</text>
  <rect x="580" y="88" width="160" height="62" rx="6" stroke="#8E1F42"/><path d="M740 102h50l30 28v20h-80z" stroke="#8E1F42"/><circle cx="620" cy="160" r="18" fill="#EFE9DC" stroke="#8E1F42"/><circle cx="790" cy="160" r="18" fill="#EFE9DC" stroke="#8E1F42"/>
  <text x="580" y="70" font-family="Grotesk" font-size="20" fill="#8E1F42" stroke="none" letter-spacing="2">SMALL MODEL</text>
  <line x1="0" y1="185" x2="888" y2="185" stroke-width="1.5"/>
 </svg>
 <div style="position:absolute;left:96px;right:96px;top:1125px;font-family:Instrument;font-size:32px;line-height:1.3;color:#3A3730">
  <i>Compare</i> &rarr; large language model. &nbsp;<i>Think of</i> a specialist van rather than a lorry.
 </div>
 <div style="position:absolute;left:96px;right:96px;bottom:62px;display:flex;justify-content:space-between;align-items:center;border-top:1px solid #1C1B19;padding-top:16px;font-family:Grotesk;font-size:18px;color:#6E675A">
  <span>Word of the day &middot; 23 December 2026</span><span style="font-family:Instrument;font-style:italic;font-size:32px;color:#1C1B19">compiled by Oludayo Oluwatosin</span>
 </div>
</div>"""

# ---------------------------------------------------------------- 6 Data poster
bars = [("Accountant",29),("Software engineer",27),("Product manager",24)]
barhtml = "".join(f"""
 <div style="display:flex;align-items:center;gap:26px;margin-top:30px">
  <div style="width:300px;font-family:Tight;font-weight:700;font-size:32px">{n}</div>
  <div style="flex:1;position:relative;height:96px;background:#E6E3DA">
   <div style="position:absolute;left:0;top:0;bottom:0;width:{v/30*72:.0f}%;background:#FF4F1F"></div>
   <div style="position:absolute;left:{v/30*72:.0f}%;top:50%;transform:translate(16px,-50%);font-family:Archivo;font-size:60px;letter-spacing:-.02em">&minus;{v}%</div>
  </div>
 </div>""" for n,v in bars)
poster = f"""
<div class="page" style="background:#F5F3EE;color:#0D0D0D;font-family:Tight">
 <div style="position:absolute;left:72px;right:72px;top:64px;display:flex;justify-content:space-between;font-weight:700;font-size:20px;letter-spacing:.16em"><span>UK ENTRY-LEVEL HIRING</span><span>YEAR TO APRIL 2026</span></div>
 <div style="position:absolute;left:72px;right:72px;top:118px;height:8px;background:#0D0D0D"></div>
 <div style="position:absolute;left:64px;right:72px;top:150px;font-family:Archivo;font-size:300px;line-height:.86;letter-spacing:-.06em">30<span style="color:#FF4F1F">/</span>38</div>
 <div style="position:absolute;left:72px;right:72px;top:440px;font-weight:700;font-size:54px;line-height:1.05;letter-spacing:-.025em">entry-level occupations hired less than the year before.</div>
 <div style="position:absolute;left:72px;right:200px;top:600px">{barhtml}
  <div style="margin-top:34px;font-weight:500;font-size:24px;color:#55524A;line-height:1.4">Engineering overall: entry-level &minus;19%, senior &minus;10%.</div>
 </div>
 <div style="position:absolute;left:72px;right:72px;top:1060px;display:grid;grid-template-columns:200px 1fr;gap:30px;border-top:3px solid #0D0D0D;padding-top:22px">
  <div style="font-weight:900;font-size:22px;letter-spacing:.14em;color:#FF4F1F">READ IT RIGHT</div>
  <div style="font-weight:500;font-size:26px;line-height:1.35">Some of the biggest falls are in roles where AI got more capable. The government says this is <b>not proof that AI caused them</b>.</div>
 </div>
 <div style="position:absolute;left:72px;right:72px;bottom:58px;display:flex;justify-content:space-between;align-items:center;font-size:16px;color:#55524A">
  <span style="max-width:640px;line-height:1.4">Source: DSIT, &#8220;A snapshot of entry-level hiring in the UK&#8221;, 8 Jun 2026 (LinkedIn data, 40m+ UK members).</span>
  <span style="font-weight:900;font-size:22px;color:#0D0D0D;letter-spacing:.04em;white-space:nowrap">OLUDAYO OLUWATOSIN</span>
 </div>
</div>"""

SAMPLES = {"1-editorial-mentor-sponsor": editorial, "2-redpen-interview": redpen, "3-briefing-ai-week": briefing,
           "4-notebook-ai-at-work": notebook, "5-dictionary-vocab": dictionary, "6-poster-data": poster}

async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--allow-file-access-from-files"])
        pg = await b.new_page(viewport={"width":1080,"height":1350})
        for k, body in SAMPLES.items():
            f = OUT / f"{k}.html"
            f.write_text(f"<!doctype html><html><head><meta charset='utf-8'><style>{FONTS}</style></head><body>{body}</body></html>")
            await pg.goto(f.as_uri()); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(400)
            await pg.screenshot(path=str(OUT / f"{k}.png"))
        await b.close()
if __name__ == "__main__":
    asyncio.run(main())
