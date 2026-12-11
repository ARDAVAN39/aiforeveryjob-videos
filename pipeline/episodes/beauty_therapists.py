"""Episode: AI for Beauticians and Makeup Artists in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the kit bag. Made-up freelance makeup artist and beauty therapist Priya runs a made-up mobile
#   business, Mallowpine Beauty (bridal, prom, lash lifts, facials). She unpacks her kit bag on camera, and
#   each compartment holds one job where AI helps or must stay out: the front pocket (her phone: enquiries
#   and bookings), the zipped pouch (patch tests, product sheets and consultation forms: nothing in it goes
#   to AI), the brush roll (planning a look and a wedding-morning running order in words, not faces), the
#   back sleeve notebook (client notes moved to the booking app; aftercare and rebook messages), the mirror
#   (photo consent, filters and honest images), the business-card pocket (captions and review replies in her
#   own voice) and the side pocket (learning). Seven card scenes, varied clients, no single client journey.
#   Different from hairdressers.py (one client's visit stop by stop; Fresha AI Concierge, Phorest, Vagaro
#   Vera, Style My Hair Pro, Canva Magic Write, Gemini + Business Profile, Translate conversation mode): here
#   the structure is compartments of a bag, not stops on a visit, and none of those tools are used.
#   Not a clock, week, round, stops, tabs, checkpoints, months, milestones, fortnight, lanyard or
#   noticeboard structure (angle lines of the other episodes skimmed, 2026-12-11).
#   Name check (2026-12-11): web searches for "Mallowpine" and "Mallowpine" beauty OR makeup found no beauty
#   business, salon, brand or company of that name (only unrelated mallow plant pages). "Mallowpine" not used
#   in pipeline/episodes or log.md (grep). Presenter name Priya was set by the run (used for minor
#   characters in first_90_days.py and physiotherapists.py, never as a presenter).
#   Scope (queue note): bookings, client notes, social posts, learning. No skin, allergy, ingredient-safety,
#   treatment-suitability or medical advice from AI: patch tests and product safety follow the manufacturer's
#   instructions and training; skin worries are referred to a doctor or pharmacist. Client face photos,
#   consultation-form and health details and personal data never go into unapproved tools. Consent before any
#   photo is posted. Filtered or AI-altered images must not mislead. No legal, tax or financial advice, no
#   prices, statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-11):
# - Booksy AI Receptionist: "AI Receptionist is in beta. Current Booksy providers can request access";
#   answers client calls, books appointments from your service menu and real-time availability; when it
#   can't handle a request it sends you a summary with a callback request; English and Spanish:
#   https://biz.booksy.com/features/ai-receptionist-beta
# - Gmail Help me write: Compose, enter a prompt in the prompt bar, Create; refine with Formalize, Friendly,
#   Shorten; available worldwide with Google Workspace or Google AI plans in supported languages; personal
#   accounts US only (script says "If your business email runs on Google Workspace"):
#   https://support.google.com/mail/answer/13955415?hl=en
# - ASA/CAP (UK), "The (mis)use of social media beauty filters when advertising cosmetic products"
#   (11 February 2021): influencers and advertisers "advised to avoid applying filters to photos or videos
#   which are directly relevant to the product being advertised"; filters that exaggerate efficacy are
#   likely to mislead; responsibility lies with the advertiser:
#   https://www.asa.org.uk/news/the-mis-use-of-social-media-beauty-filters-when-advertising-cosmetic-products.html
#   Background: ASA/CAP before-and-after photos advice (visuals must not exaggerate; keep evidence of
#   whether retouching was used): https://www.asa.org.uk/advice-online/before-and-after-photos.html
# - Instagram "Label as made with AI": when creating a post or reel, tap next to "Label as made with AI";
#   required for realistic AI-made or AI-altered video and audio; optional for images:
#   https://help.instagram.com/761121959519495
# - Claude Projects: self-contained workspaces with their own chat history and knowledge base; upload
#   documents to project knowledge; per-project instructions (e.g. tone); available to all users including
#   free accounts: https://support.claude.com/en/articles/9517075-what-are-projects
# - Gemini Guided Learning: use Gemini "as a tutor"; on gemini.google.com choose Add files > More tools >
#   Guided Learning, then enter your question: https://support.google.com/gemini/answer/16448384?hl=en
#
# Not used: Timely "Textie Bestie" (vendor page blocked from this workspace, only a search summary seen),
#   Fresha Dynamic Reassignment (not relevant to a solo artist), ChatGPT Projects (help page could not be
#   opened for verification).

CHANNEL = "AI for Every Job"
PRESENTER = "priya_beauty"
VOICE = "af_heart"
EPISODE = "AI for Beauticians and Makeup Artists in 2026"

SCENES = [
    dict(kind="title", title="AI for Makeup Artists", year="2026",
         sub="One kit bag. Seven compartments. Seven jobs.",
         beats=[
             dict(say="Hi, I'm Priya. I run Mallowpine Beauty, a made-up mobile business for this video: bridal makeup, prom, lash lifts and facials. Most days start by packing this bag."),
             dict(say="Let's unpack it together. Each compartment holds a different part of my job, and for each one I'll show where AI earns its place, and where it stays out.",
                  tts="Let's unpack it together. Each compartment holds a different part of my job, and for each one I'll show where A I earns its place, and where it stays out."),
             dict(say="One promise first: no skin, allergy or medical advice from a chatbot. Patch tests and product safety follow the manufacturer and your training. This is bookings, notes, posts and learning."),
         ]),
    dict(kind="cards", num="01", title="The front pocket",
         beats=[
             dict(say="Front pocket first: my phone. Enquiries arrive at all hours, usually while I'm halfway through someone's eyeliner. This pocket is bookings and messages, where AI saves me most.",
                  tts="Front pocket first: my phone. Enquiries arrive at all hours, usually while I'm halfway through someone's eyeliner. This pocket is bookings and messages, where A I saves me most."),
             dict(card=("Booksy AI Receptionist", "In beta: answers calls and books from your service menu"),
                  say="Booksy is testing an AI Receptionist. It answers calls, books from your menu and availability, and when it can't help, sends you a summary and a callback request.",
                  tts="Booksy is testing an A I Receptionist. It answers calls, books from your menu and availability, and when it can't help, sends you a summary and a callback request."),
             dict(card=("Help me write in Gmail", "Turn your own bullet points into a clear reply"),
                  say="With Google Workspace email, Gmail has Help me write. I type: reply to a bridal enquiry, thank her, offer a trial, ask for the date and venue. Warm and short.",
                  tts="With Google Workspace email, G mail has Help me write. I type: reply to a bridal enquiry, thank her, offer a trial, ask for the date and venue. Warm and short."),
             dict(card=("What always comes to me", "Reactions, complaints and skin questions go to a person"),
                  say="But some messages never get an automatic answer. A reaction, an allergy, a skin worry or a complaint comes straight to me, and I reply personally, the same day."),
         ]),
    dict(kind="cards", num="02", title="The zipped pouch",
         beats=[
             dict(say="Next, a small zipped pouch: my patch test kit, product sheets and consultation forms. Nothing in this pouch ever goes near a chatbot. Here's why."),
             dict(card=("Patch tests: the maker", "Follow the manufacturer's instructions and your training"),
                  say="Patch tests follow the manufacturer's instructions and my training. Not a summary, not a chatbot's version. If the sheet and an app disagree, the sheet wins."),
             dict(card=("No skin verdicts from AI", "Rashes or reactions: suggest a doctor or pharmacist"),
                  say="If a client shows me a rash and asks if she can still have her lashes done, I don't ask an app. I follow my training and suggest a doctor or pharmacist."),
             dict(card=("Forms stay in the system", "Health and consultation details never go into chatbots"),
                  say="Consultation forms hold health details. They stay in my booking system or locked away, never pasted into a chatbot, not even to tidy the wording. When in doubt, leave it out."),
         ]),
    dict(kind="cards", num="03", title="The brush roll",
         beats=[
             dict(say="The brush roll is where looks get planned. AI can't see a face, and doesn't need to. It's good at turning a client's words into questions and plans.",
                  tts="The brush roll is where looks get planned. A I can't see a face, and doesn't need to. It's good at turning a client's words into questions and plans."),
             dict(card=("Describe, don't upload", "Her words, like soft and glowy, never her photo"),
                  say="I use words, not photos. A bride wants soft, glowy, timeless makeup for an outdoor autumn wedding. Give me six questions for her trial about colours and lashes."),
             dict(card=("The wedding morning plan", "A running order for the bride and her party"),
                  say="Then the big morning. I work alone, with a bride and four bridesmaids, and photos at one. Draft a running order, bride last, with a buffer for late arrivals."),
             dict(card=("Your eye decides", "The trial and the client shape the final look"),
                  say="These are drafts to talk through, not decisions. The real look comes from the trial, her skin on the day and my judgement. The bride has the final say."),
         ]),
    dict(kind="cards", num="04", title="The back sleeve",
         beats=[
             dict(say="The back sleeve holds a paper notebook I'm slowly retiring. Client notes belong somewhere safer now, and AI helps with the routine messages around each booking.",
                  tts="The back sleeve holds a paper notebook I'm slowly retiring. Client notes belong somewhere safer now, and A I helps with the routine messages around each booking."),
             dict(card=("Notes in the booking app", "Shades and preferences stay in your own system"),
                  say="Shade matches, favourite lashes, the time she must leave: those notes go in my booking app. Not in a chat window, and never with her name attached."),
             dict(card=("Aftercare in your words", "Your own course sheet, turned into a friendly text"),
                  say="For aftercare, I paste my lash lift course sheet, no names, and ask: turn this into a short, friendly text. It may reword. If it adds advice, I delete it."),
             dict(card=("A gentle rebook nudge", "Drafted by AI, read by you, then sent"),
                  say="For regulars I ask: write a warm one line reminder that it's been a while since her last facial, with a booking link. I read every word first."),
         ]),
    dict(kind="cards", num="05", title="The mirror",
         beats=[
             dict(say="Every kit has a mirror. Mine reminds me that what people see on my page must match what they'll see in their own mirror. This pocket is photos and honesty."),
             dict(card=("Consent, every photo", "Ask first, say where it goes, record the answer"),
                  say="Before any photo, I ask. I say where it will go, my page, my website or nowhere, and note her answer. If she says no, that's the end of it."),
             dict(card=("No filter on the work", "UK ASA: filters can exaggerate what you sell"),
                  say="In the UK, the Advertising Standards Authority warns that beauty filters can exaggerate what a product does, and advises against filtering images directly relevant to what you promote. My work stays unfiltered.",
                  tts="In the U K, the Advertising Standards Authority warns that beauty filters can exaggerate what a product does, and advises against filtering images directly relevant to what you promote. My work stays unfiltered."),
             dict(card=("Label what AI made", "Instagram: Label as made with AI, as you share"),
                  say="If an image was made or changed with AI, say so. Instagram lets you switch on Label as made with AI when you post. And a client's face never goes into a chatbot.",
                  tts="If an image was made or changed with A I, say so. Instagram lets you switch on Label as made with A I when you post. And a client's face never goes into a chatbot."),
         ]),
    dict(kind="cards", num="06", title="The business cards",
         beats=[
             dict(say="The business card pocket is my marketing. I'm a makeup artist, not a copywriter, and captions and replies used to eat my evenings. Now they take minutes."),
             dict(card=("A Claude project", "Your services, voice and dos and don'ts in one place"),
                  say="I made a Claude project for Mallowpine. Its knowledge holds my service list and a page on how I sound: warm, simple, no hype. Every chat starts from that."),
             dict(card=("Captions from your notes", "Ask for three options; pick one, then make it yours"),
                  say="Then I add notes: soft bronze prom look, client happy to be tagged, golden hour. Three short captions in my voice, please. I pick one and make it mine."),
             dict(card=("Review replies", "Thank them, be specific, share nothing private"),
                  say="For a lovely review, I ask for a short thank you mentioning her bridal trial. Nothing she told me in the chair, and nothing about her skin."),
         ]),
    dict(kind="cards", num="07", title="The side pocket",
         beats=[
             dict(say="Last, the side pocket: course certificates and a list of things I want to learn. AI is a patient tutor here, as long as it's never the last word.",
                  tts="Last, the side pocket: course certificates and a list of things I want to learn. A I is a patient tutor here, as long as it's never the last word."),
             dict(card=("Gemini Guided Learning", "Pick Guided Learning from the tools, then ask"),
                  say="In Gemini on the web, I choose Guided Learning from the tools and ask: teach me how daylight and camera flash change the way makeup looks in photos."),
             dict(card=("Rehearse the explanation", "Practise explaining a service in plain words"),
                  say="I also rehearse. Play a nervous first-time client asking what happens in a lash lift. I answer from my own training, then ask where I sounded unclear."),
             dict(card=("Your trainer wins", "Techniques and safety come from your accredited course"),
                  say="But a chatbot isn't a qualification. Techniques and anything about safety come from accredited training and the manufacturer. If AI and my trainer disagree, my trainer wins.",
                  tts="But a chatbot isn't a qualification. Techniques and anything about safety come from accredited training and the manufacturer. If A I and my trainer disagree, my trainer wins."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="That's the whole bag unpacked. Before I zip it up, here are three rules from Mallowpine. They work with any tool you choose, and they keep your clients safe."),
             dict(card=("1   Safety by the maker", "Patch tests and products follow instructions and training"),
                  say="Rule one: safety belongs to the manufacturer and your training. Patch tests, products and skin worries are never a chatbot's call. Skin concerns go to a doctor or pharmacist."),
             dict(card=("2   Private by default", "Consent for photos; personal details in approved tools"),
                  say="Rule two: private by default. Ask before every photo, record the answer, and keep names, health details and pictures out of any tool your business hasn't approved."),
             dict(card=("3   Honest and checked", "No misleading filters; read every draft first"),
                  say="Rule three: honest images and checked words. No filters that flatter your work, and read every caption, message and reply before it goes out. Your name is on all of it."),
         ]),
    dict(kind="title", title="Zip up the bag", year="",
         sub="Pick one compartment and try it this week.",
         beats=[
             dict(say="You don't need the whole bag at once. Pick one compartment, maybe enquiry replies or captions, try it on your next booking, and keep your hands on the brushes."),
             dict(say="This channel is AI for Every Job. Each episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  tts="This channel is A I for Every Job. Each episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
