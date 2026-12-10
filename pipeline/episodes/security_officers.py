"""Episode: AI for Security Officers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one night patrol, checkpoint by checkpoint. Made-up security officer Kwame (fifties) works nights
#   for a made-up contract firm, Corvane Security, at a made-up warehouse, Quillmere Distribution Centre.
#   Each chapter is a checkpoint on his round, and each checkpoint is one piece of paperwork: 1 Gatehouse
#   (the handover he receives), 2 Loading bay (patrol log entries after a fire door is found propped
#   open), 3 The report (an incident report tidied with the report tool his employer uses), 4 Camera room
#   (a deliberate "hands off" chapter with no AI use: footage, faces, decisions about people, law),
#   5 Control room (site admin: a maintenance request and a staff notice), 6 Break room (licence training
#   study), 7 Gatehouse again (the handover he writes for the morning, drafted in Copilot in Word from his
#   patrol log). Location by location rather than clock by clock. Seven card scenes.
#   Name check: web searches for "Corvane Security" and "Quillmere" (2026-12-10) returned no security firm
#   or site of those names (only unrelated firms such as Corvus, Corven and Corps Security).
#   All people are made up: Kwame, Priya (day officer), Marta (supervisor), Dan (morning officer).
#   Different from police_officers.py (one neighbourhood problem; Axon Draft One, Copilot Chat, Copilot in
#   PowerPoint, ChatGPT, Gemini Guided Learning). Here: patrol checkpoints, Copilot in Word drafting from a
#   referenced file, TrackTik ReportPro AI, ChatGPT study mode, Gemini Notebook Audio Overview.
#   Scope (queue note): shift reports, handover notes, patrol logs, training study and site admin only.
#   AI never decides anything about people or incidents; site procedures, licensing rules and the law come
#   first; no personal data, CCTV footage or images in unapproved tools. No facial recognition or
#   identifying people. No legal advice. No prices, statistics or percentages. Country-neutral ("where you
#   work"), with the UK SIA named only for licence training.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-10):
# - Copilot in Word: describe what you want (topic, audience, tone, format, length); "To use a specific
#   source, type / and choose the file"; "Review the draft, then keep, discard, regenerate, or refine it";
#   "Review and verify details, especially facts, numbers, citations, names, policy statements"; needs an
#   eligible Microsoft 365 subscription and/or Microsoft 365 Copilot licence:
#   https://support.microsoft.com/en-gb/copilot-word
# - TrackTik ReportPro AI (Trackforce): AI assistant in TrackTik incident reporting (web portal and mobile
#   app); "transforms informal notes into clear, compliance-ready documentation"; "All AI-enhanced text is
#   marked so users can distinguish human and AI input"; "original and enhanced content available for
#   side-by-side comparison"; supervisors can generate executive summaries; clients opt in:
#   https://www.trackforce.com/products/tracktik/reportpro-ai/
# - ChatGPT study mode: help center (help.openai.com/en/articles/11780217, checked 2026-12-10) says
#   select + and search for Study, or type @study; guiding questions, step by step, quizzes
#   and open-ended questions with feedback; may show "inconsistent behavior and mistakes":
#   https://openai.com/index/chatgpt-study-mode/
# - Gemini Notebook Audio Overview: "deep-dive discussions between AI hosts" summarising your sources;
#   "To download the Audio Overview, select Download"; "may contain inaccuracies":
#   https://support.google.com/gemininotebook/answer/16212820?hl=en
# - SIA (UK): training must come from an approved training provider; a licence-linked qualification is
#   needed for a security guard licence; a first aid qualification is needed before the training:
#   https://www.gov.uk/guidance/check-what-training-you-need-to-get-an-sia-licence
#   (Script only says: in the UK the licence comes from the SIA and training from an approved provider;
#   elsewhere follow your own licensing rules; AI study does not replace the course.)
#
# Not used: Silvertrac (its product page describes automated daily activity reports but no AI feature);
#   Guardhouse and other guard apps (not checked on vendor sites in this run).

CHANNEL = "AI for Every Job"
PRESENTER = "security_officer"
VOICE = "am_michael"
EPISODE = "AI for Security Officers in 2026"

SCENES = [
    dict(kind="title", title="AI for Security Officers", year="2026",
         sub="One night patrol. Seven checkpoints. Seven pieces of paperwork.",
         beats=[
             dict(say="If you work in security, you know the job isn't only watching and walking. It's writing: logs, reports, handovers and emails. That writing is where AI can help."),
             dict(say="I'm Kwame. I work nights for Corvane Security at Quillmere Distribution Centre, a big warehouse. Both are made up. Tonight we follow my patrol round, checkpoint by checkpoint."),
             dict(say="At every checkpoint there is one piece of paperwork. And one firm line: AI helps with words. It never decides anything about people or incidents. Site procedures and the law come first."),
         ]),
    dict(kind="cards", num="01", title="Checkpoint 1: Gatehouse",
         beats=[
             dict(say="Checkpoint one: the gatehouse, ten at night. Priya is finishing the day shift, and her handover note is long. A barrier fault, a late contractor, a fire door alarm."),
             dict(card=("Read it yourself first", "Then talk it through with the officer going off duty"),
                  say="I read her note myself, all of it, and I ask her questions while she's still here. A conversation with the person who was there beats any summary."),
             dict(card=("Open items into a list", "Ask for a checklist of what is still open tonight"),
                  say="Then, in the tool my employer approves, I ask: turn this handover into a checklist of open items for tonight, in the order they need doing. No names go in."),
             dict(card=("Compare it to the note", "If an item is missing or unclear, ask a person"),
                  say="I tick each item against Priya's original note. If something is missing or unclear, I phone my supervisor, Marta. I never let a tool guess what the day shift meant."),
         ]),
    dict(kind="cards", num="02", title="Checkpoint 2: Loading bay",
         beats=[
             dict(say="Checkpoint two: the loading bay, just after midnight. A fire exit door on dock four is propped open with a pallet. I deal with it first, following site procedure."),
             dict(card=("Short notes on the spot", "Time, place, what you saw, what you did"),
                  say="I radio the control room, close the door and check the area. Only then do I write short notes on my phone: time, place, what I saw, what I did."),
             dict(card=("Notes into log entries", "Same facts, clearer sentences, nothing added"),
                  say="Back inside, I ask: rewrite these notes as clear patrol log entries, one per event, in plain past tense. Keep every time exactly as written, and add nothing I didn't say."),
             dict(card=("Nothing guessed", "Delete any detail you did not see yourself"),
                  say="Then I read the result like a stranger would. If it says a driver left the door open, and I never saw who did it, that line goes. Logs record facts, not guesses."),
         ]),
    dict(kind="cards", num="03", title="Checkpoint 3: The report",
         beats=[
             dict(say="Checkpoint three: the incident report. A propped fire door is a safety issue, so the site wants a proper report. This one may be read months later."),
             dict(card=("TrackTik ReportPro AI", "Turns informal notes into clearer report wording"),
                  tts="If your employer uses TrackTik, it has an assistant called Report Pro A I. Trackforce says it turns informal notes into clear documentation, if your client has switched it on.",
                  say="If your employer uses TrackTik, it has an assistant called ReportPro AI. Trackforce says it turns informal notes into clear documentation, if your client has switched it on."),
             dict(card=("Compare side by side", "AI text is marked; the original is kept"),
                  say="The useful part is honesty. AI wording is marked, and the original text is kept for a side by side comparison. So I compare them, sentence by sentence, before I submit."),
             dict(card=("Your account, your name", "AI never decides what happened or who is to blame"),
                  say="The report is my account, under my name. AI tidies the sentences. It does not decide what happened, who was responsible, or what happens next. That's for people."),
         ]),
    dict(kind="cards", num="04", title="Checkpoint 4: Hands off",
         beats=[
             dict(say="Checkpoint four: the camera room. This is the checkpoint where AI stays out completely, whatever the tool. Here is what never goes near a chatbot."),
             dict(card=("No footage, no faces", "Camera images stay in your site's approved system"),
                  tts="No C C T V footage, no stills, no photos of people. Never ask an AI tool to identify anyone. Footage stays in the system your site approves, under its rules.",
                  say="No CCTV footage, no stills, no photos of people. Never ask an AI tool to identify anyone. Footage stays in the system your site approves, under its rules."),
             dict(card=("No decisions about people", "Searches, refusals and bans follow site procedure"),
                  say="No decisions about people. Whether to refuse entry, ask someone to leave, or call the police follows your training and site procedure, and the judgement of the people in charge."),
             dict(card=("Law questions go upward", "Your supervisor, your training, official guidance"),
                  say="And no legal questions. What you're allowed to do is set by the law where you work and your licence. Ask your supervisor, and check your training and official guidance."),
         ]),
    dict(kind="cards", num="05", title="Checkpoint 5: Control room",
         beats=[
             dict(say="Checkpoint five: the control room, two in the morning. Quiet enough for site admin, the emails that keep a site running and usually get written in a rush."),
             dict(card=("Maintenance request", "Fault, location, when found, what you did"),
                  say="The barrier at gate B keeps sticking. I ask: write a short maintenance request to the site manager, covering the fault, where it is, when it started, and what I did meanwhile."),
             dict(card=("Staff reminder notice", "Clear and friendly, with no names and no blame"),
                  say="Then a notice for the loading bay: draft a friendly reminder that fire doors must stay closed, with the reason, in large plain words. No names, and no blaming anyone."),
             dict(card=("Send it the usual way", "Through your company's channels and sign-off"),
                  say="I shorten both, make them sound like me, and send them through the usual channels. If a notice goes on a wall, Marta signs it off first. That's how our site works."),
         ]),
    dict(kind="cards", num="06", title="Checkpoint 6: Break room",
         beats=[
             dict(tts="Checkpoint six: the break room, on my rest break. My licence renewal is coming. In the U K, licences come from the S I A, and training from an approved provider.",
                  say="Checkpoint six: the break room, on my rest break. My licence renewal is coming. In the UK, licences come from the SIA, and training from an approved provider."),
             dict(card=("ChatGPT study mode", "Turn on study mode to be quizzed, not told"),
                  tts="In Chat G P T, I turn on study mode from the plus menu. Then I paste my own course notes and ask: quiz me one question at a time, and explain what I got wrong.",
                  say="In ChatGPT, I turn on study mode from the plus menu. Then I paste my own course notes and ask: quiz me one question at a time, and explain what I got wrong."),
             dict(card=("Gemini Notebook audio", "Turn your notes into a discussion you can download"),
                  say="In Gemini Notebook, I add my notes and make an Audio Overview, AI hosts discussing my sources. I download it and listen on the bus home after the shift."),
             dict(card=("The course decides", "AI makes mistakes; your training material wins"),
                  say="Both tools can make mistakes, and their makers say so. So my course material and my trainer decide what's right. Outside the UK, check your own licensing rules."),
         ]),
    dict(kind="cards", num="07", title="Checkpoint 7: Handover",
         beats=[
             dict(say="Checkpoint seven: back at the gatehouse, six in the morning. Dan takes over soon, and my handover is the last piece of paperwork. It's the one he'll rely on most."),
             dict(card=("Copilot in Word", "Type / and pick your log to draft from that file"),
                  say="In Copilot in Word, I type a forward slash, choose tonight's patrol log, and ask: draft a handover for the morning officer. Open items first, in short bullet points."),
             dict(card=("Read it against the log", "Check facts, numbers and names, as Microsoft advises"),
                  say="Microsoft itself says to check facts, numbers and names in a Copilot draft. So I check every time and place: the dock four door, the gate B barrier, the contractor."),
             dict(card=("Hand over in person", "The note supports the conversation"),
                  say="And I still hand over face to face. Dan asks his questions, I answer them, and only then do I go home. The note supports that conversation. It never replaces it."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before you try any of this, three rules from my round. They work at a warehouse, an office tower, a hospital or an event, whichever site you guard."),
             dict(card=("1   Procedure first", "Site rules, your licence and the law come first"),
                  say="Rule one: procedure first. Deal with what's in front of you the way your training, your licence and your site instructions say. Paperwork, and AI, always come afterwards."),
             dict(card=("2   Keep people out of it", "No names, footage or personal data in unapproved tools"),
                  say="Rule two: keep people out of it. No names, faces, footage, vehicle details or personal data in any tool your employer hasn't approved. When in doubt, leave it out."),
             dict(card=("3   Your words, your name", "Read every line, and people make the decisions"),
                  say="Rule three: your words, your name. AI can tidy a log or a report, but you read every line, and people, not tools, make every decision about people and incidents."),
         ]),
    dict(kind="title", title="Start at one checkpoint", year="",
         sub="Pick one piece of paperwork and try it on your next shift.",
         beats=[
             dict(say="You don't need all seven checkpoints at once. Pick one, maybe your handover note or your patrol log, try it on your next shift, and see what it saves you."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
