"""Episode: AI for Hairdressers and Salon Owners in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one client's visit through a made-up salon, Marigold Lane Hair Studio, told by stylist Maya.
#   New client Ruth wants to go from dark brown to a soft copper. Each scene is one stop on her journey:
#   first message, before she arrives, the consultation chair, the colour plan, the photo, aftercare
#   and the next booking, then the review she leaves. Stock and admin ride along with the last stops.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Fresha AI Concierge (AI phone receptionist built into Fresha; books, reschedules, cancels; can
#     transfer to a team member or take a message): https://www.fresha.com/for-business/features/ai-concierge
# - Phorest Front Desk AI (answers WhatsApp messages, books and reschedules, existing clients only for
#     now; staff can step in any time): https://www.phorest.com/front-desk-ai-info-pack/
#     and https://www.phorest.com/features/ai-features/
# - Phorest Cheat Sheet AI (pre-appointment summary of client history and preferences in PhorestGo):
#     https://www.phorest.com/features/ai-features/
# - Vagaro Vera (AI scheduling assistant; answers client messages; writing assistant drafts service
#     descriptions and email and text campaigns; you can step into any conversation):
#     https://www.vagaro.com/en-ca/pro/business-ai
# - L'Oreal Professionnel Style My Hair Pro (colour consultation tool for stylists; 3D try-on,
#     swatchbook): https://www.loreal.com/en/articles/science-and-technology/haircolor-virtual-try-on-loreal-professionnel-style-myhair/
# - Canva Magic Write (AI writing assistant; first drafts including social media posts; brand voice):
#     https://www.canva.com/newsroom/news/magic-write-ai-text-generator/
# - Claude file uploads (PDF and images): https://support.claude.com/en/articles/8241126-upload-files-to-claude
# - Gemini web app with Google Business Profile (draft replies to reviews; one verified profile,
#     personal account, 18+): https://support.google.com/business/answer/17142585?hl=en&co=GENIE.Platform%3DDesktop
# - Google Translate live translate, Conversation mode (take turns speaking; translations play out
#     loud): https://support.google.com/translate/answer/6142474?hl=en&co=GENIE.Platform%3DAndroid
# Queue note honoured: patch tests, chemical processes and colour safety follow the manufacturer's
# instructions and salon training; scalp and skin concerns go to a GP or dermatologist; client photos
# only with consent; client details stay in the booking system. No prices, no business, legal or
# financial advice.

CHANNEL = "AI for Every Job"
PRESENTER = "hairdresser"
VOICE = "af_bella"
EPISODE = "AI for Hairdressers and Salon Owners in 2026"

SCENES = [
    dict(kind="title", title="AI for Hairdressers", year="2026",
         sub="One client's visit, from first message to next booking.",
         beats=[
             dict(say="I'm Maya, a stylist at Marigold Lane Hair Studio, a salon I made up for this video. Much of my day isn't hair. It's messages, planning, posts, and admin."),
             dict(say="So let's follow one client, Ruth, through a single visit. She wants to go from dark brown to a soft copper. At every stop, we'll see where AI helps and where it doesn't."),
             dict(say="One promise first. Chemical safety stays with the manufacturer's instructions and your training. Client photos need consent. And client details stay in your booking system, not in a chatbot."),
         ]),
    dict(kind="cards", num="01", title="The first message",
         beats=[
             dict(say="Stop one: Ruth gets in touch at half past nine at night, and I'm at home. Some booking systems now have an assistant that answers for the salon."),
             dict(card=("Fresha AI Concierge", "Answers calls, books and moves appointments"),
                  say="Fresha has AI Concierge, a phone receptionist built into Fresha. It can book, reschedule, or cancel using your menu and policies, and pass callers to your team."),
             dict(card=("Phorest Front Desk AI", "Replies on WhatsApp and books existing clients"),
                  say="Phorest has Front Desk AI. It replies to clients on WhatsApp and can book or reschedule. For now it handles existing clients, and your team can step in at any time."),
             dict(card=("Vagaro's Vera", "Answers client messages; you can step in any time"),
                  say="Vagaro's assistant is called Vera. It answers questions about services and policies, turns chats into bookings, and lets you jump into any conversation it is handling."),
             dict(tip="Read its first chats every day. Decide what it must always pass to a person.",
                  say="Whichever you use, read its early conversations daily. And decide what always goes to a person: complaints, colour corrections, and anything about allergies or reactions."),
         ]),
    dict(kind="cards", num="02", title="Before she arrives",
         beats=[
             dict(say="Stop two: the day before. Ruth is new, but my regulars aren't. A good consultation starts with knowing who is coming, and what to ask."),
             dict(card=("Phorest Cheat Sheet AI", "A quick summary of client history before the visit"),
                  tts="Phorest's Cheat Sheet AI gives the stylist a short summary of a client's history and preferences before the appointment, right there in the Phorest Go app.",
                  say="Phorest's Cheat Sheet AI gives the stylist a short summary of a client's history and preferences before the appointment, right there in the PhorestGo app."),
             dict(card=("Consultation questions", "History, home care, lifestyle, what they hated last time"),
                  say="For a new client, ask an assistant: write ten friendly consultation questions for someone going from dark brown to copper, covering past colour, home care, and how much upkeep they want."),
             dict(tip="Patch tests follow the manufacturer's instructions and your salon's training. Always.",
                  say="And the patch test? That follows the colour manufacturer's instructions and your salon's training, every single time. That is not a question for a chatbot."),
         ]),
    dict(kind="cards", num="03", title="The consultation chair",
         beats=[
             dict(say="Stop three: Ruth is in the chair, showing me a photo on her phone. Now we agree on what is realistic, and that is a conversation."),
             dict(card=("Style My Hair Pro", "L'Oréal Professionnel's colour try-on for stylists"),
                  tts="L'Oréal Professionnel has Style My Hair Pro, a consultation tool for stylists. It has a 3 D try on, a digital swatch book, and mood boards, so the client can see a shade on screen.",
                  say="L'Oréal Professionnel has Style My Hair Pro, a consultation tool for stylists. It has a 3D try-on, a digital swatchbook, and mood boards, so the client can see a shade on screen."),
             dict(card=("A preview, not a promise", "Real results depend on her hair, history and lift"),
                  say="But be honest with her. A try-on paints colour over a camera image. It doesn't know her porosity, her old box dye, or how much lift she needs. Your strand test does."),
             dict(card=("Google Translate", "Conversation mode: take turns, hear it out loud"),
                  say="If a client would prefer another language, Google Translate's live translate has a conversation mode. You take turns speaking, and the translation plays out loud."),
             dict(tip="For allergies and medical history, use a fluent person or a translated form.",
                  say="For small talk it's great. For allergies, medical history, or reactions, don't rely on a phone app. Use a fluent colleague or a properly translated consultation form."),
         ]),
    dict(kind="cards", num="04", title="Planning the colour",
         beats=[
             dict(say="Stop four: the colour plan. Here AI is most tempting and most risky. It can explain things. It must never decide the formula or say a process is safe."),
             dict(card=("Claude reads the PDF", "Upload a product sheet; ask for the steps in order"),
                  say="You can upload a manufacturer's technical sheet to Claude as a P D F and ask: list the mixing, timing, and test steps in order, in plain words, for my junior."),
             dict(card=("The sheet has final say", "AI can invent product facts. Check every line."),
                  say="Then check every line against the sheet. AI can invent a development time or a ratio and sound completely sure. The manufacturer's sheet wins, every time."),
             dict(card=("Scalp worries: refer on", "Redness, sores or flaking go to a GP or dermatologist"),
                  tts="And if you notice redness, sores, or unusual flaking, don't ask an app what it is. Don't colour over it. Suggest the client sees their G P or a dermatologist.",
                  say="And if you notice redness, sores, or unusual flaking, don't ask an app what it is. Don't colour over it. Suggest the client sees their GP or a dermatologist."),
         ]),
    dict(kind="cards", num="05", title="The photo and the post",
         beats=[
             dict(say="Stop five: the reveal. Ruth's copper looks gorgeous in the window light, and I want it on our page. But it's her face, so she decides."),
             dict(card=("Ask, then record it", "Consent noted in the booking system, every time"),
                  say="Ask before you take the photo, tell her where it will go, and note her answer in your booking system. If she says no, that's the end of it."),
             dict(card=("Canva Magic Write", "Drafts captions and social posts in the tone you ask for"),
                  say="Canva's Magic Write can draft social posts. Try: write a warm caption for a dark brown to copper transformation, short, sounding like a friendly local salon."),
             dict(tip="No client names, tags or locations unless she has said yes to each one.",
                  say="Then make it yours. No name, tag, or location unless she agreed to each one. And never edit the photo so the colour looks better than it is."),
         ]),
    dict(kind="cards", num="06", title="Aftercare and the rebook",
         beats=[
             dict(say="Stop six: aftercare. Copper fades if you don't look after it, and Ruth will forget half of what I say at the desk. So I send it in writing."),
             dict(card=("Aftercare from your notes", "Your advice, in a short message she will read"),
                  say="Give an assistant your own aftercare notes, without her name, and say: turn this into a short, friendly message for a new copper client. The advice comes from you."),
             dict(card=("Product facts: the label", "Check claims against the maker's information"),
                  say="If the message mentions a shampoo or mask, check what it says against the manufacturer's own information. AI likes to add claims the product never made."),
             dict(card=("Vera drafts campaigns", "Drafts email and text campaigns for you"),
                  say="To bring clients back, Vagaro's Vera can draft email and text campaigns. For example: a gentle reminder for colour clients that it's time for a gloss. Read every draft before it goes out."),
         ]),
    dict(kind="cards", num="07", title="Reviews and restocking",
         beats=[
             dict(say="Stop seven: Ruth leaves a lovely review, and her colour used our last tube of copper. So two jobs land at once: replying, and restocking."),
             dict(card=("Gemini and your profile", "Drafts a reply to a Google review for you to check"),
                  say="If you manage just one verified Google Business Profile, connect it to the Gemini web app and ask: help me draft a reply to my latest review. Then you read and edit it."),
             dict(card=("Thank her, be specific", "Warm and short; no visit details in public"),
                  say="Keep it short and specific: thank her, mention the copper, invite her back. Never share appointment details or anything she told you in the chair."),
             dict(card=("Count, then ask", "Your own stock counts into a tidy reorder list"),
                  say="For stock, do your own count, then paste it in and ask: sort this into out, low, and fine, grouped by brand. Then build your order from that."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="That's one client, start to finish. Before you try any of it, here are three rules that keep your clients, your team, and your salon safe."),
             dict(card=("1   Follow the maker", "Patch tests and processes by instructions and training"),
                  tts="Rule one: safety follows the manufacturer and your training. Patch tests, mixing, timing, and scalp concerns are never decided by AI. Skin worries go to a G P or dermatologist.",
                  say="Rule one: safety follows the manufacturer and your training. Patch tests, mixing, timing, and scalp concerns are never decided by AI. Skin worries go to a GP or dermatologist."),
             dict(card=("2   Consent for photos", "Client details stay in your booking system"),
                  say="Rule two: consent for every photo. Ask first, record the answer, and keep names, phone numbers, and notes in your booking system, not pasted into a chatbot."),
             dict(card=("3   Check it first", "Replies, captions and product facts get your eyes"),
                  say="Rule three: check before anything goes out. Replies, captions, aftercare, and product claims can all be wrong. Your name is over the door, so read it first."),
         ]),
    dict(kind="title", title="Start with one stop", year="",
         sub="Pick one stop from Ruth's visit and try it this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one stop, maybe aftercare messages or review replies, try it this week, and keep your hands on the hair."),
             dict(say="This channel is AI for Every Job. Each episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
