"""Worked examples of house style v2 (23 Dec 2026). Copy the pattern, not the words.
python3 samples_house_style.py  -> out/sample-*/{personal,blatech}/
"""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from house_style import Workshop, Editorial, render, vocab_card_html, render_card

# ---------- Workshop: soft skills (4 pages)
def handover(mark):
    k = Workshop(mark)
    return k, [
        k.cover("Soft skills &middot; workshop notes", "Off for Christmas? Write the handover that lets you switch off.",
                mark_word="switch off", notes=[("status", None), ("decisions", None), ("where", None), ("who to call", None)],
                hand="four lines. that&rsquo;s it."),
        k.page("What most of us send",
               k.h("The handover that brings the call.", 76) +
               k.card("The usual message", "&ldquo;Everything&rsquo;s on the shared drive. Shout if you need anything!&rdquo;", top=40, rot=-.6, size=34) +
               k.hand("&uarr; &ldquo;shout&rdquo; is an invitation", 42, -2, 26, 300) +
               k.rows([("Everything", "is not a place anyone can find."), ("Shout", "means you are still on call."), ("Missing", "who is allowed to decide what.")], lead=210, top=20)),
        k.page("The better version",
               k.h("Four lines. Every question answered.", 72) +
               k.rows([("Status", "The contract is with legal, expected back on 29 Dec."),
                       ("Decisions", "If legal signs it off, Priya can approve. If they ask for changes, it waits for me on 5 Jan."),
                       ("Where", "Contract and open questions: the &ldquo;Supplier 2027&rdquo; folder, file 01."),
                       ("Contact", "Anything urgent that can&rsquo;t wait: Sam. I won&rsquo;t be checking email.")], lead=190, top=34),
               source="Names, dates and folder are made up."),
        k.page("Before you log off",
               k.h("A handover isn&rsquo;t a list of files.", 80) +
               k.h("It&rsquo;s a list of <span class='mk'>decisions</span>.", 80) +
               k.p("That&rsquo;s my take. Write the four lines, send them, then actually switch off.", 30, 40) +
               k.card("Over to you", "What&rsquo;s the one line your handovers always miss?", dark=True, top=40, rot=.5),
               source="Framework and script: my own."),
    ]

# ---------- Editorial: careers insight (5 pages)
def mentor(mark):
    k = Editorial(mark)
    return k, [
        k.cover("Careers", "December 2026", "Your mentor<br>gives advice.<br><em>Who says your<br>name in the room?</em>",
                "On the people who grow you, the people who move you, and how to ask for the second kind.", size=136),
        k.page("The idea",
               k.p("Sylvia Ann Hewlett made the point in 2013: a mentor is a sounding board. They talk <i>to</i> you. A sponsor spends their own standing to put you forward for something specific. They talk <i>about</i> you.", 32, 0, drop=True) +
               k.pull("Mentors grow you.<br><em>Sponsors move you.</em>") +
               k.cols([("Mentor", "Long-term. Advice, perspective, confidence."), ("Sponsor", "Short and specific. A name, a room, a decision.")]),
               source="Hewlett, Forget a Mentor, Find a Sponsor (HBR Press, 2013). Stanford Medicine, Sponsorship: &ldquo;transactional and often episodic&rdquo;."),
        k.page("The ask",
               k.h("Same senior person.<br><em>Two different asks.</em>", 96) +
               k.cols([("To a mentor", "&ldquo;What should I learn to be ready to lead a pilot?&rdquo;"),
                       ("To a sponsor", "&ldquo;The pilot lead is chosen next month. Would you put my name forward? Here are two results you could point to.&rdquo;")], top=60, size=31) +
               k.p("The second one is specific, it has a date, and it hands them the evidence.", 28, 50, muted=True),
               source="Made-up example."),
        k.page("How I see it",
               k.h("Sponsors take a risk<br>on you.", 110) + k.h("<em>Make it an easy one.</em>", 110, 20) +
               k.p("Write down two results from this year that someone senior could repeat in a meeting without you there.", 31, 50, maxw=820), dark=True),
        k.page("Your move",
               k.p("When I hear about an opportunity I want, I will tell one senior person, in one line, why I&rsquo;m ready.", 40, 0) +
               k.pull("Who would say your name<br>in a room you&rsquo;re not in?", 80, 70),
               source="Sources: Hewlett (2013); Stanford Medicine, Sponsorship. If-then plans: Gollwitzer and Sheeran (2006), meta-analysis of 94 studies."),
    ]

ENDPOINT_SVG = '''<svg viewBox="0 0 936 300" width="936" height="300" xmlns="http://www.w3.org/2000/svg" font-family="Grot">
<text x="40" y="36" font-size="22" fill="#6E6E73" font-weight="500">A supplier's appointments API</text>
<rect x="40" y="56" width="856" height="62" rx="6" fill="#F5F5F7"/><rect x="58" y="70" width="92" height="34" rx="4" fill="#1D1D1F"/><text x="104" y="94" font-size="20" fill="#fff" text-anchor="middle" font-family="Mono">GET</text><text x="172" y="96" font-size="28" fill="#1D1D1F" font-family="Mono">/appointments</text><text x="876" y="96" font-size="22" fill="#6E6E73" text-anchor="end">read the list</text>
<rect x="40" y="130" width="856" height="62" rx="6" fill="#F5F5F7"/><rect x="58" y="144" width="92" height="34" rx="4" fill="#1D1D1F"/><text x="104" y="168" font-size="20" fill="#fff" text-anchor="middle" font-family="Mono">POST</text><text x="172" y="170" font-size="28" fill="#1D1D1F" font-family="Mono">/appointments</text><text x="876" y="170" font-size="22" fill="#6E6E73" text-anchor="end">create a booking</text>
<rect x="40" y="204" width="856" height="62" rx="6" fill="none" stroke="#E2553A" stroke-width="3" stroke-dasharray="10 8"/><text x="104" y="244" font-size="26" fill="#E2553A" text-anchor="middle" font-family="Mono">?</text><text x="172" y="244" font-size="28" fill="#E2553A">cancel a booking</text><text x="876" y="244" font-size="22" fill="#E2553A" text-anchor="end">no endpoint listed</text></svg>'''

if __name__ == "__main__":
    out = pathlib.Path(__file__).parent / "out"
    bad = 0
    for name, fn in (("sample-workshop-handover", handover), ("sample-editorial-mentor", mentor)):
        for m in ("personal", "blatech"):
            k, pages = fn(m)
            bad += render(name, pages, k)
    card = dict(tag="BA vocabulary", word="Endpoint", definition="A specific address where an API receives requests for one particular resource or function.",
                note="Each endpoint is one address for one job. Illustrative.",
                practice="Hypothetical: a supplier's API lists GET and POST for appointments but nothing to cancel one. The analyst raises the gap before the contract is signed.")
    (out / "sample-poster-vocab").mkdir(parents=True, exist_ok=True)
    for g in range(3):
        for m in ("personal", "blatech"):
            bad += render_card(vocab_card_html(card, ENDPOINT_SVG, m, g), out / "sample-poster-vocab" / f"endpoint-{m}-g{g}.png")
    print("overlaps:", bad)
