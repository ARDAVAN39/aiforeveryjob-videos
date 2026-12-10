"""Episode: AI for Florists in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the florist's year, told as the dates circled on a flower shop's wall calendar. The year runs
#   from the Valentine's rush to the quiet weeks of January, and each circled date is a different kind of
#   work: February preorders and stem counts, a March wedding consultation brief, the April wedding quote,
#   June care cards and plant safety (the chapter where AI is NOT the source), October sympathy flowers
#   handled with care, the December wreath workshop (posts, resizing, booking emails), and January admin
#   and learning. Seven card scenes.
#   Made-up florist Rafael (mid fifties) runs a made-up small high-street shop, Stemwick Flowers, with Nell
#   (part-time assistant who is studying floristry). Made-up customers: Chloe and her partner (spring
#   wedding), the Hartley family (sympathy order). All people and the shop are made up.
#   Name check: a web search for "Stemwick" (2026-12-10) returned no florist or business of that name
#   (only unrelated place names such as Stemwede and Stemshaug); "Stemwick Flowers" OR "Stemwick" florist
#   returned only unrelated shops called Stems / Stem and Stem. Names Rafael, Nell, Chloe, Hartley not used
#   before in pipeline/episodes or log.md (grep, 2026-12-10).
#   Different from landscapers.py (months in one client's garden; Jobber, Google Lens), farmers.py (season
#   by season; Gemini in Sheets, Guided Learning), bakery_owners.py (recipe steps), hairdressers.py (one
#   client's visit; Fresha, Phorest), event_planners.py (seven documents for one offsite) and the recent
#   "one job, start to finish" episodes (welders, security officers, museum staff). Here: many different
#   customers and occasions across a trading year, with Copilot in Excel for preorders, Canva's AI image
#   generator for labelled concept boards, Canva Magic Write and Magic Switch for posts, Gmail Help me write
#   for booking emails, ChatGPT study mode and Gemini Notebook flashcards for learning, and the ASPCA and RHS
#   pages for plant safety. No florist-specific software named.
#   Scope (queue note): wedding and event briefs, quotes, care cards, social posts, stock and admin. The
#   florist sets every price (AI only lays out the quote). Plant safety and toxicity for pets and children
#   come from official sources (ASPCA plant list, RHS), never a chatbot. Other florists' or Pinterest photos
#   are never passed off as your own; AI images are clearly labelled concepts. Customer details, card
#   messages and grieving families' details only in trusted tools. VAT, tax, deposits and contract terms to
#   an accountant or adviser. No prices, statistics or percentages. No medical, legal or financial advice.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-10):
# - Copilot in Excel: answers questions about your data, creates formulas, summarises data, builds charts and
#   PivotTables; "Chat only" mode analyses without changing the workbook; may not be included in every
#   Microsoft 365 subscription; FAQ: "Review, edit, and verify anything Copilot creates before you rely on it":
#   https://support.microsoft.com/en-gb/copilot-excel and .../frequently-asked-questions-about-copilot-in-excel
#   (Script: Copilot in Excel can total stems from his preorder sheet; check the totals against the recipes.)
# - Canva AI Image Generator: turns a text prompt into an image in a chosen style and size; Canva says
#   users should disclose that content contains AI-generated images, avoid imitating others' copyrighted
#   work, and that "you may not have exclusive rights to your AI-generated images":
#   https://www.canva.com/apps/generate_image/magic-media
#   (Script: concept images for a mood board, labelled as concepts, and Canva itself says to tell people
#   when an image is AI-generated.)
# - OpenAI image guidance: "ask for a generic or ownable design rather than one that imitates a specific
#   brand, product, or artwork": https://openai.com/academy/image-generation  (supporting only; not quoted)
# - Canva Magic Write: "an AI-enabled writing assistant" that writes social posts and more from a prompt;
#   Canva says output may be inaccurate, check before use:
#   https://www.canva.com/en_in/help/about-magic-write/
# - Canva Magic Switch (upgraded Magic Resize): "instantly resizes your design into many different sizes";
#   can also translate a design; sits under Canva Pro: https://www.canva.com/pro/magic-switch/
#   (Script names no plan: the page sits under Canva Pro but does not state which plans include it.)
# - Gmail Help me write: drafts new emails from a prompt and refines them (Formalize, Friendly, Shorten);
#   needs an eligible Workspace or Google AI plan (personal accounts: US only); "Gemini features may suggest inaccurate or
#   inappropriate information": https://support.google.com/mail/answer/13955415?hl=en
# - ASPCA Toxic and Non-Toxic Plants list: searchable database of plants toxic to dogs, cats and horses;
#   "not meant to be all-inclusive"; contact your vet or the poison hotline if an animal may have eaten a
#   poisonous plant: https://www.aspca.org/pet-care/animal-poison-control/toxic-and-non-toxic-plants
# - ASPCA on lilies: lilies "can be lethal to cats"; even small pollen exposures can cause kidney failure;
#   Lilium and Hemerocallis (daylilies); lilies may be hiding in bouquets:
#   https://www.aspca.org/news/do-you-know-which-flowers-and-plants-are-toxic-pets-our-experts-explain
# - RHS "Potentially harmful garden plants": not an exhaustive list; if someone eats a plant, seek medical
#   advice immediately (A&E) and take a sample of the plant; seek veterinary advice if an animal has eaten
#   a poisonous plant, with a sample:
#   https://www.rhs.org.uk/prevention-protection/potentially-harmful-garden-plants
# - ChatGPT study mode: open a chat, select + and search for Study (or type @study); asks guiding questions,
#   quizzes one question at a time; "Study mode can make mistakes. Double-check important information";
#   doesn't replace your teacher or course: https://help.openai.com/en/articles/11780217
# - Gemini Notebook (formerly NotebookLM; "We're renaming NotebookLM to Gemini Notebook", 16 July 2026):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
#   Flashcards or Quizzes from the Studio panel, built from your sources, difficulty easy/medium/hard:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
#
# Not used: Kennicott FlowerBuddy (its page mentions "AI tools that suggest flowers and tag photos" but
#   gives no detail; US wholesaler platform), Details Flowers, Curate, Floranext (no clear AI feature found
#   on their own sites in this run). Canva Dream Lab help page could not be opened, so the generic "Canva's
#   AI image generator" wording is used. No named UK pet poison line (not on the RHS page).

CHANNEL = "AI for Every Job"
PRESENTER = "florist"
VOICE = "am_adam"
EPISODE = "AI for Florists in 2026"

SCENES = [
    dict(kind="title", title="AI for Florists", year="2026",
         sub="Seven circled dates on a flower shop calendar.",
         beats=[
             dict(say="If you're a florist, your hands are full of stems and your head is full of orders. The flowers are your craft. The lists, quotes and emails are where AI helps."),
             dict(say="I'm Rafael. I run Stemwick Flowers, a small high street shop, with Nell, who works part time and is studying floristry. On our wall hangs a calendar with seven dates circled."),
             dict(say="Each chapter is one of those dates, from Valentine's to the quiet weeks of January. And we'll be honest about where AI must never be your source. Let's open up."),
         ]),
    dict(kind="cards", num="01", title="February: Valentine's",
         beats=[
             dict(say="February. Valentine's is our busiest week. Preorders arrive by phone, email and at the counter, and every one turns into stems we must order in time."),
             dict(card=("Preorders into one sheet", "Design, size, delivery day and notes, one row each"),
                  say="Nell types each preorder into one spreadsheet. Then we ask an assistant: tidy these notes into columns for design, size, delivery day and special requests."),
             dict(card=("Copilot in Excel", "Ask it to total the stems you need, then check the sums"),
                  say="I type in each design's recipe myself. Then Copilot in Excel can total the roses and foliage we need. Microsoft says verify anything it creates before relying on it, and so do I."),
             dict(card=("Card messages stay private", "Keep them out of public chatbots and in your own system"),
                  say="Card messages are the most private words in the shop. They stay in our order system, never in a public chatbot, and nobody reads them out over the counter."),
         ]),
    dict(kind="cards", num="02", title="March: the wedding brief",
         beats=[
             dict(say="March, and wedding consultations begin. Chloe and her partner arrive with a phone full of saved pictures, a colour they love, and a venue we haven't seen yet."),
             dict(card=("Notes into a brief", "Colours, flowers, pieces, venue rules, and open questions"),
                  say="Afterwards I paste my notes in and ask: turn these into a one page brief, with colours, flowers, every piece we discussed, venue rules, and questions I still need to ask."),
             dict(card=("Concept board, labelled", "AI images shown as ideas, clearly marked as concepts"),
                  say="Canva's AI image generator can sketch a mood, like soft apricot and white in a barn. Canva says tell people when an image is AI made, so each one is labelled concept."),
             dict(card=("Credit, never copy", "Saved photos are her inspiration, not your portfolio"),
                  say="Chloe's saved pictures belong to other florists and photographers. We use them to talk, but they never go on our website or into our portfolio. Our portfolio shows only work we made."),
         ]),
    dict(kind="cards", num="03", title="April: the wedding quote",
         beats=[
             dict(say="April. Chloe wants the quote. This is where the business lives or dies, so I am very clear about what AI does here, and what it never touches."),
             dict(card=("You set every price", "Stems, hours, delivery and set-up are your sums"),
                  say="I set every price. AI doesn't know what my wholesaler charges this week, how long a flower arch takes us, or how far the venue is. Those numbers are mine."),
             dict(card=("AI lays it out", "Each piece, what's included, what isn't, and key dates"),
                  say="Then I ask: lay this out as a clear quote, one line per piece, what's included, what isn't, set up times, and when we need final numbers. I check every line."),
             dict(card=("Terms go to an adviser", "Deposits, VAT and contract wording: ask a professional"),
                  tts="Deposits, cancellation terms, V A T and contract wording are not a chatbot's job. Those go to my accountant or a business adviser, and the AI never writes them.",
                  say="Deposits, cancellation terms, VAT and contract wording are not a chatbot's job. Those go to my accountant or a business adviser, and the AI never writes them."),
         ]),
    dict(kind="cards", num="04", title="June: care cards & safety",
         beats=[
             dict(say="June. Bouquets, plants and gifts go out every day, and each one gets a care card. AI helps with the wording. But on plant safety, it is never the source."),
             dict(card=("Care card from your notes", "Your own care steps, rewritten short and friendly"),
                  say="I give it my own care steps: trim the stems, fresh water, away from radiators and fruit. Then I ask: write this as a friendly care card, five short lines."),
             dict(card=("ASPCA plant list", "Toxic and non-toxic plants for dogs, cats and horses"),
                  tts="For pets, check the A S P C A's toxic and non toxic plants list. The A S P C A warns that lilies can be lethal to cats, even from a little pollen. The list isn't complete, so ask a vet.",
                  say="For pets, check the ASPCA's toxic and non toxic plants list. The ASPCA warns that lilies can be lethal to cats, even from a little pollen. The list isn't complete, so ask a vet."),
             dict(card=("RHS harmful plants", "If a plant is eaten: medical or vet advice, with a sample"),
                  tts="In the U K, the R H S has a page on potentially harmful plants. If someone may have eaten one, it says get medical advice straight away, or a vet for a pet, and take a sample.",
                  say="In the UK, the RHS has a page on potentially harmful plants. If someone may have eaten one, it says get medical advice straight away, or a vet for a pet, and take a sample."),
         ]),
    dict(kind="cards", num="05", title="October: sympathy flowers",
         beats=[
             dict(say="October. Some orders are for the hardest day of someone's life. The Hartley family come in for funeral flowers. This chapter is mostly about care, not AI."),
             dict(card=("A calm reply template", "Kind, clear words for enquiries, written once, reused"),
                  say="On a quiet afternoon, I asked an assistant to help me write a gentle template reply for funeral enquiries. I rewrote it in my own voice, so it's ready when needed."),
             dict(card=("An order checklist", "Funeral director, timings, wording, and nothing missed"),
                  say="I also made a checklist: funeral director, delivery time, the tribute, colours, and card wording read back to the family. No names or family details go into the chatbot."),
             dict(card=("The family's own words", "AI never writes the message on the card for them"),
                  say="The words on the card belong to the family. If they ask for help, I show a few examples I keep, and they choose. I sit with them. A chatbot can't."),
         ]),
    dict(kind="cards", num="06", title="December: the workshop",
         beats=[
             dict(say="December. Christmas wreaths, and our evening workshop, where twelve people make their own wreath at the big table. Nell runs posts and bookings. I run the moss and wire."),
             dict(card=("Canva Magic Write", "A first draft of the post, then rewrite it as you"),
                  say="Nell designs the poster in Canva and uses Magic Write for a first draft of the caption. Then she rewrites it to sound like us, and checks the date and time twice."),
             dict(card=("Magic Switch", "Resize one design into other sizes in one go"),
                  say="Magic Switch resizes one design into many different sizes, so the poster also becomes a post and a story. Its photo shows a real wreath we made last year."),
             dict(card=("Help me write in Gmail", "Draft the booking confirmation, then read it yourself"),
                  say="For bookings, Help me write in Gmail drafts the confirmation: what to bring, start time, and parking. Google says its suggestions can be inaccurate, so Nell reads each one before it goes."),
         ]),
    dict(kind="cards", num="07", title="January: the quiet month",
         beats=[
             dict(say="January. The shop is quiet, the buckets are half empty, and this is when we look back and learn. It's also when Nell revises for her next floristry assessment."),
             dict(card=("Look back at the year", "What sold, what was wasted, what to change"),
                  say="I ask Copilot in Excel about last year's Valentine's sheet: which designs sold out, and which stems we over ordered. I check its answers against the sheet myself."),
             dict(card=("ChatGPT study mode", "Select plus, search for Study, and get quizzed, not told"),
                  tts="Nell opens Chat G P T, selects plus, and searches for Study. Then she says: quiz me on conditioning roses, one question at a time. OpenAI says study mode can make mistakes.",
                  say="Nell opens ChatGPT, selects plus, and searches for Study. Then she says: quiz me on conditioning roses, one question at a time. OpenAI says study mode can make mistakes."),
             dict(card=("Gemini Notebook flashcards", "Flashcards built from her own course notes"),
                  tts="In Gemini Notebook, which used to be Notebook L M, she uploads her own course notes and picks Flashcards in the Studio panel. But her tutor and course book always win.",
                  say="In Gemini Notebook, which used to be NotebookLM, she uploads her own course notes and picks Flashcards in the Studio panel. But her tutor and course book always win."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before we close for the night, three rules. They're on a card pinned next to the calendar, where Nell and I see them every morning."),
             dict(card=("1   Your price, your call", "AI lays out quotes; you set every number"),
                  tts="Rule one: your price, your call. AI can lay out a quote, but every price is yours. Tax, V A T, deposits and contracts go to an accountant or adviser.",
                  say="Rule one: your price, your call. AI can lay out a quote, but every price is yours. Tax, VAT, deposits and contracts go to an accountant or adviser."),
             dict(card=("2   Safety from the source", "Toxicity from official lists, never a chatbot"),
                  tts="Rule two: safety from the source. Whether a plant is safe for pets or children comes from official sources like the A S P C A list or the R H S, never a chatbot.",
                  say="Rule two: safety from the source. Whether a plant is safe for pets or children comes from official sources like the ASPCA list or the RHS, never a chatbot."),
             dict(card=("3   Honest pictures, private people", "Your own photos; customer details in trusted tools"),
                  say="Rule three: honest pictures, private people. Show only your own work, label AI concepts, and keep card messages and customer details in tools you trust."),
         ]),
    dict(kind="title", title="Circle one date", year="",
         sub="Pick one idea from this video and try it this month.",
         beats=[
             dict(say="You don't need all of this at once. Circle one date, maybe your next wedding brief or Valentine's preorders, and try one idea before it comes round."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
