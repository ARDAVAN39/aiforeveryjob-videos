"""Episode: AI for Childcare and Nursery Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the room noticeboard, pinned item by pinned item, for one half-term topic: "Mini Beasts".
#   Made-up room leader Maya runs the Caterpillar Room (two and three year olds) at Willowbrook Nursery,
#   a made-up nursery. The children found a snail in the garden, so the topic is Mini Beasts, and each
#   scene is one item pinned on the room's cork noticeboard: the topic web, the activity cards, the parent
#   newsletter, the same newsletter in other languages, the staff side (rota, meeting agenda), the things
#   that are NEVER pinned (kept in the "locked drawer": children's data, observations, health info,
#   safeguarding), and Maya's own learning card.
#   Different from teachers.py (a teacher's week: lessons, quizzes, marking, IEPs, student integrity) and
#   social_workers.py (before / after the visit / desk), and from the clock-time, tracker-board,
#   production-board, 90-day, seven-readers, grant and book structures used before.
#   Look for the designer: Maya, late twenties, curly dark hair tied up with a yellow scrunchie, warm
#   smile, green nursery polo shirt with a lanyard, grey cardigan with rolled sleeves. The room: a bright
#   nursery room with low wooden shelves, a soft rug, small chairs, a tuff tray with toy insects and
#   magnifying glasses, paper ladybirds and a "Mini Beasts" banner above a big cork noticeboard covered in
#   pinned cards, and a window onto a garden.
#   Scope (queue note): activity ideas, parent updates, planning and admin only. Never children's names,
#   photos, observations or learning journal content in unapproved tools; safeguarding concerns go to the
#   Designated Safeguarding Lead and setting procedure, never to AI; AI never writes assessments or
#   judgements about a child; allergy, medical, dietary and health information is never handled by AI and
#   food activities are checked by staff against allergy records; risk assessments are done by staff.
#   No medical, legal or financial advice. No prices or statistics.
#
# Tool claims and where they were verified (vendor / official sites, checked 2026-12-04):
# - EYFS: "the standards that school and childcare providers must meet" for learning, development and care
#   from birth to 5; "Applies to England"; current versions came into force 1 September 2026:
#   https://www.gov.uk/government/publications/early-years-foundation-stage-framework--2
# - Canva Magic Write: Canva's AI writing assistant; "help you to get out your first draft, fast"; can
#   write in a specified tone, from playful to formal:
#   https://www.canva.com/learn/ai-writing-assistant-magic-write/
# - Famly Sidekick: writing assistant that can "Fix grammar, spelling, and tone in every single observation,
#   assessment, message, and post" (the script only uses it for messages and posts); the help article
#   says output may be incorrect and "it is very important that you carefully read and review the output";
#   works in Newsfeed posts and Messages; a manager grants the "Can use Sidekick" permission per role;
#   UK pricing page lists Sidekick as included on Foundation, Premium and Professional (Danish help page
#   lists it as a paid add-on there); data entered is not used to train the AI. Brand name is "family"
#   without the i; no official pronunciation note found, so tts says "Family":
#   https://www.famly.co/demo/sidekick
#   https://intercom.help/famly-help-center/en/articles/8205966-sidekick-writing-assistant
#   https://www.famly.co/pricing
#   https://help.famly.co/en/articles/9059315-sidekick
# - Google Translate document translation (desktop): click Documents, choose languages, upload; formats
#   .docx, .pdf, .pptx, .xlsx; "Document translation isn't available on smaller screens or mobile":
#   https://support.google.com/translate/answer/2534559?hl=en&co=GENIE.Platform%3DDesktop
# - brightwheel AI: "a built-in feature of brightwheel, not a separate product"; answers questions on
#   "billing, enrollment, attendance, ratios, rosters, staff, and family contacts"; answers "pulled from
#   your program's live brightwheel data"; "never acts without your approval"; optional; web version only:
#   https://mybrightwheel.com/ai-assistant/
# - Copilot in Word: "Ask Copilot to create a first draft from a simple request, detailed prompt, outline,
#   notes, or reference files"; "Review and verify details, especially facts, numbers, citations":
#   https://support.microsoft.com/en-us/office/draft-and-add-content-with-copilot-in-word-069c91f0-9e42-4c9a-bbce-fddf5d581541
# - General assistants: named only as "an assistant" / "an approved assistant"; no feature claims.
# - Checked and NOT used (no specific AI feature confirmed on the vendor site): Tapestry, Blossom
#   Educational, Kinderly, ParentZone, Storypark.

CHANNEL = "AI for Every Job"
PRESENTER = "childcare"
VOICE = "af_bella"
EPISODE = "AI for Childcare and Nursery Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Childcare Workers", year="2026",
         sub="One topic, pin by pin.",
         beats=[
             dict(say="Hi, I'm Maya. I'm the room leader in the Caterpillar Room at Willowbrook, a made-up nursery. Twelve two and three year olds, a busy team, and plenty of paperwork."),
             dict(tts="This half term our topic is Mini Beasts. Today I'll walk you along our room noticeboard, one pinned item at a time, and show where A I helped put it there.",
                  say="This half term our topic is Mini Beasts. Today I'll walk you along our room noticeboard, one pinned item at a time, and show where AI helped put it there."),
             dict(tts="One promise first. A I helps with ideas, parent updates, planning and admin. Children's names, photos and observations never go into it, and safeguarding always comes first.",
                  say="One promise first. AI helps with ideas, parent updates, planning and admin. Children's names, photos and observations never go into it, and safeguarding always comes first."),
         ]),
    dict(kind="cards", num="01", title="Pin 1: the topic web",
         beats=[
             dict(say="Pin one, top left: the topic web. The children found a snail in the garden and haven't stopped talking about bugs since. So, Mini Beasts for six weeks."),
             dict(card=("Start from their interests", "Children's interests in; a web of play ideas out"),
                  say="I ask an assistant: our two and three year olds love snails, worms and ladybirds. Suggest a topic web of play ideas across all areas of learning."),
             dict(card=("Your curriculum framework", "In England, the EYFS; elsewhere, your own framework"),
                  tts="In England, nurseries follow the Early Years Foundation Stage, the E Y F S. Elsewhere, use your own framework. I ask it to link each idea to an area, then check every link myself.",
                  say="In England, nurseries follow the Early Years Foundation Stage, the EYFS. Elsewhere, use your own framework. I ask it to link each idea to an area, then check every link myself."),
             dict(card=("You know the room", "Cut what won't work for your children and space"),
                  say="Then I edit hard. It suggested a pond dipping morning. We don't have a pond. The assistant gives me a starting list. My team and I know these children."),
         ]),
    dict(kind="cards", num="02", title="Pin 2: activity cards",
         beats=[
             dict(say="Pin two: the activity cards. Each idea is a small card on the board, so anyone on the team can pick it up and run it."),
             dict(card=("One idea, three ages", "Adapted for babies, twos and preschoolers"),
                  say="Prompt: give me a bug hunt activity for twos, with a simpler version for babies and a stretch for preschoolers. Include resources and three questions staff could ask."),
             dict(card=("Rainy day backup", "An indoor version for when the garden is closed"),
                  say="Then the rainy day backup: turn this garden bug hunt into an indoor version using toy insects, torches and a tuff tray. It rains a lot here."),
             dict(card=("Songs and rhymes", "New verses to tunes the children already know"),
                  say="It's good at songs too. Ask for a new verse about a wiggly worm, to a tune the children already know. Try it on your team first, because some verses flop."),
             dict(tip="Staff do every risk assessment. Food activities are checked against allergy records.",
                  say="Two firm lines. Staff do risk assessments, never AI. And any food activity, like ladybird biscuits, is checked by staff against the setting's allergy records first.",
                  tts="Two firm lines. Staff do risk assessments, never A I. And any food activity, like ladybird biscuits, is checked by staff against the setting's allergy records first."),
         ]),
    dict(kind="cards", num="03", title="Pin 3: the newsletter",
         beats=[
             dict(say="Pin three: the parent newsletter. Parents want to know what the room is up to, and how to continue it at home. Warm, short, and easy to read on a phone."),
             dict(card=("Canva Magic Write", "Gets a first draft out fast, in the tone you ask for"),
                  say="We design ours in Canva. Its Magic Write tool gets a first draft out fast, in the tone you ask for. I give it the topic, key dates, and one home idea."),
             dict(card=("Ideas for home", "Simple, free things families can try together"),
                  say="My favourite prompt: suggest three free ways families can explore mini beasts at home, like spotting spiders' webs on a walk. Nothing that needs a garden."),
             dict(card=("Famly Sidekick", "Fixes grammar, spelling and tone in messages and posts"),
                  tts="Our sister nursery uses Family. Its Sidekick writing assistant fixes grammar, spelling and tone in messages and posts. Family itself says to review every suggestion carefully.",
                  say="Our sister nursery uses Famly. Its Sidekick writing assistant fixes grammar, spelling and tone in messages and posts. Famly itself says to review every suggestion carefully."),
         ]),
    dict(kind="cards", num="04", title="Pin 4: in every language",
         beats=[
             dict(say="Pin four hangs beside it: the same newsletter in other languages. Our families speak Polish, Urdu, Portuguese and more at home, and everyone deserves to understand it."),
             dict(card=("Plain English first", "Short sentences, no idioms, then translate"),
                  say="First I ask an assistant: rewrite this in plain English, with short sentences and no idioms. Phrases like creepy crawly fun can come out very strangely in another language."),
             dict(card=("Google Translate", "On a computer, translates Word and PDF documents"),
                  tts="Google Translate on a computer can translate a whole document, like a Word file or a P D F. I only translate the general newsletter, never anything about one child.",
                  say="Google Translate on a computer can translate a whole document, like a Word file or a PDF. I only translate the general newsletter, never anything about one child."),
             dict(card=("A fluent colleague checks", "A fluent speaker reads it before it goes home"),
                  say="Then a fluent colleague, or a parent who has kindly offered, reads each version before it goes out. Machine translation can get the tone, or a key date, wrong."),
         ]),
    dict(kind="cards", num="05", title="Pin 5: rota and admin",
         beats=[
             dict(say="Pin five is the staff side of the board: the rota, the meeting agenda, and the resources list. This is the paperwork that eats a room leader's evenings."),
             dict(card=("A first-draft rota", "Shifts and breaks drafted; the manager checks ratios"),
                  say="I give an approved assistant our hours, shift patterns and break rules, using job roles, not names. It drafts a rota. The manager checks ratios and signs it off."),
             dict(card=("brightwheel AI", "Answers questions from your own program's data"),
                  tts="Settings that use brightwheel have brightwheel A I, which answers questions from the program's own data, like attendance or staff to child ratios. It never acts without approval.",
                  say="Settings that use brightwheel have brightwheel AI, which answers questions from the program's own data, like attendance or staff to child ratios. It never acts without approval."),
             dict(card=("Copilot in Word", "Drafts an agenda or a first draft from your notes"),
                  say="For staff meetings, Copilot in Word can turn my notes into a first draft agenda. Microsoft's own advice is to review and verify the details, and I always do."),
         ]),
    dict(kind="cards", num="06", title="Never on the board",
         beats=[
             dict(say="Now the most important part. Some things never go near a general AI tool, however busy the week gets. Think of them as pins that live in a locked drawer.",
                  tts="Now the most important part. Some things never go near a general A I tool, however busy the week gets. Think of them as pins that live in a locked drawer."),
             dict(card=("Children's personal data", "No names, photos, observations or journal entries"),
                  say="Children's names, photos, observations and learning journal entries stay in your setting's approved systems, under its policy. Never paste them into a general chatbot, not even to fix spelling."),
             dict(card=("Your professional judgement", "Observations and assessments are your own work"),
                  tts="A I never writes an assessment or a judgement about a child. Observations are your own professional work. You were there, you watched, and you know that child.",
                  say="AI never writes an assessment or a judgement about a child. Observations are your own professional work. You were there, you watched, and you know that child."),
             dict(card=("Health stays with staff", "Allergies, medical and dietary needs: staff only"),
                  tts="Allergy, medical, dietary and health information is never handled by A I. It stays in the setting's records, with staff. And nothing here is medical or legal advice.",
                  say="Allergy, medical, dietary and health information is never handled by AI. It stays in the setting's records, with staff. And nothing here is medical or legal advice."),
             dict(tip="Any safeguarding worry goes to your DSL, following setting procedure. Never to AI.",
                  tts="And any safeguarding concern goes straight to your Designated Safeguarding Lead, following your setting's procedure. Never to an A I tool. Not for advice, and not for wording.",
                  say="And any safeguarding concern goes straight to your Designated Safeguarding Lead, following your setting's procedure. Never to an AI tool. Not for advice, and not for wording."),
         ]),
    dict(kind="cards", num="07", title="Pin 6: my learning card",
         beats=[
             dict(say="Last pin, bottom right, is mine: my learning card. Room leaders never stop learning, and an assistant makes a patient tutor for ten minutes at nap time."),
             dict(card=("Explain it simply", "A theory explained with everyday nursery examples"),
                  say="Try: explain schemas, like transporting or enveloping, in plain words, with examples I might see in a toddler room. Then check it against your training notes."),
             dict(card=("Quiz me", "Five questions on what you learned, with answers"),
                  say="After a training course, ask it to quiz you with five questions on what you learned, and to explain any you get wrong. It sticks far better than rereading."),
             dict(card=("Practise a tricky chat", "Rehearse a parent conversation with made-up details"),
                  say="And rehearse. Say: play a parent who is upset that their child came home with muddy clothes, so I can practise staying calm. Use made up details only."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Six pins, one locked drawer, and a few evenings given back. Underneath it all sit three rules. They hold whatever tools your setting chooses. Here they are."),
             dict(card=("1   Children's data stays safe", "Approved tools and setting policy, every time"),
                  say="Rule one: children's data stays safe. No names, photos or observations in unapproved tools. Use only what your setting approves, and follow its policy every time."),
             dict(card=("2   Safeguarding goes to people", "Concerns go to your DSL, never to AI"),
                  say="Rule two: safeguarding goes to people. Any concern goes to your Designated Safeguarding Lead, following procedure. And judgements about children stay with you and your team."),
             dict(card=("3   You check everything", "Activities, translations and rotas, before use"),
                  tts="Rule three: you check everything. A I makes mistakes. Read every draft, have a fluent speaker check translations, and keep risk assessments and allergy checks with staff.",
                  say="Rule three: you check everything. AI makes mistakes. Read every draft, have a fluent speaker check translations, and keep risk assessments and allergy checks with staff."),
         ]),
    dict(kind="title", title="Start with one pin", year="",
         sub="Pick one idea from this board and try it this week.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one pin, maybe the newsletter or a rainy day activity card, try it this week, and keep what works for your room."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
