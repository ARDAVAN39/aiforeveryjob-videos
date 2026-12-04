"""Episode: AI for Plumbers and Heating Engineers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one boiler breakdown, followed from the first phone call to the five-star review. Made-up
#   plumber and heating engineer Callum runs a made-up firm, Brightwater Plumbing and Heating (one van,
#   one apprentice, Jake). The job: a late-evening voicemail from a made-up customer, Priya, then triage
#   questions by text, notes and data on site, the fault code (looked up in the maker's manual, never
#   guessed by AI), the part and the quote, the job report, invoice and review reply, then training the
#   apprentice and keeping up with official updates.
#   Different from electricians.py (seven headaches; Jobber Receptionist, Jobber Voice, Jobber Rewrite,
#   Tradify SmartWrite, Housecall Pro, Google Lens on nameplates, ServiceTitan Atlas, upload-the-manual
#   quizzes, invoice chasing), auto_mechanics.py (Shopmonkey review replies, Claude Projects, Gemini Live)
#   and construction_managers.py (Procore, Fieldwire, site diaries, RFIs).
#   Scope (queue note): quotes, job notes, customer messages, scheduling and learning. Gas, water and
#   electrical safety and regulations stay with qualified people and official standards. AI never
#   diagnoses a fault or makes a safety decision. No legal, tax or contract advice. No prices or statistics.
#
# Claims and where they were verified (official or vendor sites, checked 2026-12-04):
# - Gas work in the UK requires Gas Safe registration ("a legal requirement for anyone carrying out gas
#   work in the United Kingdom"; applies throughout the UK including Northern Ireland):
#   https://www.regulated-professions.service.gov.uk/professions/registered-gas-engineer
# - Domestic gas work: "must be a Gas Safe registered engineer and competent in that area of gas work";
#   consumers should check the engineer's Gas Safe Register ID card:
#   https://hse.gov.uk/gas/domestic/faqs.htm
# - National Gas Emergency number 0800 111 999, 24 hours, free; call it if you smell gas or suspect
#   carbon monoxide (Great Britain; Northern Ireland has a different number, so the script says
#   "In Great Britain"):
#   https://nationalgas.com/emergency-contacts
#   https://sgn.co.uk/smellgas
# - ServiceM8 Phone Agent: AI phone assistant; can take calls during business hours, after hours and/or in
#   a voicemail capacity; real-time notification with a summary when it answers; messages and booking
#   requests land in the Inbox for review:
#   https://www.servicem8.com/updates/servicem8-phone-agent
# - Commusoft AI:den: built-in assistant; One-Scan Boiler Data Capture (scan QR tags on boiler data plates
#   in the Commusoft app; extracts and logs make, model and serial number into the property record);
#   Customer-Ready Job Reports (compiles work history, parts and engineer notes after a visit):
#   https://www.commusoft.com/features/aiden/
# - Fergus Assistant (build and review quotes, including turning a supplier's PDF into a quote; draft
#   customer messages; confirmation step before anything is created, changed or sent) and Assistant on
#   Fergus Go (voice or text on site to check job details, log time, capture notes, tasks and updates
#   before, during and after a job):
#   https://fergus.com/llm-info/  (product pages: https://fergus.com/assistant/ , https://fergus.com/go-assistant/)
# - Google Translate camera: translate text in images; "Translation of small, unclear or stylised text
#   may not be accurate":
#   https://support.google.com/translate/answer/6142483?hl=en-GB
# - Google Business Profile: replies to reviews are public and appear as the business replied:
#   https://support.google.com/business/answer/3474050?hl=en-GB
# - Gas Safe Register: registered businesses can view and download Technical Bulletins, Industry Standard
#   Updates and Safety Alerts through their online account:
#   https://www.gassaferegister.co.uk/services/becoming-registered/benefits-of-registration/

CHANNEL = "AI for Every Job"
PRESENTER = "plumber"
VOICE = "am_adam"
EPISODE = "AI for Plumbers and Heating Engineers in 2026"

SCENES = [
    dict(kind="title", title="AI for Plumbers", year="2026",
         sub="One boiler breakdown, from first call to five stars.",
         beats=[
             dict(say="Hi, I'm Callum. I run Brightwater Plumbing and Heating, a made-up firm with one van, one apprentice, and more paperwork than I'd like. Boilers, bathrooms, leaks, the lot."),
             dict(say="So today I'll follow one real job all the way through, start to finish: a boiler breakdown, from a missed call late at night to a five-star review."),
             dict(say="One promise first. AI helps with messages, notes, quotes and learning. It never diagnoses a fault or makes a safety call. The manual, the regulations and my competence do."),
         ]),
    dict(kind="cards", num="01", title="21:40 The missed call",
         beats=[
             dict(say="Twenty to ten on a Tuesday. A voicemail from Priya, a new customer: no heating, no hot water, two small kids, and a code flashing on the boiler."),
             # source: https://www.servicem8.com/updates/servicem8-phone-agent
             dict(card=("ServiceM8 Phone Agent", "Can act as your voicemail, then alert you with a summary"),
                  tts="If you run Service M 8, its Phone Agent add-on, on some Service M 8 Phone plans, can take calls after hours or act as your voicemail. You get a real-time alert with a summary of the call.",
                  say="If you run ServiceM8, its Phone Agent add-on, on some ServiceM8 Phone plans, can take calls after hours or act as your voicemail. You get a real-time alert with a summary of the call."),
             # source: https://nationalgas.com/emergency-contacts , https://sgn.co.uk/smellgas
             dict(card=("Safety wording is yours", "GB: smell gas? Call 0800 111 999 straight away"),
                  tts="Write the safety wording yourself. In Great Britain, anyone who smells gas or suspects carbon monoxide should call the National Gas Emergency number, oh eight hundred, one one one, nine nine nine, straight away.",
                  say="Write the safety wording yourself. In Great Britain, anyone who smells gas or suspects carbon monoxide should call the National Gas Emergency number, 0800 111 999, straight away."),
             dict(card=("A calm reply tonight", "Kind, short, a callback time, nothing technical"),
                  say="Then I ask an assistant: write a short, kind text to Priya. Say I'll ring at half seven, and remind her of the gas emergency number. Nothing technical."),
         ]),
    dict(kind="cards", num="02", title="07:15 Questions by text",
         beats=[
             dict(say="Quarter past seven, kettle on. Before I drive anywhere, I want to know what I'm walking into. Good questions now save a wasted trip, and sometimes a second visit."),
             dict(card=("Triage questions", "Make, model, the code on screen, when it last worked"),
                  say="My prompt: draft five simple questions for a customer whose boiler has stopped. Ask for make and model, the code on the display, and when it last worked."),
             dict(card=("Ask for two photos", "The display and the data label, nothing else in shot"),
                  say="I also ask for two photos: the display, and the data label. Customers send far better photos when you say exactly what you need to see."),
             dict(card=("Questions, not answers", "Never tell a customer what a code means by text"),
                  say="Here's the limit. AI drafts my questions. It doesn't answer them. I never text a customer what a code means, or ask them to remove any casing."),
         ]),
    dict(kind="cards", num="03", title="09:30 Notes and data",
         beats=[
             dict(say="Half nine at Priya's, with my apprentice, Jake. The old me scribbled notes on a glove, then tried to read them back at ten at night."),
             # source: https://www.commusoft.com/features/aiden/
             dict(card=("Commusoft AI:den", "Scan the data plate QR tag: make, model and serial saved"),
                  tts="Commusoft offers Aiden, its built-in assistant. Scan the Q R tag on a boiler data plate in the app, and it logs the make, model and serial number.",
                  say="Commusoft offers AI:den, its built-in assistant. Scan the QR tag on a boiler data plate in the app, and it logs the make, model and serial number."),
             # source: https://fergus.com/llm-info/
             dict(card=("Fergus Go Assistant", "Speak or type on site to log time and capture notes"),
                  say="On Fergus, the Go Assistant lets you use voice or text on site to check job details, log time, and capture notes and tasks before, during and after a job."),
             dict(card=("Before and after photos", "Say what each photo shows, so the report makes sense"),
                  say="Jake takes before and after photos of anything we touch, with a line saying what each shows. Customers trust a report more when they see the work."),
         ]),
    dict(kind="cards", num="04", title="10:05 The fault code",
         beats=[
             dict(say="Now the important bit. The display shows a fault code. It's tempting to type it into a chatbot for an instant answer. That's exactly what I don't do."),
             dict(card=("The manual decides", "The maker's instructions for that exact model"),
                  say="Fault codes get looked up in the manufacturer's installation and servicing instructions for that exact model. A chatbot can mix up models and still sound sure."),
             # source: https://support.google.com/translate/answer/6142483?hl=en-GB
             dict(card=("Google Translate camera", "For a label you can't read; then get the real manual"),
                  say="Sometimes an imported appliance has a label I can't read. Google Translate's camera can help, but Google says small or unclear text may not translate accurately. So I get the maker's instructions."),
             # source: https://www.regulated-professions.service.gov.uk/professions/registered-gas-engineer , https://hse.gov.uk/gas/domestic/faqs.htm
             dict(card=("Gas Safe registered", "UK gas work needs a registered, competent engineer"),
                  say="In the UK, gas work is legally for Gas Safe registered engineers, competent in that work. Homeowners: check the engineer's ID card, and never open the casing yourself."),
             dict(tip="AI never diagnoses a fault or makes a safety call. The manual and you do.",
                  say="So the rule on my van is simple. AI never diagnoses a fault or makes a safety decision. The manual, the regulations, proper testing and my competence decide."),
         ]),
    dict(kind="cards", num="05", title="11:00 The part and quote",
         beats=[
             dict(say="The diagnosis is mine: a failed part needs replacing. The merchant can have it tomorrow, so I need a clear quote and a second visit booked."),
             # source: https://fergus.com/llm-info/
             dict(card=("Fergus Assistant", "Turns a supplier's PDF into a quote, ready to check"),
                  tts="On Fergus, the Assistant can build quotes, including turning a supplier's P D F into a quote. It shows a confirmation step before anything is created, changed or sent.",
                  say="On Fergus, the Assistant can build quotes, including turning a supplier's PDF into a quote. It shows a confirmation step before anything is created, changed or sent."),
             dict(card=("Say what's not included", "What the quote covers, what it doesn't, what if"),
                  tts="Whatever the tool, ask it to word the scope: what's included, what isn't, and what happens if I find more. Prices come from me, and V A T or contract questions go to my accountant or adviser.",
                  say="Whatever the tool, ask it to word the scope: what's included, what isn't, and what happens if I find more. Prices come from me, and VAT or contract questions go to my accountant or adviser."),
             dict(card=("Book the slot clearly", "Date, time window, and clear access to the boiler"),
                  say="Then a booking text: the date, a two-hour window, and please clear access to the boiler. Under fifty words, because nobody reads long texts at breakfast."),
         ]),
    dict(kind="cards", num="06", title="Job sheet to five stars",
         beats=[
             dict(say="Next day: part fitted, everything tested, heating back on, two happy kids. But the job isn't finished until the paperwork and the follow-up are done."),
             # source: https://www.commusoft.com/features/aiden/
             dict(card=("AI:den job reports", "Work history, parts and notes into a customer report"),
                  tts="Commusoft says Aiden compiles work history, parts and engineer notes into a customer-ready job report after a visit. I read every line, because it carries my name.",
                  say="Commusoft says AI:den compiles work history, parts and engineer notes into a customer-ready job report after a visit. I read every line, because it carries my name."),
             dict(card=("An invoice that explains", "Plain line descriptions, so nobody needs to ring you"),
                  say="For the invoice, I ask for plain descriptions of each line, using only my notes: what was wrong, what I replaced, what I tested. Nothing added."),
             # source: https://support.google.com/business/answer/3474050?hl=en-GB
             dict(card=("Reply as the business", "Thank them warmly; nothing private in public"),
                  say="Two days later I check in and ask for a review. Five stars. On Google Business Profile, replies show publicly as the business, so mine mentions nothing private."),
         ]),
    dict(kind="cards", num="07", title="Training Jake, and me",
         beats=[
             dict(say="Last stop: learning. Jake is in his first year, and boilers and regulations keep changing. Some evenings I feel like I'm the one being trained."),
             dict(card=("Explain it back", "He writes up the day; AI asks him follow-up questions"),
                  say="After a job, Jake writes what he learned in his own words, then asks an assistant to quiz him on it. I check his answers, not the chatbot."),
             dict(card=("Practise the customer talk", "Role-play a worried customer, then get feedback"),
                  say="He also practises the customer side: play a worried parent whose heating failed in winter, and ask me questions. He learns to explain calmly, without overpromising."),
             # source: https://www.gassaferegister.co.uk/services/becoming-registered/benefits-of-registration/
             dict(card=("Bulletins at the source", "Read Gas Safe bulletins and alerts in the original"),
                  say="As a registered business, I can download Gas Safe technical bulletins and safety alerts. AI can help me plan my reading, but I read the originals myself."),
             dict(tip="A study partner, not a qualification. Training and official standards decide.",
                  say="AI is a study partner, not a qualification. College, assessments, the official standards and time on the tools with me are what make Jake an engineer."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="One boiler, a day and a half, and plenty of messages. Here are the three rules underneath all of it, whichever app or assistant you use."),
             dict(card=("1   Qualified people only", "Gas, water and electrics: competence and standards"),
                  say="Rule one: qualified people only. In the UK, gas work needs a Gas Safe registered engineer. Water and electrical work follow official regulations and standards, done by competent people."),
             dict(card=("2   Never guess with AI", "No fault diagnosis or safety call from a chatbot"),
                  say="Rule two: never guess with AI. Fault codes, safety decisions and procedures come from the manufacturer's instructions, the regulations, and your own testing and judgement."),
             dict(card=("3   Protect the customer", "Keep details private, and check it all before it goes"),
                  say="Rule three: protect the customer and check your work. Keep addresses, numbers and photos out of tools you don't trust, and read everything before it goes."),
         ]),
    dict(kind="title", title="Start with one message", year="",
         sub="Pick one step from this job and try it this week.",
         beats=[
             dict(say="You don't need all of this tomorrow. Pick one step, maybe the late-night reply or the invoice wording, try it this week, and keep what works."),
             dict(say="This channel is AI for Every Job. Every episode takes one kind of work and shows what AI can and can't do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
