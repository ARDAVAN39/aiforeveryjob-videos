"""Episode: AI for Retail Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the eight questions you hear on a retail shift, asked by customers, a colleague and a new
#   starter: product differences, a mystery item, another language, a return, a sign, a handover,
#   training, an online listing. Each scene is one question and who asks it.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Claude file uploads (PDF, images): https://support.claude.com/en/articles/8241126-upload-files-to-claude
# - Google Lens (search with your camera, an image or a screenshot; find similar products; shopping
#     results limited to certain countries): https://search.google/ways-to-search/lens/
# - Google Translate conversation mode (take turns speaking; translations play out loud):
#     https://support.google.com/translate/answer/6142474
# - ChatGPT Voice ("speak with ChatGPT and hear a spoken response"; iOS, Android and web; availability
#     depends on plan, region and app version): https://help.openai.com/en/articles/8400625-voice-mode-faqs
# - Canva Magic Write (AI writing assistant for first drafts; Canva's feature page lists Docs,
#     Whiteboards, Notes and Presentations; free plan has usage limits):
#     https://www.canva.com/features/ai-writing-assistant/ (also https://www.canva.com/magic-write/)
# - Gemini Live (talk to Gemini without typing and it responds verbally, in the Gemini mobile app):
#     https://support.google.com/gemini/answer/15274899
# - Shopify Magic for product descriptions (built into Shopify admin; list a few product details,
#     choose a tone, generate and edit versions before publishing):
#     https://apps.shopify.com/built-in-features/magic-product-descriptions
# No legal, HR-legal or financial advice. Refunds, returns, age-restricted sales and security follow
# store policy and managers. Product claims (allergens, safety, warranty) come from the label,
# manufacturer and store systems.

CHANNEL = "AI for Every Job"
PRESENTER = "retail"
VOICE = "af_bella"
EPISODE = "AI for Retail Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Retail", year="2026",
         sub="Eight questions you hear on a shift, and where AI helps.",
         beats=[
             dict(tts="Work in a shop and you answer questions all day, from customers, from colleagues at handover, and from new starters. A I can help you answer them better.",
                  say="Work in a shop and you answer questions all day, from customers, from colleagues at handover, and from new starters. AI can help you answer them better."),
             dict(say="So this episode follows eight questions you hear on an ordinary shift, from what's the difference between these two, to is it on your website."),
             dict(tts="One promise first. Store policy comes first, customer data stays private, and A I never invents what a product contains. The label and store systems have the final word.",
                  say="One promise first. Store policy comes first, customer data stays private, and AI never invents what a product contains. The label and store systems have the final word."),
         ]),
    dict(kind="cards", num="01", title="What's the difference?",
         beats=[
             dict(say="A customer holds up two cordless vacuums and asks: what's the difference? They look identical, you started three weeks ago, and the boxes are full of jargon."),
             # source: https://support.claude.com/en/articles/8241126-upload-files-to-claude
             dict(card=("Spec sheets, plain words", "Upload the maker's sheets; ask what the terms really mean"),
                  say="Before your next shift, upload both spec sheets to an assistant like Claude and ask: explain the real differences in plain words, for a non-technical customer."),
             dict(card=("Likely questions", "Ask what customers will ask, answered only from the sheets"),
                  say="Then ask: what five questions will customers ask about these, answered only from the sheets? And tell me clearly when the sheets don't cover something."),
             dict(card=("The label has the last word", "Allergens, safety and warranty: label, maker, store system"),
                  tts="The honest limit: A I can sound sure and be wrong. Allergens, safety warnings and warranty terms come from the label, the manufacturer and store systems, never a chatbot.",
                  say="The honest limit: AI can sound sure and be wrong. Allergens, safety warnings and warranty terms come from the label, the manufacturer and store systems, never a chatbot."),
         ]),
    dict(kind="cards", num="02", title="What is this thing?",
         beats=[
             dict(say="Next, a customer shows you a photo of a broken plastic part from their garden hose. They ask: what is this thing, and do you sell it?"),
             # source: https://search.google/ways-to-search/lens/
             dict(card=("Google Lens", "Search with a camera or a photo when you can't name it"),
                  say="Google Lens lets you search with your camera instead of words. Point it at the part or their photo, and you often get its name and similar products."),
             dict(card=("Then check your system", "Stock, aisle and product codes come from the store system"),
                  tts="Once you have a name, look it up in your store's own system for stock, aisle and S K U. Lens searches the web, not what's on your shelves today.",
                  say="Once you have a name, look it up in your store's own system for stock, aisle and SKU. Lens searches the web, not what's on your shelves today."),
             dict(card=("Say when you're unsure", "Guide the customer; never promise it will fit"),
                  say="If the match isn't certain, say so: this looks like the right connector, but bring the old one in to compare. Fit and safety are never guesses."),
         ]),
    dict(kind="cards", num="03", title="Do you speak Polish?",
         beats=[
             dict(say="Then someone asks, a little nervously: do you speak Polish? Or Arabic. They are struggling to explain what they need, and nobody on shift shares their language."),
             # source: https://support.google.com/translate/answer/6142474
             dict(card=("Translate conversation mode", "Take turns speaking; the phone reads each translation aloud"),
                  say="Google Translate has a conversation mode. You each take a turn speaking, and the phone plays the translation out loud. Use a store device if policy asks."),
             dict(card=("A phrase card for the till", "Common phrases, checked by a fluent colleague"),
                  say="Ask an assistant to draft your ten most common till phrases in the languages you hear most. Then have a fluent colleague check them first."),
             dict(card=("Big moments need a person", "Complaints, safety or medical needs go to a manager"),
                  say="For quick questions, translation works well. For a complaint, a safety worry or a medical need, call a manager. Machine translation can drop important details."),
         ]),
    dict(kind="cards", num="04", title="Can I bring this back?",
         beats=[
             dict(say="Then the question every shop worker knows: can I bring this back? Returns are where customers get upset fastest, and where wrong answers cause trouble."),
             dict(card=("Policy into plain steps", "Paste your store's own policy; ask for a staff cheat sheet"),
                  say="Paste your store's returns policy into an approved assistant and ask: turn this into five plain steps for new staff. Then check it promises nothing the policy doesn't."),
             # source: https://help.openai.com/en/articles/8400625-voice-mode-faqs
             dict(card=("Rehearse the hard one", "ChatGPT Voice plays an upset customer; practise aloud"),
                  tts="On a break, open Chat G P T Voice and say: play an upset customer whose refund I can't give. Practise staying calm, explaining the policy, and offering what you can.",
                  say="On a break, open ChatGPT Voice and say: play an upset customer whose refund I can't give. Practise staying calm, explaining the policy, and offering what you can."),
             dict(card=("Policy and managers decide", "Refunds, age checks and security follow store rules"),
                  tts="The decision is never the assistant's. Refunds, age-restricted sales and anything about theft or security follow store policy and your manager. A I helps with words, not answers.",
                  say="The decision is never the assistant's. Refunds, age-restricted sales and anything about theft or security follow store policy and your manager. AI helps with words, not answers."),
         ]),
    dict(kind="cards", num="05", title="Where would I find it?",
         beats=[
             dict(say="When customers keep asking where would I find it, the signs aren't working. Displays and signage are where clear wording and a clear layout save everyone time."),
             # source: https://www.canva.com/features/ai-writing-assistant/
             dict(card=("Canva Magic Write", "First drafts of sign and shelf-talker wording"),
                  say="In Canva, Magic Write can draft the text for you. Try: three short sign headlines for our new picnic range, friendly, under six words each. Then edit."),
             # source: https://support.claude.com/en/articles/8241126-upload-files-to-claude
             dict(card=("Fresh eyes on a display", "Upload a photo of the table; ask what a shopper misses"),
                  say="Photograph your display, upload it to an assistant, and ask: what would a busy shopper miss here, and how could the main product stand out more?"),
             dict(card=("Facts from the system", "Prices and offers match the till; claims match the label"),
                  tts="Before any sign goes up, check prices and offers against the till system, and product claims against the label. Head office brand rules beat any A I suggestion.",
                  say="Before any sign goes up, check prices and offers against the till system, and product claims against the label. Head office brand rules beat any AI suggestion."),
         ]),
    dict(kind="cards", num="06", title="What did I miss?",
         beats=[
             dict(say="Now a colleague asks: what did I miss? The late shift is arriving, the floor is busy, and your handover is three sticky notes and your memory."),
             dict(card=("Messy notes, tidy handover", "Dictate, then sort into sold out, deliveries, follow-ups"),
                  say="Before clocking off, dictate quick notes and ask: turn this into a handover with headings for sold out, deliveries, customer follow ups, and anything for the manager."),
             dict(card=("Leave customers out", "No names, card details or loyalty numbers in unapproved tools"),
                  say="Keep it anonymous. Write: customer collecting a blue rug at four. Not their name or number. Card details and loyalty numbers never go into unapproved tools."),
             dict(card=("Your store's channel", "Post it where your team already looks"),
                  say="Read it once and post it where your store expects handovers: the log book, the team app, or the board. The assistant drafts. You own it."),
         ]),
    dict(kind="cards", num="07", title="Can you show me how?",
         beats=[
             dict(say="A new starter asks: can you show me how? Maybe the new starter is you. Training is often rushed, and there is a lot to remember."),
             # source: https://support.claude.com/en/articles/8241126-upload-files-to-claude
             dict(card=("Quiz me on the guide", "Upload the training guide, if allowed; get five questions"),
                  say="If your store allows it, upload the training guide and ask: quiz me with five questions on click and collect orders. Then explain what I got wrong."),
             # source: https://support.google.com/gemini/answer/15274899
             dict(card=("Gemini Live practice", "Talk a product explanation through out loud"),
                  say="Gemini Live lets you talk with Gemini out loud, no typing. Practise explaining a product, then ask: was that clear, and what did I forget to mention?"),
             dict(card=("The trainer signs off", "Store procedures come from your trainer and manager"),
                  tts="A I is a study partner, not your trainer. Till procedures, safety rules and age checks come from your store. If the assistant and manual disagree, the manual wins.",
                  say="AI is a study partner, not your trainer. Till procedures, safety rules and age checks come from your store. If the assistant and manual disagree, the manual wins."),
         ]),
    dict(kind="cards", num="08", title="Is it on your website?",
         beats=[
             dict(say="Last, a regular asks: is it on your website? In many small shops, the person on the floor also writes the online listings, after closing."),
             # source: https://apps.shopify.com/built-in-features/magic-product-descriptions
             dict(card=("Shopify Magic", "Drafts product descriptions from details you list"),
                  say="If your shop runs on Shopify, Shopify Magic drafts a product description from a few details you list, in a tone you choose. Then you edit it."),
             dict(card=("Facts from the box only", "Give it the label details; delete anything it adds"),
                  say="Give it only facts from the box and the manufacturer. If a draft adds a claim you never provided, like waterproof or suitable for children, delete it."),
             dict(card=("Someone signs it off", "The owner or manager approves before it goes live"),
                  say="Then the owner or manager reads it before it goes live. A listing is a promise to customers, so someone who knows the product signs it off."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="That is a whole shift of questions. Before we finish, three rules for anyone in retail using A I, at the till, in the stockroom, or on the floor.",
                  say="That is a whole shift of questions. Before we finish, three rules for anyone in retail using AI, at the till, in the stockroom, or on the floor."),
             dict(card=("1   Store policy first", "Approved tools; managers decide refunds and age checks"),
                  tts="Rule one: store policy first. Use approved tools. Returns, age-restricted sales and security follow policy and your manager. No legal, H R or money advice from a chatbot.",
                  say="Rule one: store policy first. Use approved tools. Returns, age-restricted sales and security follow policy and your manager. No legal, HR or money advice from a chatbot."),
             dict(card=("2   Protect customer data", "No names, card details or loyalty numbers in unapproved tools"),
                  say="Rule two: protect customer data. Names, card details, loyalty numbers and phone numbers stay out of unapproved tools. Describe the situation and keep the person anonymous."),
             dict(card=("3   The label, not the bot", "Allergens, safety, warranty: check label and store system"),
                  tts="Rule three: the label, not the bot. Never let A I invent what a product contains or guarantees. That comes from the label, the manufacturer and store systems.",
                  say="Rule three: the label, not the bot. Never let AI invent what a product contains or guarantees. That comes from the label, the manufacturer and store systems."),
         ]),
    dict(kind="title", title="Start with one question", year="",
         sub="Pick one question from this shift and try it this week.",
         beats=[
             dict(say="You don't need all eight at once. Pick one question, maybe the handover or the spec sheet you never understood, and try it before your next shift."),
             dict(tts="This channel is A I for Every Job. Each episode shows what A I can really do for one profession. Subscribe, and comment which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode shows what AI can really do for one profession. Subscribe, and comment which job we should cover next."),
         ]),
]
