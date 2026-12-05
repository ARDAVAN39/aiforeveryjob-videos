"""Episode: AI for Travel Agents in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one family trip told as the lines of an airport departures board, from Check-in to Landed.
#   Made-up agent Daniel works at a made-up small high-street agency, Bramblegate Travel. The trip: a
#   made-up three-generation family holiday for Frank Brennan's seventieth birthday (organised by his
#   daughter Siobhan; seven people, two children, Frank walks with a stick), four nights in Lisbon and six
#   on the Algarve. Chapters are board statuses: Check-in (the enquiry), Scheduled (itinerary drafting),
#   Go to gate (research and verification workflow), Final call (documents: deliberately AI steps back),
#   Boarding (travel pack and client messages), Delayed (disruption), Landed (follow-up, admin, learning).
#   Name check: a web search for "Bramblegate Travel" (2026-12-05) found no business of that name (only an
#   unrelated "Briggate Travel"). All people are made up: Daniel, Frank, Siobhan.
#   Different from recent structures (seven readers, one job stage by stage, room by room, built like a
#   song/agenda, month by month, countdown, seven things the help desk says, phases of a flight).
#   Scope (queue note): itinerary drafting, client messages, research workflow and admin. Entry rules,
#   prices and availability are checked with official and supplier sources. AI never decides visa, entry,
#   passport or health-entry requirements; those come from the destination's official government site, the
#   traveller's own government travel advice and the airline. No legal, visa, insurance or financial
#   advice; passenger rights and compensation go to the airline and the official regulator. Prices,
#   availability and rebooking only from the GDS, booking systems and suppliers. No passport numbers or
#   client personal data in public tools; company-approved tools only. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-05):
# - ChatGPT file uploads: documents (DOCX, PDF, TXT) can be uploaded on Free and paid plans and you ask
#   about them; on most plans retrieval is text-based, so images in documents may be missed:
#   https://help.openai.com/en/articles/8555545-uploading-files-and-audio-to-chatgpt
# - Claude Projects: "Upload relevant documents, text files, or code snippets" to the project knowledge;
#   "Set project instructions" apply to every chat in the project; "Projects are available to all users,
#   including those with free Claude accounts": https://support.claude.com/en/articles/9519177
# - Copilot in Outlook: "Summary by Copilot" (or "Summarize") at the top of an email thread; "Copilot will
#   scan the thread to look for key points and create a summary for you":
#   https://support.microsoft.com/en-us/outlook/copilot-pages/summarize-an-email-thread-with-copilot-in-outlook
#   Needs a Microsoft Copilot (work) licence (hence "With a Copilot licence"):
#   https://support.microsoft.com/en-US/Outlook/frequently-asked-questions-about-copilot-in-outlook
# - GDS: links airlines, hotels and rail with agencies to search availability and book:
#   https://amadeus.com/en/travel-glossary/gds
# - Gemini in Gmail, Help me write: drafts a new email from a prompt or refines a draft; refine options
#   Formalize, Friendly, Shorten. Workspace / Google AI plans in supported languages worldwide; personal
#   accounts US only (hence "if your agency uses Google Workspace"):
#   https://support.google.com/mail/answer/13955415
# - GOV.UK foreign travel advice has per-country "Entry requirements" pages, e.g.
#   https://gov.uk/foreign-travel-advice/portugal/entry-requirements (fetched in fact-check 2026-12-05).
#
# Not used: travel-industry AI features (GDS vendors) were not verified, so none are named.

CHANNEL = "AI for Every Job"
PRESENTER = "travel_agent"
VOICE = "am_michael"
EPISODE = "AI for Travel Agents in 2026"

SCENES = [
    dict(kind="title", title="AI for Travel Agents", year="2026",
         sub="Enquiry. Itinerary. Checks. Travel pack. Delays. Follow-up.",
         beats=[
             dict(say="If you plan trips for a living, the job is not just finding flights. It's questions, drafts, checks, changes and endless messages. AI can carry some of that."),
             dict(say="I'm Daniel, from Bramblegate Travel, a small high-street agency. Today we follow one trip: Frank's seventieth birthday, three generations of his family, Lisbon and then the Algarve."),
             dict(say="Each chapter is a line on the departures board, from check-in to landed. And we'll be clear about what AI must never decide for you. Let's open the file."),
         ]),
    dict(kind="cards", num="01", title="Check-in: the enquiry",
         beats=[
             dict(say="Check-in: the enquiry. Frank's daughter Siobhan sends a long email on a Sunday night. Seven people, two children, Frank walks with a stick, and everyone wants something different."),
             dict(card=("Turn chaos into a brief", "Paste the email, get must-haves and open questions"),
                  say="Paste her email, with surnames and contact details removed, and ask: turn this into a trip brief. List the must-haves, the nice-to-haves, and what I still need to know."),
             dict(card=("The questions you forgot", "Ask what a careful agent would check next"),
                  say="Then ask: what would a careful travel agent ask next? It might flag the children's ages on the travel dates, or how far Frank can comfortably walk."),
             dict(card=("Your reply, your voice", "Warm and short, read and sent by you"),
                  say="Ask for a friendly reply that confirms what you heard and asks five questions at most. Read it, make it sound like you, and send it yourself."),
         ]),
    dict(kind="cards", num="02", title="Scheduled: the itinerary",
         beats=[
             dict(say="Scheduled: the itinerary. Now the fun part: a first draft the whole family can react to and argue about, before you hold a single room."),
             dict(card=("Day-by-day draft", "Pace, rest days and travel time between places"),
                  say="Give it the brief and say: draft four nights in Lisbon and six on the Algarve, with gentle mornings, short walks, and one full rest day."),
             dict(card=("A Claude Project for style", "Your itinerary template and house style in every draft"),
                  say="In Claude, a Project holds files and instructions. Upload your agency's itinerary template and house style, so every draft starts in your format and voice."),
             dict(card=("Three versions to compare", "Relaxed, balanced or busy: let the family choose"),
                  say="Then ask for three versions: relaxed, balanced and busy, each with one line on who it suits. Families argue less when they can point at a choice."),
             dict(tip="An AI draft is not a quote. Prices and availability come from your booking systems.",
                  say="But an AI draft is not a quote. It may invent a hotel or a train that doesn't run. Prices and availability come only from your booking systems and suppliers."),
         ]),
    dict(kind="cards", num="03", title="Go to gate: the checks",
         beats=[
             dict(say="Go to gate: the checks. This is your research workflow. The draft looks lovely. Now every line of it has to be proven by a real source."),
             dict(card=("Make a checklist", "Every hotel, transfer and timing becomes a line to verify"),
                  say="Ask: turn this itinerary into a checklist of everything I must verify, and who to ask about each one. Lifts and step-free rooms, transfer times, opening days."),
             dict(card=("Read the long PDFs", "Upload a fact sheet, then find the line yourself"),
                  tts="In Chat G P T you can upload a hotel's P D F fact sheet and ask: does it mention step-free rooms? Then find that line and read it yourself.",
                  say="In ChatGPT you can upload a hotel's PDF fact sheet and ask: does it mention step-free rooms? Then find that line and read it yourself."),
             dict(card=("Ask the hotel directly", "Accessibility needs confirmed in writing"),
                  say="For Frank, a lift and a walk-in shower matter more than a view. Ask the hotel directly and get it in writing. A chatbot's yes is not a confirmation."),
         ]),
    dict(kind="cards", num="04", title="Final call: documents",
         beats=[
             dict(say="Final call: documents. This is where AI steps back. Passports, visas, entry rules and health requirements change often, and they are never something to guess."),
             dict(card=("Official sources only", "Entry rules from government sites and the airline"),
                  tts="Entry rules come from the destination's official government site, the traveller's own government travel advice, and the airline. In the UK, that's G O V dot U K travel advice.",
                  say="Entry rules come from the destination's official government site, the traveller's own government travel advice, and the airline. In the UK, that's GOV.UK travel advice."),
             dict(card=("Reminders, not rulings", "AI writes the reminder; it never says who needs a visa"),
                  say="AI can write a clear reminder: please check your passport and entry rules, and here are the official links. But never let it tell anyone whether they need a visa."),
             dict(card=("Passports stay out", "No passport numbers or personal data in public tools"),
                  say="And never paste passport numbers, dates of birth or health details into a public chatbot. Client data stays in your booking system and tools your agency approves."),
             dict(tip="What a policy covers comes from the insurer. No insurance or money advice from AI.",
                  say="Same with travel insurance. What a policy covers comes from the insurer's documents. Insurance and money questions go to the insurer or a qualified adviser."),
         ]),
    dict(kind="cards", num="05", title="Boarding: the travel pack",
         beats=[
             dict(say="Boarding: the travel pack. Everything is confirmed. Now seven people need one clear document, instead of the same question asked again and again in the group chat."),
             dict(card=("A pack for every age", "Confirmed details in, plain-language pack out"),
                  say="Paste the confirmed details from your booking system, without passport data, and ask for a travel pack: day by day, check-in times, transfer contacts and a packing list."),
             dict(card=("Check every time and date", "Compare each line with the confirmations"),
                  say="Then check every line against the confirmations. AI can swap days, mix up time zones, or turn an evening flight into a morning one, and still sound sure."),
             dict(card=("Copilot  ·  Gemini", "Outlook summarises threads; Gmail's Help me write drafts"),
                  say="The thread has forty messages. With a Copilot licence, Outlook's Summary by Copilot pulls out the key points. If your agency uses Google Workspace, Help me write in Gmail drafts the update."),
         ]),
    dict(kind="cards", num="06", title="Delayed: the disruption",
         beats=[
             dict(say="Delayed: the disruption. Day one, six in the morning. The Lisbon flight is delayed and the family is at the airport. Now speed matters, and so does calm."),
             dict(card=("Options come from systems", "Rebooking and seats from the airline and your GDS"),
                  tts="Rebooking options and seats come from the airline and your G D S, your booking system. A chatbot doesn't know what is actually available right now, so you search there.",
                  say="Rebooking options and seats come from the airline and your GDS, your booking system. A chatbot doesn't know what is actually available right now, so you search there."),
             dict(card=("The calm update", "What we know, what we're doing, next update when"),
                  say="Next, ask for a short update for Siobhan: what we know, what we're doing, and when we'll message next. No promises the airline hasn't made."),
             dict(card=("Knock-on checklist", "Transfers, check-in and bookings to rearrange"),
                  say="Then ask: if the flight lands four hours late, what else in this itinerary is affected? The transfer, the hotel check-in, a dinner booking. You call each one."),
             dict(tip="Passenger rights and compensation: the airline and the official regulator.",
                  say="If the family asks about compensation or their rights, don't let AI answer. Point them to the airline and to the official regulator's own guidance for their flight."),
         ]),
    dict(kind="cards", num="07", title="Landed: follow-up & admin",
         beats=[
             dict(say="Landed: follow-up and admin. Frank is home with a tan and a hundred photos. The trip is over, but the agency work isn't quite finished."),
             dict(card=("Welcome-home message", "Personal thanks and one feedback question"),
                  say="Ask for a welcome-home email that mentions the birthday dinner and asks one question: what should we do differently next time? Then add a line only you could write."),
             dict(card=("Notes for next time", "Sort feedback, then save it in your client system"),
                  say="When Siobhan replies, ask AI to sort her feedback into likes, dislikes and needs. Then save the notes in your agency's client system, not in a chat history."),
             dict(card=("Learn a new destination", "Quiz yourself, then check with official training"),
                  say="And keep learning. Ask: quiz me on the regions of Portugal, one question at a time. Then check what you learned against tourist board and supplier training."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before you go, three rules from Bramblegate Travel. They're on a card next to the desk phone, and every new agent learns them on day one."),
             dict(card=("1   Systems set the price", "Prices and availability only from suppliers and the GDS"),
                  say="Rule one: systems set the price. Prices, availability and schedules come only from your booking systems and suppliers. An AI draft is just an idea until it's confirmed."),
             dict(card=("2   Check official sources", "Entry, visa and health rules from government and airline"),
                  say="Rule two: check official sources. Passports, visas, entry and health requirements come from government sites and the airline. No visa, legal, insurance or money advice from a chatbot."),
             dict(card=("3   Guard the client", "Personal data only in company-approved tools"),
                  say="Rule three: guard the client. Passport numbers, birthdays, health needs and payment details stay in your booking system and approved tools. Never in a public chatbot."),
         ]),
    dict(kind="title", title="Your next departure", year="",
         sub="Pick one step from this video and try it on your next booking.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one step, maybe the trip brief or the travel pack, and try it on your next enquiry."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
