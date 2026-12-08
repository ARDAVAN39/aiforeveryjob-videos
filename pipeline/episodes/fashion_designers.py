"""Episode: AI for Fashion Designers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the life of one garment. Made-up independent designer Imani of a made-up small label, Tidewren
#   Studio, takes one small capsule collection ("Low Tide": a wrap jacket, wide trousers and a shirt
#   dress) through the stages a garment goes through: sketch, mood board, toile and fitting, tech pack,
#   colour and fabric, sampling with a factory, shoot and product copy, launch and admin. Her own learning
#   is folded into the last stage. Scene titles are garment stages, not the clock, days or a client's
#   questions. Different from designers.py (UX/brand design process) and interior_designers.py (a
#   client's ground floor). Name check: web search for "Tidewren" studio fashion (2026-12-08) found no
#   label of that name. People are made up: Imani, Sol (pattern cutter) and Ruth (fit model).
#   The factory is unnamed.
#   Scope (queue note): mood boards, tech-pack drafts, trend research, product copy and admin. Her designs
#   stay hers: she sketches by hand; AI images are concepts, labelled as such, never prompted with another
#   designer's name or a real person's likeness without consent. Fit, measurements and grading are
#   checked on real bodies and by the pattern cutter. Fibre content and care labels come from supplier
#   test data and official labelling guidance. IP, labelling and green-claims questions go to official
#   guidance or a qualified adviser; no legal advice. Unreleased designs and factory details only in
#   approved tools. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-08):
# - Adobe Firefly: "We only train Adobe Firefly on content where we have permission or rights to do so."
#   "We do not and have never trained Adobe Firefly on customer content."
#   https://www.adobe.com/ai/overview/ethics.html
# - Illustrator Generative Recolor: "recolor artwork using simple text prompts to achieve color variations
#   in seconds"; "Generative Recolor can help you view color variants of your vector artwork faster."
#   https://www.adobe.com/products/illustrator/generative-recolor
# - CLO AI Texture Generator: text prompts (English only) generate texture images; "The result is applied
#   to the 3D garment, and can be checked in advance."
#   https://support.clo3d.com/hc/en-us/articles/24181031004313-AI-Texture-Generator
# - Claude Projects: "You can upload relevant documents, text, code, or other files to a project's
#   knowledge base"; "define project instructions for each project":
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - ChatGPT: named only as a general assistant, no feature claims.

CHANNEL = "AI for Every Job"
PRESENTER = "fashion_designer"
VOICE = "af_bella"
EPISODE = "AI for Fashion Designers in 2026"

SCENES = [
    dict(kind="title", title='AI for Fashion Designers', year='2026',
         sub='Sketch. Fit. Tech pack. Sample. Shoot. Launch.',
         beats=[
             dict(tts="Before anyone wears a garment, it's a sketch, a fitting, a tech pack, a sample and a photo. A I helps at some stages, and stays out of others.",
                  say="Before anyone wears a garment, it's a sketch, a fitting, a tech pack, a sample and a photo. AI helps at some stages, and stays out of others."),
             dict(say="I'm Imani. I run Tidewren Studio, a small label with one cutting table, a pattern cutter called Sol, and a factory partner who makes our small runs."),
             dict(say="This season's capsule is called Low Tide: a wrap jacket, wide trousers and a shirt dress. Today I'll follow them from my sketchbook to the launch."),
         ]),
    dict(kind="cards", num='01', title='Sketch: the hand is mine',
         beats=[
             dict(say='Stage one: the sketch. This part is mine. I draw every piece by hand, because the line, the proportion and the feeling are the reason Tidewren exists.'),
             dict(card=('Words before pictures', 'Turn rough notes into a one-page design brief'),
                  tts='Where A I helps is the words around the drawing. I type my notes and ask: turn these into a one-page capsule brief, with mood, customer and fabrics.',
                  say='Where AI helps is the words around the drawing. I type my notes and ask: turn these into a one-page capsule brief, with mood, customer and fabrics.'),
             dict(card=('Questions, not answers', 'Ask what is missing from your brief'),
                  tts='Then I ask: what questions should I answer before I start the twahls? It spots gaps, like how the jacket closes, or whether the trousers need pockets.',
                  say='Then I ask: what questions should I answer before I start the toiles? It spots gaps, like how the jacket closes, or whether the trousers need pockets.'),
             dict(card=('Trend research, checked', 'Summaries are leads; read the real sources'),
                  say="For trend research, I ask for a summary of what's being said about relaxed tailoring, with links. Then I open and read the sources myself."),
         ]),
    dict(kind="cards", num='02', title='Mood board: concepts only',
         beats=[
             dict(say="Stage two: the mood board. My wall has my own beach photos, fabric swatches and paint chips. Sometimes I want to see a feeling I can't photograph."),
             dict(card=('Adobe Firefly', 'Adobe says it trains only on content it has rights to'),
                  say='I use Adobe Firefly. Adobe says it trains Firefly only on content it has rights to use, never on customer content. I prompt: grey morning shoreline, wet sand, washed indigo.'),
             dict(card=('Label it a concept', 'Every AI image on the board is marked as AI'),
                  tts='Every A I image on the board gets a small label: concept, made with A I. So nobody who sees it mistakes it for a photo or a finished design.',
                  say='Every AI image on the board gets a small label: concept, made with AI. So nobody who sees it mistakes it for a photo or a finished design.'),
             dict(card=('No names, no faces', "Never prompt with a designer's name or a real person"),
                  say="And two prompts I never type: in the style of a named designer, or a real person's face without their consent. Other designers' work and people's likeness deserve respect."),
         ]),
    dict(kind="cards", num='03', title='Toile: fit on real bodies',
         beats=[
             dict(tts='Stage three: the twahl, the first version in plain calico. Ruth, our fit model, tries on the wrap jacket while Sol pins, and I scribble notes.',
                  say='Stage three: the toile, the first version in plain calico. Ruth, our fit model, tries on the wrap jacket while Sol pins, and I scribble notes.'),
             dict(card=('Tidy the fit notes', 'Messy notes into a list grouped by body area'),
                  tts='After the fitting I type those notes in and ask: group these by body area, shoulder, back, sleeve, hem, and list each change as one clear action for the next twahl.',
                  say='After the fitting I type those notes in and ask: group these by body area, shoulder, back, sleeve, hem, and list each change as one clear action for the next toile.'),
             dict(card=('Bodies decide the fit', 'Measurements, ease and grading: Sol and real fittings'),
                  tts="But A I never decides the fit. Measurements, ease and grading come from Sol and from real fittings on real bodies. If it suggests a number, that's a question for Sol.",
                  say="But AI never decides the fit. Measurements, ease and grading come from Sol and from real fittings on real bodies. If it suggests a number, that's a question for Sol."),
         ]),
    dict(kind="cards", num='04', title='Tech pack: first draft',
         beats=[
             dict(say='Stage four: the tech pack, the document the factory builds from. It holds flat drawings, construction notes, trims, labels, and a measurement chart for every size.'),
             dict(card=('A Claude Project', 'Templates and notes in one place, with instructions'),
                  say="I keep a Claude Project for Tidewren. I've uploaded our own tech-pack template and construction standards, with instructions to write in our house style. Nothing else."),
             dict(card=('Draft the construction', 'Your notes in; numbered construction steps out'),
                  say="I paste my shirt dress notes and ask: draft the construction section as numbered steps, using our template, and flag anything you're not sure about."),
             dict(card=('Sol checks every line', 'Seams, allowances and measurements signed off'),
                  say="The draft saves an evening of typing. Then Sol checks every line, seam allowance and measurement. Nothing goes to the factory until we've both signed it off."),
         ]),
    dict(kind="cards", num='05', title='Colour and fabric',
         beats=[
             dict(say='Stage five: colour and fabric. My flats are drawn in Illustrator, and I want to see the capsule in a few colourways before ordering fabric.'),
             dict(card=('Generative Recolor', 'Text prompts for colour variations of your artwork'),
                  say="Illustrator's Generative Recolor recolours my own vector flats from a text prompt. I type: driftwood, faded navy, sea glass. Options arrive in seconds; I choose."),
             dict(card=('CLO AI Texture Generator', 'Prompt a fabric texture, preview it on the 3D garment'),
                  tts='Sol builds our pieces in Clo 3 D. Its A I Texture Generator makes fabric textures from a text prompt, and you can preview the result on the 3D garment.',
                  say='Sol builds our pieces in CLO 3D. Its AI Texture Generator makes fabric textures from a text prompt, and you can preview the result on the 3D garment.'),
             dict(card=('Real swatches win', "Screens can't show drape, weight or true colour"),
                  say="Lovely for exploring. But a screen can't tell me how a linen drapes or how a colour looks in daylight. Real swatches from the mill make the final choice."),
         ]),
    dict(kind="cards", num='06', title='Sampling with the factory',
         beats=[
             dict(say='Stage six: sampling. The factory makes the first real samples, which means lots of emails, comments and photos going back and forth across time zones.'),
             dict(card=('Clear sample comments', 'One numbered list per sample, short and polite'),
                  tts='I give Chat G P T or Claude my rough sample notes and ask: turn these into a numbered comment list for the factory, short, polite and clear for a second-language reader.',
                  say='I give ChatGPT or Claude my rough sample notes and ask: turn these into a numbered comment list for the factory, short, polite and clear for a second-language reader.'),
             dict(card=('Approved tools only', 'Unreleased designs and factory details stay private'),
                  say='Unreleased designs, factory costings and supplier details are confidential. They only go into tools my business has approved and set up, never a random app.'),
             dict(card=('Labels from test data', 'Fibre content and care from supplier data and rules'),
                  say="Fibre content and care labels never come from a chatbot. They come from the supplier's test data and the official labelling rules where we sell. Unsure? Ask a qualified adviser."),
         ]),
    dict(kind="cards", num='07', title='Shoot and product copy',
         beats=[
             dict(say='Stage seven: the shoot and the words. We shoot the capsule ourselves, on a real beach, with Ruth modelling. Then every piece needs a product page.'),
             dict(card=('Shot list and timings', 'Looks, locations and timings in one plan'),
                  say='Before the shoot, I ask: make a shot list for three looks on a beach at sunrise, with a timetable and kit list. Then I fit it to the real tide times.'),
             dict(card=('Copy from your facts', 'Give fabric, fit and details; ask for a draft'),
                  say='For product copy, I paste the facts: fabric, fit, length, pockets, care. I ask for a short, calm description in our voice, then check every claim against the tech pack.'),
             dict(card=('No unproven green claims', 'Sustainability words need real evidence'),
                  say="I watch the word sustainable. Any green claim needs real evidence behind it. If the assistant writes eco-friendly and I can't prove it, it goes."),
         ]),
    dict(kind="cards", num='08', title='Launch, admin, learning',
         beats=[
             dict(say='Stage eight: the launch, and all the admin that comes with it. Newsletters, stockist emails, order updates, and the sizing questions customers send at midnight.'),
             dict(card=('Launch week plan', 'A day-by-day list of posts, emails and tasks'),
                  say="I ask: here's our launch date and what we're releasing. Draft a launch-week plan, day by day, with one email, one post and one admin task each day."),
             dict(card=('Customer reply drafts', 'Calm replies about sizing, delivery and returns'),
                  say='For customer emails, I keep a few drafted replies about sizing and delivery, based on our real size chart and returns policy. I read every one before sending.'),
             dict(card=('Learn the craft side', 'Ask it to quiz you; check with a real expert'),
                  say='For learning, I ask it to explain a term from a factory email, or quiz me on fabric finishes. Then I check with Sol or the mill.'),
         ]),
    dict(kind="cards", num='★', title='Three rules',
         beats=[
             dict(say="Before the capsule goes out, three rules from Tidewren Studio. They're pinned above the cutting table, right next to the mood board, where everyone can see them."),
             dict(card=('1   The design is yours', 'You sketch; AI images are labelled concepts'),
                  tts="Rule one: the design is yours. You sketch it. A I images are concepts, labelled as A I, never copied from another designer and never using someone's face without consent.",
                  say="Rule one: the design is yours. You sketch it. AI images are concepts, labelled as AI, never copied from another designer and never using someone's face without consent."),
             dict(card=('2   Real bodies, real data', 'Fit, measurements and labels checked by people'),
                  say='Rule two: real bodies and real data. Fit is checked on people and by your pattern cutter. Fibre content, care labels and green claims come from test data and evidence.'),
             dict(card=('3   Keep it confidential', 'Approved tools only; legal questions to an adviser'),
                  say='Rule three: keep it confidential. Unreleased designs and factory details go only into approved tools. Questions about copying or protecting designs go to a qualified adviser.'),
         ]),
    dict(kind="title", title='Off the rail', year='',
         sub='Pick one stage of the garment and try it this week.',
         beats=[
             dict(say="You don't need all this before your next collection. Pick one stage, maybe your fit notes or a tech pack draft, and try it this week."),
             dict(tts='This channel is A I for Every Job. Each episode shows what A I can really do for one profession. Subscribe, and tell us in the comments which job we should cover next.',
                  say='This channel is AI for Every Job. Each episode shows what AI can really do for one profession. Subscribe, and tell us in the comments which job we should cover next.'),
         ]),
]
