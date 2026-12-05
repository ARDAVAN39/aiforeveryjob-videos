"""Episode: AI for Carpenters and Joiners in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one bespoke job told in the stages of the bench. Made-up joiner Tomas (around forty-five) runs a
#   made-up two-person workshop, Thornmere Joinery (Tomas and Lena, who is early in her training). The job:
#   a pair of fitted oak bookcases either side of the chimney breast for a made-up customer, Nadia. Each
#   chapter is named after a stage of the craft: Rough sawn (the enquiry), Marking out (the survey), Dry fit
#   (design and quote), Cut list (measure twice), Machines and dust (safety, deliberately short on AI),
#   Fitting and handover (week plan, delay message, care card), Sharpening (learning; the next job, a
#   staircase, goes to building control and a structural engineer).
#   Name check: a web search for "Thornmere Joinery" (2026-12-05) found no company of that name (only
#   unrelated joiners in Thornaby and Thornbury directory pages). "Kestrelbrook Joinery" was rejected because
#   real firms named Kingsbrook Joinery and Kestrel Carpentry and Joinery exist. All people are made up:
#   Tomas, Lena, Nadia.
#   Different from electricians.py (seven headaches; Jobber, Tradify, Housecall Pro, ServiceTitan),
#   plumbers.py (clock-time timeline of one breakdown; ServiceM8, Commusoft, Fergus), construction_managers.py
#   (seven readers; Procore, Fieldwire, Autodesk), landscapers.py (months of a year; Jobber, Google Lens,
#   Pl@ntNet) and cleaning_business.py (room by room; Swept, Connecteam). Here: stages of the bench, with
#   SketchUp AI Render, ChatGPT photo upload and Claude Projects for workshop standards.
#   Scope (queue note): quotes, cutting lists, customer messages, scheduling and learning. AI never sizes
#   anything from a photo and never fills a missing measurement; every cutting list is checked by hand.
#   Shelf spans, wall fixings, machine guarding, dust and PPE, stairs, structure and load-bearing walls go to
#   the maker's data and instructions, official guidance (HSE) and qualified people (building control, a
#   structural engineer). Payment terms, VAT and contracts go to an accountant or qualified adviser. No legal
#   or financial advice. Customer addresses, phone numbers and key safe codes only in trusted, approved
#   tools. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-05):
# - ChatGPT image inputs: upload an image ("Add photos & files") and ask about it; results may be less
#   accurate for unclear images; "may generate incorrect descriptions"; struggles with precise spatial tasks
#   (supports the script's "never ask it for sizes"):
#   https://help.openai.com/en/articles/8400551
# - Claude Projects: workspaces with their own knowledge base ("You can upload relevant documents, text,
#   code, or other files to a project's knowledge base") and project instructions; available to all users
#   including free accounts (with a cap):
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - SketchUp AI Render: combines the active model's viewport with a text prompt or preset style to generate
#   an image; save it or add it as a scene; Desktop (Extensions menu), iPad and Web; prompts work best in
#   English (models are English-based). Plan availability not stated on the page, so the script makes no
#   plan claim there. Trimble Credits page: each AI Render generation costs credits; Go, Pro and Studio
#   subscriptions include monthly credits, "No credits are included with a free subscription", so the
#   script says "if your SketchUp plan includes AI credits": https://help.sketchup.com/en/ai-credits
#   https://help.sketchup.com/en/sketchup-diffusion  (now titled AI Render)
#   https://help.sketchup.com/pl/using-ai-render
# - HSE (Great Britain), L114 "Safe use of woodworking machinery": Approved Code of Practice and guidance
#   under PUWER; covers provision of information and training and aspects of guarding; excludes hand-held
#   tools: https://www.hse.gov.uk/PUBNS/books/l114.htm
# - HSE wood dust: "Wood dust can cause serious health problems" incl. asthma; "Hardwood dust can cause
#   cancer, particularly of the nose"; extraction (LEV) at machines; do not sweep or use compressed air,
#   use a suitable industrial vacuum; a suitable face mask for very dusty tasks such as sanding:
#   https://www.hse.gov.uk/Woodworking/wooddust.htm
#
# Not used (could not verify or not suitable):
# - ChatGPT voice/camera sharing (help page could not be opened in time).
# - Gmail "Help me write" (verified, but on personal Google accounts it is US only; the workshop is in the UK).
# - Microsoft Copilot image upload (no clear vendor page for the consumer app; not needed).
# - Gemini file upload verified (https://support.google.com/gemini/answer/14903178) but not used, to keep
#   the episode to a few tools; Gemini is not named in the script.

CHANNEL = "AI for Every Job"
PRESENTER = "carpenter"
VOICE = "am_adam"
EPISODE = "AI for Carpenters and Joiners in 2026"

SCENES = [
    dict(kind="title", title="AI for Carpenters", year="2026",
         sub="Enquiry. Survey. Quote. Cutting list. Fitting. Learning.",
         beats=[
             dict(say="If you build with wood for a living, your hands are the skill. But the emails, quotes, lists and messages around every job still eat your evenings. AI can help there."),
             dict(say="I'm Tomas. I run Thornmere Joinery, a small workshop, just me and Lena on the bench. Today we follow one job: fitted oak bookcases either side of Nadia's chimney breast."),
             dict(say="Each chapter is a stage at the bench. And we will be clear about what stays with you, the manufacturer, and qualified people. Let's pick up the first board."),
         ]),
    dict(kind="cards", num="01", title="Rough sawn: the enquiry",
         beats=[
             dict(say="Rough sawn: the enquiry. Nadia emails on a Sunday night. Two photos, a sketch on squared paper, and one line: can you build something like this?"),
             dict(card=("Questions, not a quote", "Ask what you still need to know before you can price it"),
                  say="Paste her message into an assistant and ask: what do I need to know before I can quote this? List my questions in plain, friendly English."),
             dict(card=("ChatGPT reads the photos", "Upload a photo and ask what it shows, never how big it is"),
                  tts="In Chat G P T you can upload a photo and ask: what is around this alcove? Skirting, sockets, a radiator? Never ask it for sizes. A photo is not a tape measure.",
                  say="In ChatGPT you can upload a photo and ask: what is around this alcove? Skirting, sockets, a radiator? Never ask it for sizes. A photo is not a tape measure."),
             dict(card=("Book the survey", "Two dates offered; her address stays out of the chat"),
                  say="Then ask for a short reply offering two survey dates. Leave her address and phone number out of the chat. Make the reply sound like you, and send it yourself."),
         ]),
    dict(kind="cards", num="02", title="Marking out: the survey",
         beats=[
             dict(say="Marking out: the survey. You measure each alcove at the top, middle and bottom, because old walls are never square. AI was not there. Every number comes from your tape."),
             dict(card=("Notes into a survey sheet", "Type your rough notes in, get a tidy table back"),
                  say="Back in the van, type in your scribbled notes and ask: turn these into a survey sheet, one table per alcove, with widths, heights, depths and anything odd."),
             dict(card=("Ask what is missing", "Let it flag the gaps, never fill them in"),
                  say="Then ask: which measurements are missing or look inconsistent? It might spot a depth with no height. Go back and measure. Never let it guess a number."),
             dict(card=("Behind the plaster", "Cables, pipes and wall type are yours to check properly"),
                  say="What is behind the wall? Cables, pipes, or a wall that will not take heavy fixings? AI cannot see that. Use a proper detector, the fixing maker's instructions, and qualified help."),
         ]),
    dict(kind="cards", num="03", title="Dry fit: design and quote",
         beats=[
             dict(say="Dry fit: design and quote. Before you glue anything, you test it. Same with the design. Nadia needs to picture it, and you need a price you trust."),
             dict(card=("SketchUp AI Render", "Turns your model view and a prompt into a mood image"),
                  tts="If your Sketch Up plan includes A I credits, A I Render takes your model view plus a prompt, like oiled oak in warm evening light, and makes an image. Nadia sees the feel of it.",
                  say="If your SketchUp plan includes AI credits, AI Render takes your model view plus a prompt, like oiled oak in warm evening light, and makes an image. Nadia sees the feel of it."),
             dict(card=("A picture, not a drawing", "Sizes and details come from your own drawing"),
                  say="But a render is a mood, not a drawing. It can invent handles or change proportions. Your dimensioned drawing is what she signs off, and what you build from."),
             dict(card=("Your price, clear words", "AI sets out the quote; you do the sums and the price"),
                  tts="You work out the timber, hours and price. AI just lays it out: what is included, what is not, how long it takes. Payment terms and V A T go to your accountant.",
                  say="You work out the timber, hours and price. AI just lays it out: what is included, what is not, how long it takes. Payment terms and VAT go to your accountant."),
         ]),
    dict(kind="cards", num="04", title="Cut list: measure twice",
         beats=[
             dict(say="The cutting list. Nadia says yes. Now the drawing becomes parts, sizes and quantities. This is where AI saves time, and where a mistake costs real oak."),
             dict(card=("Drawing to parts list", "Sides, shelves, face frames, with sizes and grain"),
                  say="Give it your finished dimensions and say: make a cutting list for two carcasses, with length, width, thickness, quantity and grain direction for every part, as a table."),
             dict(card=("A Claude Project for it", "Save your workshop standards so every list starts right"),
                  say="In Claude, a Project can hold files and instructions. Add your workshop standards, like board thicknesses and your usual allowances, so each list starts from your rules."),
             dict(card=("Measure twice, by hand", "Check every line against the drawing and the room"),
                  say="Then check every line by hand against your drawing and survey. AI can add up wrongly, drop a shelf or forget the scribe allowance, and still sound sure."),
             dict(tip="Shelf spans and wall fixings: your judgement and the makers' data, never AI.",
                  say="How far a loaded shelf can span, and how the cases fix to the wall, are your call, using experience and the board and fixing makers' data. Not a chatbot's."),
         ]),
    dict(kind="cards", num="05", title="Machines and dust",
         beats=[
             dict(say="Machines and dust. Now the boards go through the saw, planer and sander. This chapter is short on AI on purpose, because workshop safety has proper sources."),
             dict(card=("The machine's manual", "Guarding and setup come from the manufacturer"),
                  say="Guarding, setup and blade changes come from the machine's own manual and your training. Not sure? Do not ask a chatbot and hope. Stop, and ask someone competent."),
             dict(card=("HSE on machines", "In Great Britain: L114, Safe use of woodworking machinery"),
                  tts="In Great Britain, the Health and Safety Executive publishes Safe use of woodworking machinery, known as L one one four. It covers training and guarding. Read the source itself.",
                  say="In Great Britain, the Health and Safety Executive publishes Safe use of woodworking machinery, known as L114. It covers training and guarding. Read the source itself."),
             dict(card=("HSE on wood dust", "Extraction, cleaning and masks from official guidance"),
                  tts="H S E warns that wood dust can cause asthma, and hardwood dust can cause cancer, particularly of the nose. Extraction, cleaning and masks come from their guidance, not AI.",
                  say="HSE warns that wood dust can cause asthma, and hardwood dust can cause cancer, particularly of the nose. Extraction, cleaning and masks come from their guidance, not AI."),
         ]),
    dict(kind="cards", num="06", title="Fitting and handover",
         beats=[
             dict(say="Fitting and handover. The cases are finished and oiled. Now it is about people: fitting day, Nadia's plans, and leaving her something useful for years."),
             dict(card=("Plan the fitting week", "List jobs and fixed dates; ask for a sensible order"),
                  say="List your week: Nadia's fitting, two other jobs, a timber delivery, the van service. Ask: put these in a sensible order and show me where it looks too tight."),
             dict(card=("The delay message", "Honest, early and short, with a new date"),
                  say="If something slips, ask for help with the wording: the oil needs another day to cure, so fitting moves to Thursday. Honest, early, short. You read it, you send it."),
             dict(card=("A care card for Nadia", "Written from the finish maker's own instructions"),
                  say="At handover, give the assistant the oil maker's care instructions and ask for a simple care card. The advice comes from the maker. AI only makes it easy to read."),
         ]),
    dict(kind="cards", num="07", title="Sharpening: learning",
         beats=[
             dict(say="Sharpening: learning. A chisel needs regular honing. So does a joiner. AI makes a patient tutor, for you and for Lena, who is early in her training."),
             dict(card=("Quiz the apprentice", "One question at a time, then a real offcut"),
                  say="Ask: quiz Lena on when to use a housing joint and when to use dowels, one question at a time. Then show her on a real offcut."),
             dict(card=("Ask, then check", "Technique answers can be wrong, so test on scrap"),
                  say="Trying a new finish? Ask for the steps, check them against the maker's sheet, and test on scrap first. AI answers can sound expert and still be wrong."),
             dict(card=("Stairs go to experts", "Ask building control or a structural engineer"),
                  say="Next, Nadia wants her staircase refurbished. Questions on stairs, structure or load-bearing walls go to building control or a structural engineer. Use AI to list your questions, never for answers."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before we finish, three rules from Thornmere Joinery. They fit on a note pinned above the bench, right next to the pencil and the tape measure."),
             dict(card=("1   Measure twice, by hand", "Every AI cutting list and number is checked by you"),
                  say="Rule one: measure twice, by hand. Every number, cutting list and quantity from AI gets checked against your drawing and the room before a single board is cut."),
             dict(card=("2   Safety from the source", "Manuals, official guidance and qualified people"),
                  say="Rule two: safety from the source. Machines, dust, structure and safety-critical fixings come from manuals, official guidance and qualified people. Contracts and tax go to your adviser."),
             dict(card=("3   Guard the customer", "Addresses, codes and details only in trusted tools"),
                  say="Rule three: guard the customer. Addresses, phone numbers, key safe codes and photos of people's homes go only into tools you trust and have approved."),
         ]),
    dict(kind="title", title="Start with one board", year="",
         sub="Pick one stage from this video and try it on your next job.",
         beats=[
             dict(say="You do not need all of this tomorrow. Pick one stage, maybe the reply to your next enquiry or a tidy survey sheet, and try it on your next job."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
