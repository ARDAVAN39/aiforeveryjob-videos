"""Episode: AI for Surveyors in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "one survey, from the roof down". Made-up building surveyor Wei (early fifties, presenter, told
#   first person) at a made-up small firm, Brindlecote Surveyors, surveys one made-up old terraced house for
#   made-up buyer Imogen; made-up trainee Tunde is studying for his APC. Each card scene is a stop on the
#   inspection route, top to bottom, and the AI moment is always the desk work that stop produces, never
#   the inspection itself: the gate (enquiry reply and terms cover email from firm templates; RICS AI
#   disclosure in the client documents), the roof (dictated site notes, facts and limitations, measure it
#   yourself), the loft (Copilot in Word drafts the section in the firm's template from the notes file,
#   every line checked), the bedrooms (photo captions and a photo-log table; occupiers' homes and belongings
#   handled with care), the kitchen (plain-English jargon, call-note summary; legal to a conveyancer or
#   solicitor, value to a qualified valuer), the cellar (what AI must never do: diagnose from photos,
#   supply numbers, make judgements), the desk (written reliability decision per the RICS standard, firm
#   checks and his own signature, APC/CPD study). Seven card scenes.
#   Different from construction_managers.py (seven readers a site manager writes for), architects.py (design
#   stages), real_estate_agents.py (listing to keys), property_managers.py (a week of a lettings manager),
#   engineers.py (one engineering change): this one is a spatial route through one house, roof to cellar.
#   Not used before on the channel (log.md structures checked 2026-12-11).
#   Name check (2026-12-11): web searches for "Brindlecote" and "Brindlecote Surveyors" found no firm,
#   brand or place of that name (only the real villages Brindle and Brindley, and an unrelated listed
#   "Old Bramblecote"). "Pellbrook" was considered (search noise only) and "Corbelstone" dropped (a real
#   US cast stone company, Corbelstone, Inc.). Wei, Imogen, Tunde, Brindlecote: not used in
#   pipeline/episodes (grep, 2026-12-11).
#   Scope (queue note): AI never replaces measurements, professional judgement or sign-off; no legal or
#   valuation advice. No prices, statistics or percentages. Client and occupier data and photos of homes
#   only in firm-approved tools. Reports follow the firm's and the professional body's standards; the
#   surveyor inspects and signs. UK/RICS references with "outside RICS, check your own country's rules".
#
# Claims and where they were verified (checked 2026-12-11):
# - RICS professional standard "Responsible use of AI" (title on page; full title "Responsible use of
#   artificial intelligence in surveying practice", September 2025), "now in effect for all members and
#   regulated firms from 9 March 2026"; assists, does not replace, professional practice:
#   https://www.rics.org/news-insights/rics-first-ever-standard-on-responsible-ai-use-now-in-effect
#   https://www.rics.org/profession-standards/rics-standards-and-guidance/conduct-competence/responsible-use-of-ai
#   (designed to be "globally applicable"; "regulated firms are still accountable for every output").
# - Standard applies "only ... to the use of AI that will have a material impact on the delivery of
#   surveying services"; professionals must "make a written decision about the reliability of an AI system
#   output"; "documentation governing the client relationship must include the information required by
#   the standard in advance" of using AI systems; firms need policies and a risk register:
#   https://www.rics.org/profession-standards/rics-standards-and-guidance/conduct-competence/responsible-use-of-ai/key-elements-of-the-professional-standard
#   Client information note: disclosed "in advance of using AI systems" in "the documents that govern the
#   client relationship", incl. "when AI will be involved in the delivery of a surveying service" (plus
#   where, PI cover, contesting, redress, opt-out; script only says "say so in advance"):
#   https://www.rics.org/profession-standards/rics-standards-and-guidance/conduct-competence/responsible-use-of-ai/client-information-note
#   Fact-check 2026-12-11: all three RICS pages above re-opened; effective "9th March 2026" also on the
#   main standard page. Correction: gate beat said "the client agreement" -> now "the client documents"
#   (RICS wording is documents governing the client relationship, not a named agreement).
#   Word Dictate, Copilot in Word ("/" source, "if available"; "Review and verify details"), ChatGPT
#   study mode (openai.com page), Gemini Notebook flashcards/quizzes help page and the rename blog post
#   (headline "NotebookLM is now Gemini Notebook", "Today, we're renaming NotebookLM to Gemini Notebook",
#   Jul 16, 2026) all re-opened 2026-12-11 at the URLs below; no other changes needed.
# - Word Dictate: Home > Dictate, start speaking to see text appear; say "new line" for a line break;
#   Microsoft 365 subscribers only:
#   https://support.microsoft.com/en-gb/office/dictate-your-documents-in-word-3876e05f-3fcc-418f-b8ab-db7ce0d11d3c
# - Copilot in Word: describe what you want and Generate; to use a specific source "type / and choose the
#   file, if available"; "Review and verify details, especially facts, numbers ..."; needs an eligible
#   Microsoft 365 subscription and/or Copilot licence (script: "which our firm provides"):
#   https://support.microsoft.com/en-gb/copilot-word
# - ChatGPT study mode: Socratic questioning and hints; "Knowledge checks" with "Quizzes and open-ended
#   questions"; logged-in users on Free, Plus, Pro, Team: https://openai.com/index/chatgpt-study-mode/
#   (help article https://help.openai.com/en/articles/11780217-chatgpt-study-mode was blocked this run;
#   script only says it quizzes him.)
# - Gemini Notebook: upload sources, Studio panel > Flashcards or Quizzes:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
#   "NotebookLM is now Gemini Notebook" (Google blog, Jul 16, 2026; page opened 2026-12-11):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# Not used: client consent wording for uploading private data (only seen in a summary, not confirmed
#   verbatim); Copilot in Excel; meeting note takers; any surveying-specific AI products.

CHANNEL = "AI for Every Job"
PRESENTER = "surveyor"
VOICE = "am_michael"
EPISODE = "AI for Surveyors in 2026"

SCENES = [
    dict(kind="title", title="AI for Surveyors", year="2026",
         sub="One survey, from the roof down.",
         beats=[
             dict(tts="A survey means ladders, torches, damp meters and careful looking. Then come hours of writing at a desk. That writing is where A I can genuinely help.",
                  say="A survey means ladders, torches, damp meters and careful looking. Then come hours of writing at a desk. That writing is where AI can genuinely help."),
             dict(say="I'm Wei, a building surveyor at Brindlecote Surveyors. The firm, the house and our client are all made up. Let's follow one survey of an old terraced house, from the roof down."),
             dict(tts="One line first. A I never measures, inspects, values or signs. It gives no legal or valuation advice. I do the survey, and my name goes on the report.",
                  say="One line first. AI never measures, inspects, values or signs. It gives no legal or valuation advice. I do the survey, and my name goes on the report."),
         ]),
    dict(kind="cards", num="01", title="The gate: the enquiry",
         beats=[
             dict(say="Before I reach the front gate, there's an email. Imogen is buying the house and wants to know which survey she needs. A clear, quick answer matters."),
             dict(card=("Reply from our templates", "Our wording in, a friendly draft reply out"),
                  say="I paste our firm's standard service descriptions, not Imogen's details, and ask: draft a friendly reply explaining these two survey levels in plain words. Then I edit it myself."),
             dict(card=("Terms cover email", "A short note that walks the client through our terms"),
                  say="The terms of engagement are our firm's approved document, and nobody rewrites them. I only ask for a short cover email: what's attached, what to read, and how to sign."),
             dict(card=("Say when AI is used", "RICS: if AI materially affects the work, say so in advance"),
                  tts="Since March 2026, an R I C S professional standard says that if A I will materially affect the service, the client documents must say so in advance. Outside R I C S, check your own country's rules.",
                  say="Since March 2026, an RICS professional standard says that if AI will materially affect the service, the client documents must say so in advance. Outside RICS, check your own country's rules."),
         ]),
    dict(kind="cards", num="02", title="The roof: say it aloud",
         beats=[
             dict(tts="First stop: the roof, seen from the street through binoculars. My hands are full, so I talk instead of writing. And A I is not up there with me.",
                  say="First stop: the roof, seen from the street through binoculars. My hands are full, so I talk instead of writing. And AI is not up there with me."),
             dict(card=("Dictate in Word", "Home, then Dictate: speak and the words appear"),
                  say="Back at the car, I open Word and choose Home, then Dictate. I speak and the text appears. Saying new line starts a fresh line. It's plain speech to text."),
             dict(card=("Facts, not guesses", "What I saw, where, and what I could not see"),
                  say="I keep it factual: front slope, slipped slates near the valley, lead flashing at the chimney lifted. And what I couldn't see, because the limits of an inspection matter too."),
             dict(card=("Measure it yourself", "No sizes, readings or missing numbers from AI"),
                  tts="Anything with a number, I measure or read myself, with a tape, a laser or a meter. A I never supplies a size, a reading or a missing measurement. Gaps stay gaps.",
                  say="Anything with a number, I measure or read myself, with a tape, a laser or a meter. AI never supplies a size, a reading or a missing measurement. Gaps stay gaps."),
         ]),
    dict(kind="cards", num="03", title="The loft: the first draft",
         beats=[
             dict(say="Up the loft hatch, torch in hand. Later, at my desk, the notes from the roof and the loft become the first draft of the report."),
             dict(card=("Copilot in Word", "Type a slash to point Copilot at your notes file"),
                  say="In our firm's report template, I open Copilot in Word, which our firm provides. I type a slash to choose my notes file, then ask it to draft the roof section."),
             dict(card=("Our template, my words", "Sort the notes into our headings, add nothing"),
                  say="The prompt matters: sort these notes under our template's headings and keep my wording. Add nothing I didn't say, and flag anything missing instead of filling it in."),
             dict(card=("Check every line", "Read it against your notes and photos"),
                  say="Then I read every line against my notes and photos. Microsoft itself says to review and verify details. If a sentence says something I didn't see, it goes."),
         ]),
    dict(kind="cards", num="04", title="The bedrooms: photo log",
         beats=[
             dict(tts="Down to the bedrooms. I take a lot of photos on a survey, and every one needs a caption. That's slow, fiddly work, and a fair job for A I.",
                  say="Down to the bedrooms. I take a lot of photos on a survey, and every one needs a caption. That's slow, fiddly work, and a fair job for AI."),
             dict(card=("Tidy my captions", "My shorthand in, clear consistent captions out"),
                  say="I type my shorthand, like rear bed, crack above window, and ask: turn these into clear captions in one consistent style. What the crack means stays my call."),
             dict(card=("A photo log table", "Photo number, room and caption, laid out for you"),
                  say="Then: lay these out as a table with photo number, room and caption, ready for the appendix. Formatting a spreadsheet is a fair job. Judging the crack is not."),
             dict(card=("Someone's home", "Keep people, post and personal items out"),
                  say="These are people's homes. I keep family photos, post and personal things out of the frame, and survey photos only go into tools our firm has approved."),
         ]),
    dict(kind="cards", num="05", title="The kitchen: plain words",
         beats=[
             dict(tts="In the kitchen, Imogen phones with questions. Surveyors speak a language of our own, and clients deserve explanations they can actually follow. Here A I helps, carefully.",
                  say="In the kitchen, Imogen phones with questions. Surveyors speak a language of our own, and clients deserve explanations they can actually follow. Here AI helps, carefully."),
             dict(card=("Explain the jargon", "Plain-English definitions, checked before they go"),
                  say="I ask: explain flashing, wall ties and a lintel in two sentences each, for a first time buyer. Then I check every definition, because a wrong one misleads."),
             dict(card=("Notes from the call", "Rough call notes into a short, clear summary"),
                  say="After the call, I paste my own rough notes and ask: turn this into a short summary of what Imogen asked and what I promised to do next."),
             dict(card=("Not advice", "Legal to her solicitor, value to a qualified valuer"),
                  tts="Some questions aren't for A I at all. Boundaries and rights of way go to her conveyancer or solicitor. What the house is worth goes to a qualified valuer, never a chatbot.",
                  say="Some questions aren't for AI at all. Boundaries and rights of way go to her conveyancer or solicitor. What the house is worth goes to a qualified valuer, never a chatbot."),
         ]),
    dict(kind="cards", num="06", title="The cellar: hands only",
         beats=[
             dict(tts="Last stop, the cellar. Down here it's damp meters, probes, a good torch and years of experience. This is where I'm firmest about what A I must never do.",
                  say="Last stop, the cellar. Down here it's damp meters, probes, a good torch and years of experience. This is where I'm firmest about what AI must never do."),
             dict(card=("No diagnosis by photo", "AI can't judge damp, rot or movement for you"),
                  say="No diagnosis from a photo. A picture can't tell rising damp from condensation, or old movement from new. That takes readings, context and someone standing in the room."),
             dict(card=("No unchecked numbers", "Readings, costs and values come from people"),
                  say="No numbers I haven't checked. Not readings, not repair costs, not values. If a figure goes into my report, it came from a measurement or a qualified person."),
             dict(card=("Judgement stays human", "What it means and what to do next is mine"),
                  say="And no judgement. What a defect means, how urgent it is, and whether Imogen needs a specialist: that's my professional judgement, and it stays mine."),
         ]),
    dict(kind="cards", num="07", title="The desk: sign and study",
         beats=[
             dict(say="Back at the office, late afternoon. The draft is done and the photos are captioned. Now comes the part that matters most: checking the report and signing it."),
             dict(card=("Is it reliable?", "RICS asks for a written decision on AI output"),
                  tts="The R I C S standard asks for a written decision about whether an A I output that materially affects the work is reliable. So I note what A I touched, and how I checked it.",
                  say="The RICS standard asks for a written decision about whether an AI output that materially affects the work is reliable. So I note what AI touched, and how I checked it."),
             dict(card=("I sign it", "Firm checks, professional standards, my signature"),
                  say="Then the report goes through our firm's checks and follows our professional body's standards. I read it once more, start to finish, and I sign it. Not the software."),
             dict(card=("Study for the APC", "ChatGPT study mode, Gemini Notebook flashcards"),
                  tts="Our trainee Tunde is preparing for his A P C. Study mode in Chat G P T quizzes him, and Gemini Notebook, formerly Notebook L M, turns his notes into flashcards. I use both for C P D.",
                  say="Our trainee Tunde is preparing for his APC. Study mode in ChatGPT quizzes him, and Gemini Notebook, formerly NotebookLM, turns his notes into flashcards. I use both for CPD."),
             dict(tip="AI can be confidently wrong. Check study answers against official RICS material.",
                  tts="One warning: A I can be confidently wrong. Every answer we learn from gets checked against official R I C S material and our firm's own guidance, before we rely on it.",
                  say="One warning: AI can be confidently wrong. Every answer we learn from gets checked against official RICS material and our firm's own guidance, before we rely on it."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for every surveyor using A I, whatever kind of surveying you do, wherever you practise, and whatever tools your firm approves for the job.",
                  say="Finally, three rules for every surveyor using AI, whatever kind of surveying you do, wherever you practise, and whatever tools your firm approves for the job."),
             dict(card=("1   You inspect, you sign", "Measurements, judgement and sign-off stay yours"),
                  tts="Rule one: you inspect and you sign. Every measurement, reading and judgement comes from you on site. A I can tidy the words. It never replaces the survey.",
                  say="Rule one: you inspect and you sign. Every measurement, reading and judgement comes from you on site. AI can tidy the words. It never replaces the survey."),
             dict(card=("2   Protect the data", "Client and occupier details only in approved tools"),
                  say="Rule two: protect the data. Client details, occupiers' details and photos of people's homes go only into tools your firm approves, as its policy allows."),
             dict(card=("3   Standards win", "Your firm's and professional body's standards first"),
                  tts="Rule three: standards win. Your report follows your firm's template and your professional body's standards. If A I suggests something that doesn't fit, the standards win.",
                  say="Rule three: standards win. Your report follows your firm's template and your professional body's standards. If AI suggests something that doesn't fit, the standards win."),
         ]),
    dict(kind="title", title="Start on your next survey", year="",
         sub="Pick one idea from this video and try it this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one thing, maybe dictating your notes or tidying your photo captions, and try it on your next survey."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
