"""Episode: AI for Tour Guides in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one walking tour, stop by stop. Made-up walking-tour guide Noor (woman, mid-thirties) runs small
#   walking tours of the old town and harbour of a made-up town, Corrowby, for her made-up company
#   Corrowby Story Walks. The episode follows one winter afternoon tour; each card scene is a stop on the
#   route card (Meeting point, Clock tower, Old bridge, Market square, The steps, Harbour café, End of the
#   tour), and each stop introduces one part of the guide's work where AI helps. Recurring made-up people:
#   the Adeyemi family (parents and two children, visiting from abroad), Ruth (a guest who uses a
#   wheelchair) and Tomasz (a fellow guide). No real people.
#   Name check: web searches for "Corrowby" and "Corrowby Story Walks" (2026-12-08) found no place or
#   business of that name (only the real villages Borrowby, North Yorkshire, and Barrowby, Lincolnshire).
#   Different from earlier structures (in-service questions, departures board, a manager's week, day shift,
#   room by room, countdown): the stops of one guided walk, told first person by the presenter.
#   Scope (queue note): route research, story scripts, multilingual phrases, bookings admin and reviews.
#   Every historical fact checked against reliable sources (archives, museum, local history society,
#   primary sources); AI only finds leads and questions. Legends labelled as legends. Safety, permits and
#   closures from the council and official sources only. Guest personal data (names, contacts, access or
#   medical needs) only in the booking system and approved tools. Reviews never faked or incentivised.
#   Guest photos only with permission. No legal, insurance, tax or financial advice. No prices,
#   statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-08):
# - Bókun AI page: "AI booking agent" drafts bookings from pasted messages, forwarded emails, screenshots
#   or speech; "You always confirm" (nothing is booked until you click complete). "AI Descriptions"
#   generates or rewrites product descriptions (shorter, warmer, clearer, different tone):
#   https://www.bokun.io/ai
# - Gemini Notebook: "Chat with your notebook to get grounded information based on your sources", "clear
#   in-line citations"; sources include PDFs, websites, YouTube videos, audio files, Google Docs/Slides:
#   https://support.google.com/gemininotebook/answer/16164461?hl=en
#   Chat help: "Chat responses in Gemini Notebook only use data from your sources", quotes as citations
#   (it also has agentic web search, so the script says "based on", not "only"):
#   https://support.google.com/gemininotebook/answer/16179559?hl=en
#   Rename from NotebookLM, blog post "NotebookLM is now Gemini Notebook" (confirmed by search 2026-12-08;
#   also workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# - Google Translate Practice tab (limited beta, select countries, Android and iOS): listening and speaking activities
#   tailored to your level with AI; scenarios such as traveling or work; English speakers can learn
#   French, German, Portuguese or Spanish; "Generative AI is experimental and can be inaccurate":
#   https://support.google.com/translate/answer/16475590?hl=en
# - GetYourGuide Supplier Portal review replies: "Optimize" button, "AI can help rewrite replies to align
#   with content guidelines"; advice to stay professional, show empathy, be honest, avoid personal or
#   booking details; replies can't be edited after submission:
#   https://supply.getyourguide.support/hc/en-us/articles/23135372019869-Replying-to-customer-reviews-in-the-Supplier-Portal
# - GetYourGuide AI review summaries: bullet points of common issues and what customers enjoy, with
#   recommendations, under Performance > Reviews:
#   https://supply.getyourguide.support/hc/en-us/articles/26509819983645-Understanding-Review-Summaries-to-improve-your-products
# - GetYourGuide AI Content Creator for new English listings ("Use AI"); review and edit each section:
#   https://supply.getyourguide.support/hc/en-us/articles/22030829836829-Using-the-AI-Content-Creator-for-your-product-listings
# - Tripadvisor review guidelines: "against our guidelines to offer or promise anything in exchange for any
#   reviews, irrespective of rating"; people affiliated with a business may not review it or suggest
#   wording: https://www.tripadvisor.com/Trust-lvBd3L1aU38Y.html
#
# Not used: ChatGPT voice mode (help page could not be fetched), Canva Magic Write (help page could not be
#   fetched), Tripadvisor AI review responses (no owner-facing AI reply feature found on Tripadvisor's own
#   site), FareHarbor and Rezdy AI features (not checked), Google Maps wheelchair routes (vendor page is
#   about transit routes, not walking tours).

CHANNEL = "AI for Every Job"
PRESENTER = "tour_guide"
VOICE = "af_heart"
EPISODE = "AI for Tour Guides in 2026"

SCENES = [
    dict(kind="title", title="AI for Tour Guides", year="2026",
         sub="One walking tour. Seven stops. One helper in my pocket.",
         beats=[
             dict(say="Hi, I'm Noor. I run Corrowby Story Walks, small walking tours of the old town and the harbour. The town, my company, my guests and I are all made up."),
             dict(say="Today you're joining one winter afternoon tour, stop by stop. At every stop, I'll show you one part of a guide's job where AI genuinely helps, and where it doesn't.",
                  tts="Today you're joining one winter afternoon tour, stop by stop. At every stop, I'll show you one part of a guide's job where A I genuinely helps, and where it doesn't."),
             dict(say="One note first: no legal, insurance or money advice here. Permits and safety rules come from your council and official bodies, and history comes from real sources."),
         ]),
    dict(kind="cards", num="01", title="Stop 1: Meeting point",
         beats=[
             dict(say="We meet under the MEET HERE sign by the clock tower. But my tour really started two days earlier, at home, with bookings and messages."),
             dict(card=("Bókun's AI booking agent", "Drafts a booking from an email; you confirm it"),
                  say="My booking system is where guest details live. Bókun, for example, has an AI booking agent that drafts a booking from a forwarded email. Nothing is booked until you confirm.",
                  tts="My booking system is where guest details live. Bo-koon, for example, has an A I booking agent that drafts a booking from a forwarded email. Nothing is booked until you confirm."),
             dict(card=("The pre-tour message", "Where to meet, what to wear, how long it lasts"),
                  say="Then I write one template with a chatbot: write a warm, short pre-tour message. Where to meet, what to wear in winter, how long we walk, and who to call if you're late."),
             dict(card=("Guest details stay put", "Names, contacts and needs only in the booking system"),
                  say="That template has no names in it. Guest names, phone numbers and access or medical needs stay in the booking system and approved tools. They never go into a public chatbot."),
         ]),
    dict(kind="cards", num="02", title="Stop 2: The clock tower",
         beats=[
             dict(say="First stop, the clock tower. Guests often ask how old it is. This is exactly where a chatbot can make a guide look foolish, fast."),
             dict(card=("Leads, never the source", "AI can confidently get dates and names wrong"),
                  say="AI chatbots can sound certain about history and still be wrong, inventing a date, a builder or a quote. So I only ask it for leads: what should I research about a town clock tower?",
                  tts="A I chatbots can sound certain about history and still be wrong, inventing a date, a builder or a quote. So I only ask it for leads: what should I research about a town clock tower?"),
             dict(card=("Gemini Notebook", "Answers from sources you upload, with citations"),
                  say="Gemini Notebook, which used to be called NotebookLM, answers questions based on sources you upload, with citations. I add my archive notes, then check each citation.",
                  tts="Gemini Notebook, which used to be called Notebook L M, answers questions based on sources you upload, with citations. I add my archive notes, then check each citation."),
             dict(card=("Check it at the archive", "Museum, local history society, original records"),
                  say="Every date and name is checked against the town archive, the museum, the local history society or an original record. If I can't confirm it, I don't say it."),
         ]),
    dict(kind="cards", num="03", title="Stop 3: The old bridge",
         beats=[
             dict(say="Next, the old bridge over the river. It's my favourite story, and for years it was also my longest. My guests' cold feet told me so."),
             dict(card=("Your notes, your voice", "Paste your checked facts; ask for a spoken draft"),
                  say="I paste in my own checked notes and ask: turn this into a story I can tell aloud, with short sentences and one moment of suspense. Then I rewrite it in my words."),
             dict(card=("Cut it to three minutes", "Ask for a shorter version that keeps the best line"),
                  say="Then I ask: cut this to about three minutes spoken, and keep the line about the flood. Then I time it, telling it aloud on the bridge itself."),
             dict(card=("Legends labelled as legends", "Say \"the story goes\" when it can't be proven"),
                  say="The bridge has a ghost legend too. I tell it, but I say clearly that it's a legend, not history. And I check the draft never turns a legend into a fact."),
         ]),
    dict(kind="cards", num="04", title="Stop 4: The market square",
         beats=[
             dict(say="In the market square I greet the Adeyemi family properly. They're visiting from abroad with two children, and I like to welcome guests in their own language."),
             dict(card=("Google Translate Practice", "Speaking and listening practice, limited beta"),
                  say="Google Translate has a Practice tab, in a limited beta, with AI speaking and listening activities. English speakers can learn French, German, Portuguese or Spanish. I practise my tour phrases out loud.",
                  tts="Google Translate has a Practice tab, in a limited beta, with A I speaking and listening activities. English speakers can learn French, German, Portuguese or Spanish. I practise my tour phrases out loud."),
             dict(card=("A phrase card per language", "Welcome, stay together, mind the step, thank you"),
                  say="I also ask a chatbot for a short phrase card: welcome, please stay together, mind the step, thank you for coming. Then a fluent speaker checks it, because tone and politeness matter."),
             dict(card=("Safety words: approved only", "Emergency info uses checked translations"),
                  say="Anything about safety, like what to do if we get separated, uses translations that a fluent speaker or official source has checked. A machine translation alone isn't good enough for that."),
         ]),
    dict(kind="cards", num="05", title="Stop 5: The steps",
         beats=[
             dict(say="Then come the harbour steps, steep and slippery in winter. Ruth, who uses a wheelchair, is with us today, so we take the step-free way down instead, which I planned in advance."),
             dict(card=("Plan the step-free route", "AI drafts the questions; you walk it yourself"),
                  say="I asked a chatbot: what should I check when planning a step-free alternative for a walking tour? It listed kerbs, slopes, surfaces and benches. Then I walked the route myself."),
             dict(card=("A rain plan, ready", "Covered stops and a shorter loop if it pours"),
                  say="I also keep a rain plan. I describe my route and ask: suggest covered places to pause and a shorter loop if the weather turns. Then I check each one is open."),
             dict(card=("Permits from the council", "Closures and safety rules from official sources"),
                  say="But permits, road closures, group size rules and harbour safety come only from the council and official bodies. A chatbot's answer about local rules is just a guess."),
         ]),
    dict(kind="cards", num="06", title="Stop 6: Harbour café",
         beats=[
             dict(say="Halfway, we warm up in the harbour café. While the children drink hot chocolate, my fellow guide Tomasz texts about last week's reviews. Reviews matter a lot in this job."),
             dict(card=("GetYourGuide's Optimize", "AI helps a reply follow the content guidelines"),
                  say="If you sell through GetYourGuide, its Supplier Portal has an Optimize button that uses AI to help a review reply follow its guidelines. I keep replies honest, kind and free of booking details.",
                  tts="If you sell through Get Your Guide, its Supplier Portal has an Optimize button that uses A I to help a review reply follow its guidelines. I keep replies honest, kind and free of booking details."),
             dict(card=("Learn from the pattern", "AI review summaries show what to fix and keep"),
                  say="GetYourGuide also shows suppliers AI review summaries: common problems and what guests enjoy. Mine said the start was hard to find, so I added a meeting point photo.",
                  tts="Get Your Guide also shows suppliers A I review summaries: common problems and what guests enjoy. Mine said the start was hard to find, so I added a meeting point photo."),
             dict(card=("Never fake or buy reviews", "No incentives, no reviews written for guests"),
                  say="One firm line: never fake a review, never write one for a guest, and never offer anything in exchange. Tripadvisor's guidelines forbid incentives for reviews, whatever the rating."),
         ]),
    dict(kind="cards", num="07", title="Stop 7: End of the tour",
         beats=[
             dict(say="We finish back by the harbour wall as the lights come on. The tour ends here for my guests, but I still have a little work tonight."),
             dict(card=("Listings that sound like you", "AI drafts the description; you correct every line"),
                  say="For my listings, Bókun's AI Descriptions can draft or rewrite a tour description, and GetYourGuide has an AI Content Creator for new listings. I read every line and fix anything untrue.",
                  tts="For my listings, Bo-koon's A I Descriptions can draft or rewrite a tour description, and Get Your Guide has an A I Content Creator for new listings. I read every line and fix anything untrue."),
             dict(card=("Photos only with permission", "Ask before you post a guest's face"),
                  say="For social posts I ask for three caption ideas about a winter harbour walk. But I only post photos of guests who have said yes, and no child without a parent's permission."),
             dict(card=("Thank-you email and learning", "A short follow-up, then quiz yourself on facts"),
                  say="Finally, a short thank-you email from my template, sent from my booking system. Then I quiz myself on tomorrow's stories, using the checked notes in my Gemini Notebook."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before you go, here are the three rules printed on the back of my route card. They work with any tool, on any route, in any town."),
             dict(card=("1   Check every fact", "Archives and real sources; legends called legends"),
                  say="Rule one: check every fact. AI can find leads, but every date, name and story is checked against archives, museums or original records. Legends are always called legends.",
                  tts="Rule one: check every fact. A I can find leads, but every date, name and story is checked against archives, museums or original records. Legends are always called legends."),
             dict(card=("2   Official rules first", "Permits, closures and rules from the council"),
                  say="Rule two: safety and permits come from official sources. Your council and the relevant authorities decide the rules. For legal or insurance questions, ask a qualified professional, never a chatbot."),
             dict(card=("3   Protect your guests", "Their data in trusted tools; honest reviews only"),
                  say="Rule three: protect your guests. Their details stay in your booking system and trusted tools, photos need permission, and reviews are always genuine. Trust brings people back."),
         ]),
    dict(kind="title", title="Thanks for walking with me", year="",
         sub="Pick one stop and try it on your next tour.",
         beats=[
             dict(say="You don't need all seven stops at once. Pick one, maybe a phrase card or a tighter story, check it's allowed where you work, and try it on your next tour."),
             dict(say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
