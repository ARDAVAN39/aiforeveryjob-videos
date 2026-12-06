"""Episode: AI for Interior Designers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: seven questions from one client. Made-up designer Anjali (early fifties) runs a made-up small
#   studio, Quillmoor Interiors. The project: made-up clients Ruth and Owen are redoing the ground floor of
#   their old terraced house, the living room and the kitchen-diner. Each chapter is a question they ask
#   Anjali, and AI helps with the workflow part of her answer: What do we actually want? (the brief), What
#   will it feel like? (mood boards), Can we see it first? (concept visuals and image rights), Will the sofa
#   fit? (measuring on site, supplier specs), Which white? (colour on real samples), Can that wall go?
#   (deliberately AI steps back: qualified professionals, fire safety labels, no legal advice), What
#   happens, and when? (proposal, admin and learning).
#   Name check: a web search for "Quillmoor" interiors (2026-12-06) found no business of that name (only
#   unrelated studios such as a "Quill Interior Design" in Malaysia). "Fernhill Studio" was avoided because
#   language_at_work.py already uses it for a made-up interior design firm. All people are made up: Anjali,
#   Ruth, Owen.
#   Different from designers.py (product/UX design: Figma, FigJam, Framer, Dovetail; research to handoff),
#   architects.py (brief to site visits; Forma, Veras, Midjourney, Revit) and cleaning_business.py (room by
#   room along a floor plan; Swept, Connecteam). Here: questions a client asks, with Canva Magic Media,
#   Houzz Pro, Photoshop Generative Fill, ChatGPT and Claude Projects.
#   Scope (queue note): mood boards, client briefs, concept visuals, proposals and admin, plus learning.
#   Image rights: own photos or licensed images; client photos of their home only with permission and in
#   approved tools; AI images labelled as concepts, not promises; check each tool's terms for commercial
#   use. AI never measures from photos: tape or laser on site. Colours checked on physical samples in the
#   room's real light. Product sizes, stock and lead times from suppliers. Fire safety of furnishings from
#   manufacturers' labels and certification. Walls, structure, building regulations, electrics and gas go
#   to qualified professionals (structural engineer, building control, registered electrician, registered
#   gas engineer). No legal advice. No prices, budgets in numbers, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-06):
# - Canva Magic Media: "Generate unique images, graphics, or videos by describing what you want to see";
#   images in photography / digital art / fine art styles; you own what you create subject to the Terms of
#   Use; copyright rules for AI-generated content vary by country; recognisable people, characters or
#   brands need the rights holder's permission. No plan conditions stated on the page, so none claimed:
#   https://canva.com/help/using-magic-media/
# - Houzz Pro AI ("How to Use AI in Houzz Pro"): Mood Boards "applies the edit directly to the image on
#   your board" from a text prompt, reference image, library item or colour; Financial Documents create
#   estimates, proposals, invoices from a typed or spoken description; Clipper "extracts product
#   information from any supplier website"; Messages drafts and refines replies to clients. Plans: only
#   Takeoffs is flagged as not on all plans, so the script says "if your studio uses Houzz Pro":
#   https://pro.houzz.co.uk/pro-help/r/how-to-use-ai-in-houzz-pro
# - Photoshop Generative Fill: "Select the area where you want to add, remove, or modify content", type a
#   description, "The generated content will appear in a new layer"; uses generative credits per
#   generation (not mentioned in the script):
#   https://helpx.adobe.com/ph_en/photoshop/desktop/create-open-import-images/create-images/edit-images-with-generative-fill.html
# - ChatGPT image inputs: upload images and ask about them; "may generate incorrect descriptions";
#   "struggles with tasks requiring precise spatial localization" (supports "never measures from a photo").
#   The script uses ChatGPT only for a text checklist: https://help.openai.com/en/articles/8400551
# - Claude Projects: "self-contained workspaces with their own chat histories and knowledge bases", upload
#   documents to the knowledge base, set project instructions; "Projects are available to all users,
#   including those with free Claude accounts":
#   https://support.claude.com/en/articles/9517075-what-are-projects
#
# - Fact-check 2026-12-06 (independent): re-verified Canva Magic Media (images from a description; copyright
#   rules vary by country), Houzz Pro AI (mood board edits by prompt/reference/colour; proposals and
#   messages from a description; Clipper pulls product details from supplier sites; only Takeoffs
#   plan-limited), Photoshop Generative Fill (select, prompt, new layer; credits per generation), ChatGPT
#   image-input limits, Claude Projects (files + instructions; all users incl. free, via the .md copy of
#   the support article). Planning Portal: building regulations "will normally apply" when removing an
#   internal wall. UK furniture fire regulations (FFFSR 1988, council fact sheet) cover upholstered
#   furniture, cushions and covers with display/permanent labels but exclude curtains and carpets, so
#   "curtains and fabrics" became "cushions and covers". Softened "Most people" to "Many people" and
#   "shift every shade" to "can shift shades" (unsourced generalisations).
#
# Not used (could not verify in this run, or not needed):
# - SketchUp AI Render (help.sketchup.com pages could not be fetched in this run; verified in carpenters.py
#   but left out here to keep the tool list to what was checked today).
# - ChatGPT image generation (help.openai.com image-generation article would not load).
# - Adobe Firefly, Pinterest, Gemini in Gmail/Docs, Copilot in Word/Outlook (not needed).

CHANNEL = "AI for Every Job"
PRESENTER = "interior_designer"
VOICE = "af_heart"
EPISODE = "AI for Interior Designers in 2026"

SCENES = [
    dict(kind="title", title="AI for Interior Designers", year="2026",
         sub="Briefs. Mood boards. Concepts. Measuring. Colour. Proposals.",
         beats=[
             dict(say="If you design interiors for a living, clients rarely ask for a mood board. They ask questions. Today we answer some, with AI helping on the work behind each one."),
             dict(say="I'm Anjali. I run Quillmoor Interiors, a small studio. Our clients, Ruth and Owen, are redoing the ground floor of their old terraced house: the living room and kitchen-diner."),
             dict(say="Each chapter is one question they asked me. AI helps with briefs, boards, visuals and paperwork, and I'll say clearly where it must step aside. Let's open their file."),
         ]),
    dict(kind="cards", num="01", title="What do we actually want?",
         beats=[
             dict(say="Their first question, half joking: what do we actually want? Ruth sent a long email, Owen six voice notes. They agree on almost nothing, except that the kitchen feels dark."),
             dict(card=("Notes into a brief", "Needs, wishes, dislikes and open questions in one page"),
                  say="Paste the email and voice note transcripts, with addresses and phone numbers removed, and ask: turn this into a design brief. Needs, wishes, dislikes, and questions I still must ask."),
             dict(card=("Where do they differ?", "A table of what Ruth wants and what Owen wants"),
                  say="Then ask: where do Ruth and Owen want different things? Put it in a table. She wants calm and clear surfaces. He wants his records on display."),
             dict(card=("Bring it to the table", "A printed brief they can correct with a pen"),
                  say="Print it on one page and take it to the next meeting. They cross things out and scribble in the margins. The brief is theirs, not the chatbot's."),
         ]),
    dict(kind="cards", num="02", title="What will it feel like?",
         beats=[
             dict(say="Question two: what will it feel like? Warm and calm mean different things to different people. So before any drawing, we agree a mood, in pictures."),
             dict(card=("Canva Magic Media", "Atmosphere images from a description, for mood only"),
                  say="In Canva, Magic Media makes images from a description. Try: a calm Victorian living room, lime-washed walls, warm oak, low evening lamplight. It sets a mood, not real products."),
             dict(card=("Houzz Pro mood boards", "Edit a board image with a prompt, a colour or a reference"),
                  say="If your studio uses Houzz Pro, its mood boards can edit a board image from a text prompt, a reference picture or a colour. Handy when Ruth says: lovely, but greener."),
             dict(card=("Own or licensed images", "Your photos, licensed stock, real samples"),
                  say="Fill the rest with your own photos, licensed images and real fabric samples. Canva itself says rules on AI images differ by country, so check the terms first."),
         ]),
    dict(kind="cards", num="03", title="Can we see it first?",
         beats=[
             dict(say="Question three, from Owen: can we see it before we spend anything? Fair. Many people find it hard to picture a room from a plan and a box of swatches."),
             dict(card=("Their home, with consent", "Client photos only with permission, in approved tools"),
                  say="Ask before photos of a client's home go into any AI tool, and use only tools your studio has approved. Ruth said yes, if no family photos were visible."),
             dict(card=("Photoshop Generative Fill", "Select an area, describe the change, get a new layer"),
                  say="In Photoshop, Generative Fill lets you select an area and describe a change. Select the empty alcoves and type: fitted oak shelves, painted cupboards below. It appears on a new layer."),
             dict(card=("Label it a concept", "A direction, not a promise of size, finish or product"),
                  say="Every image gets a label: concept only. AI can invent a window, stretch a room, or show a lamp nobody sells. It shows a direction, never a promise."),
         ]),
    dict(kind="cards", num="04", title="Will the sofa fit?",
         beats=[
             dict(say="Question four, everyone's favourite: will the sofa actually fit? Owen loves a deep velvet corner sofa. The house has a narrow hall and a tight turn by the door."),
             dict(card=("Tape, never a photo", "Every measurement taken on site, by tape or laser"),
                  say="AI never measures from a photo. Doorways, the hall, ceilings and that awkward turn are measured on site, with a tape or laser, and written into your survey."),
             dict(card=("ChatGPT for the checklist", "What to measure on the route from street to room"),
                  tts="But Chat G P T is good at checklists. Ask: what should I measure to check a large sofa can get from the street into the living room? Then you go and measure it.",
                  say="But ChatGPT is good at checklists. Ask: what should I measure to check a large sofa can get from the street into the living room? Then you go and measure it."),
             dict(card=("Specs from the supplier", "Sizes, stock and lead times, in writing"),
                  say="Sofa sizes, whether the arms come off, stock and lead times come from the supplier, in writing. A chatbot may happily describe last year's model."),
         ]),
    dict(kind="cards", num="05", title="Which white?",
         beats=[
             dict(say="Question five, from Ruth: which white? There are hundreds, and on a screen they look almost the same. In her north-facing kitchen, they certainly won't."),
             dict(card=("Learn the undertones", "Warm, cool and neutral whites, explained plainly"),
                  say="Ask an assistant: explain how warm, cool and neutral whites can behave in a north-facing room, in plain words I can use with a client."),
             dict(card=("Your shortlist", "A few whites you choose from the makers' own charts"),
                  say="Then you choose a short list from the paint makers' own charts. Don't trust a colour from an AI image or a screen. Screens and printers can shift shades."),
             dict(card=("Real samples, real light", "Big swatches, seen at morning, dusk and lamplight"),
                  say="Paint large sample boards and leave them in the room for a few days. Ruth and Owen look at them morning, dusk and lamplight. Then they decide."),
         ]),
    dict(kind="cards", num="06", title="Can that wall go?",
         beats=[
             dict(say="Question six, and Owen asks it casually: can we just take that wall out? This is where AI steps back. That answer isn't mine, or a chatbot's."),
             dict(card=("Qualified people decide", "Walls, structure, wiring and gas go to the experts"),
                  say="Removing a wall goes to a structural engineer and building control. Electrics go to a registered electrician, and gas to a registered gas engineer. AI doesn't get a vote."),
             dict(card=("Prepare good questions", "A clear list for the engineer, from your notes"),
                  say="AI can help you prepare. Ask: turn my notes into a short list of questions for a structural engineer about opening up this wall. Then the engineer answers them."),
             dict(card=("Fire safety on the label", "From labels and certificates, never from a chatbot"),
                  say="The fire safety of sofas, cushions and covers comes from the manufacturer's labels and certification. Check those yourself, and keep copies in the project file."),
             dict(tip="No legal advice from AI. Rules and contracts go to qualified people.",
                  say="And no legal advice from a chatbot. Contracts, permissions and regulations go to building control or a qualified adviser. AI can explain a word, not give a ruling."),
         ]),
    dict(kind="cards", num="07", title="What happens, and when?",
         beats=[
             dict(say="Last question: what happens now, and when? Ruth and Owen want a clear proposal. And I want the admin off my desk before ten at night."),
             dict(card=("A Claude Project", "Your proposal template and studio voice in every draft"),
                  say="In Claude, a Project holds files and instructions. Upload your proposal template, scope wording and studio voice, then ask for a first draft from the brief."),
             dict(card=("Houzz Pro admin", "Drafts proposals and messages; Clipper saves products"),
                  say="Houzz Pro can draft proposals and client messages from a description, and its Clipper saves product details from supplier websites. Check each item with the supplier."),
             dict(card=("Keep learning", "Let it quiz you, then check with trusted training"),
                  say="And keep learning. Ask: quiz me on layering light in a living room, one question at a time. Then check the answers against trusted training and manufacturers' guidance."),
             dict(tip="Fees, terms and dates come from you. Read every draft before it's sent.",
                  say="But fees, terms and dates come from you, not from AI. Read every draft before it reaches a client, because your studio's name is on it."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before you go, three rules from Quillmoor Interiors. They're pinned above my sample library, and every project follows them, from the first brief to the last cushion."),
             dict(card=("1   Respect every image", "Own, licensed or permitted; AI images labelled concepts"),
                  say="Rule one: respect every image. Use your own photos, licensed images, and client photos only with permission. Label AI images as concepts, and check tool terms for commercial use."),
             dict(card=("2   Measure and sample", "Tape on site, real samples, specs from suppliers"),
                  say="Rule two: measure and sample for real. Sizes from a tape or laser on site, colours on physical samples in real light, and product details from the supplier."),
             dict(card=("3   Experts for safety", "Structure, fire, electrics and gas stay with professionals"),
                  say="Rule three: experts for safety. Walls, structure, building regulations, electrics, gas and fire safety stay with qualified professionals. AI helps you ask questions, never answer them."),
         ]),
    dict(kind="title", title="Start with one question", year="",
         sub="Pick one idea from this video and try it on your next project.",
         beats=[
             dict(say="You don't need all of this at once. Pick one question, maybe the brief or the sofa checklist, and try it with your next client this week."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
