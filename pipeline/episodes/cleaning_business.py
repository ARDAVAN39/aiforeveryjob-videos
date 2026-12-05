"""Episode: AI for Cleaning Business Owners in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one office contract, walked room by room along the client's floor plan. Made-up owner Grace runs
#   a made-up company, Wrenfield Cleaning (offices and some homes, a small team, two vans). The new client
#   is a made-up architects' office, Fenwick and Ash, with office manager Tom. Each card scene is one room
#   of that building, and each room prompts one part of running the contract: front door (walkthrough
#   notes into a scope of work), reception (the quote), open plan (the site checklist), the cleaner's
#   cupboard (chemical safety), the back door where the evening team signs in (rota and cover), the
#   kitchen (training new starter Ana with translated task cards checked by a fluent speaker), and the
#   boardroom (the renewal a year later: the complaint reply, a year in review, a case study with
#   permission).
#   Name check: "Brightwell Cleaning" was not used (it is close to plumbers.py's Brightwater and similar
#   names are trading); "Wrenfield Cleaning" returned no matching cleaning business in a web search.
#   Different from plumbers.py (clock-time timeline of one breakdown; ServiceM8, Commusoft, Fergus,
#   Google Translate camera, Google Business Profile), landscapers.py (Jobber, months of a year) and
#   small_business_owners.py: here the tools are Swept and Connecteam plus general assistants.
#   Scope (queue note): quotes, rotas, checklists, customer messages and marketing. Chemical safety comes
#   from product labels, safety data sheets and official guidance (HSE COSHH in Great Britain), never AI.
#   AI never sets prices. Keys, alarm codes, addresses and staff details stay out of unapproved tools.
#   Employment, contracts, insurance, tax and VAT go to a qualified adviser. No legal or financial advice.
#   No prices, statistics or percentages.
#
# Claims and where they were verified (official or vendor sites, checked 2026-12-05):
# - HSE (Great Britain), CAIS22 "Safe use of cleaning substances": "Never mix cleaning substances";
#   "When diluting, always add the concentrated liquid to water, not the water to the concentrate";
#   "Keep safety data sheets in a place known to staff"; "Make sure all your employees are informed,
#   trained and supervised in using cleaning substances"; protective clothing available:
#   https://www.hse.gov.uk/PUBNS/cais22.pdf
# - HSE "COSHH and cleaners - key messages": some ingredients in cleaning products can cause skin
#   allergies and asthma; some are corrosive and can cause skin burns and eye damage; PPE like gloves,
#   aprons and eye protection; store cleaning products safely:
#   https://www.hse.gov.uk/COSHH/industry/cleaning.htm
# - HSE: a safety data sheet describes the hazards and gives handling, storage and emergency information:
#   https://hse.gov.uk/chemicals/using.htm
# - Swept checklists: "Cleaners get the right checklist when their shift starts"; "add one optional image to
#   each completed checklist task"; checklist tasks can be translated (cleaners use a translate button):
#   https://sweptworks.com/features/janitorial-checklist-software
# - Swept inspections ("Capture time-stamped photos, notes, and quality issues during inspections";
#   "Share professional inspection reports with clients"), "Translate checklists", and Swept AI: "The Swept
#   Claude and ChatGPT connector (MCP). Ask about janitorial hours and inspections.":
#   https://sweptworks.com/features  (also https://sweptworks.com/about)
# - Connecteam Auto Scheduling: fills shifts by "availability & qualifications" (FAQ: availability, work
#   preferences, qualifications, shift requirements); managers can "adjust shifts, lock key roles, or make
#   bulk edits before publishing":
#   https://connecteam.com/employee-scheduling-app/auto-scheduling/
# - Connecteam AI Updates & Translate: enhances messages and "auto-translates posts and chats" into each
#   employee's preferred language:
#   https://connecteam.com/ai-capabilities/
# - ChatGPT and Claude are named only as general chat assistants (drafting, reformatting, answering
#   questions about pasted text); their existence as assistants is also shown by Swept's connector page.

CHANNEL = "AI for Every Job"
PRESENTER = "cleaning_owner"
VOICE = "af_bella"
EPISODE = "AI for Cleaning Business Owners in 2026"

SCENES = [
    dict(kind="title", title="AI for Cleaning Owners", year="2026",
         sub="One office contract, room by room.",
         beats=[
             dict(say="Hi, I'm Grace. I run Wrenfield Cleaning, a made-up company with a small team, two vans, and a phone that never stops. Mostly offices, and every key accounted for."),
             dict(say="Today we're walking round one new client: Fenwick and Ash, a made-up architects' office. Each room reminds me of one job where AI saves me time."),
             dict(say="One promise first. AI drafts my words and tidies my lists. It never sets my prices, and it never tells my team which chemicals to use or mix."),
         ]),
    dict(kind="cards", num="01", title="Front door: walkthrough",
         beats=[
             dict(say="We start at the front door with Tom, the office manager. My walkthrough notes used to be half words and arrows, scribbled on the back of a leaflet."),
             dict(card=("Notes into a scope", "Areas, tasks and how often, in a table you can check"),
                  tts="I voice-note each room as we walk. In the van, I paste the notes into an assistant like Chat G P T or Claude: turn this into a scope of work, with area, task and frequency.",
                  say="I voice-note each room as we walk. In the van, I paste the notes into an assistant like ChatGPT or Claude: turn this into a scope of work, with area, task and frequency."),
             dict(card=("Ask what's missing", "What would a client expect that my notes don't cover?"),
                  say="Then: what should I ask Tom before I quote? It often spots something I skipped, like who restocks the washroom supplies, or whether the blinds are included."),
             dict(card=("Keys stay out", "Alarm codes and access details never go in a chatbot"),
                  say="One thing never goes in: keys, alarm codes and access details. They live in my locked key safe and our approved system, never in a chatbot or a group chat."),
         ]),
    dict(kind="cards", num="02", title="Reception: the quote",
         beats=[
             dict(say="At reception, Tom asks the question every owner dreads: so, what will it cost? I smile and promise a proper quote by Thursday. Then I work it out myself."),
             dict(card=("Your price, your sums", "Hours, wages, supplies and margin come from you"),
                  say="The price is mine: hours, wages, supplies, margin. A chatbot doesn't know my business, and it can sound confident about a number it made up."),
             dict(card=("Wording around the price", "What's included, what isn't, how extras are agreed"),
                  say="AI is good at the wording. My prompt: write a friendly cover letter for this quote. List what's included and what isn't, and how we agree any extra work."),
             dict(card=("Contracts to an adviser", "Terms, insurance, tax and VAT go to a qualified person"),
                  tts="Contract terms, insurance, tax and V A T are not chatbot questions. My accountant or a qualified adviser checks those, and client contracts stay out of unapproved tools.",
                  say="Contract terms, insurance, tax and VAT are not chatbot questions. My accountant or a qualified adviser checks those, and client contracts stay out of unapproved tools."),
         ]),
    dict(kind="cards", num="03", title="Open plan: the checklist",
         beats=[
             dict(say="Tom says yes. So now the open-plan floor: rows of desks, carpet, glass partitions and a printer corner. A clear checklist is what stops things being forgotten here."),
             dict(card=("Daily, weekly, monthly", "Group the agreed scope by area, then by how often"),
                  say="I ask: turn the agreed scope into a site checklist, grouped by area, then split into daily, weekly and monthly tasks. Keep lines short enough for a phone."),
             dict(card=("Swept checklists", "The right site checklist at shift start, photo optional"),
                  say="In Swept, software for commercial cleaning teams, cleaners get the right checklist for the site when their shift starts, and they can add a photo to a finished task."),
             dict(card=("Read it as a newcomer", "Ask: what would confuse someone on their first shift?"),
                  say="Then I ask: read this like a new cleaner. Which lines are vague? Wipe the desks is vague. Which desks, with what, and what about the keyboards?"),
         ]),
    dict(kind="cards", num="04", title="The cupboard: chemicals",
         beats=[
             dict(say="Next, the cleaner's cupboard under the stairs. This is where I'm strictest, because some cleaning products can burn skin, damage eyes or cause asthma. So AI takes a back seat."),
             dict(card=("Label and data sheet", "Dilution, gloves and storage come from the product"),
                  say="Dilution, gloves, eye protection and storage come from the product label and the supplier's safety data sheet. I keep the data sheets where every cleaner knows to find them."),
             # source: https://www.hse.gov.uk/PUBNS/cais22.pdf
             dict(card=("Official guidance", "Great Britain: HSE and COSHH. Elsewhere, your local rules"),
                  tts="In Great Britain, the official guidance comes from the H S E, under cosh. It says never mix cleaning substances, and add concentrated liquid to water, not water to the concentrate.",
                  say="In Great Britain, the official guidance comes from the HSE, under COSHH. It says never mix cleaning substances, and add concentrated liquid to water, not water to the concentrate."),
             dict(card=("AI only does the layout", "Paste the label's words; it formats, adds nothing"),
                  say="AI helps with layout. I type the label's instructions and ask: format this as a clear cupboard poster, change no wording, add nothing. Then I check it against the label."),
             dict(tip="Never ask a chatbot what's safe to mix. The label and official guidance decide.",
                  say="My cupboard rule is simple. Never ask a chatbot what's safe to mix or how strong to make it. The label, the data sheet and official guidance decide."),
         ]),
    dict(kind="cards", num="05", title="Back door: rota and cover",
         beats=[
             dict(say="The back door is where the evening team signs in. Fenwick and Ash want cleaning after six, every weeknight, so I need a fair rota and a sick-day plan."),
             # source: https://connecteam.com/employee-scheduling-app/auto-scheduling/
             dict(card=("Connecteam auto-scheduling", "Fills shifts by availability and roles; edit, then publish"),
                  tts="Connect team, a team app, has auto-scheduling that fills shifts using availability and qualifications. I can adjust shifts or lock key roles before publishing, and I check it's fair.",
                  say="Connecteam, a team app, has auto-scheduling that fills shifts using availability and qualifications. I can adjust shifts or lock key roles before publishing, and I check it's fair."),
             dict(card=("A cover plan", "Who to call first, and what can wait if you're short"),
                  say="For cover, I ask an assistant: write a simple plan for when someone calls in sick. Who to ring first, which tasks come first, and what can wait."),
             dict(card=("Staff rules to an adviser", "Pay, breaks, holiday and contracts are employment law"),
                  say="Pay, breaks, holiday and contracts are employment law, and rules differ by country. Those go to a qualified adviser or official guidance. And staff details stay in approved tools."),
         ]),
    dict(kind="cards", num="06", title="Kitchen: a new starter",
         beats=[
             dict(say="In the kitchen, I'm training Ana, who joined us this month. She's brilliant, but her English is still growing, and kitchens have lots of steps to get right."),
             dict(card=("Simple task cards", "One job per card, short steps, plus your own photo"),
                  say="I ask for task cards, one per job: clean the microwave, wipe the fridge handles, empty the food bin. Short steps, plain words, and our own photo."),
             # source: https://connecteam.com/ai-capabilities/ , https://sweptworks.com/features
             dict(card=("Translation built in", "Connecteam translates posts and chats; Swept, checklists"),
                  tts="Connect team can auto-translate posts and chats into each employee's preferred language, and Swept can translate checklists. Handy, but a machine translation is a draft, not a guarantee.",
                  say="Connecteam can auto-translate posts and chats into each employee's preferred language, and Swept can translate checklists. Handy, but a machine translation is a draft, not a guarantee."),
             dict(card=("A fluent speaker checks", "Every translated card is read by someone fluent first"),
                  say="So before Ana sees anything, a fluent speaker on my team reads the translated cards, safety steps especially. Then I show her each task, and watch her try."),
         ]),
    dict(kind="cards", num="07", title="Boardroom: the renewal",
         beats=[
             dict(say="A year on, we're in the boardroom for the renewal. Tom has one sore point: in the spring, a washroom was missed. Bins full, no soap. How I handled it matters now."),
             dict(card=("Own the complaint", "Apologise once, explain the fix, never blame a cleaner"),
                  say="My prompt that day: help me reply to this complaint. Apologise once, say what went wrong and what we changed, and don't blame my cleaner. I checked it, then sent it."),
             # source: https://sweptworks.com/features
             dict(card=("Swept with Claude, ChatGPT", "A connector to ask about cleaning hours and inspections"),
                  tts="For today, Swept's connector lets me ask Claude or Chat G P T about our janitorial hours and inspections. I check the answers against Swept's reports, then write a one-page year in review.",
                  say="For today, Swept's connector lets me ask Claude or ChatGPT about our janitorial hours and inspections. I check the answers against Swept's reports, then write a one-page year in review."),
             dict(card=("Marketing, with permission", "A case study only with the client's written OK"),
                  say="Tom renews, and I ask to share the story. With his written OK, an assistant drafts a short case study for our website, using only facts he's approved."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="One office, seven rooms, and a whole year of messages. Here are the three rules underneath all of it, whichever tools you use in your cleaning business."),
             dict(card=("1   Safety from the source", "Label, data sheet, official guidance; never a chatbot"),
                  tts="Rule one: chemical safety comes from the source. Mixing, dilution, gloves and storage come from the label, the safety data sheet and official guidance like cosh. Never from a chatbot.",
                  say="Rule one: chemical safety comes from the source. Mixing, dilution, gloves and storage come from the label, the safety data sheet and official guidance like COSHH. Never from a chatbot."),
             dict(card=("2   Your price, their advice", "Prices are yours; contracts, staff and tax go to an adviser"),
                  tts="Rule two: you set the price, and the experts advise. Contracts, employment, insurance, tax and V A T go to a qualified adviser. AI only drafts the words around them.",
                  say="Rule two: you set the price, and the experts advise. Contracts, employment, insurance, tax and VAT go to a qualified adviser. AI only drafts the words around them."),
             dict(card=("3   Guard keys and people", "Codes, addresses, staff details stay out; check it all"),
                  say="Rule three: guard keys and people. Alarm codes, client addresses and staff details stay out of tools you haven't approved. And read every message before it goes."),
         ]),
    dict(kind="title", title="Start with one room", year="",
         sub="Pick one step from this video and try it this week.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one room, maybe the walkthrough notes or the complaint reply, try it this week, and keep what works."),
             dict(say="This channel is AI for Every Job. Every episode takes one kind of work and shows what AI can and can't do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
