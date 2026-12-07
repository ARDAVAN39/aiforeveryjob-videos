"""Episode: AI for Teaching Assistants in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the lanyard. Made-up teaching assistant Sam (early thirties) works in Year 3 at a made-up primary
#   school, Larkwhistle Primary, in a made-up seaside town, Marram Bay. Behind his ID badge he keeps a
#   small stack of laminated prompt cards, one per job, and each card scene flips to the next card:
#   the teacher's plan, resources, one task three ways, reading support, small-group admin, his own
#   learning, and the back of the lanyard (the safeguarding card: what never goes into AI, and who to
#   go to). The class teacher, Mrs Okafor (made up), leads; Sam adapts and prepares under her plan.
#   Name check: a web search for "Larkwhistle Primary" (2026-12-07) found no school of that name.
#   Different from teachers.py (a teacher's own week: planning, quizzes, marking, families, IEPs,
#   integrity; Gemini in Classroom, Teach in Copilot, Diffit, MagicSchool, Brisk), childcare_workers.py
#   (noticeboard pins; Canva Magic Write, Famly, brightwheel), students.py (study and applications) and
#   librarians.py (patron questions as titles). Not a clock, calendar, tracker board, recipe, song,
#   noticeboard or binder structure. Different tools from teachers.py: Oak's Aila, Widgit Online,
#   Immersive Reader, and the Gemini app on a school account.
#   Scope (queue note): resource prep, differentiation ideas, reading support and admin. Follow school
#   policy; never pupils' names, personal data, SEN details or photos in unapproved tools; anonymise;
#   safeguarding concerns go straight to the DSL following school procedure, never into a chatbot; the
#   teacher leads and decides. AI does not identify dyslexia or any SEN need. Decodable text ideas are
#   checked against the school's phonics scheme. No medical, legal or diagnostic content. No prices,
#   statistics or percentages.
#
# Claims and where they were verified (vendor / official sites, checked 2026-12-07):
# - DfE "Generative artificial intelligence (AI) in education" (England): recommends personal data is not
#   entered into generative AI tools; staff use professional judgement; AI-generated content needs checking
#   for accuracy and appropriateness, and can be inaccurate; schools set their own approach. Script keeps
#   this general ("the D f E has published guidance ... check what AI makes, keep personal data out"):
#   https://www.gov.uk/government/publications/generative-artificial-intelligence-in-education/generative-artificial-intelligence-ai-in-education
# - Oak National Academy's Aila: free AI lesson assistant; builds a lesson plan and resources step by step
#   (slides, starter and exit quizzes, worksheets); national curriculum-aligned, geared to UK classrooms;
#   "Everything you create is fully editable"; can adapt for reading age, for SEND pupils, and for stretch
#   and challenge; teachers "must not input personally identifiable information into Aila"; check all
#   resources carefully before use:
#   https://www.thenational.academy/blog/introducing-aila-for-ai-lesson-planning
#   https://support.thenational.academy/aila-faqs
# - Widgit Online: "Template-driven symbol resources from your browser"; "Symbols as you type"; visual
#   timetables, curriculum resources, vocabulary sheets; print or share. The vendor page does not call it
#   AI, so the script does not either:
#   https://www.widgit.com/products/widgit-online/
# - Immersive Reader (Microsoft Learning Tools, in Word, OneNote, Edge and other apps): read aloud, line
#   focus "to highlight smaller pieces of longer content", picture dictionary "a visual representation of a
#   word", syllables, parts of speech:
#   https://support.microsoft.com/en-us/education/student-help-center/boost-reading-comprehension-with-learning-tools
# - Gemini app on a Google Workspace for Education account: admins control access; for Education edition
#   users "chats and uploaded files won't be reviewed by human reviewers or otherwise used to improve
#   generative AI models". Script only says the school has switched it on for staff and set its rules:
#   https://knowledge.workspace.google.com/admin/gemini/gemini-for-google-workspace-faq-education
# - Fact-check 2026-12-07: all above re-opened and confirmed (DfE page updated 12 Aug 2025; Immersive
#   Reader line focus shows one, three or five lines; Picture Dictionary is in Word/OneNote for the web).
#   Rule three softened to "AI can get ... wrong" (DfE: content can be inaccurate, not always wrong).
#
# Not used: Microsoft Reading Coach (support page says it currently supports US-English only), Canva
#   Magic Write (already in childcare_workers.py and librarians.py).

CHANNEL = "AI for Every Job"
PRESENTER = "ta"
VOICE = "am_michael"
EPISODE = "AI for Teaching Assistants in 2026"

SCENES = [
    dict(kind="title", title="AI for Teaching Assistants", year="2026",
         sub="Six cards on a lanyard. One on the back.",
         beats=[
             dict(tts="Hi, I'm Sam. I'm a teaching assistant in Year 3 at Larkwhistle Primary, a made-up school in a made-up seaside town. Thirty children, one teacher, and me.",
                  say="Hi, I'm Sam. I'm a teaching assistant in Year 3 at Larkwhistle Primary, a made-up school in a made-up seaside town. Thirty children, one teacher, and me."),
             dict(say="Behind my ID badge I keep a few laminated cards, each with a prompt that saves time. Today I'll flip through them, one job at a time, to show where AI fits in.",
                  tts="Behind my I D badge I keep a few laminated cards, each with a prompt that saves time. Today I'll flip through them, one job at a time, to show where A I fits in."),
             dict(tts="First, the ground rules. Mrs Okafor, our class teacher, leads and decides. I follow our school's A I policy. And pupils' personal details never go into an unapproved tool.",
                  say="First, the ground rules. Mrs Okafor, our class teacher, leads and decides. I follow our school's AI policy. And pupils' personal details never go into an unapproved tool."),
         ]),
    dict(kind="cards", num="01", title="Card 1: the teacher's plan",
         beats=[
             dict(say="Card one: where everything starts, Mrs Okafor's plan. My job is to support her lesson, not invent a new one. So first, I read the plan properly."),
             dict(card=("Ask what the goal is", "Paste the objective, ask what pupils must understand"),
                  say="I paste in only the learning objective, say, adding three digit numbers, and ask: what must a Year 3 pupil understand here, and where do they usually go wrong?"),
             dict(card=("Use the approved tool", "Our school switched on the Gemini app for staff"),
                  tts="Our school has switched on the Gemini app on our staff Google accounts, with clear rules. That's the one I use. Your school might choose something else. Ask first.",
                  say="Our school has switched on the Gemini app on our staff Google accounts, with clear rules. That's the one I use. Your school might choose something else. Ask first."),
             dict(card=("Show the teacher first", "She says yes, changes it, or says no"),
                  say="Anything I make goes past Mrs Okafor before a child sees it. Sometimes she loves it. Sometimes she says, not quite, we teach it a different way. She's right."),
             dict(tip="The DfE has published guidance: check what AI makes, keep personal data out.",
                  tts="In England, the D f E has published guidance on A I in education. In short: check everything A I produces carefully, and keep personal data out of it.",
                  say="In England, the DfE has published guidance on AI in education. In short: check everything AI produces carefully, and keep personal data out of it."),
         ]),
    dict(kind="cards", num="02", title="Card 2: resources",
         beats=[
             dict(say="Card two: resources. Word mats, sentence starters, a quick end of lesson game. This is where a little help saves me the most evenings, if I check carefully."),
             dict(card=("Oak's Aila", "Free lesson assistant; plans, slides and quizzes to edit"),
                  tts="Mrs Okafor sometimes starts with Aila, Oak National Academy's free A I lesson assistant. It builds slides, quizzes and worksheets you can edit, and Oak says to check everything.",
                  say="Mrs Okafor sometimes starts with Aila, Oak National Academy's free AI lesson assistant. It builds slides, quizzes and worksheets you can edit, and Oak says to check everything."),
             dict(card=("A word mat in one go", "Ten key words, child-friendly meanings, one example"),
                  say="My prompt for a word mat: ten key words for a Year 3 lesson on the Stone Age, each with a short, child friendly meaning and one example sentence."),
             dict(card=("Widgit Online", "Symbol resources from templates, symbols as you type"),
                  tts="For visual timetables and symbol word mats, our school uses Widgit Online. You pick a template, type the words, and symbols appear as you type. Then you print.",
                  say="For visual timetables and symbol word mats, our school uses Widgit Online. You pick a template, type the words, and symbols appear as you type. Then you print."),
         ]),
    dict(kind="cards", num="03", title="Card 3: three ways in",
         beats=[
             dict(say="Card three: differentiation ideas. Mrs Okafor decides who needs what. I prepare options, so one task works for children who need more steps, and those who need stretch."),
             dict(card=("Smaller steps", "Break one task into a checklist with a worked example"),
                  say="I ask: break this column addition task into five small steps, as a simple checklist, plus one fully worked example. Same goal, just more, smaller stairs."),
             dict(card=("Hands-on version", "The same idea with counters, place value cards or drawing"),
                  say="Then: suggest a hands on version of the same task using counters, cubes or place value cards. Practical ideas like these are where assistants are surprisingly useful."),
             dict(card=("A stretch question", "One why or what-if question for pupils who finish early"),
                  say="And for the quick finishers: write two why questions that make them explain their thinking. I bring all three versions to Mrs Okafor, and she chooses."),
         ]),
    dict(kind="cards", num="04", title="Card 4: reading support",
         beats=[
             dict(tts="Card four is my favourite: reading. I run small reading groups every morning. A I gives me ideas fast, but our phonics scheme and Mrs Okafor always come first.",
                  say="Card four is my favourite: reading. I run small reading groups every morning. AI gives me ideas fast, but our phonics scheme and Mrs Okafor always come first."),
             dict(card=("Decodable text ideas", "Only sounds taught so far, checked against our scheme"),
                  say="I list the sounds the group has been taught and ask for a short story using only those. Then I check every word against our phonics scheme. Tricky words sneak in."),
             dict(card=("Questions and word cards", "Retrieval, inference and vocabulary from one text"),
                  say="For a class book chapter: write three retrieval questions, two inference questions, and five vocabulary cards with simple meanings. I fix anything that doesn't match the actual text."),
             dict(card=("Immersive Reader", "Read aloud, line focus, picture dictionary, syllables"),
                  tts="In Word or One Note, Immersive Reader can read text aloud, use line focus to show a few lines at a time, show a picture dictionary, and split words into syllables.",
                  say="In Word or OneNote, Immersive Reader can read text aloud, use line focus to show a few lines at a time, show a picture dictionary, and split words into syllables."),
             dict(tip="AI never identifies dyslexia or any need. Concerns go to the teacher and SENCo.",
                  tts="One honest limit. A I cannot tell you whether a child has dyslexia or any other need. If you notice something, tell the teacher and the senco. That's their job.",
                  say="One honest limit. AI cannot tell you whether a child has dyslexia or any other need. If you notice something, tell the teacher and the SENCo. That's their job."),
         ]),
    dict(kind="cards", num="05", title="Card 5: group admin",
         beats=[
             dict(tts="Card five: admin. Nobody becomes a teaching assistant for the paperwork, but there's plenty of it. Here A I helps me with templates and wording, not with children's records.",
                  say="Card five: admin. Nobody becomes a teaching assistant for the paperwork, but there's plenty of it. Here AI helps me with templates and wording, not with children's records."),
             dict(card=("A blank session log", "Columns for date, skill and next step, names added later"),
                  say="I ask for a blank template for intervention notes: date, skill practised, what went well, next step. The names go in later, on the school system, never in the chat."),
             dict(card=("Tidy my own notes", "Turn scribbles into a short update for the teacher"),
                  say="After a group, I type my own quick notes using initials only, for example, fluency better, still stuck on split digraphs, and ask for a clear three line update."),
             dict(card=("Labels and displays", "Headings, captions and checklists for the classroom"),
                  say="And the little jobs: display headings, tray labels, a five step tidy up checklist. Quick to draft, then I check every spelling, because children copy the wall."),
         ]),
    dict(kind="cards", num="06", title="Card 6: my own learning",
         beats=[
             dict(say="Card six is just for me. Teaching assistants are asked to support maths, phonics and science, sometimes in one morning. An assistant is a patient tutor when I'm unsure."),
             dict(card=("Explain the method", "How a method works, the way a child would meet it"),
                  say="Before maths I ask: explain column subtraction with exchanging, step by step, as if I'm the child. Then I check it matches our school's calculation policy."),
             dict(card=("Quiz me", "Five questions on today's topic before I teach it"),
                  say="Then: quiz me with five questions on the Stone Age, one at a time. If I can't answer them, I'm not ready to help eight year olds with them."),
             dict(card=("Practise the hard bit", "Rehearse how to explain a mistake kindly"),
                  say="And I rehearse wording: how do I tell a child an answer is wrong without knocking their confidence? I try a few phrases out loud first."),
         ]),
    dict(kind="cards", num="07", title="The back of the lanyard",
         beats=[
             dict(say="Now I turn the lanyard over. On the back is the most important card. It lists what never goes into a chatbot, and who I go to instead."),
             dict(card=("Pupils' personal data", "No names, photos, reports, SEN details or work with names"),
                  tts="No pupil names, photos, reports, send details or work with names on it in unapproved tools. When I need an example, I anonymise it or make it up.",
                  say="No pupil names, photos, reports, SEND details or work with names on it in unapproved tools. When I need an example, I anonymise it or make it up."),
             dict(card=("Safeguarding to the DSL", "Follow school procedure straight away, never ask AI"),
                  tts="If a child says something worrying, I follow our safeguarding procedure and go straight to the D S L. I never type it into a chatbot, or ask one what to do.",
                  say="If a child says something worrying, I follow our safeguarding procedure and go straight to the DSL. I never type it into a chatbot, or ask one what to do."),
             dict(card=("No diagnosis, no advice", "Health, needs and behaviour plans belong to experts"),
                  say="And no diagnosis or medical questions about children. Health, needs and behaviour plans belong to the teacher, the specialists and the family. A chatbot doesn't know the child."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="So that's my lanyard. If you remember nothing else, remember these three rules. They work whichever tools your school chooses, and they keep children safe."),
             dict(card=("1   The teacher leads", "You prepare and adapt; the teacher decides"),
                  say="Rule one: the teacher leads. You prepare, adapt and suggest. The teacher decides what is taught, who gets which version, and what goes in front of children."),
             dict(card=("2   Protect the children", "Policy, approved tools, and safeguarding to the DSL"),
                  tts="Rule two: protect the children. Follow your school's A I policy, use approved tools, anonymise everything, and take any safeguarding worry straight to the D S L, every time.",
                  say="Rule two: protect the children. Follow your school's AI policy, use approved tools, anonymise everything, and take any safeguarding worry straight to the DSL, every time."),
             dict(card=("3   Check every word", "Phonics, facts, spellings and answers, before use"),
                  tts="Rule three: check every word. A I can get phonics, facts, spellings and answers wrong, and sounds sure anyway. If a child will read it, you read it first.",
                  say="Rule three: check every word. AI can get phonics, facts, spellings and answers wrong, and sounds sure anyway. If a child will read it, you read it first."),
         ]),
    dict(kind="title", title="Start with one card", year="",
         sub="Make one prompt card and try it this week.",
         beats=[
             dict(say="You don't need a whole lanyard by Monday. Write one prompt on one card, maybe a word mat, show your teacher, and try it this week."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
