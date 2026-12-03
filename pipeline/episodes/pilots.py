"""Episode: AI for Pilots in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one study month told like the phases of a flight. Ines, a first officer at a made-up
#   regional airline, Kestrel Coast Airways, has a recurrent simulator check coming. Each scene is
#   one phase: preflight (plan the month), taxi (gather her own notes), takeoff (flashcards),
#   climb (a tricky system concept), cruise (practise briefing out loud), descent (paperwork),
#   shutdown (debrief notes, staying current, the next application). Three rules before parking.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - NotebookLM (add your own sources; flashcards and quizzes generated from your sources, choose
#     topic and difficulty; "explain" gives an overview with citations to your sources):
#     https://blog.google/technology/google-labs/notebooklm-student-features/
#     https://blog.google/technology/google-labs/notebooklm-app-quizzes-flashcards/
# - Claude Projects (upload documents to project knowledge; project instructions apply to all chats
#     in the project; available to all users, free accounts limited in number of projects):
#     https://support.claude.com/en/articles/9519177-add-content-to-projects
# - ChatGPT study mode ("Study and learn" in the tools menu; guiding questions, hints, knowledge
#     checks such as quizzes; logged-in Free, Plus, Pro, Team; "can make mistakes"):
#     https://openai.com/index/chatgpt-study-mode/
# - Gemini Live (talk to Gemini and it responds verbally; interrupt to add details; practise aloud
#     for important moments; Gemini mobile app, not the web app; rolling out gradually):
#     https://support.google.com/gemini/answer/15274899?hl=en
# - Copilot in Excel (sort, filter, conditional formatting, summarise data, surface outliers;
#     needs a Microsoft 365 subscription that includes Copilot, enabled by the organisation):
#     https://support.microsoft.com/en-us/copilot-excel
# - Copilot in Word (first draft from a prompt, notes or reference files; review all generated
#     content; eligible Microsoft 365 / Copilot licence): https://support.microsoft.com/en-us/copilot-word
# Queue note honoured: study, briefing preparation, paperwork and learning only. AI never reads
#   weather or NOTAMs for decisions, never computes weight and balance or performance, and never
#   states what regulations require. Approved manuals, official briefings, operator SOPs, ATC,
#   instructors and examiners, and the regulator decide. No medical or legal advice. Operator AI
#   policy and approved EFB apps only; no manuals, crew or passenger data in public tools.

CHANNEL = "AI for Every Job"
PRESENTER = "pilot"
VOICE = "af_heart"
EPISODE = "AI for Pilots in 2026"

SCENES = [
    dict(kind="title", title="AI for Pilots", year="2026",
         sub="One sim check. One study month. Preflight to shutdown.",
         beats=[
             dict(tts="I'm a first officer, and much of my job happens on the ground: studying, revising and doing paperwork. In 2026, that ground work is where A I can genuinely help a pilot.",
                  say="I'm a first officer, and much of my job happens on the ground: studying, revising and doing paperwork. In 2026, that ground work is where AI can genuinely help a pilot."),
             dict(say="So we follow one study month. I'm Ines, at a made up regional airline, Kestrel Coast Airways, and my recurrent simulator check is coming. We go phase by phase, like a flight."),
             dict(tts="One firm line first. A I is for study, admin and learning only. The approved manuals, official briefings, A T C, my instructors and the regulator decide everything. A chatbot decides nothing.",
                  say="One firm line first. AI is for study, admin and learning only. The approved manuals, official briefings, ATC, my instructors and the regulator decide everything. A chatbot decides nothing."),
         ]),
    dict(kind="cards", num="01", title="Preflight: plan the month",
         beats=[
             dict(say="Preflight. Every flight starts with a plan, and so does a study month. Otherwise the roster eats the weeks and revision gets squeezed into the last nights."),
             dict(card=("Fit study to the roster", "Short sessions around real days off, nothing heroic"),
                  say="I type my rough roster pattern, with no company details, and ask: build a study plan around these days off. Short sessions, one topic each, and rest before the check."),
             dict(card=("List what the check covers", "From your training department, never from a chatbot"),
                  say="The topics come from my training department's own brief for the check. I type that list in myself. A chatbot can't know what my operator checks, so I never ask it."),
             dict(card=("Shaky topics first", "Rate yourself honestly, then reorder the plan"),
                  say="Then I mark each topic solid, shaky or rusty, and ask: put the shaky and rusty ones first, with extra sessions. Honest self assessment does the real work."),
         ]),
    dict(kind="cards", num="02", title="Taxi: gather your notes",
         beats=[
             dict(say="Taxi. Now I line up my own material: ground school notes, handouts I'm allowed to keep, and questions I wrote down after last year's check."),
             dict(card=("NotebookLM", "Answers from the sources you add, with citations"),
                  tts="In Notebook L M, I add my own notes as sources. Then I can ask: what do my notes say about the hydraulic system? It points back to the passages it used.",
                  say="In NotebookLM, I add my own notes as sources. Then I can ask: what do my notes say about the hydraulic system? It points back to the passages it used."),
             dict(card=("Claude Projects", "Your notes as project knowledge, plus instructions"),
                  say="Claude Projects works similarly. I upload my notes and add one standing instruction: quiz me, keep answers short, and say clearly when my notes don't cover something."),
             dict(card=("Tidy old notes", "Messy shorthand into clear headings, nothing added"),
                  say="Last year's notes are arrows and abbreviations. I ask: sort these into clear headings and add nothing. Then I compare the result with the originals, line by line."),
             dict(tip="Company manuals stay in approved tools. Follow your operator's AI policy.",
                  tts="But company manuals belong to the company. They never go into a public tool. Follow your operator's A I policy, and use approved E F B apps only.",
                  say="But company manuals belong to the company. They never go into a public tool. Follow your operator's AI policy, and use approved EFB apps only."),
         ]),
    dict(kind="cards", num="03", title="Takeoff: flashcards",
         beats=[
             dict(say="Takeoff, and the real work starts: memory. Some things a pilot simply has to know cold, and flashcards are still one of the best ways to get them there."),
             dict(card=("NotebookLM flashcards", "Cards and quizzes built from your own sources"),
                  tts="Notebook L M can turn my sources into flashcards and quizzes. I choose the topic, say electrics, and the difficulty. The cards come from my notes, not from the internet.",
                  say="NotebookLM can turn my sources into flashcards and quizzes. I choose the topic, say electrics, and the difficulty. The cards come from my notes, not from the internet."),
             dict(card=("One question at a time", "Wait for my answer, then show what I missed"),
                  say="In any assistant I can also say: ask me one question at a time from my notes, wait for my answer, then tell me exactly what I missed."),
             dict(card=("Check every card", "A wrong card learned well is worse than none"),
                  say="Then I check each card against the approved manual before I learn it. A wrong card learned well is worse than no card at all."),
         ]),
    dict(kind="cards", num="04", title="Climb: hard concepts",
         beats=[
             dict(say="Climb. Every pilot has one system that never quite clicks. For me it's pressurisation. Reading the same paragraph again doesn't help. Hearing it explained differently might."),
             dict(card=("ChatGPT study mode", "Study and learn: guiding questions and checks"),
                  tts="Chat G P T has a study mode, called study and learn in the tools menu. Instead of just handing me answers, it asks guiding questions and checks what I understood.",
                  say="ChatGPT has a study mode, called study and learn in the tools menu. Instead of just handing me answers, it asks guiding questions and checks what I understood."),
             dict(card=("Explain it, then I explain", "Plain words, an analogy, then teach it back"),
                  say="My prompt: explain in general terms how aircraft pressurisation works, first in plain words, then with an analogy. Then I explain it back, and it corrects me."),
             dict(card=("The manual wins", "Your aircraft's approved documents have the final word"),
                  tts="But a general explanation is not my aircraft. Limits and procedures come only from the approved manuals and my instructors. If they disagree with A I, the manual wins.",
                  say="But a general explanation is not my aircraft. Limits and procedures come only from the approved manuals and my instructors. If they disagree with AI, the manual wins."),
             dict(tip="AI can sound sure and be wrong. In aviation, that is exactly the danger.",
                  tts="A I can sound completely confident and still be wrong. In aviation, that is exactly the danger. So for me it's a study partner, never a reference.",
                  say="AI can sound completely confident and still be wrong. In aviation, that is exactly the danger. So for me it's a study partner, never a reference."),
         ]),
    dict(kind="cards", num="05", title="Cruise: brief out loud",
         beats=[
             dict(say="Cruise. In the simulator, the crew brief out loud. Knowing something and saying it clearly to a captain under a little pressure are different skills, so I practise speaking."),
             dict(card=("Gemini Live", "Talk it through out loud, interrupt, try again"),
                  say="Gemini Live lets me talk to Gemini on my phone and hear it answer out loud. I can interrupt and start again, turning my notes into clear spoken sentences."),
             dict(card=("A calm practice partner", "Follow-up questions on your own study topics"),
                  say="I say: act like a calm instructor. I'll explain this system from my notes, then ask me two follow up questions. It's a rehearsal for my words, not a source of facts."),
             dict(card=("Your SOPs set the brief", "Format and content come from the operator"),
                  tts="The real brief always follows my operator's standard operating procedures and the official briefing material. A I helps me sound fluent. It never decides what goes in.",
                  say="The real brief always follows my operator's standard operating procedures and the official briefing material. AI helps me sound fluent. It never decides what goes in."),
         ]),
    dict(kind="cards", num="06", title="Descent: the paperwork",
         beats=[
             dict(say="Descent. Before the check, the admin catches up with me: logbook entries, training records, expense claims, and the roster swap I promised to sort out weeks ago."),
             dict(card=("Copilot in Excel", "Sort, filter and summarise your personal flying log"),
                  say="I keep a personal spreadsheet of my flying. Copilot in Excel can sort, filter and summarise it, so odd or missing entries are easier to spot."),
             dict(card=("Your logbook, your job", "AI helps you tidy; you check every entry yourself"),
                  tts="My official logbook is my own responsibility. A I can help me spot gaps, but I check every single correction against the original source records myself.",
                  say="My official logbook is my own responsibility. AI can help me spot gaps, but I check every single correction against the original source records myself."),
             dict(card=("Claims and swap requests", "Rough notes into a short, polite message"),
                  say="For expenses and swaps I ask: turn these notes into a short, polite message to crewing. Dull admin, done fast, and I still read it before I send it."),
         ]),
    dict(kind="cards", num="07", title="Shutdown and next leg",
         beats=[
             dict(tts="Shutdown. The check is done, and on the day A I played no part: the crew, the examiner and the procedures did. Afterwards, it helps me keep what I learned.",
                  say="Shutdown. The check is done, and on the day AI played no part: the crew, the examiner and the procedures did. Afterwards, it helps me keep what I learned."),
             dict(card=("Write up the debrief", "Your own notes into lessons and next steps"),
                  say="I type my rough notes from the examiner's debrief and ask: turn these into clear lessons and what I'll practise next. The examiner's words stay the reference."),
             dict(card=("Stay current", "A short weekly quiz from your own notes"),
                  say="Then I keep the notebook alive with a short quiz every week, so I'm not starting from zero next year. Little and often beats one panicked month."),
             dict(card=("Copilot in Word", "Draft a CV or upgrade application from your notes"),
                  tts="And the next leg: an upgrade application, or a C V for another airline. Copilot in Word can draft it from my notes. Every hour and qualification, I check myself.",
                  say="And the next leg: an upgrade application, or a CV for another airline. Copilot in Word can draft it from my notes. Every hour and qualification, I check myself."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Before we park, three rules for every pilot using A I. The same habit that keeps us safe in the cockpit: trust what is approved, and verify the rest.",
                  say="Before we park, three rules for every pilot using AI. The same habit that keeps us safe in the cockpit: trust what is approved, and verify the rest."),
             dict(card=("1   Approved sources decide", "Manuals, SOPs, briefings, ATC and instructors"),
                  tts="Rule one: approved sources decide. Manuals, S O Ps, official briefings, A T C, instructors and the regulator. A I never makes an operational call, and never tells you what the rules require.",
                  say="Rule one: approved sources decide. Manuals, SOPs, official briefings, ATC, instructors and the regulator. AI never makes an operational call, and never tells you what the rules require."),
             dict(card=("2   Company data stays in", "Your operator's AI policy and approved apps only"),
                  tts="Rule two: company data stays inside. Follow your operator's A I policy, use approved apps, and never paste manuals, crew details or passenger data into public tools.",
                  say="Rule two: company data stays inside. Follow your operator's AI policy, use approved apps, and never paste manuals, crew details or passenger data into public tools."),
             dict(card=("3   Confident is not correct", "Check every fact against the source"),
                  say="Rule three: confident is not correct. Check every fact against the source before you learn it, file it or send it. A fluent wrong answer is the most dangerous kind."),
         ]),
    dict(kind="title", title="Start with one phase", year="",
         sub="Pick one phase from this video and try it before your next check.",
         beats=[
             dict(say="You don't need all of this at once. Pick one phase, maybe flashcards from your own notes or the paperwork pile, and try it before your next check."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
