"""Builds the free practice-question pages for TLC Exam Prep (/tlc/) and SPSV Test Ireland (/spsv/)
from each app's own question bank. Same layout as /seru/ (built by pco_prep/tool/make_seru_page.py).

    python -I tools/make_exam_pages.py

Run from the bevylabs.github.io folder. To change a sample, edit that page's "picks" (question IDs).
"""
import html
import json
import pathlib

SITE = pathlib.Path(__file__).resolve().parent.parent
APPS = SITE.parent
UPDATED = "2026-12-10"

PAGES = {
    "tlc": {
        "bank": APPS / "tlc_prep/assets/questions/tlc.json",
        "lang": "en-US",
        "play": "https://play.google.com/store/apps/details?id=com.bevylabs.tlc_prep",
        "privacy": "../tlc_prep_privacy_policy.html",
        "colors": ("#b45309", "#ffffff", "#fdf3e3", "#f59e0b", "#231503", "#33260f"),
        "title": "Free TLC Exam Practice Questions with Answers (NYC, 2026)",
        "description": "{count} free practice questions with answers for the NYC TLC driver license exam, "
                       "the exam format, how to prepare, and a TLC exam prep app with no subscription.",
        "og_title": "Free TLC exam practice questions with answers",
        "og_description": "Try {count} TLC driver license exam questions for New York City taxi and for-hire "
                          "drivers, with explanations in English, Spanish, Bengali, Urdu and Arabic.",
        "eyebrow": "TLC driver license exam · New York City taxi and for-hire",
        "h1": "Free TLC exam practice questions with answers",
        "lead": "{count} questions like the real TLC driver license exam, each with a clear explanation, in "
                "English, Spanish, Bengali, Urdu or Arabic. Tap an answer to check it.",
        "cta": "Get all 542 questions on Android",
        "cta_small": "From the TLC Exam Prep app by BevyLabs. Free to try, then $9.99 once. No subscription.",
        "facts": [("80", "multiple-choice questions"), ("2 hours", "to finish"),
                  ("70%", "needed to pass (56 right)"), ("4", "exam languages: English, Spanish, Bengali, Urdu")],
        "facts_note": 'Check the <a href="https://www.nyc.gov/site/tlc/drivers/tlc-driver-license-ed-requirements.page">'
                      "TLC's driver license requirements</a> before your exam.",
        "langs": [("en", "English", "ltr"), ("es", "Español", "ltr"), ("bn", "বাংলা", "ltr"),
                  ("ur", "اردو", "rtl"), ("ar", "العربية", "rtl")],
        "sections": {
            1: "Agencies and licensing", 2: "Vehicles and fares", 3: "Passengers and trips",
            4: "Customer service", 5: "Accessible service", 6: "Proper conduct", 7: "Vision Zero safety",
            8: "Penalties and points", 9: "Manhattan geography", 10: "Boroughs, bridges and airports",
        },
        "show_sections": None,
        "sections_h2": "What the TLC exam covers",
        "sections_intro": "The app follows the 10 topics of the TLC driver education course and exam:",
        "questions_h2": "TLC exam practice questions",
        "picks": [
            "tlc-s1-006", "tlc-s1-018", "tlc-s2-003", "tlc-s2-012", "tlc-s3-009", "tlc-s3-021",
            "tlc-s4-003", "tlc-s4-021", "tlc-s5-012", "tlc-s5-015", "tlc-s6-006", "tlc-s6-012",
            "tlc-s7-006", "tlc-s7-015", "tlc-s8-003", "tlc-s8-021", "tlc-s9-003", "tlc-s9-015",
            "tlc-s10-006", "tlc-s10-021",
        ],
        "panel_h2": "Want the full TLC exam practice?",
        "panel_intro": "<strong>TLC Exam Prep: NYC Taxi Test</strong> has 542 original questions across all 10 topics of the exam:",
        "panel_points": [
            "Full mock tests in the exam format: 80 questions, 2 hours, 70% to pass",
            "Practice by topic, with short study notes in plain English",
            "Every explanation in English, Spanish, Bengali, Urdu and Arabic",
            "Manhattan avenues, highway exits, bridges, tunnels and airport routes",
            "Review brings back the questions you got wrong until you know them",
            "Works offline, no account, no ads",
        ],
        "panel_price": "Free to try: 30 questions, the topic 1 notes and a full mock test. Unlock everything "
                       "with one payment of $9.99. No subscription.",
        "faq_h2": "TLC exam questions people ask",
        "faq": [
            ("What is the TLC driver license exam?",
             "It is the test you take to get a New York City Taxi and Limousine Commission (TLC) Driver License, "
             "which you need to drive a yellow taxi, a green cab or a for-hire vehicle such as a rideshare, black "
             "car or livery. It covers TLC rules, passengers and fares, accessible service, safety, penalties and "
             "New York City geography."),
            ("What is the TLC exam format?",
             "It is 80 multiple-choice questions taken on a computer, with 2 hours to finish. You need 56 right "
             "answers (70%) to pass. You can take it in English, Spanish, Bengali or Urdu. Check the TLC website "
             "for the latest details before your exam."),
            ("How should I prepare for the TLC exam?",
             "Study one topic at a time and practise questions on it straight away. Spend extra time on Manhattan "
             "geography, bridges and airports, which many drivers find hardest. Once you are scoring well, take "
             "full timed mock tests (80 questions, 2 hours) and go back over every question you got wrong."),
            ("Can I read the explanations in Spanish, Bengali, Urdu or Arabic?",
             "Yes. The questions in the TLC Exam Prep app are in English, and every explanation can also be read "
             "in Spanish, Bengali, Urdu or Arabic, so you understand why an answer is right."),
            ("Is there a TLC exam practice app without a subscription?",
             "Yes. TLC Exam Prep: NYC Taxi Test (by BevyLabs, Android) is free to try with 30 practice questions, "
             "the topic 1 study notes and a full mock test. One payment of $9.99 unlocks all 542 questions, every "
             "mock test and all study notes for good. No subscription, no ads, and it works offline."),
            ("Is this page or the app official TLC material?",
             "No. BevyLabs is independent and is not affiliated with, endorsed by or connected to the New York "
             "City Taxi and Limousine Commission or any government agency. All questions are written by us. "
             "Always read the official TLC driver study guide and TLC Rules too."),
        ],
        "app_name": "TLC Exam Prep: NYC Taxi Test",
        "app_description": "TLC driver license exam practice for New York City taxi and for-hire drivers: 542 "
                           "questions, 80-question mock tests and explanations in English, Spanish, Bengali, Urdu "
                           "and Arabic. Free to try; one-time $9.99 unlock, no subscription.",
        "currency": "USD", "price": "9.99",
        "quiz_name": "Free TLC driver license exam practice questions",
        "quiz_about": "NYC Taxi and Limousine Commission (TLC) driver license exam",
        "quiz_level": "New York City TLC driver license applicants",
        "footer": "BevyLabs is independent and is not affiliated with, endorsed by or connected to the New York "
                  "City Taxi and Limousine Commission (TLC) or any government agency. All questions and "
                  "explanations are written by BevyLabs to help you learn the topics in the TLC exam. Always read "
                  "the official TLC driver study guide and TLC Rules too.",
    },
    "spsv": {
        "bank": APPS / "spsv_prep/assets/questions/spsv.json",
        "lang": "en-IE",
        "play": "https://play.google.com/store/apps/details?id=com.bevylabs.spsv_prep",
        "privacy": "../spsv_prep_privacy_policy.html",
        "colors": ("#15803d", "#ffffff", "#e7f6ec", "#4ade80", "#06210f", "#16301f"),
        "title": "Free SPSV Test Practice Questions with Answers (Ireland, 2026)",
        "description": "{count} free practice questions with answers for the SPSV Driver Entry Test in Ireland "
                       "(taxi, hackney, limousine): Industry Knowledge and Dublin Area Knowledge, the test format "
                       "and how to prepare.",
        "og_title": "Free SPSV test practice questions with answers",
        "og_description": "Try {count} SPSV Driver Entry Test questions for taxi, hackney and limousine drivers "
                          "in Ireland, from both modules.",
        "eyebrow": "SPSV Driver Entry Test · Ireland taxi, hackney and limousine",
        "h1": "Free SPSV test practice questions with answers",
        "lead": "{count} questions like the real SPSV Driver Entry Test, from both the Industry Knowledge and the "
                "Dublin Area Knowledge modules, each with a clear explanation. Tap an answer to check it.",
        "cta": "Get all 809 questions on Android",
        "cta_small": "From the SPSV Test Ireland app by BevyLabs. Free to try, then €9.99 once. No subscription.",
        "facts": [("54 in 54 min", "Industry Knowledge module"), ("36 in 36 min", "Area Knowledge module"),
                  ("75%", "needed to pass each module"), ("27%", "of full tests passed in 2025")],
        "facts_note": 'Pass rate from <a href="https://www.irishexaminer.com/news/arid-41872188.html">the Irish '
                      "Examiner's report of NTA figures</a>. Check the NTA's own SPSV pages before your test.",
        "langs": [("en", "English", "ltr")],
        "sections": {
            1: "The SPSV industry", 2: "Driver licensing", 3: "Choosing a vehicle", 4: "Vehicle licensing",
            5: "Working as an operator", 6: "Finding your way", 7: "Fares", 8: "Customer service",
            9: "Your SPSV business", 10: "Staying safe", 11: "Dublin city centre streets",
            12: "Dublin districts and routes", 13: "Dublin hospitals", 14: "Dublin hotels",
            15: "Dublin transport hubs", 16: "Dublin landmarks and venues", 17: "Dublin colleges and shopping",
        },
        "show_sections": None,
        "sections_h2": "What the SPSV test covers",
        "sections_intro": "Industry Knowledge follows the chapters of the NTA's SPSV manual. Area Knowledge asks "
                          "about the county you choose when you book (the app covers Dublin):",
        "questions_h2": "SPSV test practice questions",
        "picks": [
            "spsv-s1-003", "spsv-s1-006", "spsv-s2-006", "spsv-s2-012", "spsv-s3-012", "spsv-s4-003",
            "spsv-s5-009", "spsv-s7-003", "spsv-s7-006", "spsv-s8-006", "spsv-s8-015", "spsv-s9-006",
            "spsv-s10-006", "spsv-s10-012",
            "spsv-s11-bridge-grattan", "spsv-s12-m2-ashbourne", "spsv-s13-coombe", "spsv-s15-heuston-trains",
            "spsv-s15-dart-dunlaoghaire", "spsv-s16-aviva",
        ],
        "panel_h2": "Want the full SPSV test practice?",
        "panel_intro": "<strong>SPSV Test Ireland: Taxi Prep</strong> has 809 original questions for both modules:",
        "panel_points": [
            "Industry Knowledge mock: 54 questions in 54 minutes, 75% to pass",
            "Dublin Area Knowledge mock: 36 questions in 36 minutes, 75% to pass",
            "493 Industry Knowledge questions across every chapter of the manual",
            "316 Dublin questions: streets, bridges, routes, hospitals, hotels, stations and venues",
            "\"Choose two\" questions like the real test, every answer explained",
            "Works offline, no account, no ads",
        ],
        "panel_price": "Free to try: 30 Industry Knowledge questions and a full mock test. Unlock everything with "
                       "one payment of €9.99. No subscription.",
        "faq_h2": "SPSV test questions people ask",
        "faq": [
            ("What is the SPSV Driver Entry Test?",
             "It is the test you pass to get a small public service vehicle (SPSV) driver licence in Ireland, for "
             "driving a taxi, hackney or limousine. It is run for the National Transport Authority (NTA) and has "
             "two modules: Industry Knowledge and Area Knowledge."),
            ("What is the SPSV test format?",
             "It is taken on a computer at an NTA test centre and costs €90. The Industry Knowledge module has 54 "
             "questions in 54 minutes, and the Area Knowledge module has 36 questions in 36 minutes on the county "
             "you choose when booking. You need 75% on each module. Questions are multiple choice, and some ask "
             "you to choose two correct answers."),
            ("How many people pass the SPSV test?",
             "Not many. The Irish Examiner reported NTA figures showing that only about 27% of full tests were "
             "passed in 2025. Practising with timed mock tests and going back over your wrong answers makes a "
             "real difference."),
            ("What happens if I fail one module?",
             "You only resit the module you failed, within 12 months. Check the NTA's current rules when you book."),
            ("What does the Area Knowledge module ask about?",
             "Main streets and one-way systems, motorways and routes between towns, districts, hotels, hospitals, "
             "transport hubs, landmarks, sports and entertainment venues, colleges and shopping centres in the "
             "county you chose. The SPSV Test Ireland app covers Dublin."),
            ("Is there an SPSV practice app without a subscription?",
             "Yes. SPSV Test Ireland: Taxi Prep (by BevyLabs, Android) is free to try with 30 Industry Knowledge "
             "questions and a full mock test. One payment of €9.99 unlocks all 809 questions and unlimited mocks "
             "for both modules. No subscription, no ads, and it works offline."),
            ("Is this page or the app official NTA material?",
             "No. BevyLabs is independent and is not affiliated with, endorsed by or connected to the National "
             "Transport Authority (NTA). All questions are written by us. Always study the NTA's official SPSV "
             "manual too."),
        ],
        "app_name": "SPSV Test Ireland: Taxi Prep",
        "app_description": "SPSV Driver Entry Test practice for taxi, hackney and limousine drivers in Ireland: "
                           "809 questions for Industry Knowledge and Dublin Area Knowledge, with timed mocks in the "
                           "real format. Free to try; one-time €9.99 unlock, no subscription.",
        "currency": "EUR", "price": "9.99",
        "quiz_name": "Free SPSV Driver Entry Test practice questions",
        "quiz_about": "Ireland SPSV Driver Entry Test (NTA)",
        "quiz_level": "Ireland SPSV driver licence applicants",
        "footer": "BevyLabs is independent and is not affiliated with, endorsed by or connected to the National "
                  "Transport Authority (NTA). All questions and explanations are written by BevyLabs to help you "
                  "learn the topics in the SPSV Driver Entry Test. Dublin questions use map data © OpenStreetMap "
                  "contributors. Always study the NTA's official SPSV manual too.",
    },
}


def esc(s):
    return html.escape(s, quote=True)


def correct(q):
    return q["answers"] if q["type"] == "two" else [q["answer"]]


def question_html(n, q, cfg):
    text = esc(q["question"]).replace("___", '<span class="gap">_____</span>')
    kind = {"gap": "Fill the gap", "two": "Choose two"}.get(q["type"], "Multiple choice")
    letters = "ABCDEF"
    opts = "".join(
        f'<li><button type="button" class="opt" data-i="{i}">'
        f'<span class="key">{letters[i]}</span><span>{esc(o)}</span></button></li>'
        for i, o in enumerate(q["options"]))
    right = correct(q)
    right_text = " and ".join(f"{letters[i]}" for i in right)
    right_opts = "; ".join(esc(q["options"][i]) for i in right)
    expl = [f'<p class="expl" lang="en" data-lang="en">{esc(q["explanation"])}</p>']
    for code, _, d in cfg["langs"][1:]:
        t = q.get("translations", {}).get(code)
        if t:
            expl.append(f'<p class="expl" lang="{code}" dir="{d}" data-lang="{code}" hidden>{esc(t)}</p>')
    return f"""
<article class="q" id="q{n}" data-answer="{",".join(map(str, right))}">
  <p class="meta">Question {n} · {esc(cfg["sections"][q["section"]])} · {kind}</p>
  <h3>{text}</h3>
  <ol class="opts">{opts}</ol>
  <details class="ans">
    <summary>Show answer</summary>
    <p class="right"><strong>Answer: {right_text}.</strong> {right_opts}</p>
    {''.join(expl)}
  </details>
</article>"""


def build(slug, cfg):
    bank = {q["id"]: q for q in json.loads(cfg["bank"].read_text("utf-8"))}
    qs = [bank[i] for i in cfg["picks"]]
    count = len(qs)
    fmt = {"count": count}
    questions = "".join(question_html(n, q, cfg) for n, q in enumerate(qs, 1))
    faq_html = "".join(f'<details class="faq"><summary>{esc(a)}</summary><p>{esc(b)}</p></details>'
                       for a, b in cfg["faq"])
    if len(cfg["langs"]) > 1:
        options = "".join(f'<option value="{c}">{esc(n)}</option>' for c, n, _ in cfg["langs"])
        lang_ui = f'<label>Explanations in <select id="lang">{options}</select></label>'
    else:
        lang_ui = "<span></span>"
    sections = "".join(f"<li>{esc(t)}</li>" for t in cfg["sections"].values())
    facts = "".join(f"<li><b>{esc(a)}</b>{esc(b)}</li>" for a, b in cfg["facts"])
    points = "".join(f"<li>{esc(p)}</li>" for p in cfg["panel_points"])
    page_url = f"https://bevylabs.github.io/{slug}/"
    ld = [
        {"@context": "https://schema.org", "@type": "FAQPage",
         "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}}
                        for a, b in cfg["faq"]]},
        {"@context": "https://schema.org", "@type": "MobileApplication", "name": cfg["app_name"],
         "operatingSystem": "Android", "applicationCategory": "EducationalApplication",
         "url": cfg["play"], "installUrl": cfg["play"], "description": cfg["app_description"],
         "offers": [{"@type": "Offer", "price": "0", "priceCurrency": cfg["currency"], "name": "Free version"},
                    {"@type": "Offer", "price": cfg["price"], "priceCurrency": cfg["currency"],
                     "name": "Full unlock (one-time)"}],
         "publisher": {"@type": "Organization", "name": "BevyLabs", "url": "https://bevylabs.github.io/"}},
        {"@context": "https://schema.org", "@type": "Quiz", "name": cfg["quiz_name"], "about": cfg["quiz_about"],
         "educationalLevel": cfg["quiz_level"],
         "hasPart": [{"@type": "Question", "name": q["question"],
                      "acceptedAnswer": {"@type": "Answer",
                                         "text": "; ".join(q["options"][i] for i in correct(q))}} for q in qs]},
    ]
    ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>'
                      for x in ld)
    brand, brand_ink, soft, dbrand, dbrand_ink, dsoft = cfg["colors"]
    page = TEMPLATE.format(
        lang=cfg["lang"], title=esc(cfg["title"]), description=esc(cfg["description"].format(**fmt)),
        og_title=esc(cfg["og_title"]), og_description=esc(cfg["og_description"].format(**fmt)),
        page=page_url, play=cfg["play"], privacy=cfg["privacy"], updated=UPDATED,
        brand=brand, brand_ink=brand_ink, soft=soft, dbrand=dbrand, dbrand_ink=dbrand_ink, dsoft=dsoft,
        ld=ld_html, eyebrow=esc(cfg["eyebrow"]), h1=esc(cfg["h1"]), lead=esc(cfg["lead"].format(**fmt)),
        cta=esc(cfg["cta"]), cta_small=esc(cfg["cta_small"]), facts=facts, facts_note=cfg["facts_note"],
        questions_h2=esc(cfg["questions_h2"]), lang_ui=lang_ui, count=count, questions=questions,
        panel_h2=esc(cfg["panel_h2"]), panel_intro=cfg["panel_intro"], points=points,
        panel_price=esc(cfg["panel_price"]), sections_h2=esc(cfg["sections_h2"]),
        sections_intro=esc(cfg["sections_intro"]), sections=sections, faq_h2=esc(cfg["faq_h2"]), faq=faq_html,
        footer=esc(cfg["footer"]))
    out = SITE / slug / "index.html"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(page, "utf-8", newline="\n")
    print(f"Wrote {out} ({len(page) // 1024} KB, {count} questions)")


TEMPLATE = """<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="canonical" href="{page}">
<meta property="og:type" content="website">
<meta property="og:title" content="{og_title}">
<meta property="og:description" content="{og_description}">
<meta property="og:url" content="{page}">
<link rel="icon" href="../favicon.png">
<style>
:root {{
  --bg: #f6f7f6; --card: #ffffff; --ink: #1f2a29; --muted: #5b6b69; --line: #d9e0de;
  --brand: {brand}; --brand-ink: {brand_ink}; --soft: {soft}; --good: #15803d; --good-bg: #e7f6ec;
  --bad: #b42318; --bad-bg: #fdecea;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --bg: #111615; --card: #1a201f; --ink: #e6efed; --muted: #9db0ad; --line: #2c3634;
    --brand: {dbrand}; --brand-ink: {dbrand_ink}; --soft: {dsoft}; --good: #5fd28a; --good-bg: #16301f;
    --bad: #ff8a80; --bad-bg: #3a1c1a;
  }}
}}
* {{ box-sizing: border-box; }}
body {{ margin: 0; background: var(--bg); color: var(--ink);
  font: 17px/1.6 system-ui, -apple-system, "Segoe UI", Roboto, sans-serif; }}
main {{ max-width: 760px; margin: 0 auto; padding: 0 16px 64px; }}
a {{ color: var(--brand); }}
header.hero {{ padding: 40px 0 8px; }}
.eyebrow {{ color: var(--brand); font-weight: 700; letter-spacing: .02em; margin: 0; }}
h1 {{ font-size: clamp(28px, 6vw, 40px); line-height: 1.15; margin: 8px 0 12px; }}
h2 {{ font-size: 24px; line-height: 1.25; margin: 48px 0 12px; }}
.lead {{ font-size: 19px; color: var(--muted); margin: 0 0 20px; }}
.cta {{ display: inline-block; background: var(--brand); color: var(--brand-ink); text-decoration: none;
  font-weight: 700; padding: 12px 20px; border-radius: 12px; }}
.cta:hover {{ filter: brightness(1.08); }}
.small {{ font-size: 14px; color: var(--muted); }}
.facts {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(150px, 1fr)); gap: 10px; padding: 0;
  list-style: none; margin: 20px 0; }}
.facts li {{ background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 12px 14px; }}
.facts b {{ display: block; font-size: 22px; }}
.toolbar {{ position: sticky; top: 0; z-index: 2; background: var(--bg); border-bottom: 1px solid var(--line);
  padding: 10px 0; display: flex; flex-wrap: wrap; gap: 8px 16px; align-items: center; justify-content: space-between; }}
.toolbar label {{ font-size: 15px; color: var(--muted); }}
select {{ font: inherit; font-size: 15px; padding: 6px 8px; border-radius: 8px; border: 1px solid var(--line);
  background: var(--card); color: var(--ink); }}
#score {{ font-weight: 700; }}
.q {{ background: var(--card); border: 1px solid var(--line); border-radius: 16px; padding: 18px; margin: 16px 0; }}
.meta {{ margin: 0; font-size: 14px; color: var(--muted); }}
.q h3 {{ font-size: 19px; line-height: 1.4; margin: 6px 0 12px; }}
.gap {{ color: var(--brand); font-weight: 700; }}
.opts {{ list-style: none; padding: 0; margin: 0; display: grid; gap: 8px; }}
.opt {{ width: 100%; display: flex; gap: 12px; align-items: flex-start; text-align: left; font: inherit;
  color: var(--ink); background: var(--bg); border: 1px solid var(--line); border-radius: 12px;
  padding: 10px 12px; cursor: pointer; }}
.opt:hover:not(:disabled) {{ border-color: var(--brand); }}
.opt:disabled {{ cursor: default; }}
.opt.picked {{ border-color: var(--brand); background: var(--soft); }}
.key {{ flex: none; width: 26px; height: 26px; border-radius: 50%; display: grid; place-items: center;
  background: var(--soft); color: var(--brand); font-weight: 700; font-size: 14px; }}
.opt.right {{ background: var(--good-bg); border-color: var(--good); }}
.opt.right .key {{ background: var(--good); color: var(--card); }}
.opt.wrong {{ background: var(--bad-bg); border-color: var(--bad); }}
.opt.wrong .key {{ background: var(--bad); color: var(--card); }}
.ans {{ margin-top: 12px; }}
.ans summary {{ cursor: pointer; color: var(--brand); font-weight: 600; }}
.ans .right {{ margin: 10px 0 4px; }}
.expl {{ margin: 4px 0; }}
.expl[dir="rtl"] {{ text-align: right; font-size: 19px; }}
.panel {{ background: var(--soft); border-radius: 16px; padding: 20px; margin: 24px 0; }}
.panel h2 {{ margin-top: 0; }}
.panel ul {{ padding-left: 20px; }}
.faq {{ background: var(--card); border: 1px solid var(--line); border-radius: 12px; padding: 12px 16px; margin: 10px 0; }}
.faq summary {{ cursor: pointer; font-weight: 700; }}
.faq p {{ margin: 8px 0 0; }}
ol.sections {{ columns: 2; column-gap: 24px; padding-left: 22px; }}
@media (max-width: 480px) {{ ol.sections {{ columns: 1; }} }}
footer {{ border-top: 1px solid var(--line); margin-top: 48px; padding-top: 16px; }}
</style>
{ld}
</head>
<body>
<main>
<header class="hero">
  <p class="eyebrow">{eyebrow}</p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  <a class="cta" href="{play}">{cta}</a>
  <p class="small">{cta_small}</p>
</header>

<ul class="facts" aria-label="The test at a glance">{facts}</ul>
<p class="small">{facts_note}</p>

<h2 id="questions">{questions_h2}</h2>
<div class="toolbar">
  {lang_ui}
  <span id="score" aria-live="polite">0 of {count} answered</span>
</div>
{questions}

<section class="panel">
  <h2>{panel_h2}</h2>
  <p>{panel_intro}</p>
  <ul>{points}</ul>
  <p>{panel_price}</p>
  <a class="cta" href="{play}">Get it on Google Play</a>
</section>

<h2 id="sections">{sections_h2}</h2>
<p>{sections_intro}</p>
<ol class="sections">{sections}</ol>

<h2 id="faq">{faq_h2}</h2>
{faq}

<footer>
  <p class="small">{footer}</p>
  <p class="small">Updated {updated} · <a href="{privacy}">App privacy policy</a> · <a href="../">More apps by BevyLabs</a> · <a href="mailto:bevylabs@gmail.com">bevylabs@gmail.com</a></p>
</footer>
</main>
<script>
(function () {{
  var done = 0, right = 0, total = document.querySelectorAll('.q').length;
  var score = document.getElementById('score');
  document.querySelectorAll('.q').forEach(function (q) {{
    var answers = q.dataset.answer.split(',').map(Number);
    var picks = [];
    q.querySelectorAll('.opt').forEach(function (b) {{
      b.addEventListener('click', function () {{
        var i = +b.dataset.i;
        if (picks.indexOf(i) >= 0) return;
        picks.push(i);
        b.classList.add('picked');
        if (picks.length < answers.length) return;
        var ok = true;
        q.querySelectorAll('.opt').forEach(function (o) {{
          var oi = +o.dataset.i;
          o.disabled = true;
          o.classList.remove('picked');
          if (answers.indexOf(oi) >= 0) o.classList.add('right');
          else if (picks.indexOf(oi) >= 0) {{ o.classList.add('wrong'); ok = false; }}
        }});
        if (ok) right++;
        q.querySelector('.ans').open = true;
        done++;
        score.textContent = right + ' right out of ' + done + ' answered' + (done === total ? ' · all done!' : '');
      }});
    }});
  }});
  var lang = document.getElementById('lang');
  if (lang) lang.addEventListener('change', function () {{
    document.querySelectorAll('.expl').forEach(function (p) {{
      p.hidden = p.dataset.lang !== lang.value && p.dataset.lang !== 'en';
    }});
  }});
}})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    for slug, cfg in PAGES.items():
        build(slug, cfg)
