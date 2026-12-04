"""Episode: AI for Gardeners and Landscapers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: a year in one garden, month by month. Each card scene is one month in the life of a single made-up
#   client garden: January learning, February quote, March planting plan, April mystery plant, May weather
#   week, July customer update, September photos and reviews, November year in review. Three rules close
#   "the gardening year".
#   All names are made up: presenter Mei, landscape gardener who runs Hollyhock Gardens, a made-up two-person
#   business (Mei and her colleague Dev); the client is Mrs Okafor, with a steep, muddy, south-facing back
#   garden on heavy clay, grandchildren and a dog.
#   Different from farmers.py (season by season; Gemini in Sheets, Guided Learning, Google Translate, Canva,
#   voice notes on the tractor), electricians.py (Jobber Receptionist, Jobber Voice, Jobber Rewrite, Google
#   Lens on nameplates) and plumbers.py (one boiler breakdown; Google Business Profile review reply). Here
#   Jobber appears only for AI quote drafting, AI marketing content and the Custom Report Builder; Google
#   Lens is used for plants.
# Presenter look: Mei, East Asian woman around forty, wide-brimmed sun hat, olive work shirt and canvas
#   gilet; inside a potting shed with stacked terracotta pots, seed trays and hand tools, a window looking
#   onto a garden. (Nothing about appearance in the narration.)
# Scope (queue note): quotes, plant planning, customer messages, scheduling and learning. AI plant
#   identification can be wrong: never relied on for whether a plant is poisonous, safe for children or
#   pets, or invasive; checked with a reliable source (RHS in the UK, local extension service in the US,
#   official guidance). Pesticides and herbicides: product label, local rules, training and certification,
#   said generally, no chemical advice. Protected trees, planning rules, contracts, VAT and tax go to the
#   local council, an accountant or a qualified adviser. Customer data (addresses, phone numbers, gate
#   codes) only in approved, trusted tools. No legal or financial advice. No prices, statistics or
#   percentages. AI doesn't know the site: Mei visits, measures and decides.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Jobber AI drafts quotes and writes marketing content: "Jobber AI ... automates repetitive tasks, drafts
#   quotes, builds custom reports from plain-language requests"; "Writes expert marketing content and
#   customer communication in seconds"; features page FAQ: Jobber AI "can also draft quotes" and "create
#   marketing content".
#   https://www.getjobber.com/llm-info/
#   https://getjobber.com/features/ai/
#   (Jobber lists Landscaping among industries served: https://www.getjobber.com/industries/landscaping-software/)
# - Jobber Custom Report Builder: "Describe a report in plain language, and Jobber AI builds it from the
#   business's live data as a reusable custom report"; web app; "included in Jobber Plus" -> script says
#   "On some Jobber plans".
#   https://www.getjobber.com/llm-info/
# - Google Lens (from Google Photos or the Google app): photograph a plant or animal and "Learn about
#   species and breeds".
#   https://support.google.com/photos/answer/7539151?hl=en&co=GENIE.Platform%3DAndroid
# - Pl@ntNet: "citizen science platform that uses artificial intelligence (AI)"; web, Android and iOS;
#   identify plants from photos; users confirm or suggest names on shared observations.
#   https://plantnet.org/en/about/
#   Photograph "several organs of the plant" to "maximize accuracy"; offers "a list of possible
#   identifications, ranked by order of certainty"; "Your data will be reviewed and validated by other users".
#   https://docs.plantnet.org/en/tutorials/identify-a-plant/
# - RHS Grow app plant identifier: take a photo, "tap 'Use this photo' and wait for RHS Grow to find a
#   match"; "at launch this app is only available within the UK".
#   https://www.rhs.org.uk/rhsgrow/faqs
# - RHS Find a Plant toxicity notes: "Additional information on toxicity and irritation can be found on
#   plants listed in our Find a Plant tool"; "Teach children not to play with or eat growing plants";
#   "Seek veterinary advice if you think an animal has eaten a poisonous plant."
#   https://www.rhs.org.uk/prevention-protection/potentially-harmful-garden-plants
# - Invasive plants carry legal duties (RHS): in England and Wales it is an offence to plant or cause to
#   grow in the wild plants on Schedule 9 of the Wildlife and Countryside Act 1981; some (e.g. Japanese
#   knotweed) are controlled waste with disposal rules; correct identification is key. Script says only
#   "Some invasive plants have legal rules for removal and disposal, so check official guidance."
#   https://www.rhs.org.uk/advice/profile?pid=530
# - Google Business Profile review replies: "If your reply is approved, it will be publicly posted under
#   the customer's review"; "It will appear like your business replied, and your personal name won't be
#   shown"; business must be verified.
#   https://support.google.com/business/answer/3474050?hl=en
# - ChatGPT and Claude: named only as general assistants for text prompts, no feature claims (no image
#   upload claim: the vendor help pages could not be opened during research).
# Not used (could not verify on the vendor's own site during research): Canva before-and-after templates
#   and Magic Write (canva.com refused by the network proxy); ChatGPT image inputs FAQ (help.openai.com
#   refused); Claude file upload help page and search.google Lens page (permission requests not answered);
#   "Jobber Copilot" (not named on Jobber's current pages); PictureThis, Yardbook, LMN, Aspire, Met Office
#   (not researched, not named). The US "local extension service" is named as a general kind of source,
#   not a tool.
# Fact-check 2026-12-04 (independent): re-opened every URL above; all quoted wording confirmed (Jobber
#   llm-info and features/ai, Google Photos Lens help, Pl@ntNet about and identify tutorial, RHS Grow FAQ
#   incl. "at launch ... only available within the UK", RHS harmful plants, RHS invasive plants incl.
#   Schedule 9 and controlled waste, Google Business Profile review replies incl. verification). Also
#   checked getjobber.com/features/jobber-ai/ and /plus/pricing/: neither says which plans include Jobber
#   AI quote drafting or marketing content, so both Jobber lines now say "on some plans". RHS says toxicity
#   info "can be found on plants listed" in Find a Plant, not on every entry: "include" -> "can include"
#   (card: "note" -> "can note"). No prices, statistics or percentages; safety, chemical, legal and tax
#   lines stay at "check reliable sources / label and local rules / council, accountant or adviser".

CHANNEL = "AI for Every Job"
PRESENTER = "landscaper"
VOICE = "af_bella"
EPISODE = "AI for Gardeners and Landscapers in 2026"

SCENES = [
    dict(kind="title", title="Gardeners & Landscapers", year="2026",
         sub="One garden. One year. Month by month.",
         beats=[
             dict(tts="A garden changes every month, and so does the desk work behind it: quotes, plans, messages, photos. In 2026, A I can help with much of it.",
                  say="A garden changes every month, and so does the desk work behind it: quotes, plans, messages, photos. In 2026, AI can help with much of it."),
             dict(say="I'm Mei. I run Hollyhock Gardens, a small landscaping business: just me and my colleague Dev. Every name in this video, ours included, is made up."),
             dict(say="We'll follow one garden for a year: Mrs Okafor's steep, muddy back garden, month by month, from first quote to review. Then three rules. January first."),
         ]),
    dict(kind="cards", num="01", title="Jan: learning season",
         beats=[
             dict(say="January. The beds are bare, the ground is often frozen, and the phone is quiet. For me, that makes it learning season, before the spring rush."),
             dict(card=("Quiz me on plant names", "Ten botanical names a morning, with my coffee"),
                  tts="I ask Chat G P T or Claude: quiz me on ten botanical names of shrubs for shade, one at a time, and correct my spelling. Ten minutes, daily.",
                  say="I ask ChatGPT or Claude: quiz me on ten botanical names of shrubs for shade, one at a time, and correct my spelling. Ten minutes, daily."),
             dict(card=("Explain, then check", "A plain answer first, a trusted source second"),
                  say="Then: explain how a soakaway works, as if to a new apprentice. It's a quick start, but I check the details with a trusted horticultural source."),
             dict(card=("A winter study plan", "What Dev and I want to get better at this year"),
                  say="Finally: Dev and I want to improve at walls, lawns and design. Make that a winter study plan. Required certificates, I confirm with official bodies."),
         ]),
    dict(kind="cards", num="02", title="Feb: the quote",
         beats=[
             dict(say="February. Mrs Okafor calls. Her garden slopes steeply, the lawn turns to mud, and she wants steps, two raised beds, and a seat in the sun."),
             dict(card=("Site visit first", "AI hasn't seen the slope, the soil or the drainage"),
                  say="First, I visit. An assistant has never stood on that slope, dug that clay, or watched where rainwater runs. So I measure, photograph, and take notes."),
             dict(card=("Jobber AI drafts the quote", "Site notes in, a draft out, every line checked"),
                  tts="If you use Jobber, on some plans its A I can draft quotes. I give it my site notes, then check every line and quantity myself, because I'm building it.",
                  say="If you use Jobber, on some plans its AI can draft quotes. I give it my site notes, then check every line and quantity myself, because I'm building it."),
             dict(card=("Big questions to experts", "Trees, planning, contracts: council or adviser"),
                  say="There's an old oak by her fence. Is it protected? Do the steps need permission? I ask the council or a qualified adviser, not a chatbot."),
         ]),
    dict(kind="cards", num="03", title="Mar: planting plan",
         beats=[
             dict(say="March. The quote is accepted, and now the fun part: plants. Mrs Okafor wants colour and low upkeep, and her grandchildren and dog visit most weekends."),
             dict(card=("Brief in, shortlist out", "Sun, soil, slope and wishes; a reason for each plant"),
                  say="I ask: south facing bank, heavy clay, steep, low upkeep. Suggest twelve shrubs and perennials, with a reason for each. That's a shortlist, not a plan."),
             dict(card=("Check every plant", "In the UK, RHS plant pages can note toxicity"),
                  tts="Then I check each one. In the UK, plant entries in R H S Find a Plant can include toxicity notes. In the US, ask your local extension service.",
                  say="Then I check each one. In the UK, plant entries in RHS Find a Plant can include toxicity notes. In the US, ask your local extension service."),
             dict(card=("Final list into a table", "Plant, quantity and which bed it goes in"),
                  say="Then I ask: turn my final list into a table with plant, quantity, and which bed. Spacing comes from the grower's label, not the chatbot."),
         ]),
    dict(kind="cards", num="04", title="Apr: what's that plant?",
         beats=[
             dict(say="April. Dev spots tall shoots behind Mrs Okafor's shed, spreading fast. Nobody planted them. Is it harmless, or something needing careful removal? Out come the phones."),
             dict(card=("Google Lens", "Photograph a plant to learn about the species"),
                  say="Google Lens gives a quick first look. Photograph a plant, and it can show information about the species. I treat that as a lead, nothing more."),
             dict(card=("Pl@ntNet", "Photos of several parts; ranked possible matches"),
                  tts="Plant Net works best with sharp photos of several parts, like leaves and flowers. It lists possible matches ranked by certainty, and users review shared observations.",
                  say="Pl@ntNet works best with sharp photos of several parts, like leaves and flowers. It lists possible matches ranked by certainty, and users review shared observations."),
             dict(card=("RHS Grow, in the UK", "An app with a plant identifier, UK only at launch"),
                  tts="In the UK, the R H S Grow app has a plant identifier too. But three apps agreeing isn't proof. When it matters, I get it confirmed properly.",
                  say="In the UK, the RHS Grow app has a plant identifier too. But three apps agreeing isn't proof. When it matters, I get it confirmed properly."),
             dict(tip="Poisonous? Safe for kids or pets? Invasive? Never take an app's word for it.",
                  say="Poisonous? Safe for children and pets? Invasive? Never take an app's word. Some invasive plants have legal rules for removal and disposal, so check official guidance."),
         ]),
    dict(kind="cards", num="05", title="May: the weather week",
         beats=[
             dict(say="May. A week of heavy rain, right when the steps are due. Wet clay on a slope isn't safe to dig, so the whole schedule shifts."),
             dict(card=("Reshuffle the week", "Jobs and forecast in; a new order out"),
                  say="I paste the job list and add: rain till Thursday. Reorder so sheltered jobs come first and the steps move to Friday. Dev and I decide."),
             dict(card=("Friendly heads-up texts", "One short message per client, checked by me"),
                  say="Then: write a short, friendly text telling each client their visit is moving, and why. I add the new day and check each before it goes."),
             dict(card=("Spraying? Label first", "Follow the label, local rules and your training"),
                  say="Some people ask a chatbot what to spray on weeds. Don't. Follow the product label, your local rules, and any training or certification your area requires."),
         ]),
    dict(kind="cards", num="06", title="Jul: the customer update",
         beats=[
             dict(say="July. Mrs Okafor is away for two weeks, and the new planting needs watering. She wants to know her garden is in safe hands meanwhile."),
             dict(card=("Voice note to update", "Speak the visit, then tidy it into a message"),
                  say="After each visit, I speak notes into my phone in the van. Then I ask: turn this into a short, warm client update, with no jargon at all."),
             dict(card=("A simple care sheet", "Watering tips she can follow once she's home"),
                  say="I also ask for a one page care sheet for her new beds, in plain English. I check every line; the assistant doesn't know her soil."),
             dict(card=("Gate codes stay private", "Addresses, phones and codes in trusted tools only"),
                  say="Her gate code, address and phone number never go into a random chatbot. Client details stay in approved tools we trust. The update says nothing private."),
         ]),
    dict(kind="cards", num="07", title="Sep: photos & reviews",
         beats=[
             dict(say="September. The steps are in, the beds are full, and Mrs Okafor is delighted. For a small business, this is when the next jobs are won."),
             dict(card=("Ask before you post", "Her permission first; no house number in shot"),
                  say="First, I ask Mrs Okafor if we can share before and after photos. She agrees, so I crop out her house number and anything that shows the street."),
             dict(card=("Jobber marketing content", "A draft post; you add the real details"),
                  tts="If you use Jobber, on some plans its A I can write marketing content. I ask for a short post: muddy slope to terraced beds. Then I trim the hype.",
                  say="If you use Jobber, on some plans its AI can write marketing content. I ask for a short post: muddy slope to terraced beds. Then I trim the hype."),
             dict(card=("Reply to her review", "Google replies are public and show as the business"),
                  say="She leaves a lovely review. I ask for three thank you drafts, pick one, and add a real detail. Google shows replies publicly, as the business."),
         ]),
    dict(kind="cards", num="08", title="Nov: the year in review",
         beats=[
             dict(say="November. Leaves are down, and so is the workload. Time to look back over the whole year, every job included, and plan the next one."),
             dict(card=("Custom Report Builder", "Describe a report in Jobber; on some plans"),
                  say="On some Jobber plans, the Custom Report Builder turns a plain language request into a report. I ask which jobs kept us busiest each month."),
             dict(card=("What we learned", "The year's notes in; lessons and changes out"),
                  say="Then I paste our notes and ask: what kept going wrong, what took longer than quoted, what should change? Dev and I discuss it over tea."),
             dict(card=("Tax goes to the experts", "VAT, tax and contracts: accountant or adviser"),
                  tts="A I can sort receipts into a tidy list. But V A T, tax and contracts go to our accountant or a qualified adviser, never to a chatbot.",
                  say="AI can sort receipts into a tidy list. But VAT, tax and contracts go to our accountant or a qualified adviser, never to a chatbot."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="A year in one garden taught us three rules. They hold for a one person mowing round or a big landscaping firm, whatever app you use."),
             dict(card=("1   Check plants properly", "Poison, pets, invasives: confirm with a reliable source"),
                  tts="Rule one: check plants properly. A I can be wrong. For poisonous, pet safe or invasive questions, confirm with the R H S, an extension service, or official guidance.",
                  say="Rule one: check plants properly. AI can be wrong. For poisonous, pet safe or invasive questions, confirm with the RHS, an extension service, or official guidance."),
             dict(card=("2   Protect client details", "Addresses, phones and gate codes in trusted tools only"),
                  say="Rule two: protect client details. Addresses, phone numbers and gate codes go only into approved tools you trust, never into a random chatbot or free app."),
             dict(card=("3   You're the gardener", "AI drafts; you visit the site and decide"),
                  tts="Rule three: you're the gardener. A I drafts quotes, plans and messages. You visit the site, feel the soil, check the slope, and make the final call.",
                  say="Rule three: you're the gardener. AI drafts quotes, plans and messages. You visit the site, feel the soil, check the slope, and make the final call."),
         ]),
    dict(kind="title", title="Your garden year", year="",
         sub="Pick the month you're in and try one idea.",
         beats=[
             dict(say="You don't need all eight months at once. Pick the one you're in, maybe the quote or the customer update, and try it this week."),
             dict(tts="This channel is A I for Every Job. Each episode shows how A I helps one job. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode shows how AI helps one job. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
