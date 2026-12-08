"""Episode: AI for Firefighters in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "between the bells". One made-up day shift on a made-up watch: presenter Rhys, a firefighter on
#   Blue Watch at Fallowmere Fire Station (not a real station; web search 2026-12-08 found no fire station
#   of that name). Made-up crewmate Lena. Each card scene is one slot of the day, always away from
#   incidents: after roll call (station admin), drill yard (training admin), mess room (promotion study),
#   school visit (community fire-safety talk), home safety leaflets (plain English from official text),
#   the office (non-incident write-ups, approved tools), and before the night watch (what AI must never
#   do). Three rules close. Country-neutral wording ("your service", "your department").
#   Different from paramedics.py (moments off the road, CPD, night-block planning), police_officers.py
#   (one neighbourhood problem), care_workers.py (stops on a round), sports_coaches.py / bakery_owners.py
#   (session phases / recipe steps): this one follows the slots of a station day shift.
# Presenter look (suggestion): Rhys, man in his late twenties, fair skin, short ginger hair, light stubble;
#   navy station work wear with a plain reflective-free T-shirt and no real service's badge or crest; in a
#   station mess room / office with a whiteboard watch board, lockers, a kettle, and a red fire engine
#   (no livery) visible through a window onto the appliance bay. (Nothing about appearance in narration.)
# Scope (queue note): study, training admin, community fire-safety talks, station admin and reports only.
#   Never operational or incident decisions, tactics or risk assessments; procedures from the service's
#   own policies and official guidance; no incident or personal data (addresses, names, casualty details,
#   incident numbers) in unapproved tools. Training content set by the service and instructors; training
#   records stay in the service's own system. Safety messages come from the service and official
#   guidance; AI changes wording only. Translation: ask the service for approved translations; no
#   machine translation of safety wording without a qualified check. Welfare to occupational health,
#   welfare and peer support (UK: The Fire Fighters Charity); crisis -> emergency services / crisis line.
#   No medical, legal or financial advice. No prices, statistics or percentages.
#
# Claims and where they were verified (checked 2026-12-08):
# - ChatGPT study mode: step-by-step learning with Socratic questioning; "Knowledge checks" include
#   "Quizzes and open-ended questions, along with personalized feedback"; for logged-in users on Free,
#   Plus, Pro and Team: https://openai.com/index/chatgpt-study-mode/
#   (help article https://help.openai.com/en/articles/11780217-using-study-mode-in-chatgpt would not open
#   this run; it was verified in care_workers.py: upload notes, quiz one question at a time.)
# - Gemini Notebook flashcards / quizzes: add sources, Studio panel, choose Flashcards or Quizzes,
#   difficulty easy, medium or hard: https://support.google.com/gemininotebook/answer/16958963?hl=en
#   "formerly NotebookLM" (renamed July 2026), as verified for paramedics.py:
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# - Canva presentations: presentation templates; Canva AI presentation builder generates slides from a
#   conversation; available on a Free account with limited uses: https://www.canva.com/create/presentations/
# - GOV.UK "Fire safety in the home" (Home Office, applies to England; leaflet with simple tips, plus an
#   accessible HTML and an easy-read version): https://www.gov.uk/government/publications/fire-safety-in-the-home
# - U.S. Fire Administration: "Free materials to help your fire department increase community awareness
#   about preparing for and preventing home fires": https://www.usfa.fema.gov/prevention/home-fires/
# - NFCC looks after Operational Guidance (page heading; formerly National Operational Guidance), a framework for fire and rescue service activity:
#   https://nfcc.org.uk/our-services/national-operational-guidance/about-national-operational-guidance/
# - The Fire Fighters Charity supports "all members of the fire services community, both working and
#   retired, as well as their families" (physical health, mental health, personal wellbeing, practical
#   support): https://firefighterscharity.org.uk/about-us
# - Microsoft Copilot Chat (organisational use covered by enterprise data protection; prompts and
#   responses not used to train foundation models):
#   https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection
#   Script only says "for example ... if your service provides it and allows it"; no feature claims.
# Not used: Fire Standards Board, NFPA (not researched); translation tools (safety wording: approved
#   translations or qualified check instead).

CHANNEL = "AI for Every Job"
PRESENTER = "firefighter"
VOICE = "am_adam"
EPISODE = "AI for Firefighters in 2026"

SCENES = [
    dict(kind="title", title="AI for Firefighters", year="2026",
         sub="One day shift on Blue Watch, between the bells.",
         beats=[
             dict(tts="Firefighting means calls, drills and kit. But there's also paperwork, study and talks to prepare. That quieter side of the job is where A I can genuinely help.",
                  say="Firefighting means calls, drills and kit. But there's also paperwork, study and talks to prepare. That quieter side of the job is where AI can genuinely help."),
             dict(say="I'm Rhys, a firefighter on Blue Watch at Fallowmere Fire Station. The station and I are both made up. Let's walk through one day shift, between the bells."),
             dict(tts="One line first, and it never moves. A I has no part in incidents: no tactics, no decisions. Your service's procedures, official guidance and your officers decide.",
                  say="One line first, and it never moves. AI has no part in incidents: no tactics, no decisions. Your service's procedures, official guidance and your officers decide."),
         ]),
    dict(kind="cards", num="01", title="After roll call: admin",
         beats=[
             dict(say="Roll call is done, and the watch shares out the day's jobs. First up for me: station admin. Emails, notices and a rota swap, none of it touching an incident."),
             dict(card=("Rota swap email", "The facts in, a short and polite request out"),
                  say="I give the facts: swap my Thursday night for Lena's Monday day, both agreed, needs the watch manager's approval. Then: write a short, polite email asking for sign off."),
             dict(card=("Mess room notice", "Clear, friendly, and readable at a glance"),
                  say="Next, a mess room notice about the new recycling bins. I ask: rewrite this so it's friendly, clear, and readable in ten seconds from across the room."),
             dict(card=("Watch meeting actions", "Rough notes into actions, owners and dates"),
                  say="And my scrawled notes from the watch meeting: turn these into a list of actions, who owns each one, and when it's due. Then I check it against what was agreed."),
         ]),
    dict(kind="cards", num="02", title="Drill yard: training admin",
         beats=[
             dict(tts="Mid morning: training. What we drill, and how, is set by the service, its training team and our instructors. A I doesn't touch that. But the admin around training is fair game.",
                  say="Mid morning: training. What we drill, and how, is set by the service, its training team and our instructors. AI doesn't touch that. But the admin around training is fair game."),
             dict(card=("Training calendar", "Agreed topics in, a clean weekly schedule out"),
                  say="The watch manager gives me the topics already agreed for next quarter. I ask: lay these out as a table by week, avoiding dates when people are on leave."),
             dict(card=("Session briefing sheet", "Where to meet, what to bring, who's attending"),
                  say="Then a short briefing sheet for each session: where we meet, what to bring, and who's attending. The training content itself comes from our service's own materials, nothing invented."),
             dict(card=("Records stay official", "Training records live in your service's system"),
                  say="One limit. Training and competence records live in the service's own system. A chatbot summary is never a training record, and never proof that anyone is competent."),
         ]),
    dict(kind="cards", num="03", title="Mess room: study time",
         beats=[
             dict(tts="After lunch, a quiet half hour. I'm studying for promotion, and my notes are a mess. This is where A I earns its place, as a patient study partner.",
                  say="After lunch, a quiet half hour. I'm studying for promotion, and my notes are a mess. This is where AI earns its place, as a patient study partner."),
             dict(card=("Quiz me, one at a time", "ChatGPT study mode asks questions and checks"),
                  tts="I turn on study mode in Chat G P T and paste my own notes on one topic. Then: quiz me one question at a time, wait for my answer, and tell me what I missed.",
                  say="I turn on study mode in ChatGPT and paste my own notes on one topic. Then: quiz me one question at a time, wait for my answer, and tell me what I missed."),
             dict(card=("Flashcards from my notes", "Gemini Notebook makes quizzes from your sources"),
                  tts="Or in Google's Gemini Notebook, formerly Notebook L M, I add my notes as sources and ask for flashcards or a quiz, set to easy, medium or hard.",
                  say="Or in Google's Gemini Notebook, formerly NotebookLM, I add my notes as sources and ask for flashcards or a quiz, set to easy, medium or hard."),
             dict(card=("The official text wins", "Check answers against your service's material"),
                  tts="But A I can be confidently wrong. Anything that sounds like a procedure gets checked against my service's own documents. If they disagree, the official text wins.",
                  say="But AI can be confidently wrong. Anything that sounds like a procedure gets checked against my service's own documents. If they disagree, the official text wins."),
         ]),
    dict(kind="cards", num="04", title="School visit: the talk",
         beats=[
             dict(tts="Afternoon: we're visiting a primary school to talk about fire safety. Seven year olds are a tough audience, and A I helps me pitch it right.",
                  say="Afternoon: we're visiting a primary school to talk about fire safety. Seven year olds are a tough audience, and AI helps me pitch it right."),
             dict(card=("Pitch it for age seven", "Same safety messages, words a child understands"),
                  say="I paste our service's approved key messages and ask: explain these to seven year olds in short, simple sentences. Don't add new safety advice. Only use what's here."),
             dict(card=("A quick class quiz", "True or false questions from approved messages"),
                  say="Then: write five true or false questions based only on these messages, so the children can shout out answers. I read every one, to be sure nothing has been twisted."),
             dict(card=("Slides with Canva", "Templates and an AI draft for the class screen"),
                  tts="For the classroom screen, Canva has presentation templates, and Canva A I can help build a first draft. I keep it to big pictures and few words, then check every slide.",
                  say="For the classroom screen, Canva has presentation templates, and Canva AI can help build a first draft. I keep it to big pictures and few words, then check every slide."),
             dict(tip="Safety messages come from your service and official guidance, never a chatbot.",
                  tts="The rule here: every safety message comes from your service's materials and official guidance. A I can change the wording for the audience. It never changes the advice.",
                  say="The rule here: every safety message comes from your service's materials and official guidance. AI can change the wording for the audience. It never changes the advice."),
         ]),
    dict(kind="cards", num="05", title="Home safety leaflets",
         beats=[
             dict(say="Next, I'm preparing for home fire safety visits. Our leaflets are accurate, but some residents find them hard going. A plain English version can help everyone."),
             dict(card=("Start from official text", "Your service, GOV.UK in England, USFA in the US"),
                  tts="I always start from official material: my service's own leaflets, or for example the Home Office's Fire safety in the home guidance in England, or the U S Fire Administration's free outreach materials.",
                  say="I always start from official material: my service's own leaflets, or for example the Home Office's Fire safety in the home guidance in England, or the US Fire Administration's free outreach materials."),
             dict(card=("Plain English version", "Shorter sentences, same meaning, nothing added"),
                  say="Then I ask: rewrite this paragraph in plain English, with short sentences, keeping the meaning exactly the same. And I compare it line by line with the original."),
             dict(card=("Other languages", "Ask for approved translations first"),
                  say="For residents who speak other languages, I first ask our service whether approved translations already exist. Safety wording is too important for machine translation without a qualified check."),
         ]),
    dict(kind="cards", num="06", title="The office: write-ups",
         beats=[
             dict(tts="Late afternoon: write ups. Some have nothing to do with incidents, like the school visit or a community event. Those are good jobs for A I, used with care.",
                  say="Late afternoon: write ups. Some have nothing to do with incidents, like the school visit or a community event. Those are good jobs for AI, used with care."),
             dict(card=("Approved tools only", "Use what your service allows, nothing else"),
                  say="First, which tool? Only one my service has approved. For example, Microsoft Copilot Chat with a work account, if your service provides it and allows it."),
             dict(card=("From my notes, not guesses", "Facts in, structure out, gaps flagged"),
                  say="I give it my own notes on the school visit and ask: turn this into a short report under these headings, and flag anything missing instead of filling the gap."),
             dict(card=("No incident data", "No addresses, names or incident details"),
                  say="Incident reports are different. Addresses, names, casualty details and incident numbers never go into a public chatbot. Those reports follow your service's own systems and procedures."),
         ]),
    dict(kind="cards", num="07", title="Before the night watch",
         beats=[
             dict(tts="Before the night watch takes over, the most important part of the day. These are the places A I does not belong, whatever any advert says.",
                  say="Before the night watch takes over, the most important part of the day. These are the places AI does not belong, whatever any advert says."),
             dict(card=("No incident decisions", "Tactics and decisions stay with crews and officers"),
                  say="No incident decisions. Not tactics, not risk assessments, not where crews go. Those come from your training, your service's procedures and your officers on the ground."),
             dict(card=("Procedures from the source", "Your service's policies and national guidance"),
                  tts="Procedures come from the source: your service's own policies and, in the U K, the Operational Guidance looked after by the N F C C. Elsewhere, your department's own standards.",
                  say="Procedures come from the source: your service's own policies and, in the UK, the Operational Guidance looked after by the NFCC. Elsewhere, your department's own standards."),
             dict(card=("Support comes from people", "Occupational health, welfare and peer support"),
                  tts="After a hard shift, support comes from people: occupational health, welfare and peer support. In the U K, The Fire Fighters Charity supports serving and retired staff and their families.",
                  say="After a hard shift, support comes from people: occupational health, welfare and peer support. In the UK, The Fire Fighters Charity supports serving and retired staff and their families."),
             dict(tip="Struggling? Talk to a person today. A chatbot is not a counsellor.",
                  say="If you or a colleague is struggling, talk to someone today, and in a crisis contact emergency services or a crisis line. A chatbot is not a counsellor."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, here are three rules for every firefighter who uses A I, whether you're full time, on call or a volunteer, and whatever tools your service allows.",
                  say="Finally, here are three rules for every firefighter who uses AI, whether you're full time, on call or a volunteer, and whatever tools your service allows."),
             dict(card=("1   Incidents stay human", "No operational decisions from AI, ever"),
                  tts="Rule one: incidents stay human. A I plays no part in tactics or operational decisions. Your service's procedures, your training and your officers decide, every time.",
                  say="Rule one: incidents stay human. AI plays no part in tactics or operational decisions. Your service's procedures, your training and your officers decide, every time."),
             dict(card=("2   Protect the data", "No incident or personal data in unapproved tools"),
                  say="Rule two: protect the data. No incident details, addresses or personal information in unapproved tools. Follow your service's information rules, and ask when you're not sure."),
             dict(card=("3   Official words win", "Check it against official guidance first"),
                  say="Rule three: official words win. Every safety message, procedure or fact gets checked against your service's materials and official guidance before it goes anywhere. Your name is on it."),
         ]),
    dict(kind="title", title="Start on your next shift", year="",
         sub="Pick one idea from this video and try it this week.",
         beats=[
             dict(say="You don't need all of this. Pick one thing, maybe a mess room study quiz or a plain English leaflet, and try it on your next day shift."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
