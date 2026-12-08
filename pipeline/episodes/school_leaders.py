"""Episode: AI for Headteachers and School Leaders in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the signature line. Made-up headteacher Femi Adeyemi (man) leads a made-up primary school,
#   Tallowmere Primary, in a made-up town, Brindlecombe. Every card scene is one paper that ends on his
#   desk waiting for a signature (our own AI policy, the homework policy refresh, a snow-day letter home,
#   the head's report to governors, next year's timetable, the school improvement plan), and the lead-in
#   says who really signs it off (often the governors, not him). Scene 07 is the pile AI never touches
#   (safeguarding, exclusions, staff decisions). Theme throughout: AI drafts, the leader and governors decide.
#   Name check: web searches for "Tallowmere Primary School" and "Brindlecombe" (2026-12-08) found no
#   school or place of those names (only similar names such as Talbot Primary and Brimblecombe).
#   Different from teachers.py (a teacher's week: lessons, quizzes, marking, families, IEPs; Gemini in
#   Classroom, Teach in Copilot, Diffit, MagicSchool, Brisk), teaching_assistants.py (the lanyard of
#   prompt cards; Aila, Widgit, Immersive Reader), lecturers.py (one module, one term), childcare_workers.py
#   (noticeboard), managers.py (a manager's week; Copilot in Teams, Otter, Notion), meetings.py (agenda)
#   and performance_review.py (review folder). Not a clock, calendar, tracker board, recipe, noticeboard,
#   binder, lanyard, stop-by-stop walk, folder or term structure. Main tools new to the channel's school
#   episodes: Microsoft 365 Copilot Chat on a school account, Arbor AI / Ask Arbor (MIS), the DfE product
#   safety standards and data protection guidance; Gemini in Google Docs (writing features) briefly.
#   Scope (queue note): policy drafting, letters home, governor reports, timetabling and planning admin
#   only. Safeguarding and staffing decisions stay with people; no pupil or staff personal data in
#   unapproved tools; follow official education guidance; policies checked against official guidance and
#   approved through the school's own process (governors). Exclusions, safeguarding cases, staff
#   performance/capability and hiring are never delegated to AI. No legal, HR, medical or financial
#   advice. No prices, statistics or percentages. Timetable constraints use roles, not names.
#
# Claims and where they were verified (vendor / official sites, checked 2026-12-08):
# - DfE "Generative artificial intelligence (AI) in education" (England, updated 12 Aug 2025): "Schools
#   and colleges are free to make their own choices about the most suitable use cases"; "Teachers,
#   leaders and staff must use their professional judgement when using these tools"; "Any content
#   produced requires critical judgement to check for appropriateness and accuracy"; "It is recommended
#   that personal data is not used in generative AI tools"; "Schools and colleges may wish to review
#   homework policies, and other types of unsupervised study"; refers to Keeping children safe in education:
#   https://gov.uk/government/publications/generative-artificial-intelligence-in-education/generative-artificial-intelligence-ai-in-education
#   (the www.gov.uk spelling of the same URL timed out on a permission prompt; the gov.uk one opened.)
# - DfE "Generative AI: product safety standards" (updated 19 Jan 2026): "mainly intended for edtech
#   developers and suppliers"; "Schools and colleges may also find these standards helpful"; covers
#   filtering, monitoring, security, privacy and data protection and more:
#   https://www.gov.uk/government/publications/generative-ai-product-safety-standards/generative-ai-product-safety-standards
# - DfE "Generative AI and data protection in schools" (updated 25 Nov 2026): "check that the type of tool
#   being used is approved by your school"; if entering pupils' personal data "you must discuss this with
#   your data protection officer before using the tool this way"; time can be saved "without including
#   personal data":
#   https://www.gov.uk/guidance/data-protection-in-schools/generative-artificial-intelligence-ai-and-data-protection-in-schools
# - Microsoft 365 Copilot Chat for education: available when signed in with a school or work account to
#   faculty and staff; "enterprise data protection"; can "summarize or analyze files". Script: "with my
#   school account ... can summarise or analyse files I upload" (no price or licence claim):
#   https://www.microsoft.com/en-gb/education/products/copilot-in-education
# - Gemini in Google Docs: "Highlight text to Rephrase, Shorten, Elaborate, Bulletize, or Summarize";
#   "update the content to More formal or More casual"; "requires an eligible Google Workspace or Google
#   AI plan" (script: "if your school has it"):
#   https://support.google.com/docs/answer/13951448?hl=en
# - Arbor AI / Ask Arbor (Arbor MIS): "Just ask a question and get the data straight from Arbor";
#   drafts emails, letters or SMS in a chosen tone and languages; "As an Arbor admin you decide who has
#   access to Arbor AI": https://arbor-education.com/arbor-ai/
#   Ask Arbor for Admins and SLT: retrieves whole-school data; uses include governor and Ofsted reporting;
#   the Data Explorer lists each calculated data point and its base group, so you can confirm the
#   calculations "were based on the data you expected it to use":
#   https://support.arbor-education.com/hc/en-us/articles/35667319160093
#
# Not used: Oak's Aila (already in teaching_assistants.py and about lesson planning); Bromcom, Canva and
#   timetabling software AI features (not checked on vendor pages, so the timetable scene names no tool);
#   Arbor "governor packs" (listed as "coming soon" on the vendor page); Google's Education add-on and
#   licence details (unclear across pages, so the script only says "if your school has it").
#
# Fact-check 2026-12-08 (independent checker, pages opened fresh): confirmed DfE "Generative AI in
#   education" (updated 12 Aug 2025: own use cases, professional judgement, check for appropriateness and
#   accuracy, personal data not recommended, may review homework policies, KCSIE obligations); DfE product
#   safety standards (updated 19 Jan 2026: mainly for edtech developers/suppliers, schools may find them
#   helpful); DfE "Generative AI and data protection in schools" (updated 25 Nov 2026: check the tool is
#   approved by your school, seek advice from your DPO or IT lead, save time without personal data);
#   KCSIE 2026 part one (updated 17 Nov 2026: report concerns to the DSL or deputy without delay, follow
#   the child protection policy); statutory "School suspensions and permanent exclusions" guidance
#   (updated 26 Jul 2026); Copilot Chat (school or work account, faculty and staff, enterprise data
#   protection, summarize or analyze files; needs an eligible Microsoft 365 A1/A3/A5 licence); Gemini in
#   Docs Refine options (Rephrase, Shorten, More formal, More casual) and "eligible Google Workspace or
#   Google AI plan"; Arbor AI (admin decides access, school must opt in; Ask Arbor compares attendance
#   between terms; Data Explorer shows each data point's base group; governor packs still "coming soon",
#   correctly not used). Made-up names: no school "Tallowmere Primary", no place "Brindlecombe", no
#   headteacher "Femi Adeyemi" found. Edits: (1) Copilot card "On a school account: ..." -> "Eligible
#   school licence: ..." (availability depends on licence, not just an account); (2) scene 01 beat 1
#   "And this paper ... Governors approve it." -> "This paper ... Our governors approve it." (approval
#   routes vary by school and trust; word count unchanged).

CHANNEL = "AI for Every Job"
PRESENTER = "school_leader"
VOICE = "am_adam"
EPISODE = "AI for Headteachers and School Leaders in 2026"

SCENES = [
    dict(kind="title", title="AI for School Leaders", year="2026",
         sub="Policies. Letters. Governors. Timetables. Plans.",
         beats=[
             dict(say="Running a school in 2026 means a desk full of paperwork: policies, letters home, governor reports, and timetables. AI can draft much of it. It cannot sign any of it."),
             dict(say="I'm Femi Adeyemi, headteacher of Tallowmere Primary in Brindlecombe. The school, the town and I are made up. Every paper here ends on my desk, waiting for a signature."),
             dict(say="We follow six papers, from our AI policy to the improvement plan, then one pile that AI never touches. The rule throughout: AI drafts, people decide."),
         ]),
    dict(kind="cards", num="01", title="Our own AI policy",
         beats=[
             dict(say="Paper one: our own AI policy. Staff are already trying these tools, so they need clear rules. This paper is not mine alone to sign. Our governors approve it."),
             dict(card=("Start from the guidance", "DfE: schools choose uses, staff use professional judgement"),
                  say="I start from the Department for Education's guidance on generative AI. Schools choose their own uses, staff use professional judgement, and AI output must be checked for accuracy."),
             dict(card=("Microsoft 365 Copilot Chat", "Eligible school licence: summarise or analyse files you upload"),
                  tts="With my school account, Microsoft three sixty five Copilot Chat can summarise or analyse files I upload. I ask: turn these staff meeting notes into a draft policy, with a section on personal data.",
                  say="With my school account, Microsoft 365 Copilot Chat can summarise or analyse files I upload. I ask: turn these staff meeting notes into a draft policy, with a section on personal data."),
             dict(card=("Questions for suppliers", "DfE product safety standards can guide what you ask"),
                  tts="The D f E's product safety standards are mainly for suppliers, but schools may find them helpful. I ask: turn these standards into ten plain questions for any supplier.",
                  say="The DfE's product safety standards are mainly for suppliers, but schools may find them helpful. I ask: turn these standards into ten plain questions for any supplier."),
         ]),
    dict(kind="cards", num="02", title="The homework policy",
         beats=[
             dict(tts="Paper two: a policy refresh. Our homework policy is four years old. The D f E guidance even says schools may wish to review homework policies now AI exists.",
                  say="Paper two: a policy refresh. Our homework policy is four years old. The DfE guidance even says schools may wish to review homework policies now AI exists."),
             dict(card=("Find what's out of date", "Old policy in, a list of gaps and unclear lines out"),
                  say="I paste in the old policy, which holds no personal data, and ask: list anything unclear, anything contradictory, and anything that assumes pupils have no AI at home."),
             dict(card=("Ask before you change", "Short, neutral survey questions for families"),
                  say="Then: write six short, neutral questions for parents and older pupils about homework. I want their views before changing anything, so the questions must not lead."),
             dict(card=("Draft the new version", "Plain English, clear sections, under two pages"),
                  say="Finally, a first draft: using our agreed principles, write a homework policy under two pages, in plain English. I rewrite every generic line so it sounds like us."),
         ]),
    dict(kind="cards", num="03", title="Letter home: snow day",
         beats=[
             dict(say="Paper three: a letter home. Snow is forecast for Thursday. Parents need to know how we decide on closing, and where they will hear first."),
             dict(card=("Facts first, then draft", "Give the real times, channels and contacts yourself"),
                  say="I give it only facts I have checked: write a short letter to parents about a possible snow closure. Decision by seven in the morning, by text and website."),
             dict(card=("Gemini in Google Docs", "Rephrase, shorten, or make it more formal or casual"),
                  say="If your school uses Google Workspace with Gemini, in Google Docs you can highlight text and choose rephrase or shorten, or make it more formal or more casual."),
             dict(card=("Read it as a parent", "Ask what a busy parent might misunderstand"),
                  say="Then: read this as a busy parent on a phone. What could be misunderstood? Last time it flagged a line about late opening that could be read two ways."),
             dict(tip="A person checks every date, time and phone number before it goes out.",
                  say="Before it goes out, a colleague checks every date, time and phone number. AI can change a detail while tidying a sentence, and parents act on what we write."),
         ]),
    dict(kind="cards", num="04", title="Report to governors",
         beats=[
             dict(say="Paper four: my report to governors. Attendance, events, curriculum news and progress on our priorities. It used to take a weekend. Now the first draft takes an evening."),
             dict(card=("Ask Arbor", "Questions about whole-school data, inside your MIS"),
                  tts="Our records live in the Arbor M I S. If your admin has switched on Arbor A I, you can ask: compare attendance this term with last term, by year group.",
                  say="Our records live in the Arbor MIS. If your admin has switched on Arbor AI, you can ask: compare attendance this term with last term, by year group."),
             dict(card=("Check the workings", "Arbor's Data Explorer shows what each figure was based on"),
                  say="Then I check the workings. Arbor's Data Explorer lists each data point and the group it was based on. If a number looks odd, I find out why."),
             dict(card=("You write the meaning", "AI drafts the summary. The analysis is yours."),
                  say="Then the words: turn these figures and my notes into a two page report for governors. No pupil names. What the figures mean, and what next, I write myself."),
         ]),
    dict(kind="cards", num="05", title="The timetable puzzle",
         beats=[
             dict(say="Paper five: next year's timetable. A new class, a part time teacher, and one hall shared by everyone. AI is a decent partner for thinking the puzzle through."),
             dict(card=("List the constraints", "Roles not names: days, rooms, shared spaces, fixed slots"),
                  tts="I write constraints with roles, not names: teacher A works Monday to Wednesday, the hall is free in afternoons, every class needs two P E slots. What clashes do you see?",
                  say="I write constraints with roles, not names: teacher A works Monday to Wednesday, the hall is free in afternoons, every class needs two PE slots. What clashes do you see?"),
             dict(card=("Ask for options", "Three ways to fit it, with the trade-offs of each"),
                  say="Next: suggest three ways to share the hall, with the trade offs. It cannot see everything we know, so these are ideas to test, not a finished timetable."),
             dict(card=("Explain the change", "A short note to staff: what moves, why, who to ask"),
                  say="Once the real timetable is built and checked in our own system, I ask for a short staff note: what changes in September, why, and who to ask."),
         ]),
    dict(kind="cards", num="06", title="The improvement plan",
         beats=[
             dict(say="Paper six: the school improvement plan. Leaders and governors set the priorities, this year reading for pleasure and attendance. AI helps turn them into a plan people can follow."),
             dict(card=("From priority to steps", "Actions, owners by role, milestones, how you'll know"),
                  tts="I ask: turn this priority into termly actions, with an owner by role, a milestone, and how we'll know it works. A tidy table to argue about with S L T.",
                  say="I ask: turn this priority into termly actions, with an owner by role, a milestone, and how we'll know it works. A tidy table to argue about with SLT."),
             dict(card=("What could go wrong?", "Risks, overload, and what to stop doing"),
                  say="Then: what could stop this working, and what should we stop doing to make room for it? Leaders forget that second question. Teachers' time is not endless."),
             dict(card=("One plan, three readers", "Short versions for staff, parents and governors"),
                  say="Finally, a one page version in plain words for staff and parents, and a summary for governors. Same plan, different readers. Governors still challenge it."),
         ]),
    dict(kind="cards", num="07", title="Never on AI's desk",
         beats=[
             dict(say="Paper seven is a pile. Some decisions are never handed to AI, not even as a first draft. A signature only means something if a person did the thinking."),
             dict(card=("Safeguarding", "Concerns go to the DSL, following school procedures"),
                  tts="Safeguarding. Any concern goes straight to the designated safeguarding lead, the D S L, following our procedures and Keeping Children Safe in Education. No details go into a chatbot.",
                  say="Safeguarding. Any concern goes straight to the designated safeguarding lead, the DSL, following our procedures and Keeping Children Safe in Education. No details go into a chatbot."),
             dict(card=("Suspensions and exclusions", "Serious decisions, made by people under official guidance"),
                  say="Suspensions and exclusions. Serious decisions with their own official guidance and process. People weigh the evidence and the child's needs. AI plays no part in that judgement."),
             dict(card=("Staff decisions", "Hiring, appraisal and capability stay with people"),
                  tts="Staff decisions. Hiring, appraisal, performance and capability affect real livelihoods. They stay with leaders and governors, with proper H R advice, and staff details stay out of AI tools.",
                  say="Staff decisions. Hiring, appraisal, performance and capability affect real livelihoods. They stay with leaders and governors, with proper HR advice, and staff details stay out of AI tools."),
             dict(tip="Unsure about personal data in a tool? Talk to your data protection officer.",
                  tts="Unsure about personal data and a tool? The D f E's data protection guidance says check the tool is approved by your school, and talk to your data protection officer.",
                  say="Unsure about personal data and a tool? The DfE's data protection guidance says check the tool is approved by your school, and talk to your data protection officer."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules sit beside my pen whenever I sign something AI helped to draft. They work whichever tools your school chooses, and protect pupils, staff and you."),
             dict(card=("1   Keep personal data out", "Approved tools only, no pupil or staff details"),
                  say="Rule one: keep personal data out. Use only tools your school has approved, and leave pupil and staff details out. You can save plenty of time without them."),
             dict(card=("2   People decide", "Safeguarding, exclusions and staffing stay human"),
                  say="Rule two: people decide. AI can draft a letter or a plan. Safeguarding, exclusions, hiring and staff performance are decided by people, with the right advice."),
             dict(card=("3   Guidance, then governors", "Check official guidance, then your approval process"),
                  say="Rule three: guidance, then governors. Check every policy against current official guidance, then your own approval process. AI can be wrong, and it does not know your school."),
         ]),
    dict(kind="title", title="Sign off one paper", year="",
         sub="Let AI draft one paper this week. You still sign it.",
         beats=[
             dict(say="You do not need all of this. Pick one paper, like the next letter home, let AI draft it, check it properly, and see what time comes back."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
