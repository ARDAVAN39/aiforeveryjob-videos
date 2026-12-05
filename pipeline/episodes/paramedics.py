"""Episode: AI for Paramedics and Ambulance Staff in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "off the road". Each card scene is one moment between jobs, never on a call: on station with the
#   kettle on (revision), station admin, end of shift (reflection), rest day (CPD portfolio), a student
#   joining the crew (placement prep and feedback), a new rota with a night block (planning meals, sleep
#   window, family), and after a hard job (signposting and asking for support). Three rules close.
#   All names are made up: presenter Joel, paramedic at Fernbrook station, Westmarsh Ambulance Service (not
#   a real service); crewmate Bea; student paramedic Amira, for whom Joel is practice educator.
#   Different from nurses.py (one twelve-hour shift by the clock; ambient charting, policy lookup, handouts,
#   precepting) and doctors.py (one clinic day; scribes, inbox, letters, evidence). No scribes, no ePCR
#   drafting, no patient-facing material, no translation here: everything happens away from patients.
# Presenter look: Joel, man in his early thirties, light brown skin, short curly dark hair and a trimmed
#   beard; green ambulance-style uniform shirt with reflective trim (no real service's badge or livery);
#   in a station crew room with lockers, a kettle and mugs, a noticeboard, and a parked ambulance through
#   the window. (Nothing about appearance in the narration.)
# Scope (queue note): study, revision, admin and wellbeing routines only. No clinical advice: no doses,
#   treatment steps, triage or diagnosis; no chatbot on scene. Clinical guidelines (JRCALC in the UK,
#   local protocols elsewhere) and clinical leads decide care; rules vary by country and service. No
#   patient data (names, addresses, ages, dates, incident numbers, patient-record content) in unapproved
#   tools. Wellbeing = practical steps and signposting (service wellbeing team, occupational health, peer
#   support, manager, TASC in the UK, emergency services or a crisis line); AI is not a counsellor. Meals
#   and sleep are framed as planning; health questions go to a professional / occupational health / doctor.
#   Student placement prep starts from the university handbook. No prices, statistics or percentages.
#
# Tool claims and where they were verified (checked 2026-12-05):
# - JRCALC: "best known for the production of clinical guidelines for UK paramedics"; produced on behalf of
#   AACE; "The JRCALC iCPG and JRCALC Plus apps contain the complete and most current clinical guidance."
#   https://www.jrcalc.org.uk/?p=35
# - JRCALC Plus app (Class Publishing Ltd; "Class Professional are the exclusive publisher of the JRCALC
#   Clinical Practice Guidelines"): "In order to gain access to JRCALC Plus, you must be part of a
#   registered trust" -> script says "if your trust provides it".
#   https://apps.apple.com/gb/app/jrcalc-plus/id1317027458
# - Gemini Notebook (formerly NotebookLM, renamed July 2026): add sources, then in the Studio panel choose
#   Flashcards or Quizzes; difficulty easy, medium or hard.
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# - HCPC standards for CPD: registrants must "Upon request, present a written profile (which must be their
#   own work and supported by evidence) explaining how they have met the Standards for CPD".
#   https://www.hcpc-uk.org/aboutregistration/standards/cpd/
# - The Ambulance Staff Charity (TASC): "is here to support present and past ambulance staff and their
#   families in time of need" (Charity Commission register, charity 5056936).
#   https://register-of-charities.charitycommission.gov.uk/en/charity-search/-/charity-details/5056936/charity-overview
#   (College of Paramedics news on a TASC service for UK ambulance workers and student paramedics:
#    https://collegeofparamedics.co.uk/COP/News/2025/TASC%20launch%20service%20to%20support%20ambulance%20staff%20and%20student%20paramedics.aspx)
# - ChatGPT and Claude: named only as general text assistants, no feature claims.
# Not used: TASC's own site (theasc.org.uk; permission request not answered in time, so the charity's
#   description comes from the Charity Commission register); translation tools for patients (out of scope:
#   patient-facing); reflective models by name (e.g. Gibbs; "the model my university taught me" instead);
#   College of Paramedics CPD tools (not researched).

CHANNEL = "AI for Every Job"
PRESENTER = "paramedic"
VOICE = "am_adam"
EPISODE = "AI for Paramedics and Ambulance Staff in 2026"

SCENES = [
    dict(kind="title", title="AI for Paramedics", year="2026",
         sub="Seven moments off the road, between the calls.",
         beats=[
             dict(say="Ask any paramedic about the job and they'll talk about the calls. But a lot of working life happens off the road: on station, at home, studying, recovering."),
             dict(tts="I'm Joel, a paramedic at Fernbrook station, part of Westmarsh Ambulance Service. Both names are made up. Today: seven moments between jobs where A I can genuinely help.",
                  say="I'm Joel, a paramedic at Fernbrook station, part of Westmarsh Ambulance Service. Both names are made up. Today: seven moments between jobs where AI can genuinely help."),
             dict(say="One promise first. Nothing here is clinical advice. Your guidelines, your protocols and your clinical leads decide patient care, and the rules vary by country and by service."),
         ]),
    dict(kind="cards", num="01", title="On station: quick quiz",
         beats=[
             dict(say="First moment: back on station, kit restocked, kettle on. Maybe twenty minutes before the next call. That's perfect for a short, focused burst of revision."),
             dict(card=("Quiz me, one at a time", "Ten questions on one topic, answers held back"),
                  tts="I ask Chat G P T or Claude: quiz me on the cranial nerves, one question at a time, and wait for my answer before marking it. Ten questions, one cup of tea.",
                  say="I ask ChatGPT or Claude: quiz me on the cranial nerves, one question at a time, and wait for my answer before marking it. Ten questions, one cup of tea."),
             dict(card=("Flashcards from my notes", "Gemini Notebook makes quizzes from sources you add"),
                  tts="If you use Google's Gemini Notebook, formerly Notebook L M, add your lecture notes as sources. It can turn them into flashcards and quizzes, at the difficulty you choose.",
                  say="If you use Google's Gemini Notebook, formerly NotebookLM, add your lecture notes as sources. It can turn them into flashcards and quizzes, at the difficulty you choose."),
             dict(card=("The guideline wins", "Check answers against JRCALC or your local protocols"),
                  tts="A I can be confidently wrong. In the U K, I check anything clinical against J R C A L C, for example in the J R C A L C Plus app, if your trust provides it. Elsewhere, your own guidelines decide.",
                  say="AI can be confidently wrong. In the UK, I check anything clinical against JRCALC, for example in the JRCALC Plus app, if your trust provides it. Elsewhere, your own guidelines decide."),
             dict(tip="AI quizzes are for practice. Guidelines and protocols decide patient care.",
                  say="And never use a chatbot on scene, for a dose or a decision. This is revision only. Patient care follows your guidelines, protocols and clinical leads."),
         ]),
    dict(kind="cards", num="02", title="Station admin",
         beats=[
             dict(say="Second moment: station admin. Emails, a rota swap, a crew room notice, the training session you somehow agreed to run. None of it needs patient information."),
             dict(card=("Rota swap request", "Dates and reason in, a short and polite email out"),
                  say="I give the facts: swap my Saturday late for Bea's Tuesday early, both agreed, needs manager approval. Then: write a short, polite email to my station manager."),
             dict(card=("Crew room notice", "Friendly, clear, and readable in ten seconds"),
                  say="For the crew room: rewrite this notice about keeping the kitchen tidy so it's friendly, clear, and readable in ten seconds. Then I take out any sarcasm it kept."),
             dict(card=("Training session outline", "Learning aims, timings and a short quiz to finish"),
                  say="I'm running a short session on our new equipment log. I ask for an outline: learning aims, timings, and a quiz. The content comes from our service's own documents."),
         ]),
    dict(kind="cards", num="03", title="End of shift: reflect",
         beats=[
             dict(say="Third moment: end of shift. A job is still on your mind. Reflection helps you learn from it, but it's hard to write at two in the morning."),
             dict(card=("Strip out identifiers", "No names, ages, addresses, dates or incident numbers"),
                  tts="Before any A I tool sees it, anything identifying comes out: names, ages, addresses, dates, incident numbers, anything from the patient record. Just: a busy job where communication broke down.",
                  say="Before any AI tool sees it, anything identifying comes out: names, ages, addresses, dates, incident numbers, anything from the patient record. Just: a busy job where communication broke down."),
             dict(card=("Questions, not answers", "It coaches your reflection, it doesn't write it"),
                  say="Then, if my service allows it, I ask: using the reflective model I was taught, ask me questions one at a time. Don't write it for me."),
             dict(card=("Tidy my own words", "Structure and spelling only; the thinking is yours"),
                  say="Once I've answered in my own words, I ask it to tidy the structure and spelling, without adding anything. A reflection only counts if the thinking is really mine."),
         ]),
    dict(kind="cards", num="04", title="Rest day: CPD portfolio",
         beats=[
             dict(tts="Fourth moment: a rest day, and my C P D portfolio. Registration bodies often expect a record of learning, and in the U K, the H C P C can ask for a written C P D profile.",
                  say="Fourth moment: a rest day, and my CPD portfolio. Registration bodies often expect a record of learning, and in the UK, the HCPC can ask for a written CPD profile."),
             dict(card=("Turn notes into a log", "Activity, what I learned, how my practice changed"),
                  tts="I paste scrappy notes from the week: a webinar, an article, a station session. Then: turn these into a C P D log with the activity, what I learned, and what changed.",
                  say="I paste scrappy notes from the week: a webinar, an article, a station session. Then: turn these into a CPD log with the activity, what I learned, and what changed."),
             dict(card=("Map it to the standards", "Which entry shows which standard? I decide"),
                  tts="Next: here are the H C P C standards for C P D. Which entries could show each one, and where are my gaps? A starting point. I decide what really fits.",
                  say="Next: here are the HCPC standards for CPD. Which entries could show each one, and where are my gaps? A starting point. I decide what really fits."),
             dict(card=("My own work", "Profiles must be your own work, backed by evidence"),
                  tts="One limit. The H C P C says a C P D profile must be your own work and supported by evidence. So A I helps me organise, never invent. Other countries have their own rules.",
                  say="One limit. The HCPC says a CPD profile must be your own work and supported by evidence. So AI helps me organise, never invent. Other countries have their own rules."),
         ]),
    dict(kind="cards", num="05", title="A student on board",
         beats=[
             dict(say="Fifth moment: Amira, a student paramedic, joins my crew for placement next week. I'm her practice educator, and she's nervous. We can both prepare off the road."),
             dict(card=("Placement prep questions", "What should I ask my educator in week one?"),
                  say="Amira asked: I'm starting my first ambulance placement. What sensible questions should I ask my practice educator in week one? A good list, but her university's handbook comes first."),
             dict(card=("Learn the abbreviations", "Flashcards from your approved list, nothing else"),
                  say="She's also drowning in abbreviations. Her tip: take your service's or university's approved abbreviation list, and ask for flashcards from that list only. Chatbots can invent meanings."),
             dict(card=("Feedback, clearly worded", "My observations in, clearer and kinder words out"),
                  say="For me: I write rough feedback on her communication and teamwork, with no patient details, and ask: make this specific, balanced and encouraging. The judgments stay mine."),
         ]),
    dict(kind="cards", num="06", title="Night block: plan ahead",
         beats=[
             dict(tts="Sixth moment: the new rota lands, with a block of nights. Shift work makes food, sleep, family and the school run hard to plan. A I is a decent planner.",
                  say="Sixth moment: the new rota lands, with a block of nights. Shift work makes food, sleep, family and the school run hard to plan. AI is a decent planner."),
             dict(card=("Four weeks at a glance", "Shifts, family plans and rest days on one page"),
                  say="I paste my shifts and family commitments: lay out the next four weeks as a table, and flag any day where a late finish runs into an early start."),
             dict(card=("Meals that travel", "Batch cooking and a shopping list for shift days"),
                  say="Then: suggest five simple meals to batch cook and take on shift, with a shopping list. Dietary needs or health questions go to a professional, not a chatbot."),
             dict(card=("Protect the sleep window", "Agree quiet mornings with the people at home"),
                  say="And: draft a short message asking my family for quiet mornings during my nights. That's planning, not medical advice. Ongoing sleep problems go to occupational health or your doctor."),
         ]),
    dict(kind="cards", num="07", title="After a hard job",
         beats=[
             dict(tts="Seventh moment, the most important: after a hard job. Some calls stay with you. A I is not a counsellor or a crewmate, but it can help with practical steps.",
                  say="Seventh moment, the most important: after a hard job. Some calls stay with you. AI is not a counsellor or a crewmate, but it can help with practical steps."),
             dict(card=("Know your support options", "Wellbeing team, occupational health, peer support"),
                  tts="On a calm day, gather your options in one place: the wellbeing team, occupational health, peer support, your manager. Ask A I to turn them into a phone note.",
                  say="On a calm day, gather your options in one place: the wellbeing team, occupational health, peer support, your manager. Ask AI to turn them into a phone note."),
             dict(card=("Ask for a conversation", "A short message to your manager, no job details"),
                  say="If the words won't come, ask: help me write a short message asking my manager for time to talk after a difficult shift. No job details needed."),
             dict(card=("TASC, in the UK", "A charity for present and past ambulance staff"),
                  tts="In the U K, The Ambulance Staff Charity, known as Task, supports present and past ambulance staff and their families. Other countries have their own services, so find yours.",
                  say="In the UK, The Ambulance Staff Charity, known as TASC, supports present and past ambulance staff and their families. Other countries have their own services, so find yours."),
             dict(tip="In a crisis, call emergency services or a crisis line. A chatbot is not support.",
                  say="And if you or a colleague is ever in crisis, contact emergency services or a crisis line straight away. Talk to people. A chatbot is not a support service."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for every paramedic, technician and student who uses A I. They hold whatever country you work in, and whatever tools your service allows.",
                  say="Finally, three rules for every paramedic, technician and student who uses AI. They hold whatever country you work in, and whatever tools your service allows."),
             dict(card=("1   Patient data stays out", "No patient details in unapproved tools, ever"),
                  say="Rule one: patient data stays out. Names, addresses, incident numbers, anything from the patient record: never in an unapproved tool. Follow your service's information governance rules."),
             dict(card=("2   Guidelines decide care", "Protocols and clinical leads, never a chatbot"),
                  tts="Rule two: guidelines decide care. No doses, no triage, no clinical decisions from A I, on scene or off. Your guidelines, your protocols, and your clinical leads are the authority.",
                  say="Rule two: guidelines decide care. No doses, no triage, no clinical decisions from AI, on scene or off. Your guidelines, your protocols, and your clinical leads are the authority."),
             dict(card=("3   Check it, own it", "Facts checked; reflections and portfolio yours"),
                  tts="Rule three: check it, and own it. A I can sound sure and still be wrong. Check facts against official sources, and keep your portfolio and reflections truly yours.",
                  say="Rule three: check it, and own it. AI can sound sure and still be wrong. Check facts against official sources, and keep your portfolio and reflections truly yours."),
         ]),
    dict(kind="title", title="Start between jobs", year="",
         sub="Pick one moment from this video and try it this week.",
         beats=[
             dict(tts="You don't need all seven. Pick one moment, maybe a quiz on station or tidying your C P D log, and try it before your next block of shifts.",
                  say="You don't need all seven. Pick one moment, maybe a quiz on station or tidying your CPD log, and try it before your next block of shifts."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
