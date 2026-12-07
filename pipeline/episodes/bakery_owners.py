"""Episode: AI for Bakery and Cafe Owners in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the episode is written like a recipe card. Each card scene is one step of a bake's method
#   (weigh, mix, rest, prove, shape, glaze, slice), and each step is a different part of running a small
#   bakery-café in December: scaling a recipe for a big order, the winter menu words, allergens and food
#   safety (deliberately the step where AI "rests"), stock and waste, the rota, posts and reviews, and
#   admin. Three rules are chalked "above the mixer"; the closing scene is "Out of the oven".
#   Made-up owner and baker Ade runs a made-up small high-street bakery-café, Linnet Bakehouse, with Jess
#   (café side) and Kai (apprentice baker). The thread: a made-up community choir orders mince pies for
#   its carol concert. Name check: a web search for "Linnet Bakehouse" OR "Linnet Bakery" (2026-12-07)
#   found no business of that name. All people are made up: Ade, Jess, Kai.
#   Different from chefs.py (one restaurant dish from idea to reviews, Toast IQ, Square, MarketMan,
#   7shifts, OpenTable) and hospitality.py (24 hours in a hotel, by the clock). Not hour by hour.
#   Scope (queue note): menus, recipe scaling workflow, stock, rotas, social posts and admin. Scaled
#   recipes are drafts checked by hand and by weighing a test batch. Allergen and food-safety information
#   comes from ingredient labels, supplier specs and official guidance, never a chatbot. Pricing, VAT, tax,
#   loans and employment questions stay with the owner, the accountant and qualified advisers. No prices,
#   statistics or percentages.
#
# Claims and where they were verified (official and vendor sites, checked 2026-12-07):
# - Fourteen allergens ("By law, you must tell your customers if certain food allergens are in the food
#   you prepare"; list includes cereals containing gluten, eggs, sesame, lupin; get ingredient information
#   from the supplier and keep it up to date), FSA Safer food, better business caterers pack:
#   https://www.food.gov.uk/sites/default/files/media/document/sfbb-caterers-pack-fixed_0_3.pdf
# - PPDS ("food that is packaged at the same place it is offered or sold to consumers"; for bakers e.g.
#   sandwiches, cakes, bread packed on the premises before a customer selects them; label with the name of
#   the food and a full ingredients list, allergenic ingredients emphasised; "Also known as Natasha's Law"):
#   FSA guide for bakers, https://www.food.gov.uk/print/pdf/node/6861
#   (HTML version: https://www.food.gov.uk/business-guidance/prepacked-for-direct-sale-ppds-allergen-labelling-changes-for-bakers)
# - Safer food, better business: "a food safety management system based on the principles of HACCP",
#   "for small catering businesses such as restaurants, cafés and takeaways":
#   https://www.food.gov.uk/sites/default/files/media/document/sfbb-introduction_2.pdf
# - Deputy auto-scheduling builds shifts from agreed hours or demand data; "publish your shifts once you
#   are happy with the schedule": https://help.deputy.com/hc/en-au/articles/4688892429839-Using-Auto-scheduling
#   and AI demand forecasting / "Schedule staff based on demand, availability, and budget":
#   https://www.deputy.com/features/smart-scheduling
# - Canva Magic Write: AI text generator for a first draft, e.g. social captions; limited free queries,
#   more with Canva Pro: https://canva.com/magic-write/
# - Google Business Profile posts (updates, offers, events shown on Search and Maps):
#   https://support.google.com/business/answer/7342169 ; review replies are posted publicly under the
#   review, shown as the business: https://support.google.com/business/answer/3474050
# - ChatGPT and Claude: named only as general assistants, no feature claims.
#
# Not used: RotaCloud (its Pro page describes no AI rota building), Square/Toast AI (already in chefs.py).

CHANNEL = "AI for Every Job"
PRESENTER = "bakery_owner"
VOICE = "am_adam"
EPISODE = "AI for Bakery and Cafe Owners in 2026"

SCENES = [
    dict(kind="title", title="AI for Bakery Owners", year="2026",
         sub="Weigh. Mix. Rest. Prove. Shape. Glaze. Slice.",
         beats=[
             dict(tts="A bakery starts in the dark. By the time the first customer orders coffee, you've done half a day's work, and the paperwork is waiting. A I can lighten some of it.",
                  say="A bakery starts in the dark. By the time the first customer orders coffee, you've done half a day's work, and the paperwork is waiting. AI can lighten some of it."),
             dict(tts="I'm Ahday. I run Linnet Bakehouse, a small bakery and café on a busy high street, with Jess on the café side and Kai, our apprentice baker.",
                  say="I'm Ade. I run Linnet Bakehouse, a small bakery and café on a busy high street, with Jess on the café side and Kai, our apprentice baker."),
             dict(say="Today's video is written like a recipe card: weigh, mix, rest, prove, shape, glaze and slice. Each step of the method is a different part of running the place."),
         ]),
    dict(kind="cards", num="01", title="Weigh: scale the recipe",
         beats=[
             dict(say="Step one: weigh. The community choir has ordered a hundred and twenty mince pies for their carol concert. My recipe makes twenty-four. Time to do some scaling."),
             dict(card=("Draft the bigger batch", "Paste your recipe and ask for grams at the new size"),
                  say="I paste in my recipe and ask: scale this from twenty-four pies to a hundred and twenty. Keep everything in grams, and show me the multiplier you used."),
             dict(card=("Ask for the working", "Every sum on show, so a slip has nowhere to hide"),
                  say="Asking for the working matters. If it says five times, I can check each line in seconds. Assistants can get simple sums wrong and still sound completely sure."),
             dict(card=("Fit it to your kit", "Split the batch for your mixer bowl and trays"),
                  say="Then I ask it to split the batch to fit my mixer bowl and my trays, so Kai and I know how many rounds of pastry to make before six."),
             dict(tip="A scaled recipe is a draft until you check the sums and weigh a test batch.",
                  say="But it stays a draft. I check the sums by hand, weigh a test batch and taste it. Pastry doesn't always scale neatly, and the oven knows the difference."),
         ]),
    dict(kind="cards", num="02", title="Mix: the winter menu",
         beats=[
             dict(say="Step two: mix. The winter menu goes up on the chalkboard next week. I know what I'm baking. I need the words, and an assistant is quick with those."),
             dict(card=("Ten lines, keep one", "Ask for options, then finish the best in your voice"),
                  say="I ask: write ten short chalkboard lines for a spiced pear and almond tart, cosy, eight words at most. Most are cheesy. One is close, and I finish it."),
             dict(card=("A menu read from the queue", "Group it, trim long names, flag anything unclear"),
                  say="Then I paste the whole café menu and ask: group this so it's easy to read from the queue, shorten long names, and tell me what's confusing."),
             dict(card=("Your bake, not any bake", "No made-up claims about how it's made"),
                  say="And I check it describes my tart, not any tart. If it says homemade custard and we buy ours in, that goes. The word healthy goes too."),
         ]),
    dict(kind="cards", num="03", title="Rest: allergens & safety",
         beats=[
             dict(tts="Step three: rest. Dough needs to rest, and here A I rests too. Allergens and food safety are where one confident wrong answer could put a customer in hospital.",
                  say="Step three: rest. Dough needs to rest, and here AI rests too. Allergens and food safety are where one confident wrong answer could put a customer in hospital."),
             dict(card=("14 allergens, from labels", "Ingredient labels and supplier specs, never a chatbot"),
                  say="The Food Standards Agency lists fourteen allergens you must tell customers about, from gluten and eggs to sesame and lupin. Ours come from labels and supplier specs, never a chatbot."),
             dict(card=("Packed here? Label it", "Name, full ingredients, allergens emphasised"),
                  say="Anything we pack here before a customer chooses it, like a boxed sandwich or a bagged loaf, needs a label: its name, full ingredients, and allergens emphasised. That's Natasha's Law."),
             dict(card=("Safety: the official pack", "Safer food, better business: methods and diary"),
                  say="Food safety works the same way. The agency's Safer food, better business pack is written for small businesses like cafés. We follow it, not a chatbot."),
         ]),
    dict(kind="cards", num="04", title="Prove: stock and orders",
         beats=[
             dict(say="Step four: prove. Proving takes patience and planning, and so does stock. Run out of butter in December and you're stuck. Over-order cream and it's binned."),
             dict(card=("Count, then ask", "Turn the stock count into a draft supplier order"),
                  say="On Sunday Kai counts the shelves. I type in the counts and next week's bake plan and ask: what will we run short of? Draft an order for each supplier."),
             dict(card=("Plan for the leftovers", "Ideas for day-old bread and fruit going soft"),
                  say="For waste, I ask: on Mondays we often have day-old sourdough and soft pears. Give me ideas for the café counter. Bread pudding wins nearly every time."),
             dict(card=("You know the week", "Markets, weather and school dates change demand"),
                  say="But the assistant doesn't know the Christmas market is on Saturday, or that the schools break up on Friday. I adjust the numbers and check everything before ordering."),
         ]),
    dict(kind="cards", num="05", title="Shape: the rota",
         beats=[
             dict(say="Step five: shape. In December the rota needs as much care as the croissants. Early bakes, a full café, and everybody wants the same Saturday off."),
             dict(card=("Deputy auto-scheduling", "Builds shifts from your rules; live when you publish"),
                  say="On some plans, scheduling apps like Deputy can auto-schedule, building shifts from the hours and demand you set. Nothing goes live until you publish, so you read every shift first."),
             dict(card=("A fair draft, no app", "Shifts, hours and requests in; a draft rota out"),
                  say="No app? Give an assistant the shifts, first names, contracted hours and holiday requests, and ask: draft a fair rota, and flag anyone with too many early starts."),
             dict(card=("Contracts stay human", "Pay, breaks and contracts: ask an adviser"),
                  say="What it must never do is answer employment questions. Pay, breaks, contracts and working-time rules go to official guidance and a qualified adviser. Staff details stay in approved tools."),
         ]),
    dict(kind="cards", num="06", title="Glaze: posts & reviews",
         beats=[
             dict(say="Step six: glaze. The bakes look lovely, but people need to see them. My posting usually happens at nine at night, with flour still on my sleeves."),
             dict(card=("Canva Magic Write", "First-draft captions right inside your design"),
                  say="In Canva, Magic Write drafts text like social captions right beside your design. Free accounts get limited uses. I ask for three captions and keep the plainest."),
             dict(card=("Google Business Profile", "Posts on Search and Maps; replies as the bakery"),
                  say="Our Google Business Profile shows posts on Search and Maps, so the winter menu goes there too. And that's where I reply to reviews, as the bakery."),
             dict(card=("Replies in your own words", "A calm draft first, then rewrite it yourself"),
                  say="For a tricky review, I ask for a short, calm reply to a customer who waited too long for a toastie. Thank them, no excuses. Then I rewrite it myself."),
         ]),
    dict(kind="cards", num="07", title="Slice: the admin",
         beats=[
             dict(say="Step seven: slice. Admin is a whole loaf, but you can cut it into thin slices. A little each day beats a shoebox of receipts in January."),
             dict(card=("Firm, polite emails", "Give the facts; ask for a clear, polite email"),
                  say="A supplier sent the wrong flour twice. I give ChatGPT or Claude the facts and ask for a firm, polite email requesting a credit note. Then I check it and send it.",
                  tts="A supplier sent the wrong flour twice. I give Chat G P T or Claude the facts and ask for a firm, polite email requesting a credit note. Then I check it and send it."),
             dict(card=("Write the routine down", "Opening and closing checklists for new staff"),
                  say="I type out how I close up, in any order, and ask for a numbered closing checklist. Jess checks it against what we really do, then it goes up."),
             dict(card=("Prices and VAT: a pro", "Pricing, tax and loans go to your accountant"),
                  tts="A I can explain a word I don't understand. But it doesn't set our prices or advise on V A T, tax or loans. Those decisions are ours, made with our accountant.",
                  say="AI can explain a word I don't understand. But it doesn't set our prices or advise on VAT, tax or loans. Those decisions are ours, made with our accountant."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before the last slice, three rules from Linnet Bakehouse. They're chalked on the board above the mixer, where Kai and Jess see them every morning."),
             dict(card=("1   Labels, not chatbots", "Allergens from labels, specs and official guidance"),
                  tts="Rule one: labels, not chatbots. Allergen information comes from ingredient labels, supplier specs and official guidance. Food safety follows your official pack and records. A I never fills the gap.",
                  say="Rule one: labels, not chatbots. Allergen information comes from ingredient labels, supplier specs and official guidance. Food safety follows your official pack and records. AI never fills the gap."),
             dict(card=("2   Weigh it yourself", "Recipes, orders and rotas are drafts until checked"),
                  say="Rule two: weigh it yourself. A scaled recipe, a stock order or a rota is only a draft. You check the sums, weigh the test batch, and sign it off."),
             dict(card=("3   People decide money", "Prices, tax and contracts go to qualified people"),
                  say="Rule three: people decide the big things. Prices, tax, contracts and staff questions go to you and qualified advisers. Keep staff and customer details out of unapproved tools."),
         ]),
    dict(kind="title", title="Out of the oven", year="",
         sub="Pick one step from the recipe card and try it this week.",
         beats=[
             dict(say="You don't need all of this before tomorrow's bake. Pick one step, maybe the chalkboard lines or Sunday's stock order, and try it this week."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
