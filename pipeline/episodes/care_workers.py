"""Episode: AI for Care and Support Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the round. Made-up home care and support worker Bea works for a made-up provider, Quillfern Home
#   Care, which runs home-care visits and a small supported living house. Each card scene is one stop on
#   her round, where a different job comes up: the office (rules first), the rota, the handover, the
#   supported living house (activity ideas), words that land (plain English and translation limits),
#   the car park (what never goes into a chatbot, and who to go to), and the kitchen table at home (her
#   own learning, supervision and wellbeing). Made-up colleagues: Nia (registered manager) and Tomasz
#   (rota coordinator). No real people. Name check: a web search for "Quillfern" care (2026-12-08) found
#   no care provider of that name.
#   Different from nurses.py (clock-time shift, ambient charting), childcare_workers.py (noticeboard pins),
#   social_workers.py (before / after the visit / desk), teaching_assistants.py (lanyard cards) and
#   bakery_owners.py (recipe-card method). Not a clock, pin, card-stack or recipe structure: stops on a
#   round. Tools not used in those episodes for this purpose: Access Smart Notes, ChatGPT study mode,
#   Google Translate speech.
#   Scope (queue note): rotas, handover notes, activity ideas, training and admin only. No clinical,
#   medication, moving-and-handling, legal, benefits or financial advice. People's personal or health
#   details never go into unapproved tools; anonymise otherwise. Safeguarding concerns go to the
#   provider's safeguarding lead and procedure, never a chatbot. AI drafts; the person, the care plan, the
#   manager and the provider's policies decide. Translation tools only for everyday small talk; consent,
#   health, money and complaints need a professional interpreter. No prices, statistics or percentages.
#
# Claims and where they were verified (official / vendor sites, checked 2026-12-08):
# - DfE and DHSC "Artificial intelligence (AI) in social care": non-statutory guidance, published
#   20 November 2026, "Applies to England", covers children's and adults' social care:
#   https://www.gov.uk/government/publications/artificial-intelligence-ai-in-social-care
# - Its "Using AI in social care: a quick guide for practitioners": do not enter personal, confidential or
#   case-specific information into publicly available AI tools (gives ChatGPT, Claude and Gemini as
#   examples); use only tools your organisation has approved; treat AI output as a first draft and check
#   it; "Responsibility and accountability remain with you and your organisation"; AI should not decide
#   support or determine risk, need or safeguarding thresholds:
#   https://www.gov.uk/government/publications/artificial-intelligence-ai-in-social-care/using-ai-in-social-care-a-quick-guide-for-practitioners
# - Care workers' statement (The Care Workers' Charity with the Institute for Ethics in AI, Oxford, and
#   Digital Care Hub; written by frontline care workers at a 2024 roundtable): "Always get the OK to use
#   generative AI from your employer in writing"; "no personally identifiable or sensitive data should be
#   put into it"; AI output may be made up, so check it:
#   https://thecareworkerscharity.org.uk/wp-content/uploads/2024/09/Careworkers-guidance-and-statement-of-expectations-on-the-responsible-use-of-AI-and-particularly-generative-AI-in-adult-social-care.pdf
#   Background (not quoted): Oxford Statement, https://oxford-aiethics.ox.ac.uk/oxford-statement-responsible-use-generative-ai-adult-social-care
# - Access Smart Notes (The Access Group): "AI-powered voice dictation" that fills a formatted care-note
#   template; "Simply review your notes, edit and approve once you are happy":
#   https://www.theaccessgroup.com/en-gb/health-social-care/care-management-software/access-smart-notes/
#   Script phrases it as "some digital care record systems ... for example". DHSC DSCR guidance also lists
#   voice-to-text note recording as a feature providers may have:
#   https://www.gov.uk/guidance/digital-social-care-records-how-to-get-more-from-your-system
# - Google Translate app: tap Speak, say the phrase, and in some languages hear the translation aloud:
#   https://support.google.com/translate/answer/6142468?hl=en&co=GENIE.Platform%3DAndroid
# - ChatGPT study mode: available across ChatGPT plans; upload course materials or notes; ask it to
#   "quiz you one question at a time": https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt
# - Care Certificate standards: set of standards for the non-regulated health and social care workforce,
#   e.g. care assistants, home care and support workers; published by DHSC, NHS England, Skills for Care and
#   Skills for Health (England): https://www.skillsforhealth.org.uk/resources/the-care-certificate-standards
#
# Not used: Canva Magic Design (vendor pages would not open for verification), Immersive Reader (already in
#   teaching_assistants.py), number of Care Certificate standards (kept out to avoid numbers).

CHANNEL = "AI for Every Job"
PRESENTER = "care_worker"
VOICE = "af_bella"
EPISODE = "AI for Care and Support Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Care Workers", year="2026",
         sub="One round. Seven stops. People first.",
         beats=[
             dict(say="Hi, I'm Bea, a home care and support worker with Quillfern Home Care, a made-up provider. My days are visits, a supported living house, and lots of driving."),
             dict(say="Today I'll take you on my round, stop by stop. At each stop there's a job where AI can save me a little time, and a line it must never cross.",
                  tts="Today I'll take you on my round, stop by stop. At each stop there's a job where A I can save me a little time, and a line it must never cross."),
             dict(say="One promise first. This video covers rotas, handover notes, activity ideas, training and admin. No clinical or medication advice. Safeguarding and your provider's policy always come first."),
         ]),
    dict(kind="cards", num="01", title="Stop 1: the office",
         beats=[
             dict(say="Stop one: the office. Before I try any AI tool for work, I ask one question. What has my provider actually approved, and for what?",
                  tts="Stop one: the office. Before I try any A I tool for work, I ask one question. What has my provider actually approved, and for what?"),
             dict(card=("Ask what's approved", "Your provider's AI policy decides which tools you use"),
                  say="Nia, our registered manager, keeps our AI policy short. It lists the tools we may use, and what must never go into them. If your provider hasn't got one yet, ask.",
                  tts="Nia, our registered manager, keeps our A I policy short. It lists the tools we may use, and what must never go into them. If your provider hasn't got one yet, ask."),
             dict(card=("England's new guidance", "No personal details in public AI tools; you stay responsible"),
                  say="In England, new government guidance on AI in social care says: no personal or case details in public tools like ChatGPT, treat answers as a first draft, and responsibility stays with you.",
                  tts="In England, new government guidance on A I in social care says: no personal or case details in public tools like Chat G P T, treat answers as a first draft, and responsibility stays with you."),
             dict(card=("Written by care workers", "Get the OK in writing; keep people's data out"),
                  say="Care workers wrote their own statement too, with The Care Workers' Charity and Oxford's Institute for Ethics in AI. Their advice: get your employer's OK in writing, and keep personal details out.",
                  tts="Care workers wrote their own statement too, with The Care Workers' Charity and Oxford's Institute for Ethics in A I. Their advice: get your employer's OK in writing, and keep personal details out."),
         ]),
    dict(kind="cards", num="02", title="Stop 2: the rota",
         beats=[
             dict(say="Stop two: the rota. Tomasz, our coordinator, juggles visits and everyone's lives. My messages to him used to be long and muddled. Now they're clear.",
                  tts="Stop two: the rota. Tomash, our coordinator, juggles visits and everyone's lives. My messages to him used to be long and muddled. Now they're clear."),
             dict(card=("A clear swap request", "Which shift, why, and who could cover"),
                  say="I type: help me ask my coordinator to swap my Saturday late for Sunday early, for a family wedding. Polite, three sentences, mention a colleague offered to cover.",
                  tts="I type: help me ask my coordinator to swap my Saturday late for Sunday early, for a family wedding. Polite, three sentences, mention a colleague offered to cover."),
             dict(card=("A visit time change", "A warm draft for the office to check and send"),
                  say="When a visit time moves, our office tells families. I can help with a draft: a short, warm note about next week's new time. No names go into the chat.",
                  tts="When a visit time moves, our office tells families. I can help with a draft: a short, warm note about next week's new time. No names go into the chat."),
             dict(card=("The coordinator decides", "Drafts help; the rota and the rules stay human"),
                  say="But the assistant doesn't run the rota. Tomasz decides who goes where, following our policies. And questions about pay or contracts go to the office, not a chatbot.",
                  tts="But the assistant doesn't run the rota. Tomash decides who goes where, following our policies. And questions about pay or contracts go to the office, not a chatbot."),
         ]),
    dict(kind="cards", num="03", title="Stop 3: the handover",
         beats=[
             dict(say="Stop three: the handover. After a visit, the next carer needs to know clearly what happened. A good note takes time, and I never have enough of it."),
             dict(card=("Voice notes in the record", "Some care record systems now draft notes as you speak"),
                  say="Some digital care record systems now offer AI voice dictation. Access Smart Notes is one example. You speak, it fills the note template, and you review, edit and approve it.",
                  tts="Some digital care record systems now offer A I voice dictation. Access Smart Notes is one example. You speak, it fills the note template, and you review, edit and approve it."),
             dict(card=("Only the approved system", "Real notes never go into a public chatbot"),
                  say="Notes about real people only go into the system my provider chose. Never a public chatbot. If our system has no AI, I write the note myself. That's fine.",
                  tts="Notes about real people only go into the system my provider chose. Never a public chatbot. If our system has no A I, I write the note myself. That's fine."),
             dict(card=("Practise on made-up notes", "Build a clear handover structure without names"),
                  say="In a public chatbot I only practise with made-up examples. I ask: suggest clear headings for a home care handover, like what I did, what I noticed, and what needs passing on."),
             dict(tip="Facts you saw, not guesses. Read every word before you approve it.",
                  say="Then I check every word. A note says what I saw and did, not guesses or invented details. If my name is on it, I read it first."),
         ]),
    dict(kind="cards", num="04", title="Stop 4: the house",
         beats=[
             dict(say="Stop four: the supported living house. Thursday afternoons are for activities. Fresh ideas every week are hard, and this is where an assistant really shines."),
             dict(card=("Ideas from interests", "Describe hobbies, never the person"),
                  say="I describe interests, not people. For example: give me six indoor gardening activities for a rainy December afternoon, for adults who love plants, nothing messy or sharp."),
             dict(card=("Music and memories", "Reminiscence ideas from songs, places and decades"),
                  say="For a music afternoon I ask: suggest a reminiscence session about seaside holidays, with songs, photo prompts and gentle questions. Then I swap anything that doesn't suit our group."),
             dict(card=("The person chooses", "Offer ideas; follow choices and the support plan"),
                  say="But the ideas are only a menu. The people I support choose, and every activity fits their support plans and our risk assessments, not a chatbot's guess."),
         ]),
    dict(kind="cards", num="05", title="Stop 5: words that land",
         beats=[
             dict(say="Stop five: words. Not everyone reads long letters easily, and not everyone's first language is English. AI can help with everyday words. But it has clear limits.",
                  tts="Stop five: words. Not everyone reads long letters easily, and not everyone's first language is English. A I can help with everyday words. But it has clear limits."),
             dict(card=("A plain English version", "Short sentences for a general house notice"),
                  say="For a general house notice, like the new bin day, I ask: rewrite this in plain English, short sentences, one idea per line. Then a colleague checks it still says the same."),
             dict(card=("Translate app: small talk", "Everyday phrases only, like tea or the weather"),
                  say="For everyday small talk, I use the Google Translate app. I tap Speak, say, would you like a cup of tea, and in some languages it reads the translation aloud."),
             dict(card=("Interpreters: big things", "Consent, health, money and complaints: a professional"),
                  say="But anything important goes through a professional interpreter, booked the way our provider says. Consent, health, money and complaints are far too important for an app's best guess."),
         ]),
    dict(kind="cards", num="06", title="Stop 6: the car park",
         beats=[
             dict(say="Stop six: the car park, between visits. This is where it's tempting to grab my phone and ask a chatbot something serious. Here's what never goes into a chat."),
             dict(card=("Safeguarding: the lead", "Follow your provider's procedure straight away"),
                  say="If I'm worried someone is being harmed or neglected, I follow our safeguarding procedure and contact our safeguarding lead straight away. I never ask a chatbot what to do."),
             dict(card=("Medication and health", "The care plan, the manager and health professionals"),
                  say="No medication, health or moving and handling questions either. Those answers come from the care plan, my training, my manager and health professionals. A chatbot doesn't know the person."),
             dict(card=("Names, photos, addresses", "Personal details only in approved systems"),
                  say="And no names, photos, addresses or health details in unapproved tools. When I need an example, I make one up. People trust us with their homes, and their information."),
         ]),
    dict(kind="cards", num="07", title="Stop 7: the kitchen table",
         beats=[
             dict(say="Last stop: my kitchen table, after the round. This is where I study, get ready for supervision, and plan a week that leaves room for me."),
             dict(card=("ChatGPT study mode", "Upload your own notes; get quizzed one question at a time"),
                  say="I'm working through the Care Certificate standards. In ChatGPT's study mode I upload my own course notes and ask it to quiz me, one question at a time. My trainer's answer always wins.",
                  tts="I'm working through the Care Certificate standards. In Chat G P T's study mode I upload my own course notes and ask it to quiz me, one question at a time. My trainer's answer always wins."),
             dict(card=("Ready for supervision", "Turn your own thoughts into a few clear points"),
                  say="Before supervision, I jot down how the month went, with no names. Then I ask: turn this into three points to discuss, one thing I'm proud of, and one question for my manager."),
             dict(card=("A week with room for you", "Plan rest, meals and time off around your shifts"),
                  say="And I ask for help planning my week: when to batch cook, when to rest, and how to protect my day off. Caring for others starts with caring for yourself."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="That's the round. Before I park up, here are three rules from Quillfern. They work with any tool your provider chooses, and they keep people safe."),
             dict(card=("1   Safeguarding first", "Concerns go to your lead and procedure, never AI"),
                  say="Rule one: safeguarding first. Any worry about harm or neglect goes straight to your safeguarding lead, following your provider's procedure. Never to a chatbot, and never later."),
             dict(card=("2   Guard people's details", "Approved tools only; anonymise everything else"),
                  say="Rule two: protect people's details. Follow your provider's policy, use only approved tools for anything about the people you support, and anonymise or make up everything else."),
             dict(card=("3   People decide", "The person, the care plan and your manager decide"),
                  say="Rule three: AI drafts, people decide. Care belongs to the person you support, their care plan, your manager and health professionals. Check every word before you use it.",
                  tts="Rule three: A I drafts, people decide. Care belongs to the person you support, their care plan, your manager and health professionals. Check every word before you use it."),
         ]),
    dict(kind="title", title="End of the round", year="",
         sub="Pick one stop and try it this week.",
         beats=[
             dict(say="You don't need all seven stops by tomorrow. Pick one, maybe a clearer rota message or an activity idea, check it's allowed where you work, and try it this week."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
