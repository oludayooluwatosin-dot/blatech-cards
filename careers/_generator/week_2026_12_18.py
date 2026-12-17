"""Careers in the AI era: posts for 18-23 Dec 2026 (weekly run of 17 Dec 2026).
Multi-page posts that teach by doing. Renders personal and blatech versions to out/<slug>/<mark>/.
Usage: python3 week_2026_12_18.py [slug ...]
"""
import sys, pathlib, asyncio
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from week_2026_12_04 import P, N, kick, src, hl, num_style
from week_2026_12_11 import chip, label, box, rows, take, ask, carousel
import week_2026_12_11 as W11

ROOT = pathlib.Path(__file__).parent

# =============================================================== Fri 18 Dec 17:00 - AI this week, roundup (Midnight + Paper + Ivory + Wine)
def ai_this_week(mark):
    M, W, I, Wi = P["midnight"], P["paper"], P["ivory"], P["wine"]; T = 6
    def k(p, i): return kick(p, "AI this week", f"{i:02d} / {T:02d}")
    S = []
    items = [("1", "A new OpenAI model that works for hours"),
             ("2", "AI productivity gains, and a widening gap"),
             ("3", "The UK's four &ldquo;Trusted AI&rdquo; guardrails"),
             ("4", "AI behind a fake job-offer scheme")]
    S.append((M, f'''{k(M,1)}
      <div class="pad" style="top:200px">
        {chip(M, "Week to 17 December 2026")}
        <h1 style="font-size:88px;margin-top:36px">4 AI updates.<br>{hl(M, "What each means<br>for your job.")}</h1>
        <div style="margin-top:44px">{rows(M, items, size=30, lead=60)}</div>
        <p style="font-size:26px;font-weight:600;margin-top:30px;color:{M['mu']}">Each checked against the original announcement or report.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "11 Dec &middot; OpenAI", "#E6EEFC")}
        <h2 style="font-size:64px;margin-top:24px">GPT-6.3 Astra can work<br>on one request {hl(W, "for hours.")}</h2>
        <div style="margin-top:34px">{rows(W, [
            ("Persistent mode", "OpenAI says it can work alone &ldquo;for hours, sometimes for more than a day&rdquo;."),
            ("Audio and video", "It understands uploaded audio and video directly, not only from a transcript."),
            ("Who gets it", "Paid ChatGPT plans (Plus, Pro, Business, Edu, Enterprise), Codex and the API.")], size=28, lead=230)}</div>
        <div style="margin-top:30px;font-size:29px;font-weight:600;line-height:1.38"><span style="color:{W['ac']}">For your job:</span> the longer AI works alone, the more the brief and the final check matter. Write down what &ldquo;done&rdquo; means before you hand it over.</div>
      </div>
      {src(W, "Source: OpenAI, Introducing GPT-6.3 Astra (openai.com), announced 11 Dec 2026 (OpenAI Developer Community).", 160)}'''))
    S.append((M, f'''{k(M,3)}
      <div class="pad" style="top:180px">
        {chip(M, "15 Dec &middot; two new reports")}
        <h2 style="font-size:62px;margin-top:24px">The gains are showing.<br>{hl(M, "So is the gap.")}</h2>
        <div style="margin-top:36px;display:flex;align-items:center;gap:30px">{N(M, "20%+", 120)}
          <div style="font-size:27px;font-weight:500;line-height:1.34">Rise in labour productivity in AI-exposed US industries since late 2022, against 3% in less exposed ones. The authors say AI is &ldquo;likely not the only cause&rdquo;.</div></div>
        <div style="margin-top:34px;display:flex;align-items:center;gap:30px;border-top:1px solid {M['line']};padding-top:30px">{N(M, "8.1&times;", 120)}
          <div style="font-size:27px;font-weight:500;line-height:1.34">How much more AI output (tokens) per active user the top 10% of ChatGPT Enterprise firms generate than typical firms. It was 4.9&times; in May.</div></div>
        <div style="margin-top:30px;font-size:28px;font-weight:600;line-height:1.38"><span style="color:{M['ac']}">For your job (my reading):</span> where you work may shape your AI skills as much as what you do on your own.</div>
      </div>
      {src(M, "Sources: Anthropic Economic Index report, Undercurrents (15 Dec 2026), US data to Q2 2026. OpenAI, Enterprise Signals (15 Dec 2026): its own customer data, Nov 2026; output tokens are not a measure of business value.", 146)}'''))
    g = [("Human control", "People can spot when AI goes wrong and step in."),
         ("Transparency", "Developers share the risks and report incidents quickly."),
         ("Independent checks", "Outside experts can verify risks are managed."),
         ("A force for good", "AI is kept away from people who would do harm.")]
    S.append((I, f'''{k(I,4)}
      <div class="pad" style="top:180px">
        {chip(I, "15 Dec &middot; No 10")}
        <h2 style="font-size:60px;margin-top:24px">The UK will treat AI as<br>{hl(I, "&ldquo;foundational&rdquo;.")} With 4 guardrails.</h2>
        <div style="margin-top:30px">{rows(I, g, size=28, lead=250)}</div>
        <div style="margin-top:26px;font-size:29px;font-weight:600;line-height:1.38"><span style="color:{I['ac']}">For your job (my reading):</span> &ldquo;humans must be able to spot when it goes wrong&rdquo; is a job description. Practise being that person.</div>
      </div>
      {src(I, "Source: Prime Minister's Office, Plan for Britain will treat AI as foundational to the economy (gov.uk, 15 Dec 2026). Guardrails summarised.", 160)}'''))
    signs = ["A large one-off payment for an ordinary job", "An app to install from outside the official app store", "Being told what not to say about where you are going"]
    S.append((Wi, f'''{k(Wi,5)}
      <div class="pad" style="top:180px">
        {chip(Wi, "15 Dec &middot; Anthropic, Meta, OpenAI")}
        <h2 style="font-size:58px;margin-top:24px">AI helped run a fake<br>{hl(Wi, "job-offer scheme.")}</h2>
        <p style="font-size:28px;font-weight:500;margin-top:26px;line-height:1.38">Job seekers in countries such as Zimbabwe, DR Congo and Ecuador were offered jobs such as drivers and technicians. The aim was to sign them up to the Russian armed forces. The three companies say they have disrupted it.</p>
        {label(Wi, "Warning signs from the case", 30)}
        <div style="margin-top:8px">{rows(Wi, signs, size=28)}</div>
        <div style="margin-top:24px;font-size:28px;font-weight:600;line-height:1.38"><span style="color:{Wi['ac']}">For your job:</span> if an offer is fast, generous and secret, stop and check.</div>
      </div>
      {src(Wi, "Source: Anthropic, Disrupting a deceptive recruitment operation (anthropic.com, 15 Dec 2026). Warning signs drawn from the case details.", 150)}'''))
    S.append((M, f'''{k(M,6)}
      <div class="pad" style="top:220px">
        <p style="font-size:30px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:{M['ac']}">My take</p>
        <h1 style="font-size:72px;margin-top:28px">AI is doing longer<br>work on its own.</h1>
        <h1 class="n" style="font-size:72px;margin-top:20px;{num_style(M)}">The person who checks<br>it matters more.</h1>
        {ask(M, "Your turn: which of these 4 will change your work first?", 56)}
        <p style="font-size:28px;font-weight:500;margin-top:36px;line-height:1.4;color:{M['mu']}">Follow for AI updates that matter for your job.</p>
      </div>
      {src(M, "Sources: OpenAI (11 Dec 2026); Anthropic Economic Index (15 Dec 2026); OpenAI Enterprise Signals (15 Dec 2026); Prime Minister's Office, gov.uk (15 Dec 2026); Anthropic threat report (15 Dec 2026).", 150)}'''))
    return carousel(S, mark)

# =============================================================== Tue 22 Dec 17:00 - careers insight: mentor or sponsor? (Wine + Ivory)
def mentor_sponsor(mark):
    Wi, I = P["wine"], P["ivory"]; T = 5
    def k(p, i): return kick(p, "Careers in the AI era", f"{i:02d} / {T:02d}")
    S = []
    S.append((Wi, f'''{k(Wi,1)}
      <div class="pad" style="top:240px">
        {chip(Wi, "Careers insight")}
        <h1 style="font-size:90px;margin-top:40px">Your mentor gives<br>advice. Who says<br>{hl(Wi, "your name in the room?")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{Wi['mu']}">Mentor or sponsor: what each does,<br>a worked example, and the ask.</p>
      </div>'''))
    S.append((I, f'''{k(I,2)}
      <div class="pad" style="top:180px">
        {chip(I, "The problem")}
        <h2 style="font-size:62px;margin-top:24px">Good work. Good reviews.<br>{hl(I, "Still passed over.")}</h2>
        <p style="font-size:30px;font-weight:500;margin-top:34px;line-height:1.4">Sylvia Ann Hewlett&rsquo;s argument: mentors &ldquo;provide a sounding board&rdquo;, but they are &ldquo;not your ticket to the top&rdquo;.</p>
        <p style="font-size:30px;font-weight:500;margin-top:24px;line-height:1.4">A sponsor is a senior champion who <b>advocates for you</b> when a promotion or a raise is decided.</p>
      </div>
      {src(I, "Source: Sylvia Ann Hewlett, Forget a Mentor, Find a Sponsor (Harvard Business Review Press, 2013). A 2013 book: the idea, not new data.", 160)}'''))
    tbl = [("Mentor", "Helps you grow. Talks <b>to</b> you. Usually long-term."),
           ("Sponsor", "Puts you forward for a specific opportunity. Talks <b>about</b> you. Often short and one-off."),
           ("Both", "One person can be both. Seek both.")]
    S.append((Wi, f'''{k(Wi,3)}
      <div class="pad" style="top:180px">
        {chip(Wi, "Framework")}
        <h2 style="font-size:64px;margin-top:24px">Mentors grow you.<br>{hl(Wi, "Sponsors move you.")}</h2>
        <div style="margin-top:38px">{rows(Wi, tbl, size=30, lead=180)}</div>
      </div>
      {src(Wi, "Framework after Hewlett (2013) and Stanford Medicine, Sponsorship (med.stanford.edu): sponsorship is &ldquo;transactional and often episodic&rdquo;; mentorship &ldquo;usually longitudinal&rdquo;.", 150)}'''))
    S.append((I, f'''{k(I,4)}
      <div class="pad" style="top:180px">
        {chip(I, "Worked example &middot; made up")}
        <h2 style="font-size:54px;margin-top:22px">A BA wants to lead<br>{hl(I, "the next AI pilot.")}</h2>
        {label(I, "To a mentor", 34)}
        <div style="margin-top:12px">{box(I, "&ldquo;What should I learn to be ready to lead a pilot?&rdquo;", size=29)}</div>
        {label(I, "To a sponsor", 26)}
        <div style="margin-top:12px">{box(I, "&ldquo;The pilot lead is chosen next month. Would you put my name forward? Here are two results from this year you could point to.&rdquo;", bg="#14213D", fg="#F3EFE7", size=29)}</div>
        <p style="font-size:27px;font-weight:500;margin-top:24px;line-height:1.38;color:{I['mu']}">The second ask is specific, timed, and gives them the evidence.</p>
      </div>
      {src(I, "Illustrative example, not a documented case.", 160)}'''))
    S.append((Wi, f'''{k(Wi,5)}
      <div class="pad" style="top:180px">
        {chip(Wi, "Your move")}
        <div style="margin-top:26px;background:{Wi['card']};border-radius:24px;padding:28px 32px;font-size:30px;font-weight:600;line-height:1.38">When I hear about an opportunity I want, I will tell one senior person, in one line, why I&rsquo;m ready.</div>
        {take(Wi, "sponsors take a risk on you. Make it an easy one with clear evidence.", 30, 34)}
        {ask(Wi, "Your turn: who would say your name in a room you&rsquo;re not in?", 34)}
        <p style="font-size:27px;font-weight:500;margin-top:34px;color:{Wi['mu']}">Save this for your next career conversation.</p>
      </div>
      {src(Wi, "Sources: Hewlett (2013); Stanford Medicine, Sponsorship. If-then plans: Gollwitzer and Sheeran (2006), meta-analysis of 94 studies.", 150)}'''))
    return carousel(S, mark)

# =============================================================== Wed 23 Dec 12:00 - soft skills: the handover before leave (Mist + Paper)
def soft_skills_handover(mark):
    Mi, W = P["mist"], P["paper"]; T = 4
    def k(p, i): return kick(p, "Soft skills", f"{i:02d} / {T:02d}")
    S = []
    S.append((Mi, f'''{k(Mi,1)}
      <div class="pad" style="top:240px">
        {chip(Mi, "Soft skills &middot; script", "#FFFFFF")}
        <h1 style="font-size:90px;margin-top:40px">Off for Christmas?<br>Write the handover<br>{hl(Mi, "that lets you switch off.")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{Mi['mu']}">The situation, what most people send,<br>and a better script.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "The situation &middot; made up", "#E6EEFC")}
        <p style="font-size:32px;font-weight:600;margin-top:28px;line-height:1.38">You&rsquo;re off from tomorrow. A supplier contract needs sign-off while you&rsquo;re away.</p>
        {label(W, "What people usually send", 40)}
        <div style="margin-top:14px">{box(W, "&ldquo;Everything&rsquo;s on the shared drive. Shout if you need anything!&rdquo;", bg="#FFFFFF", size=34, pad="34px 38px")}</div>
        {label(W, "Why it fails (my reading)", 40)}
        <div style="margin-top:8px">{rows(W, ["&ldquo;Shout if you need anything&rdquo; invites the call.", "&ldquo;Everything&rdquo; is not a place anyone can find.", "Nobody knows what they&rsquo;re allowed to decide."], size=29)}</div>
      </div>'''))
    script = [("Status", "The contract is with legal, expected back on 29 Dec."),
              ("Decisions", "If legal signs it off, Priya can approve. If they ask for changes, it waits for me on 5 Jan."),
              ("Where", "Contract and open questions: the &ldquo;Supplier 2027&rdquo; folder, file 01."),
              ("Contact", "Anything urgent that can&rsquo;t wait: Sam. I won&rsquo;t be checking email.")]
    S.append((Mi, f'''{k(Mi,3)}
      <div class="pad" style="top:180px">
        {chip(Mi, "The better script &middot; made up", "#FFFFFF")}
        <h2 style="font-size:58px;margin-top:22px">Four lines. Every<br>{hl(Mi, "question answered.")}</h2>
        <div style="margin-top:30px">{rows(Mi, script, size=28, lead=180)}</div>
      </div>
      {src(Mi, "Names, dates and folder are made up.", 160)}'''))
    S.append((W, f'''{k(W,4)}
      <div class="pad" style="top:180px">
        {chip(W, "Why it works &middot; my framework", "#E6EEFC")}
        <div style="margin-top:22px">{rows(W, [
            ("Status", "Where things stand, with a date."),
            ("Decisions", "Who can decide what, as if-then rules."),
            ("Where", "One exact place, not &ldquo;the drive&rdquo;."),
            ("Contact", "One name for urgent things, and your boundary.")], size=28, lead=180)}</div>
        {take(W, "a good handover is a list of decisions, not a list of files.", 30, 30)}
        {ask(W, "Your turn: what is the one line your handovers always miss?", 30)}
      </div>
      {src(W, "Framework and script: my own.", 160)}'''))
    return carousel(S, mark)

# =============================================================== Wed 23 Dec 14:00 - careers insight / template: year-end review (Gold + Paper)
def year_end_review(mark):
    G, W = P["gold"], P["paper"]; T = 5
    def k(p, i): return kick(p, "Careers in the AI era", f"{i:02d} / {T:02d}")
    S = []
    S.append((G, f'''{k(G,1)}
      <div class="pad" style="top:240px">
        {chip(G, "Template &middot; save this")}
        <h1 style="font-size:92px;margin-top:40px">Review your year<br>{hl(G, "before someone<br>else does.")}</h1>
        <p style="font-size:34px;font-weight:500;margin-top:50px;line-height:1.38;color:{G['mu']}">6 questions, an evidence log,<br>and one if-then habit for January.</p>
      </div>'''))
    S.append((W, f'''{k(W,2)}
      <div class="pad" style="top:180px">
        {chip(W, "The problem", "#E6EEFC")}
        <h2 style="font-size:60px;margin-top:24px">&ldquo;What did you achieve<br>{hl(W, "this year?&rdquo;")}</h2>
        <p style="font-size:30px;font-weight:500;margin-top:34px;line-height:1.4">The answer is scattered across emails, chats, tickets and slides.</p>
        <p style="font-size:30px;font-weight:500;margin-top:20px;line-height:1.4">The quiet days at the end of the year are a good time to collect it, while you still remember the details.</p>
      </div>'''))
    qs = [("1", "What did I deliver that someone else used?"),
          ("2", "What changed because of it? A number, if I have one."),
          ("3", "What can I do now that I couldn&rsquo;t in January?"),
          ("4", "Where did I use AI, and how did I check it?"),
          ("5", "Who helped me, and who did I help?"),
          ("6", "What do I want more of, and less of, next year?")]
    S.append((G, f'''{k(G,3)}
      <div class="pad" style="top:180px">
        {chip(G, "6 questions &middot; my framework")}
        <div style="margin-top:26px">{rows(G, qs, size=30, lead=50)}</div>
      </div>
      {src(G, "Questions: my own framework.", 160)}'''))
    head = "".join(f'<th style="color:#6E6E73">{h}</th>' for h in ["When", "What I did", "Result", "Proof"])
    ex = "".join(f'<td>{c}</td>' for c in ["Mar", "Mapped the repairs booking process", "Steps cut from 9 to 5", "Process map v3, signed off"])
    blank = "".join('<td style="height:58px"></td>' for _ in range(4))
    S.append((W, f'''{k(W,4)}
      <div class="pad" style="top:180px">
        {chip(W, "The evidence log", "#E6EEFC")}
        <h2 style="font-size:56px;margin-top:22px">One line per win.<br>{hl(W, "Proof attached.")}</h2>
        <table class="tbl" style="margin-top:30px;background:#FFFFFF;border-radius:20px">
          <tr style="border-bottom:1px solid {W['line']}">{head}</tr>
          <tr style="border-bottom:1px solid {W['line']}">{ex}</tr>
          <tr style="border-bottom:1px solid {W['line']}">{blank}</tr>
          <tr>{blank}</tr>
        </table>
        <p style="font-size:26px;font-weight:500;margin-top:22px;line-height:1.38;color:{W['mu']}">First row is a made-up example. Add &ldquo;Who saw it&rdquo; if you can.</p>
      </div>
      {src(W, "Template: my own.", 160)}'''))
    S.append((G, f'''{k(G,5)}
      <div class="pad" style="top:180px">
        {chip(G, "Your if-then habit")}
        <div style="margin-top:26px;background:{G['card']};border-radius:24px;padding:28px 32px;font-size:31px;font-weight:600;line-height:1.38">When I finish something that matters, I will add one line to the log that day.</div>
        <p style="font-size:27px;font-weight:500;margin-top:24px;line-height:1.38;color:{G['mu']}">Why if-then: in a 2006 meta-analysis of 94 studies, plans written this way improved goal achievement more than goals alone (d = 0.65).</p>
        {take(G, "your evidence log is the brief a sponsor needs.", 30, 28)}
        {ask(G, "Your turn: which of the 6 questions is hardest for you this year?", 28)}
      </div>
      {src(G, "Source: Gollwitzer and Sheeran (2006), Implementation intentions and goal achievement, Advances in Experimental Social Psychology 38. Questions and log: my own.", 146)}'''))
    return carousel(S, mark)

POSTS = {
 "2026-12-18-1700-ai-this-week-roundup": ai_this_week,
 "2026-12-22-1700-mentor-or-sponsor": mentor_sponsor,
 "2026-12-23-1200-soft-skills-handover": soft_skills_handover,
 "2026-12-23-1400-year-end-review": year_end_review,
}

if __name__ == "__main__":
    W11.POSTS.update(POSTS)
    slugs = sys.argv[1:] or list(POSTS)
    total = 0
    for s in slugs:
        for m in ("personal", "blatech"):
            total += asyncio.run(W11.render(s, m))
    print("done; overlaps:", total)
