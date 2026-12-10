"""Episode: AI for Welders and Fabricators in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one small job told as the passes of a multi-pass weld. Made-up fabricator-welder Ffion (mid
#   thirties) runs a made-up three-person shop, Larchmoor Fabrication. The job: a steel garden gate and two
#   matching railing panels for a made-up customer, Sunita. Each chapter is named after a step of the weld:
#   Prep (clean the joint = clean up the enquiry), Tack (hold it in place = site-visit notes), Root (the
#   quote layout and options), Fill (the cutting list), then a deliberate "The line AI won't cross" chapter
#   (WPS, codes, HSE on fume and hot work; no AI use in it), Cap (job sheet, delay message, a care note
#   from the coating maker's datasheet) and Inspect (studying for her next qualification with flashcards
#   from her own notes). Seven card scenes.
#   Name check: a web search for "Larchmoor Fabrication" (2026-12-10) returned no business of that name
#   (only unrelated fabricators such as Lochrin Fabrication, Malin Fabrication and Larchwood Machine Tools).
#   All people are made up: Ffion, Sunita, Owen (the shop's apprentice).
#   Different from electricians.py (seven headaches; Jobber, Tradify, Housecall Pro, ServiceTitan),
#   plumbers.py (clock-time timeline of one breakdown; ServiceM8, Commusoft, Fergus), carpenters.py
#   (stages of the bench; SketchUp AI Render, Claude Projects), auto_mechanics.py (AutoLeap, Shopmonkey,
#   Gemini Live), construction_managers.py (seven readers; Procore, Fieldwire, Autodesk) and landscapers.py
#   (months of a year). Here: weld passes, with ChatGPT photo upload for datasheets and Gemini Notebook
#   flashcards and quizzes for study. No job-management app named.
#   Scope (queue note): quotes, cutting lists, job sheets, customer messages and study for qualifications.
#   AI never writes or chooses a weld procedure (WPS), parameters, filler, preheat or any structural
#   decision; codes and standards are read from the standard itself and signed off by qualified people
#   (welding coordinator, inspector, engineer). Fume, hot work, gas cylinders, confined spaces and PPE go to
#   official guidance (HSE in Great Britain) and the manufacturer's instructions. AI never sizes anything
#   from a photo; every cutting list is checked by hand. No prices, statistics or percentages. No legal or
#   financial advice (payment terms and VAT go to an accountant). Customer details only in trusted tools.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-10):
# - ChatGPT: open the tools menu and choose "Add photos or files"; supported types include JPEG, PNG, PDF,
#   DOCX, XLSX: https://openai.com/academy/working-with-files/
#   File uploads FAQ (images up to 20MB each; for PDFs with text and images only the text is analysed;
#   image-only PDFs not supported; free users have a daily upload cap):
#   https://help.openai.com/en/articles/8555545-file-uploads-faq
#   (Script only says you can add a photo or PDF of the coating maker's datasheet, ask for a plain care note,
#   then check it against the original sheet.)
# - Gemini Notebook (formerly NotebookLM; renamed 16 July 2026, "We're renaming NotebookLM to Gemini
#   Notebook"): https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
#   Flashcards and Quizzes: upload sources to a notebook, in the Studio panel select Flashcards or Quizzes,
#   optional difficulty (easy, medium, hard) and a prompt to guide focus; built "from your sources":
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
# - HSE Safety Alert STSU1-2019 (Feb 2019), "Change in Enforcement Expectations for Mild Steel Welding
#   Fume": "exposure to mild steel welding fume can cause lung cancer and possibly kidney cancer in humans";
#   "suitable engineering controls for all welding activities indoors" e.g. local exhaust ventilation;
#   "general ventilation does not achieve the necessary control"; RPE for residual fume and for welding
#   outdoors: https://www.hse.gov.uk/safetybulletins/mild-steel-welding-fume.htm
#   (Script says: HSE says mild steel welding fume can cause lung cancer; indoors it expects engineering
#   controls such as extraction, and general ventilation is not enough.)
# - HSE "Safety risks from welding": fire ("Clear away wood, fabric, cardboard and other flammable
#   material"), gas cylinders (acetylene), confined spaces (lack of oxygen), electric shock, drums and tanks:
#   https://www.hse.gov.uk/Welding/other-welding-risks.htm
# - HSE safety bulletin on hot work on drums and containers that held flammable or combustible liquids:
#   "There is a risk of explosion causing serious injury or death":
#   https://www.hse.gov.uk/safetybulletins/hotwork.htm
#
# Not used (could not verify or not suitable):
# - Claude Projects (vendor help page could not be opened in this run).
# - ChatGPT Image Inputs FAQ (help.openai.com/en/articles/8400551) could not be opened in this run, so no
#   claim about image accuracy is attributed to OpenAI; the "never sizes from a photo" line is house policy.
# - Job-management apps (Tradify, Fergus, Jobber): already covered in electricians and plumbers episodes.
# - Named welding standards (BS EN ISO, AWS D1.1) and qualification bodies: not named, to avoid implying
#   which standard or scheme applies to a given job.
#
# Fact-check (independent, 2026-12-10): re-opened every source above and checked 14 claims.
# - ChatGPT "Add photos or files" with JPEG/PNG/PDF (openai.com/academy/working-with-files) and the File
#   uploads FAQ (images up to 20MB; text-based PDFs only, image-only PDFs not supported): confirmed.
# - NotebookLM renamed Gemini Notebook, 16 July 2026 (blog.google): confirmed. Flashcards and Quizzes
#   from the Studio panel, easy/medium/hard difficulty (support.google.com/gemininotebook/answer/16958963):
#   confirmed.
# - HSE STSU1-2019: mild steel welding fume can cause lung cancer; engineering controls (typically LEV)
#   for all indoor welding; general ventilation does not achieve control: confirmed.
# - HSE welding risks page (fire, acetylene cylinders, confined spaces, drums) and hot-work bulletin
#   (risk of explosion on drums/containers that held flammable substances): confirmed.
# - No prices, statistics, percentages, weld parameters, or medical, legal or financial advice; AI is never
#   presented as deciding code compliance or safety. Card limits, beat lengths (25 to 45 words) and total
#   (1094 words) are within limits. No edits needed.

CHANNEL = "AI for Every Job"
PRESENTER = "welder"
VOICE = "af_heart"
EPISODE = "AI for Welders and Fabricators in 2026"

SCENES = [
    dict(kind="title", title="AI for Welders", year="2026",
         sub="Prep. Tack. Root. Fill. Cap. Inspect.",
         beats=[
             dict(say="If you weld and fabricate for a living, the skill is in your hands. But the quotes, lists and messages around each job still follow you home. AI can help there."),
             dict(say="I'm Ffion. I run Larchmoor Fabrication, a small shop with me, my business partner and Owen, our apprentice. Today we follow one job: a steel garden gate and two railing panels for Sunita."),
             dict(say="Each chapter is named after a step in a weld, from prep to inspection. And we'll be clear about what stays with qualified people and the standards. Let's strike an arc."),
         ]),
    dict(kind="cards", num="01", title="Prep: the enquiry",
         beats=[
             dict(say="Prep. You never weld onto rust and paint, you clean the joint first. Enquiries are the same. Sunita's message is three lines, a blurry photo and a link to a gate she likes."),
             dict(card=("Clean up the message", "Turn a messy enquiry into a clear list of questions"),
                  say="Paste her message into an assistant and ask: what do I still need to know before I can price a gate like this? Give me friendly questions, one line each."),
             dict(card=("Ask about the finish", "Galvanised, painted, powder coat: let her choose"),
                  say="The list might include: opening width, which way it swings, a lock or latch, and the finish she wants. You pick the questions that matter and delete the rest."),
             dict(card=("Book the visit", "Offer two dates; keep her address out of the chat"),
                  say="Then ask for a short reply offering two visit dates. Leave her address and phone number out of the chat. Make it sound like you, and send it yourself."),
         ]),
    dict(kind="cards", num="02", title="Tack: the site visit",
         beats=[
             dict(say="Tack. Small welds that hold everything in place before you commit. The site visit does that for the job. You measure the opening, the posts and the slope of the path."),
             dict(card=("Notes into a sheet", "Type your scribbles in, get one tidy table back"),
                  say="Back in the van, type your rough notes in and ask: turn these into a site sheet, with the gap at the top and bottom, post sizes, ground level and anything awkward."),
             dict(card=("Flag the gaps", "Let it point out what's missing, never fill it in"),
                  say="Then ask: which measurements are missing or don't add up? If it spots a height with no width, go back and measure. Never let it guess a number for you."),
             dict(card=("Photos show, not size", "Ask what a photo shows, never how big anything is"),
                  say="A photo of the old gate can help you remember the hinge side. But a photo is not a tape measure. Every size on that sheet comes from your own tape."),
         ]),
    dict(kind="cards", num="03", title="Root: the quote",
         beats=[
             dict(say="Root. The first pass that everything else sits on. Get it wrong and the rest is wasted. For the business, that's the quote. Sunita needs to know exactly what she is getting."),
             dict(card=("You set the price", "Steel, hours and coating are your sums, not AI's"),
                  say="You work out the steel, the hours, the coating and the fitting. AI never sets a price. It doesn't know your suppliers, your machines or how long your welds take."),
             dict(card=("AI lays it out", "Included, not included, lead time, what she must do"),
                  tts="Then ask: lay this out as a clear quote with what's included, what isn't and the lead time. Payment terms, V A T and contract wording go to your accountant or adviser.",
                  say="Then ask: lay this out as a clear quote with what's included, what isn't and the lead time. Payment terms, VAT and contract wording go to your accountant or adviser."),
             dict(card=("Options side by side", "Painted or galvanised: she chooses, you price each one"),
                  say="Ask it to set out two options side by side, painted or galvanised and powder coated, so Sunita can choose. You fill in every price yourself."),
         ]),
    dict(kind="cards", num="04", title="Fill: the cutting list",
         beats=[
             dict(say="Fill. The passes that build up the joint. In the shop, that's the cutting list: every bar, every length, every quantity, taken from your own drawing."),
             dict(card=("Drawing to cutting list", "Give your sizes; get a table of bars and quantities"),
                  say="Type in the finished sizes from your drawing and ask: make a cutting list for one gate and two panels, with section, length, quantity and a note for each part."),
             dict(card=("Group by stock length", "Ask how to nest the cuts to save offcuts"),
                  say="Then ask: group these by section and suggest how to cut them from my stock lengths with the least waste. It's a starting point for planning the saw, not the final word."),
             dict(card=("Check every line", "AI can add up wrong and still sound sure"),
                  say="Now check every line by hand against your drawing. AI can drop a bar, double a length or forget the saw cut, and still sound completely sure."),
         ]),
    dict(kind="cards", num="05", title="The line AI won't cross",
         beats=[
             dict(say="Here is the line AI does not cross. How the joint is welded, and how you stay safe doing it, is not a writing task. Those answers come from qualified people and official sources."),
             dict(card=("The W P S stays human", "Procedures and codes come from qualified people"),
                  tts="Your welding procedure specification, the W P S, comes from your welding coordinator or engineer. Codes are read from the standard itself. Never ask AI for settings, filler or preheat.",
                  say="Your welding procedure specification, the WPS, comes from your welding coordinator or engineer. Codes are read from the standard itself. Never ask AI for settings, filler or preheat."),
             dict(card=("Fume is a cancer risk", "In Great Britain, HSE expects real control indoors"),
                  tts="In Great Britain, the Health and Safety Executive says mild steel welding fume can cause lung cancer. Indoors, it expects controls such as extraction. General ventilation is not enough.",
                  say="In Great Britain, the Health and Safety Executive says mild steel welding fume can cause lung cancer. Indoors, it expects controls such as extraction. General ventilation is not enough."),
             dict(card=("Hot work and cylinders", "Fire, gas and drums: official guidance and the maker"),
                  tts="H S E also covers fire, gas cylinders and confined spaces. Hot work on a drum that held anything flammable can explode. Read their guidance and your kit's manual, not a summary.",
                  say="HSE also covers fire, gas cylinders and confined spaces. Hot work on a drum that held anything flammable can explode. Read their guidance and your kit's manual, not a summary."),
         ]),
    dict(kind="cards", num="06", title="Cap: sheet and handover",
         beats=[
             dict(say="Cap. The last pass, the one the customer actually sees. The gate is made, coated and ready. Now it's about clear paperwork and honest messages."),
             dict(card=("The job sheet", "Parts, checks and fitting steps on one page"),
                  say="Ask: turn my notes into a one-page job sheet for Owen, with parts to load, fixings, tools and the fitting steps in order. Then read it through yourself."),
             dict(card=("The delay message", "Early, honest and short, with a new date"),
                  say="The coating comes back a day late. Ask for help with the wording: honest, early and short, with a new fitting date. You check the facts, and you press send."),
             dict(card=("Photo the datasheet", "ChatGPT turns the coating sheet into a care note"),
                  tts="At handover, add a photo or P D F of the coating maker's datasheet in Chat G P T and ask for a simple care note for Sunita. Then check it against the original sheet.",
                  say="At handover, add a photo or PDF of the coating maker's datasheet in ChatGPT and ask for a simple care note for Sunita. Then check it against the original sheet."),
         ]),
    dict(kind="cards", num="07", title="Inspect: study time",
         beats=[
             dict(say="Inspect. Every weld gets checked, and so does the welder. I'm studying for my next qualification, and Owen is at college. AI can make study time go further."),
             dict(card=("Gemini Notebook", "Flashcards and quizzes from your own course notes"),
                  tts="In Gemini Notebook, which used to be Notebook L M, you upload your own course notes, then pick Flashcards or Quizzes in the Studio panel. You can even set the difficulty.",
                  say="In Gemini Notebook, which used to be NotebookLM, you upload your own course notes, then pick Flashcards or Quizzes in the Studio panel. You can even set the difficulty."),
             dict(card=("Quiz the apprentice", "One question at a time, then a real test piece"),
                  say="For Owen, ask: quiz me on weld defects from these notes, one question at a time. Then show him the real thing on a test piece at the bench."),
             dict(card=("The exam body decides", "Official materials and your tutor are the source"),
                  say="But the exam body's own materials and your tutor are the source. If a flashcard disagrees with your course book, the book wins. AI helps you revise."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before we finish, three rules from Larchmoor Fabrication. They're written in big letters on the whiteboard next to the saw, where Owen can't possibly miss them."),
             dict(card=("1   Check it like a weld", "Every AI list, sum and message gets inspected by you"),
                  say="Rule one: check it like a weld. Every cutting list, sum and message from AI gets inspected by you before steel is cut or a customer reads it."),
             dict(card=("2   Go to the source", "WPS, codes and safety: standards and qualified people"),
                  tts="Rule two: go to the source. The W P S, settings, codes, fume and hot work all come from the standards, official guidance, the maker and qualified people. Never a chatbot.",
                  say="Rule two: go to the source. The WPS, settings, codes, fume and hot work all come from the standards, official guidance, the maker and qualified people. Never a chatbot."),
             dict(card=("3   Guard the customer", "Addresses and details only in trusted tools"),
                  say="Rule three: guard the customer. Addresses, phone numbers and photos of people's homes go only into tools you trust and have approved for the business."),
         ]),
    dict(kind="title", title="Start with one pass", year="",
         sub="Pick one step from this video and try it on your next job.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one pass, maybe the reply to your next enquiry or a tidy cutting list, and try it on your next job."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
