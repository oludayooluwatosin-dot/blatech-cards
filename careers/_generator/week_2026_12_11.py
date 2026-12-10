"""Careers in the AI era: posts for 11-21 Dec 2026 (weekly run of 10 Dec 2026).
Multi-page posts that teach by doing: a problem, a worked example, a question for the reader.
Renders personal and blatech versions to careers/_generator/out/<slug>/<mark>/.
Usage: python3 week_2026_12_11.py [slug ...]
"""
import sys, pathlib, asyncio
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from week_2026_12_04 import P, EXTRA, N, kick, section, src, hl, num_style, CSS
from playwright.async_api import async_playwright

ROOT = pathlib.Path(__file__).parent
SERIES = "Careers in the AI era"

def chip(p, t, bg=None, fg=None):
    return f'<span class="chip" style="background:{bg or p["card"]};color:{fg or p["ac"]}">{t}</span>'

def label(p, t, top=0):
    return f'<div style="margin-top:{top}px;font-size:22px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{p["mu"]}">{t}</div>'

def box(p, inner, pad="26px 32px", bg=None, fg=None, size=27):
    return f'<div style="background:{bg or p["card"]};color:{fg or p["tx"]};border-radius:24px;padding:{pad};font-size:{size}px;font-weight:500;line-height:1.38">{inner}</div>'

def rows(p, items, size=29, lead=None):
    out = ""
    for it in items:
        if isinstance(it, tuple):
            a, b = it
            out += f'<div style="display:flex;gap:24px;padding:18px 0;border-top:1px solid {p["line"]}"><div style="font-size:{size}px;font-weight:700;color:{p["ac"]};width:{lead or 200}px;flex:none;line-height:1.3">{a}</div><div style="font-size:{size-2}px;font-weight:500;line-height:1.36">{b}</div></div>'
        else:
            out += f'<div style="font-size:{size}px;font-weight:600;line-height:1.32;padding:16px 0;border-top:1px solid {p["line"]}">{it}</div>'
    return out

def take(p, t, size=29, top=26):
    return f'<div style="margin-top:{top}px;font-size:{size}px;font-weight:600;line-height:1.36"><span style="color:{p["ac"]}">My take:</span> {t}</div>'

def ask(p, t, top=26):
    return f'<div style="margin-top:{top}px;border-left:6px solid {p["ac"]};padding:6px 0 6px 26px;font-size:30px;font-weight:600;line-height:1.36">{t}</div>'

def carousel(slides, mark):
    return [section(p, inner, mark, swipe=(i < len(slides) - 1)) for i, (p, inner) in enumerate(slides)]

# =============================================================== Fri 11 Dec 17:00 - AI this week (single story, Graphite & Gold + Midnight)
def ai_this_week(mark):
    G, M = P["gold"], P["midnight"]; T = 5
    def k(p, i): return kick(p, "AI this week", f"{i:02d} / {T:02d}")
    S = []
    S.append((G, f'''{k(G,1)}
      <div class="pad" style="top:230px">
        {chip(G, "One story this week")}
        <h1 style="font-size:92px;margin-top:40px">AI found weak spots<br>in some of the maths<br>that {hl(G, "protects the internet.")}</h1>
        <p style="font-size:36px;font-weight:500;margin-top:50px;line-height:1.38;color:{G['mu']}">What happened, what it is not,<br>and what it means for your job.</p>
        <p style="font-size:26px;font-weight:600;margin-top:40px;color:{G['mu']}">The week to 10 December 2026. Checked against the original statements.</p>
      </div>'''))
    tl = [("2 Dec &middot; NCSC (UK)", "After a US NSA advisory, the UK's cyber security centre says organisations should take &ldquo;urgent action&rdquo; on moving to post-quantum cryptography."),
          ("5 Dec &middot; Anthropic and OpenAI", "A joint statement: while testing unreleased models, their researchers separately found weaknesses in the maths behind some internet encryption."),
          ("5 Dec &middot; Same statement", "Both reported it to the US government, are not publishing their methods, and aim to move their own systems to post-quantum cryptography in the first half of 2027.")]
    S.append((G, f'''{k(G,2)}
      <div class="pad" style="top:180px">
        <h2 style="font-size:66px">What happened</h2>
        <div style="margin-top:44px">{rows(G, tl, size=30, lead=250)}</div>
        <div style="margin-top:30px;font-size:28px;font-weight:600;line-height:1.38"><span style="color:{G['ac']}">For your job:</span> AI is now finding security weaknesses, not just writing code. Know who owns encryption on your project, and ask.</div>
      </div>
      {src(G, "Sources: NCSC, statement of 2 Dec 2026 (ncsc.gov.uk). Anthropic and OpenAI, Joint statement on recent advances in cryptography (5 Dec 2026, anthropic.com).", 160)}'''))
    S.append((M, f'''{k(M,3)}
      <div class="pad" style="top:180px">
        {chip(M, "What it is not")}
        <h2 style="font-size:70px;margin-top:24px">Not an immediate<br>{hl(M, "threat to the public.")}</h2>
        <div style="margin-top:40px">{rows(M, [
            ("The labs", "The weaknesses &ldquo;aren't an immediate threat to the public&rdquo; and &ldquo;do not affect NIST's post-quantum standards&rdquo;."),
            ("The NCSC", "For most users and systems, &ldquo;a measured approach&rdquo;. Urgent for high-value data and critical systems.")], size=29, lead=190)}</div>
        <div style="margin-top:36px;display:flex;align-items:center;gap:30px">{N(M, "2031", 130)}
          <div style="font-size:28px;font-weight:500;line-height:1.32">is the NCSC's target for the highest-priority upgrades. Planning should be done by 2028.</div></div>
      </div>
      {src(M, "Sources: Anthropic and OpenAI joint statement (5 Dec 2026). NCSC, statement of 2 Dec 2026, and PQC migration timelines (20 Mar 2025): to 2028 plan, 2028&ndash;2031 priority upgrades, 2031&ndash;2035 complete.", 160)}'''))
    qs = [("1. Where is it?", "Which of our systems and suppliers rely on encryption we would have to change?"),
          ("2. Who moves first?", "What does our cloud provider plan to do, and when?"),
          ("3. Who pays?", "Is the migration in next year's business plan, or nobody's budget?")]
    S.append((G, f'''{k(G,4)}
      <div class="pad" style="top:180px">
        {chip(G, "Worked example &middot; made up")}
        <h2 style="font-size:60px;margin-top:24px">A council's housing repairs<br>system. {hl(G, "3 questions to ask.")}</h2>
        <div style="margin-top:36px">{rows(G, qs, size=30, lead=270)}</div>
        <div style="margin-top:30px;font-size:27px;font-weight:500;line-height:1.38;color:{G['mu']}">The NCSC advises seeing your data, assets and suppliers clearly, asking your cloud provider about its plans, and building the cost into business plans.</div>
      </div>
      {src(G, "Example is illustrative. Advice: NCSC statements of 1 and 2 Dec 2026 (ncsc.gov.uk). Questions are my framing.", 160)}'''))
    S.append((M, f'''{k(M,5)}
      <div class="pad" style="top:220px">
        <p style="font-size:30px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{M['ac']}">My take</p>
        <h1 style="font-size:76px;margin-top:28px">This week's AI story<br>wasn't a new tool.</h1>
        <h1 class="n" style="font-size:76px;margin-top:20px;{num_style(M)}">It was a security<br>to-do list.</h1>
        {ask(M, "Your turn: has anyone in your organisation mentioned post-quantum migration yet?", 60)}
        <p style="font-size:28px;font-weight:500;margin-top:40px;line-height:1.4;color:{M['mu']}">Follow for AI updates that matter for your job.</p>
      </div>
      {src(M, "Sources: NCSC statements (1 and 2 Dec 2026) and PQC migration timelines (20 Mar 2025), ncsc.gov.uk. Anthropic and OpenAI, Joint statement on recent advances in cryptography (5 Dec 2026).", 160)}'''))
    return carousel(S, mark)

# =============================================================== Mon 14 Dec 12:00 - AI at work: transcript to user stories (Ivory + Paper)
def ai_transcript_stories(mark):
    I, W = P["ivory"], P["paper"]; T = 5
    def k(p, i): return kick(p, "AI at work", f"{i:02d} / {T:02d}")
    S = []
    S.append((I, f'''{k(I,1)}
      <div class="pad" style="top:240px">
        {chip(I, "Worked example to try")}
        <h1 style="font-size:96px;margin-top:40px">From meeting<br>transcript to<br>{hl(I, "draft user stories.")}</h1>
        <p style="font-size:36px;font-weight:500;margin-top:50px;line-height:1.38;color:{I['mu']}">How AI helps, what you must check,<br>and where it fails.</p>
      </div>'''))
    quotes = ["&ldquo;Tenants ring three times before anyone tells them when we're coming.&rdquo;",
              "&ldquo;Our surveyors need photos before they leave the office.&rdquo;",
              "&ldquo;And can we stop booking jobs at the wrong address?&rdquo;"]
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "The task", "#E6EEFC")}
        <h2 style="font-size:62px;margin-top:24px">A 40-minute workshop.<br>{hl(W, "Stories due Friday.")}</h2>
        {label(W, "From the transcript (made-up example)", 44)}
        <div style="margin-top:16px;display:flex;flex-direction:column;gap:14px">{"".join(box(W, q, size=29, bg="#FFFFFF") for q in quotes)}</div>
        <p style="font-size:28px;font-weight:500;margin-top:30px;line-height:1.38;color:{W['mu']}">Housing repairs, a council team. Three needs, buried in 40 minutes of talk.</p>
      </div>'''))
    brief = ("From this workshop transcript, draft user stories as &ldquo;As a&hellip; I want&hellip; so that&hellip;&rdquo;. "
             "Under each story, quote the line it came from. List open questions separately. Only use what was said.")
    S.append((W, f'''{k(W,3)}
      <div class="pad" style="top:180px">
        {chip(W, "How AI helps", "#E6EEFC")}
        <h2 style="font-size:58px;margin-top:24px">Give it a brief that<br>{hl(W, "makes it show its working.")}</h2>
        {label(W, "The brief", 36)}
        <div style="margin-top:14px">{box(W, brief, bg="#1D1D1F", fg="#F5F5F7", size=27)}</div>
        {label(W, "One draft it might return", 30)}
        <div style="margin-top:14px">{box(W, '<b>As a tenant, I want a text with my visit time, so that I don&rsquo;t have to keep calling.</b><br><span style="color:#6E6E73">From: &ldquo;Tenants ring three times&hellip;&rdquo;</span>', bg="#FFFFFF", size=27)}</div>
      </div>
      {src(W, "Brief and output are an illustrative worked example, not a documented case.", 160)}'''))
    checks = [("Trace it", "Every story points to a real line. Delete any that don&rsquo;t."),
              ("Who&rsquo;s missing", "A transcript only holds the people who spoke. Tenants weren&rsquo;t in the room."),
              ("Data first", "Names and addresses in a transcript are personal data. Check your AI policy before you paste."),
              ("Agree it", "Acceptance criteria are agreed with people, not generated.")]
    S.append((I, f'''{k(I,4)}
      <div class="pad" style="top:180px">
        {chip(I, "What a person must check")}
        <h2 style="font-size:62px;margin-top:24px">The draft is fast.<br>{hl(I, "The checking is the job.")}</h2>
        <div style="margin-top:36px">{rows(I, checks, size=29, lead=220)}</div>
        <div style="margin-top:22px;font-size:26px;font-weight:500;line-height:1.38;color:{I['mu']}">Why: language models can produce content that &ldquo;appears plausible but may actually be factually incorrect&rdquo;.</div>
      </div>
      {src(I, "Quote: Artificial Intelligence Playbook for the UK Government (GDS, 10 Feb 2025), Limitations. Checklist is my own.", 160)}'''))
    fails = ["Decisions made in the corridor, not the meeting", "Two people asking for opposite things: it smooths it over", "Jokes and sarcasm, taken literally"]
    S.append((W, f'''{k(W,5)}
      <div class="pad" style="top:180px">
        {chip(W, "Where it fails", "#E6EEFC")}
        <div style="margin-top:20px">{rows(W, fails, size=30)}</div>
        {take(W, "AI drafts the stories. The BA owns the conversation that proves them.", 32, 40)}
        {ask(W, "Your turn: what is the first check you would run on an AI-drafted story?", 40)}
        <p style="font-size:27px;font-weight:500;margin-top:36px;color:{W['mu']}">Save this for your next workshop.</p>
      </div>
      {src(W, "Sources: AI Playbook for the UK Government (gov.uk, 10 Feb 2025). Worked example and checklist: my own.", 160)}'''))
    return carousel(S, mark)

# =============================================================== interview helper (Blatech Blue + Paper)
def interview_post(mark, num, question, weak, weak_why, strong_label, strong, tmpl, move, my, q, why=""):
    B, W = P["blue"], P["paper"]; T = 4
    def k(p, i): return kick(p, "Interview", f"{i:02d} / {T:02d}")
    S = []
    S.append((B, f'''{k(B,1)}
      <div class="pad" style="top:250px">
        {chip(B, "One question, two answers")}
        <h1 style="font-size:90px;margin-top:40px">{question}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{B['mu']}">A weak answer, a strong one,<br>and a template you can reuse.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "The weak answer", "#F6E3E8", "#8E1F42")}
        <div style="margin-top:28px">{box(W, weak, bg="#FFFFFF", size=34, pad="34px 38px")}</div>
        {label(W, "Why it falls flat (my reading)", 44)}
        <div style="margin-top:8px">{rows(W, weak_why, size=29)}</div>
      </div>'''))
    S.append((W, f'''{k(W,3)}
      <div class="pad" style="top:180px">
        {chip(W, strong_label, "#E6EEFC")}
        <div style="margin-top:22px">{rows(W, strong, size=27, lead=150)}</div>
        <div style="margin-top:26px;font-size:29px;font-weight:600;line-height:1.36;border-top:1px solid {W['line']};padding-top:24px"><span style="color:{W['ac']}">Why it works (my reading):</span> {why}</div>
      </div>
      {src(W, "Made-up example. Structure: the STAR method (Situation, Task, Action, Result), introduced by DDI in 1974.", 160)}'''))
    S.append((B, f'''{k(B,4)}
      <div class="pad" style="top:180px">
        {chip(B, "Template &middot; save this")}
        <div style="margin-top:22px">{rows(B, tmpl, size=29, lead=150)}</div>
        <div style="margin-top:24px;background:#FFFFFF;color:#0E1A33;border-radius:24px;padding:22px 30px;font-size:26px;font-weight:600;line-height:1.38"><span style="color:#1B4FBF">Your move:</span> {move}</div>
        {take(B, my, 28, 22)}
        {ask(B, q, 22)}
      </div>
      {src(B, "Template adapts DDI's STAR method (ddi.com). If-then plans: Gollwitzer and Sheeran (2006), meta-analysis.", 146)}'''))
    return carousel(S, mark)

def interview_disagreed(mark):
    return interview_post(mark, 1,
        "&ldquo;Tell me about a time you disagreed with a stakeholder.&rdquo;",
        "&ldquo;I don&rsquo;t really have conflicts. I get on with everyone.&rdquo;",
        ["It dodges the question they asked.", "They wanted to see your judgement under pressure.", "Every analyst disagrees with someone. Saying you don&rsquo;t sounds untrue."],
        "The strong answer &middot; made-up example",
        [("Situation", "Housing wanted the new repairs app live in December, without the address check."),
         ("Task", "I owned the requirements. I thought dropping the check would cost more than it saved."),
         ("Action", "I listened first: the date was tied to winter demand. Then I brought 3 months of failed visits to wrong addresses, and offered a lighter check."),
         ("Result", "We went live on time, with the lighter check, and agreed to review it after a month. The working relationship stayed good.")],
        [("S / T", "The context, and what you were responsible for."),
         ("Their side", "What they wanted, and why it made sense to them."),
         ("Action", "The evidence you used, and the option you offered."),
         ("Result", "The outcome, and the relationship afterwards.")],
        "when I prepare for my next interview, I will write one disagreement story in these 4 lines and say it aloud twice.",
        "interviewers aren&rsquo;t testing whether you win. They&rsquo;re testing whether people still want to work with you afterwards.",
        "Your turn: what is the hardest disagreement question you have been asked?",
        "it shows you listened, used evidence and offered a way forward, not just an objection.")

def interview_mistake(mark):
    return interview_post(mark, 2,
        "&ldquo;Tell me about a time you got something wrong.&rdquo;",
        "&ldquo;I&rsquo;m a perfectionist, so I sometimes work too hard.&rdquo;",
        ["It isn&rsquo;t a mistake, so it doesn&rsquo;t answer the question.", "It shows nothing about how you recover.", "The question is really about learning, not blame."],
        "The strong answer &middot; made-up example",
        [("Situation", "On a payments project I assumed &ldquo;customer&rdquo; meant the same thing to both teams."),
         ("Task", "I wrote the requirements, so the gap was mine."),
         ("Action", "Testing showed one team counted households, the other people. I owned it straight away, set up a joint session and rewrote 6 stories that day."),
         ("Result", "Go-live held. Since then I write a one-page glossary at every kick-off.")],
        [("Situation", "A real mistake, small enough to tell, big enough to matter."),
         ("Your part", "Own it in one sentence. No blame."),
         ("Action", "How you caught it and fixed it, quickly."),
         ("Change", "The habit you changed, and still use.")],
        "when I prepare for my next interview, I will pick one real mistake and write the habit it taught me.",
        "the best answers to this question end with a habit, not an apology.",
        "Your turn: what is a mistake that taught you a habit you still use?",
        "a real mistake, owned in one line, fixed fast, and a habit that stops it happening again.")

# =============================================================== Wed 16 Dec 12:00 - soft skills: the late change (Midnight + Paper)
def soft_skills_late_change(mark):
    M, W = P["midnight"], P["paper"]; T = 4
    def k(p, i): return kick(p, "Soft skills", f"{i:02d} / {T:02d}")
    S = []
    S.append((M, f'''{k(M,1)}
      <div class="pad" style="top:240px">
        {chip(M, "The situation")}
        <h1 style="font-size:88px;margin-top:40px">The day before go-live,<br>a director asks for<br>{hl(M, "&ldquo;one small change&rdquo;.")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{M['mu']}">What people usually say,<br>and a better script.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "What people usually say", "#F6E3E8", "#8E1F42")}
        <div style="margin-top:34px;display:flex;flex-direction:column;gap:18px">
          {box(W, '<b style="font-size:34px">&ldquo;Sure, no problem.&rdquo;</b><br><span style="color:#6E6E73">You take on the risk quietly. If testing slips, it&rsquo;s your name on it.</span>', bg="#FFFFFF", size=28, pad="30px 34px")}
          {box(W, '<b style="font-size:34px">&ldquo;No, it&rsquo;s too late.&rdquo;</b><br><span style="color:#6E6E73">Probably true, but it closes the door. The director stops bringing you problems.</span>', bg="#FFFFFF", size=28, pad="30px 34px")}
        </div>
        <p style="font-size:30px;font-weight:600;margin-top:36px;line-height:1.36">Both answers decide for them. {hl(W, "A better one lets them choose.")}</p>
      </div>
      {src(W, "My reading.", 160)}'''))
    script = [("1. Show you care", "&ldquo;I want to get this right for you.&rdquo;"),
              ("2. Name the cost", "&ldquo;If we add it today, testing moves, so go-live moves to Friday.&rdquo;"),
              ("3. Offer two options", "&ldquo;We go live tomorrow and add it on the 8th. Or we add it now and go live Friday.&rdquo;"),
              ("4. Let them decide", "&ldquo;Which matters more to you: the date or the change?&rdquo;")]
    S.append((W, f'''{k(W,3)}
      <div class="pad" style="top:180px">
        {chip(W, "A better script &middot; my framework", "#E6EEFC")}
        <h2 style="font-size:58px;margin-top:24px">Don&rsquo;t say yes or no.<br>{hl(W, "Say what it costs.")}</h2>
        <div style="margin-top:32px">{rows(W, script, size=28, lead=250)}</div>
      </div>
      {src(W, "Script is my own; dates are an example.", 160)}'''))
    S.append((M, f'''{k(M,4)}
      <div class="pad" style="top:220px">
        <h1 style="font-size:84px">A trade-off they choose<br>is one {hl(M, "they own.")}</h1>
        <div style="margin-top:50px;background:#F5F5F7;color:#0B0D14;border-radius:26px;padding:26px 32px;font-size:27px;font-weight:600;line-height:1.4"><span style="color:#1B4FBF">Your move:</span> when a late change lands, I will name what moves and offer two options before I say yes or no.</div>
        {take(M, "pushing back well is a service, not a refusal.", 30, 34)}
        {ask(M, "Your turn: what is your go-to line when a late change lands?", 34)}
      </div>
      {src(M, "If-then plans help people follow through: Gollwitzer and Sheeran (2006), meta-analysis of 94 tests.", 160)}'''))
    return carousel(S, mark)

# =============================================================== Wed 16 Dec 14:00 - careers insight: UK AI Playbook read by a BA (Ivory)
def ai_playbook_ba(mark):
    I, W = P["ivory"], P["paper"]; T = 4
    def k(p, i): return kick(p, SERIES, f"{i:02d} / {T:02d}")
    S = []
    S.append((I, f'''{k(I,1)}
      <div class="pad" style="top:240px">
        {N(I, "10", 300)}
        <h1 style="font-size:84px;margin-top:20px">principles for AI in<br>UK government.<br>{hl(I, "4 of them are BA work.")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:46px;line-height:1.38;color:{I['mu']}">My reading of the government&rsquo;s AI Playbook,<br>as a business analyst.</p>
      </div>'''))
    S.append((I, f'''{k(I,2)}
      <div class="pad" style="top:180px">
        {chip(I, "What it is")}
        <h2 style="font-size:62px;margin-top:24px">A free guide for anyone<br>using AI in the {hl(I, "public sector.")}</h2>
        <div style="margin-top:40px">{rows(I, [
            ("Published", "10 February 2025, by the Government Digital Service."),
            ("For", "Civil servants and public sector bodies."),
            ("Covers", "More than generative AI: machine learning and computer vision too."),
            ("Core", "10 principles to follow when using AI in government.")], size=29, lead=200)}</div>
      </div>
      {src(I, "Sources: Artificial Intelligence Playbook for the UK Government (gov.uk, 10 Feb 2025). GDS blog, Launching the AI Playbook (10 Feb 2025).", 160)}'''))
    four = [("Principle 1", "&ldquo;You know what AI is and what its limitations are&rdquo;", "What happens when it is confidently wrong?"),
            ("Principle 4", "&ldquo;You have meaningful human control at the right stages&rdquo;", "Where exactly does a person check, and can they stop it?"),
            ("Principle 6", "&ldquo;You use the right tool for the job&rdquo;", "Would a simpler fix, like a better form, do?"),
            ("Principle 8", "&ldquo;You work with commercial colleagues from the start&rdquo;", "Who is talking to procurement this week?")]
    items = "".join(f'''<div style="padding:16px 0;border-top:1px solid {W['line']}">
        <div style="font-size:20px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{W['mu']}">{a}</div>
        <div style="font-size:26px;font-weight:500;line-height:1.3;margin-top:4px">{b}</div>
        <div style="font-size:28px;font-weight:700;line-height:1.3;margin-top:6px;color:{W['ac']}">Ask: {c}</div></div>''' for a,b,c in four)
    S.append((W, f'''{k(W,3)}
      <div class="pad" style="top:170px">
        {chip(W, "My reading &middot; the BA question", "#E6EEFC")}
        <div style="margin-top:16px">{items}</div>
      </div>
      {src(W, "Principle wording: AI Playbook for the UK Government (gov.uk). The questions are my own.", 160)}'''))
    S.append((I, f'''{k(I,4)}
      <div class="pad" style="top:180px">
        {chip(I, "Worked example &middot; made up")}
        <h2 style="font-size:54px;margin-top:22px">A council wants AI to sort<br>housing repair requests.</h2>
        <div style="margin-top:28px">{rows(I, [
            ("Wrong?", "A damp report tagged &ldquo;cosmetic&rdquo; waits weeks."),
            ("Control", "A person checks every request tagged urgent or health-related."),
            ("Tool", "Half the errors came from a free-text box. Fix the form first."),
            ("Buying", "Procurement joins at discovery, not at contract.")], size=27, lead=160)}</div>
        {take(I, "the Playbook isn&rsquo;t just for engineers. Most of it is requirements, process and change.", 27, 20)}
        {ask(I, "Your turn: which of the 10 principles do you see skipped most?", 20)}
      </div>
      {src(I, "Example is illustrative. Source: AI Playbook for the UK Government (gov.uk, 10 Feb 2025).", 146)}'''))
    return carousel(S, mark)

# =============================================================== Thu 17 Dec 17:00 - careers carousel: entry-level jobs and AI (Wine + Paper)
def entry_level_ai(mark):
    V, W = P["wine"], P["paper"]; T = 6
    def k(p, i): return kick(p, SERIES, f"{i:02d} / {T:02d}")
    OECD = "Source: OECD, The employment impact of AI: 2026 OECD AI Surveys of Employers and Workers (1 Dec 2026). 8,000+ employers, 22,000+ workers, 13 OECD countries plus Japan."
    DSIT = "Source: DSIT, A snapshot of entry-level hiring in the UK (8 Jun 2026), LinkedIn data. The report says this is not causal evidence of AI's impact."
    S = []
    S.append((V, f'''{k(V,1)}
      <div class="pad" style="top:240px">
        {chip(V, "What the data says")}
        <h1 style="font-size:92px;margin-top:40px">Is AI taking the<br>first rung off the<br>{hl(V, "career ladder?")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{V['mu']}">Two new datasets, read carefully.<br>Then what to do about it.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        <h2 style="font-size:64px">Mass AI job losses?<br>{hl(W, "Not in this data.")}</h2>
        <p style="font-size:28px;font-weight:500;margin-top:30px;color:{W['mu']}">Employers that use AI, over the past year:</p>
        <div style="margin-top:30px;display:flex;flex-direction:column;gap:36px">
          <div style="display:flex;align-items:center;gap:36px"><div style="width:250px;flex:none">{N(W, "39%", 110)}</div><div style="font-size:31px;font-weight:500;line-height:1.3">increased headcount</div></div>
          <div style="display:flex;align-items:center;gap:36px"><div style="width:250px;flex:none">{N(dict(W, num=W["tx"]), "11%", 110)}</div><div style="font-size:31px;font-weight:500;line-height:1.3">reduced headcount</div></div>
          <div style="display:flex;align-items:center;gap:36px"><div style="width:250px;flex:none">{N(dict(W, num=W["mu"]), "~1%", 110)}</div><div style="font-size:31px;font-weight:500;line-height:1.3">cut jobs with AI playing a major role</div></div>
        </div>
      </div>
      {src(W, OECD, 160)}'''))
    S.append((V, f'''{k(V,3)}
      <div class="pad" style="top:200px">
        <p style="font-size:30px;font-weight:600;color:{V['mu']}">Where AI did lead to cuts&hellip;</p>
        <div style="margin-top:30px">{N(V, "47%", 220)}</div>
        <p style="font-size:38px;font-weight:600;line-height:1.3;margin-top:20px">of those employers said early-career staff were hit harder.<br><span style="color:{V['mu']}">9% said advanced-career staff were.</span></p>
        <div style="margin-top:40px;border-top:1px solid {V['line']};padding-top:26px;font-size:27px;font-weight:500;line-height:1.38;color:{V['mu']}">Scale check: that is 1.7% of all employers using AI. Small, but pointing one way.</div>
      </div>
      {src(V, OECD, 160)}'''))
    roles = [("Accountant", "&minus;29%"), ("Software Engineer", "&minus;27%"), ("Product Manager", "&minus;24%")]
    S.append((W, f'''{k(W,4)}
      <div class="pad" style="top:180px">
        {chip(W, "The UK picture", "#E6EEFC")}
        <h2 style="font-size:58px;margin-top:22px">{hl(W, "30 of 38")} entry-level jobs<br>are hiring less.</h2>
        <div style="margin-top:30px">{"".join(f'<div style="display:flex;justify-content:space-between;align-items:baseline;padding:16px 0;border-top:1px solid {W["line"]}"><span style="font-size:32px;font-weight:600">{a}</span><span style="font-size:44px;font-weight:700;color:#8E1F42">{b}</span></div>' for a,b in roles)}</div>
        <p style="font-size:27px;font-weight:500;margin-top:24px;line-height:1.38">Entry-level hiring, year on year to April 2026. In engineering, entry-level fell 19% against 10% for senior roles. Some of the biggest falls are in jobs where AI has become more capable.</p>
      </div>
      {src(W, DSIT, 160)}'''))
    S.append((W, f'''{k(W,5)}
      <div class="pad" style="top:180px">
        {chip(W, "What to do &middot; my reading", "#E6EEFC")}
        <div style="margin-top:20px">{rows(W, [
            ("Early career", "Show judgement, not just output. Bring one example of catching an AI mistake to every interview."),
            ("Senior", "Protect the junior route: real tasks, shadowing and feedback, not just the work AI can&rsquo;t do."),
            ("Organisations", "The OECD points to white-collar apprenticeships and micro-credentials to keep early-career routes open.")], size=29, lead=210)}</div>
      </div>
      {src(W, "Advice is my own, except the last row: " + OECD.replace("Source: ", ""), 160)}'''))
    S.append((V, f'''{k(V,6)}
      <div class="pad" style="top:220px">
        <p style="font-size:30px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{V['ac']}">My take</p>
        <h1 style="font-size:78px;margin-top:26px">The ladder is still there.<br>{hl(V, "The first rung is narrower.")}</h1>
        {ask(V, "Your turn: are juniors in your team getting real work, or only the leftovers AI can&rsquo;t do?", 50)}
        <p style="font-size:27px;font-weight:500;margin-top:40px;line-height:1.4;color:{V['mu']}">Save this. Follow for careers in the AI era.</p>
      </div>
      {src(V, "Sources: OECD, The employment impact of AI (1 Dec 2026). DSIT, A snapshot of entry-level hiring in the UK (8 Jun 2026). Neither proves AI caused the falls.", 160)}'''))
    return carousel(S, mark)

# =============================================================== Mon 21 Dec 12:00 - AI at work: brief AI like a new colleague (Mist + Paper)
def ai_brief_colleague(mark):
    Mi, W = P["mist"], P["paper"]; T = 5
    def k(p, i): return kick(p, "AI at work", f"{i:02d} / {T:02d}")
    S = []
    S.append((Mi, f'''{k(Mi,1)}
      <div class="pad" style="top:240px">
        {chip(Mi, "Worked example to try", "#FFFFFF")}
        <h1 style="font-size:92px;margin-top:40px">Brief AI like a<br>brilliant colleague<br>{hl(Mi, "on their first day.")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{Mi['mu']}">A 4-part brief, one worked example,<br>and the test to run before you send it.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "The problem", "#F6E3E8", "#8E1F42")}
        <div style="margin-top:30px">{box(W, '<b style="font-size:38px">&ldquo;Summarise this report.&rdquo;</b>', bg="#FFFFFF", pad="34px 38px")}</div>
        <p style="font-size:30px;font-weight:600;margin-top:34px;line-height:1.36">You get a summary. Just not the one your steering group needed.</p>
        <div style="margin-top:34px;border-top:1px solid {W['line']};padding-top:26px;font-size:29px;font-weight:500;line-height:1.38">Anthropic&rsquo;s own guidance: think of the model as &ldquo;a brilliant but new employee who lacks context&rdquo;.</div>
      </div>
      {src(W, "Source: Claude Platform Docs, Prompting best practices (Anthropic, opened 10 Dec 2026).", 160)}'''))
    parts = [("Context", "Who it&rsquo;s for and why it matters."),
             ("Task", "The exact output you want."),
             ("Format", "Length, structure, or an example to copy."),
             ("Checks", "What to flag: gaps, guesses, anything unsure.")]
    S.append((Mi, f'''{k(Mi,3)}
      <div class="pad" style="top:180px">
        {chip(Mi, "The 4-part brief &middot; my framework", "#FFFFFF")}
        <h2 style="font-size:62px;margin-top:24px">What you&rsquo;d tell a<br>{hl(Mi, "new starter.")}</h2>
        <div style="margin-top:30px;display:grid;grid-template-columns:1fr 1fr;gap:16px">{"".join(f'<div style="background:#fff;border-radius:24px;padding:26px 28px;height:190px"><div style="font-size:34px;font-weight:700;color:{Mi["ac"]}">{a}</div><div style="font-size:27px;font-weight:500;line-height:1.34;margin-top:10px">{b}</div></div>' for a,b in parts)}</div>
      </div>
      {src(Mi, "My framework, built on Anthropic's guidance: give context and motivation, be specific about output and format, and use examples.", 160)}'''))
    brief = [("Context", "This goes to Thursday&rsquo;s steering group. They have 5 minutes and must decide whether to fund phase 2."),
             ("Task", "Summarise the attached discovery report as a decision note."),
             ("Format", "Under 200 words: the problem, 3 findings, the cost, a recommendation."),
             ("Checks", "Quote the page for every figure. List anything the report doesn&rsquo;t answer.")]
    S.append((W, f'''{k(W,4)}
      <div class="pad" style="top:180px">
        {chip(W, "Worked example &middot; made up", "#E6EEFC")}
        <h2 style="font-size:56px;margin-top:22px">The same task,<br>{hl(W, "properly briefed.")}</h2>
        <div style="margin-top:26px">{rows(W, brief, size=28, lead=150)}</div>
      </div>
      {src(W, "Illustrative example, not a documented case.", 160)}'''))
    S.append((Mi, f'''{k(Mi,5)}
      <div class="pad" style="top:180px">
        {chip(Mi, "The test before you send", "#FFFFFF")}
        <h2 style="font-size:54px;margin-top:22px">Would a colleague with<br>no context {hl(Mi, "know what to do?")}</h2>
        <p style="font-size:27px;font-weight:500;margin-top:20px;line-height:1.38;color:{Mi['mu']}">Anthropic&rsquo;s key test: if they&rsquo;d be confused, the model will be too.</p>
        <div style="margin-top:20px">{rows(Mi, [
            ("Still check", "Every figure against the page it quotes."),
            ("It can&rsquo;t know", "The politics, the history, what was said in the corridor.")], size=27, lead=190)}</div>
        {take(Mi, "a vague brief gets a vague answer. Briefing is a BA skill.", 28, 18)}
        {ask(Mi, "Your turn: what is one line you now add to every AI brief?", 18)}
      </div>
      {src(Mi, "Source: Claude Platform Docs, Prompting best practices (Anthropic). Checks and take: my own.", 146)}'''))
    return carousel(S, mark)

POSTS = {
 "2026-12-11-1700-ai-this-week-crypto": ai_this_week,
 "2026-12-14-1200-ai-transcript-user-stories": ai_transcript_stories,
 "2026-12-14-1400-interview-disagreed-stakeholder": interview_disagreed,
 "2026-12-16-1200-soft-skills-late-change": soft_skills_late_change,
 "2026-12-16-1400-ai-playbook-ba": ai_playbook_ba,
 "2026-12-17-1700-entry-level-ai": entry_level_ai,
 "2026-12-21-1200-ai-brief-like-colleague": ai_brief_colleague,
 "2026-12-21-1400-interview-mistake": interview_mistake,
}

async def render(slug, mark):
    secs = POSTS[slug](mark)
    out = ROOT / "out" / slug / mark
    out.mkdir(parents=True, exist_ok=True)
    html = f"<!doctype html><html><head><meta charset='utf-8'><style>{CSS}{EXTRA}</style></head><body>{''.join(secs)}</body></html>"
    (out / "page.html").write_text(html)
    async with async_playwright() as pw:
        b = await pw.chromium.launch(executable_path="/usr/bin/google-chrome")
        pg = await b.new_page(viewport={"width": 1080, "height": 1350})
        await pg.set_content(html)
        await pg.evaluate("document.fonts.ready")
        over = await pg.evaluate("""() => [...document.querySelectorAll('section')].map((s,i)=>{
            const r=s.getBoundingClientRect(); const pads=[...s.querySelectorAll('.pad:not(.kick):not(.foot):not(.src)')];
            const src=s.querySelector('.src'); const foot=s.querySelector('.foot');
            const lim = src? src.getBoundingClientRect().top - 12 : foot.getBoundingClientRect().top - 24;
            let m=0; pads.forEach(p=>{p.querySelectorAll('*').forEach(e=>{const b=e.getBoundingClientRect().bottom; if(b>m)m=b;})});
            let wide=0; s.querySelectorAll('*').forEach(e=>{ if(e.scrollWidth>e.clientWidth+2 && getComputedStyle(e).overflow!=='visible') wide++; });
            const srcTop = src? src.getBoundingClientRect().bottom : 0; const footTop = foot.getBoundingClientRect().top;
            return {i:i+1, contentBottom:Math.round(m-r.top), limit:Math.round(lim-r.top), srcClash: src && srcTop > footTop - 8};})""")
        bad = 0
        for o in over:
            flag = "OVERLAP" if o["contentBottom"] > o["limit"] or o["srcClash"] else "ok"
            bad += flag != "ok"
            print(f"  {slug} {mark} p{o['i']}: content ends {o['contentBottom']} / limit {o['limit']} {flag}")
        els = await pg.query_selector_all("section")
        for i, s in enumerate(els, 1):
            await s.screenshot(path=str(out / f"slide-{i:02d}.png"))
        from PIL import Image
        ims = [Image.open(out / f"slide-{i:02d}.png").convert("RGB") for i in range(1, len(els) + 1)]
        ims[0].save(out / "carousel.pdf", save_all=True, append_images=ims[1:], resolution=72, quality=92)
        await b.close()
    return bad

if __name__ == "__main__":
    slugs = sys.argv[1:] or list(POSTS)
    total = 0
    for s in slugs:
        for m in ("personal", "blatech"):
            total += asyncio.run(render(s, m))
    print("done; overlaps:", total)
