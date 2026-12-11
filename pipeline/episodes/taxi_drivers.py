"""Episode: AI for Taxi and Private Hire Drivers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "who was in the back seat". Made-up private hire driver Defne (fifties, presenter, told first
#   person) drives for a made-up firm, Quillbridge Cars. Each card scene is one passenger from one of her
#   weeks, and what she did about them afterwards, parked with the engine off, in the drivers' rest room
#   (sign: PARK UP FIRST) or on her day off: the Tuesday account regular (messages to a regular and the
#   dispatcher), the early-flight family (airport pages into a checklist), a visitor from Porto (Google
#   Translate, typed by the passenger while parked), Mr Hollis and his guide dog (reading gov.uk accessibility
#   guidance and quizzing herself on it), the phone left behind (lost-property template), Jonah's test (a new colleague's local knowledge study), and
#   the last passenger, herself (expenses log, formula help only). Seven card scenes.
#   Different from logistics.py (one parcel's journey; Onfleet, Translate conversation and camera, Claude
#   uploads, Gemini in Sheets): here it is passengers, not parcels, and the structure is people, not stops.
#   Different from paramedics.py ("off the road" moments), security_officers.py (checkpoints), retail_workers.py
#   (questions heard on a shift) and the day/month/tab structures.
#   Name check: web searches for "Quillbridge", "Quillbridge Cars" and Quillbridge with taxi / private hire /
#   minicab (2026-12-11) found no taxi or private hire firm, and no town or place, of that name. The nearest
#   result is an unrelated used-car dealer with a different name, Quarterbridge Cars (Brighouse).
#   People are all made up: Defne, Mrs Ellis (account regular), Bilal (dispatcher), Mr Hollis and his guide
#   dog Juniper, Jonah (new driver). None of these names appear in earlier episodes or
#   log.md (grep, 2026-12-11).
#   Scope (queue note): passenger work only. No phone, voice assistant or AI app while driving, hands-free or
#   not: every AI moment is parked with the engine off, before or after a shift, or on a day off (title
#   scene and rule one). No tax, insurance, licensing or legal advice: licensing and tests go to the
#   licensing authority, insurance to the insurer, tax to an accountant. Passenger personal data (names,
#   numbers, addresses, pick-up history) never goes into general AI tools; templates use gaps in brackets.
#   No prices, statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-11):
# - ChatGPT Temporary Chat: "Temporary Chats won't appear in your history", not used to improve models,
#   "For safety purposes we may still keep a copy for up to 30 days":
#   https://help.openai.com/en/articles/8914046-temporary-chat-faq
# - Claude incognito chats: not saved to chat history or memory, not used for training, kept for 30 days by
#   default: https://support.claude.com/en/articles/12260368-use-incognito-chats
#   (Script: these chats don't appear in your history but are still kept for a while, so passenger details
#   stay out anyway.)
# - Google Translate, translate written words: choose languages, enter the text; "To hear your translation,
#   tap Listen": https://support.google.com/translate/answer/6142478?hl=en&co=GENIE.Platform%3DAndroid
# - Google Translate live translate: modes Listening, Conversation and Text only; in Conversation mode
#   "Take turns speaking" and translations play aloud:
#   https://support.google.com/translate/answer/6142474?hl=en&co=GENIE.Platform%3DAndroid
#   (Script uses it only with the car stopped.)
# - gov.uk "Transport support services for disabled people: taxis and minicabs": "It's against the law for
#   drivers not to take you on a journey because of a disability or for bringing an assistance dog";
#   drivers and operators have to give help to use their service, including getting in and out:
#   https://www.gov.uk/transport-disabled/taxis-and-minicabs
# - DfT statutory guidance "Access to taxis and private hire vehicles for disabled users" (England, Wales
#   and Scotland; covers assistance dog and wheelchair duties, exemptions handled by licensing authorities):
#   https://www.gov.uk/government/publications/access-to-taxis-and-private-hire-vehicles-for-disabled-users/access-to-taxis-and-private-hire-vehicles-for-disabled-users--2
# - Gemini Notebook (formerly NotebookLM; help centre is "Gemini Notebook Help"), Flashcards and Quizzes:
#   upload sources to a notebook, in the Studio panel select Flashcards or Quizzes; customise difficulty
#   (easy, medium, hard) and a prompt for focus: https://support.google.com/gemininotebook/answer/16958963?hl=en
#   (Rename itself confirmed by welders.py on 2026-12-10 via
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/ ; that page
#   could not be opened in this run.)
# - Google Sheets SUMIF: "Returns a conditional sum across a range", SUMIF(range, criterion, [sum_range]):
#   https://support.google.com/docs/answer/3093583?hl=en
#
# Fact-check pass (independent, 2026-12-11), all pages re-opened:
# - Temporary Chat (not in history, not used to improve models, copy kept up to 30 days):
#   https://help.openai.com/en/articles/8914046-temporary-chat-faq  (verified 2026-12-11)
# - Claude incognito (not in chat history or memory, not used for training, retained 30 days by default):
#   https://support.claude.com/en/articles/12260368-use-incognito-chats  (verified 2026-12-11)
# - Translate typed text + Listen icon: https://support.google.com/translate/answer/6142478  (verified 2026-12-11)
# - Live translate Conversation mode, "Take turns speaking", plays aloud:
#   https://support.google.com/translate/answer/6142474  (verified 2026-12-11)
# - gov.uk taxis and minicabs: against the law to refuse for disability or assistance dog; help getting
#   in and out; exemptions; wheelchair-accessible taxis only in some areas, ask the council licensing office:
#   https://www.gov.uk/transport-disabled/taxis-and-minicabs  (verified 2026-12-11)
# - DfT guidance: statutory part (paras 3.1-6.1) applies to licensing authorities in England, Wales and
#   Scotland (hence "Great Britain"); covers assistance dogs, wheelchair users, getting in and out; licensing
#   authority issues exemption certificates: URL above  (verified 2026-12-11)
# - Rename: "Today, we're renaming NotebookLM to Gemini Notebook" (16 July 2026):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/  (verified 2026-12-11)
# - Gemini Notebook Studio panel, Flashcards/Quizzes, difficulty and focus prompt:
#   https://support.google.com/gemininotebook/answer/16958963  (verified 2026-12-11)
# - Gemini Notebook sources include web URLs (text of the page) and pasted text:
#   https://support.google.com/gemininotebook/answer/16215270  (verified 2026-12-11)
# - SUMIF: https://support.google.com/docs/answer/3093583  (verified 2026-12-11)
# - Local knowledge tests: DfT best practice guidance (England) says authorities should require a
#   topographical test for taxi drivers but not for private hire drivers, so the script no longer says
#   "the council's" test for a private hire firm's driver; "licensing authority" used instead of "council":
#   https://www.gov.uk/government/publications/taxi-and-private-hire-vehicle-licensing-best-practice-guidance/taxi-and-private-hire-vehicle-licensing-best-practice-guidance-for-licensing-authorities-in-england
#   (verified 2026-12-11)
# - Live translate beat changed from "car stopped" to "parked with the engine off" (stopped in traffic is
#   still driving; channel rule is engine off).
#
# Not used (could not verify or not suitable):
# - Offline live translate: Google's page says offline live translation is only on some Pixel phones, too
#   narrow for the script; no offline claim made.
# - Any fine, penalty or licence consequence figure from gov.uk (no figures, and no legal advice).
# - Whether Gemini Notebook accepts web links as sources (not confirmed on the page read), so the script
#   only says she added the official pages as sources. (Fact-check 2026-12-11: web URLs are a supported
#   source type, see answer/16215270 below.)

CHANNEL = "AI for Every Job"
PRESENTER = "taxi_driver"
VOICE = "af_heart"
EPISODE = "AI for Taxi and Private Hire Drivers in 2026"

SCENES = [
    dict(kind="title", title="AI for Taxi Drivers", year="2026",
         sub="Seven passengers. One rule: park up first.",
         beats=[
             dict(say="If you drive a taxi or a private hire car, your week is full of people: regulars, early flights, visitors, lost phones. AI can help with the words around them."),
             dict(say="I'm Defne, and I drive for Quillbridge Cars. Today I'll walk you through seven passengers from one of my weeks, and what I did about each one afterwards."),
             dict(say="But first, the sign on our rest room wall: park up first. I never use a phone or AI app while driving, not even hands-free. Engine off, then the phone."),
         ]),
    dict(kind="cards", num="01", title="The Tuesday regular",
         beats=[
             dict(say="Passenger one: Mrs Ellis, an account customer I take to her bowling club every Tuesday. This week the firm changed its booking times, and she needed a polite message."),
             dict(card=("A message to a regular", "Describe the change; no name, address or phone number"),
                  tts="In the rest room, I asked an assistant like Chat G P T: write a short, warm message telling a regular customer that bookings now close earlier, and why. I left her details out.",
                  say="In the rest room, I asked an assistant like ChatGPT: write a short, warm message telling a regular customer that bookings now close earlier, and why. I left her details out."),
             dict(card=("A note to the dispatcher", "Your rough version in; short, polite, one clear ask out"),
                  say="Then a note to Bilal on the dispatch desk. I typed my rough version and asked: make this shorter and polite, with one clear question at the end."),
             # source: https://help.openai.com/en/articles/8914046-temporary-chat-faq
             # source: https://support.claude.com/en/articles/12260368-use-incognito-chats
             dict(card=("Temporary and incognito chats", "Kept out of your history, but still stored for a while"),
                  tts="Chat G P T has Temporary Chat and Claude has incognito chats, which stay out of your chat history. They're still stored for a while, so passenger details stay out anyway.",
                  say="ChatGPT has Temporary Chat and Claude has incognito chats, which stay out of your chat history. They're still stored for a while, so passenger details stay out anyway."),
         ]),
    dict(kind="cards", num="02", title="The early flight",
         beats=[
             dict(tts="Passenger two: a family catching a six A M flight. Airports can change their pick up and drop off areas, so the night before, at home, I read up.",
                  say="Passenger two: a family catching a 6 a.m. flight. Airports can change their pick-up and drop-off areas, so the night before, at home, I read up."),
             dict(card=("Read the airport's own pages", "Drop-off, pick-up and waiting areas, from the source"),
                  say="Start with the airport's own website, not a chatbot's memory. Find the pages on drop off, pick up, and where drivers can wait. They're the real answer."),
             dict(card=("Turn it into a checklist", "Paste the page text; ask for a short driver's checklist"),
                  tts="Then I pasted that page text into Claude and asked: turn this into a short checklist for a driver doing an early drop off. Easier at five A M.",
                  say="Then I pasted that page text into Claude and asked: turn this into a short checklist for a driver doing an early drop off. Easier at 5 a.m."),
             dict(card=("Check it against the page", "If they differ, the airport's page wins"),
                  say="I checked every line against the original page. AI can mix up terminals or add rules that aren't there. If anything differs, the airport's page wins."),
         ]),
    dict(kind="cards", num="03", title="A visitor from Porto",
         beats=[
             dict(say="Passenger three: a visitor from Porto with very little English, going to a hotel I didn't recognise from her pronunciation. We sorted it before I set off."),
             # source: https://support.google.com/translate/answer/6142478
             dict(card=("Let them type it, parked", "Google Translate: they type, tap Listen to hear it"),
                  say="Still parked at the pick up, I opened Google Translate, chose Portuguese, and handed her the phone to type the address. Tap Listen, and it reads the translation aloud."),
             # source: https://support.google.com/translate/answer/6142474
             dict(card=("Live translate, parked up", "Conversation mode: take turns speaking"),
                  say="For a longer chat, the app's live translate has a conversation mode where you take turns speaking. I only use it parked with the engine off, never once we are moving."),
             dict(card=("Learn a few phrases", "Day off: hello, seat belt, we have arrived"),
                  say="On my day off I asked an assistant for friendly phrases in Portuguese, Polish and Romanian, with how to say them. Then I checked them with speakers I trust."),
         ]),
    dict(kind="cards", num="04", title="Mr Hollis and Juniper",
         beats=[
             dict(say="Passenger four: Mr Hollis and Juniper, his guide dog. I've always carried assistance dogs, but I realised I had never actually read the official guidance myself."),
             # source: https://www.gov.uk/transport-disabled/taxis-and-minicabs
             dict(card=("Read the official page", "gov.uk: disabled passengers in taxis and minicabs"),
                  tts="In Great Britain, gov dot U K says it's against the law for drivers to refuse a journey because of a disability, or because the passenger has an assistance dog.",
                  say="In Great Britain, gov.uk says it's against the law for drivers to refuse a journey because of a disability, or because the passenger has an assistance dog."),
             # source: https://support.google.com/gemininotebook/answer/16958963
             dict(card=("Quiz yourself on it", "Gemini Notebook: official pages as sources, then a quiz"),
                  tts="I added that page and the government's statutory guidance to Gemini Notebook, the tool that used to be called Notebook L M, and asked for a quiz from those sources.",
                  say="I added that page and the government's statutory guidance to Gemini Notebook, the tool that used to be called NotebookLM, and asked for a quiz from those sources."),
             dict(card=("Your licensing office decides", "Local rules, exemptions and your licence: ask them"),
                  say="The guidance also covers wheelchair users and help getting in and out. Local rules differ, so anything about exemptions or your licence goes to your licensing authority, not a chatbot."),
         ]),
    dict(kind="cards", num="05", title="The phone left behind",
         beats=[
             dict(say="Passenger five left a phone on the back seat after a Friday night out. It happens a lot, and the firm had no standard reply, so I wrote one."),
             dict(card=("A lost property template", "Gaps in brackets: item, date, where to collect"),
                  say="On my break I asked: write a short, friendly message for a passenger who has lost an item in a taxi, with gaps in square brackets for the item, date and collection point."),
             dict(card=("Follow the firm's process", "Log it, hand it in, the office replies"),
                  say="A template only works inside the firm's own process. At Quillbridge, found items are logged and handed in to the office, and the office replies, not me from my own phone."),
             dict(card=("Only the blank goes in", "Fill the gaps yourself, outside the AI tool"),
                  say="I never paste a passenger's name, number or pick up address into an assistant. The office fills in the gaps in our own system. The AI only ever sees the blank template."),
         ]),
    dict(kind="cards", num="06", title="Jonah's test",
         beats=[
             dict(say="Passenger six wasn't a fare at all. Jonah, our newest driver, is revising for his local knowledge test, and asked me how I would use AI to study."),
             # source: https://support.google.com/gemininotebook/answer/16958963
             dict(card=("Flashcards from your notes", "Gemini Notebook: Studio panel, then Flashcards"),
                  say="Put your own notes and the official study materials into Gemini Notebook, open the Studio panel and choose Flashcards. You can set the difficulty and say what to focus on."),
             dict(card=("Then try a quiz", "Built from your sources, so check your sources"),
                  say="Then try Quizzes. The questions come from your sources, so if your notes have a road wrong, the quiz will too. Check anything odd against the official map or materials."),
             dict(card=("The authority sets the test", "Licensing rules come from them, not a chatbot"),
                  say="And don't ask a chatbot what is on the test or how it's marked. Your licensing authority sets the rules for licences and tests, so their pages and staff are the source."),
         ]),
    dict(kind="cards", num="07", title="The last passenger: me",
         beats=[
             dict(say="Passenger seven is me. At the end of each week I keep a simple log of fuel, car washes and other costs, so my accountant isn't handed a shoebox of receipts."),
             dict(card=("Build a simple log", "Date, category, amount, note: one row per receipt"),
                  say="I asked an assistant to suggest columns for a simple expenses log in Google Sheets. It gave me date, category, amount and a note. Simple enough to keep up."),
             # source: https://support.google.com/docs/answer/3093583
             dict(card=("Ask for the formula", "SUMIF totals one category in Google Sheets"),
                  tts="Then I asked how to total each category. It suggested the sum if function, which adds up only the rows that match a condition. I checked one total by hand.",
                  say="Then I asked how to total each category. It suggested the SUMIF function, which adds up only the rows that match a condition. I checked one total by hand."),
             dict(card=("Tax goes to an accountant", "AI helps with formulas, not with what to claim"),
                  say="What I don't ask AI is what I can claim, or anything about tax. That goes to my accountant. Insurance questions go to my insurer."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="So here are three rules from the Quillbridge rest room wall. They work for any driver, at any firm, whichever AI app you prefer to use."),
             dict(card=("1   Park up first", "Engine off before any phone or AI app, no exceptions"),
                  say="Rule one: park up first. Never use a phone, voice assistant or AI app while driving, hands-free or not. Stop somewhere safe and legal, engine off, and then use it."),
             dict(card=("2   Passengers stay private", "No names, numbers, addresses or pick-up history"),
                  say="Rule two: passengers stay private. Names, phone numbers, addresses and pick up history never go into general AI tools. Use templates with gaps, and keep details in your firm's system."),
             dict(card=("3   The right source decides", "Licensing office, insurer, accountant, official pages"),
                  say="Rule three: the right source decides. Licensing comes from your licensing authority, insurance from your insurer, tax from an accountant, and facts from official pages. AI only helps with the words."),
         ]),
    dict(kind="title", title="Park up, then start", year="",
         sub="Pick one passenger from this video and try it this week.",
         beats=[
             dict(say="You don't need all seven at once. Pick one, maybe the lost property template or a few phrases in another language, and try it on your next day off."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
