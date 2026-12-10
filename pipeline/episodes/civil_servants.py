"""Episode: AI for Civil Servants and Public Sector Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the life of one public consultation. Made-up policy officer Maryam (presenter, told first person)
#   works at a made-up council, Wrenholt Borough Council, in a made-up town, Wrenholt. She follows ONE
#   consultation on changes to the town's bus routes through its whole life: drafting the document, plain
#   English and accessibility, reading the responses, checking the themes, the briefing note for decision
#   makers, the replies to the public, and learning plus handover. Recurring made-up people: Tobias (data
#   analyst, pulls the random sample) and Linda (head of transport, signs off the briefing). No real people.
#   Name check: web searches for "Wrenholt" council / town (2026-12-10) found no place, council or
#   organisation of that name (only Wrenshall, Wrexham, Wendell and other unrelated names).
#   Different from earlier structures (clock-by-clock day, week, questions at the desk, papers on the desk,
#   in-service questions, stop-by-stop walk). Closest relatives: police_officers.py (one neighbourhood
#   problem start to finish; Axon Draft One, Copilot in PowerPoint) and nonprofit_workers.py (one grant full
#   circle). This one is built on the stages of a consultation and uses tools new to the channel: i.AI's
#   Consult, the UK AI Playbook, Copilot in Word's Rewrite, Gemini Refine in Docs, Civil Service Learning.
#   Scope (queue note): drafting, summarising consultations, plain-English letters, briefings and learning.
#   Follow departmental / organisational AI guidance; no sensitive, personal or unpublished official
#   information in unapproved or public tools; decisions about people (cases, permits, benefits, hiring)
#   stay with officials; legal questions go to the legal team (no legal advice); political impartiality.
#   No prices, statistics or percentages.
#
# Claims and where they were verified (official / vendor sites, checked 2026-12-10):
# - AI Playbook for the UK Government (published 10 Feb 2025) is "practical guidance to public servants";
#   Principle 10: "You use these principles alongside your organisation's policies"; "You should follow any
#   organisation-specific policies, especially ones about security and data handling"; on public AI
#   applications: "you must not enter official information unless it has been published or is cleared for
#   publication"; "generative AI models cannot be trusted to produce factual content"; Principle 4
#   "meaningful human control":
#   https://www.gov.uk/government/publications/ai-playbook-for-the-uk-government/artificial-intelligence-playbook-for-the-uk-government-html
# - Consult: built by the Incubator for Artificial Intelligence (i.AI); "helps government teams analyse
#   public consultation responses by identifying themes across large volumes of responses" and maps each
#   response to those themes; for UK civil servants, waitlist and department-by-department onboarding ahead
#   of a "full cross-government rollout planned for 2027":
#   https://www.gov.uk/government/publications/consult-register-your-interest/consult-ai-tool
#   Part of the "Humphrey suite"; "Officials will always review the themes and how responses are sorted
#   into them"; "designed to keep the experts in the loop throughout":
#   https://gov.uk/government/news/government-built-humphrey-ai-tool-reviews-responses-to-consultation-for-first-time-in-bid-to-save-millions
#   "Users of the tool have the ability to edit any of the AIs outputs if they disagree with them";
#   "Its output should be combined with domain expertise":
#   https://www.gov.uk/algorithmic-transparency-records/dsit-consult
# - Microsoft Copilot Chat as used by organisations: "the prompts, responses, and data accessed through
#   Microsoft Graph aren't used to train foundation models":
#   https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection
#   (also verified 2026-12-09 for receptionists.py on
#   https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school)
# - Copilot in Word Rewrite: highlight text, select Copilot, choose Auto Rewrite or type a request; then
#   Replace, Insert below or Regenerate; may not be included in every subscription / may be limited by the
#   organisation (script: "if your organisation has it" framing via "approved"):
#   https://support.microsoft.com/en-gb/word/copilot/rewrite-text-with-copilot-in-word
# - Gemini in Google Docs Refine menu: Rephrase, Shorten, Elaborate, More formal, More casual, Bulletize,
#   Summarize; needs a qualifying Google Workspace or Google AI plan (script: "if your organisation uses
#   Google Workspace with Gemini"): https://support.google.com/docs/answer/13951448?hl=en
# - Civil Service Code: impartiality is "acting solely according to the merits of the case" and "serving
#   equally well Governments of different political persuasions"; must not "allow your personal political
#   views to determine any advice you give". (Opened on the Welsh Government copy, https://gov.wales/civil-service-code-html;
#   the gov.uk copy timed out on a permission prompt.) Script stays general: "public servants advise on the
#   evidence, whoever is in charge".
# - "Artificial intelligence skills for all" (Government Skills, published 31 Mar 2026): free AI courses
#   for civil servants at Awareness, Working and Practitioner levels, all on Civil Service Learning:
#   https://www.gov.uk/guidance/artificial-intelligence-skills-for-all
#
# Not used: Minute (Humphrey meeting notes, council pilot 2025; not needed), Australian DTA staff guidance
#   (verified at https://www.digital.gov.au/policy/ai/staff-guidance-public-generative-ai but cut for
#   length; the script says "in any country" generically), One Big Thing 2025 "AI for All" (a 2025
#   campaign; not needed), US agency policies (not verified).

CHANNEL = "AI for Every Job"
PRESENTER = "civil_servant"
VOICE = "af_bella"
EPISODE = "AI for Civil Servants and Public Sector Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Civil Servants", year="2026",
         sub="Drafts. Plain English. Responses. Briefings. Replies. Learning.",
         beats=[
             dict(say="Hi, I'm Maryam, a policy officer at Wrenholt Borough Council. This year I ran one public consultation, on changes to our bus routes. Let's follow it from first draft to final letter."),
             dict(tts="At each stage, I'll show where A I helped: drafting, plain English, reading the responses, the briefing, the replies, and learning. All the names in this story are made up.",
                  say="At each stage, I'll show where AI helped: drafting, plain English, reading the responses, the briefing, the replies, and learning. All the names in this story are made up."),
             dict(say="I'll also be honest about what stays with people: decisions about residents, legal questions and political judgement. And at the end, three rules for anyone in public service."),
         ]),
    dict(kind="cards", num="01", title="Draft the consultation",
         beats=[
             dict(say="It starts with a blank page. Councillors wanted views on a new bus network, and I had to write a consultation anyone could answer, whatever they think."),
             dict(card=("Guidance first", "Your organisation's AI policy says which tools you may use"),
                  tts="Before typing a word, I checked our council's A I guidance. In the U K, the government's A I Playbook says to follow your organisation's own policies. Wherever you work, local rules come first.",
                  say="Before typing a word, I checked our council's AI guidance. In the UK, the government's AI Playbook says to follow your organisation's own policies. Wherever you work, local rules come first."),
             dict(card=("Copilot Chat at work", "Work account: prompts aren't used to train its models"),
                  say="We're approved to use Copilot Chat with work accounts. Microsoft says prompts and responses there aren't used to train its foundation models. I asked: suggest a clear structure for a bus route consultation."),
             dict(card=("Neutral questions", "Ask it to flag leading or loaded wording"),
                  say="Then my favourite check: flag any of my draft questions that sound leading or loaded. Public servants must be impartial, so a question that nudges people one way has to go."),
         ]),
    dict(kind="cards", num="02", title="Plain English for all",
         beats=[
             dict(say="My first draft read like a council report. Nobody waiting at a bus stop wants that. So step two was making it plain, short and accessible for everyone in Wrenholt."),
             dict(card=("Copilot in Word: Rewrite", "Select text, describe the change, then Replace or Regenerate"),
                  say="In Copilot in Word, I select a paragraph and ask: rewrite this in plain English for a general reader, short sentences, no jargon. Then Replace, or Regenerate for another try."),
             dict(card=("Gemini in Google Docs", "Refine: Rephrase, Shorten, More formal or More casual"),
                  say="If your organisation uses Google Workspace with Gemini, Docs has a Refine menu: rephrase, shorten, more formal or more casual. Same idea, and the same need to read every line yourself."),
             dict(card=("People check the meaning", "Easy Read and translations made and tested with people"),
                  say="Plain words can quietly change the meaning, so our transport team checked every route detail. Easy Read and translated versions were made by specialists and tested with residents."),
         ]),
    dict(kind="cards", num="03", title="Read every response",
         beats=[
             dict(say="Six weeks later the consultation closed, with a mountain of responses: online forms, emails and letters. Every one deserves a proper reading, but sorting them by hand is slow."),
             dict(card=("Consult, from i.AI", "UK government tool that finds themes in consultation replies"),
                  tts="In U K central government there's Consult, built by the Incubator for A I as part of the Humphrey tools. It finds themes across large numbers of responses and maps each response to them.",
                  say="In UK central government there's Consult, built by the Incubator for AI as part of the Humphrey tools. It finds themes across large numbers of responses and maps each response to them."),
             dict(card=("Experts stay in the loop", "Officials review the themes and how responses are sorted"),
                  say="The government says officials always review the themes and how responses are sorted, and users can edit anything they disagree with. Departments join through a waitlist."),
             dict(card=("No Consult? Same method", "Approved tool, personal details removed, you read along"),
                  say="We're a council, so we used our own approved tool. First we removed names, addresses and anything personal. Then I asked: group these comments into themes, with two example quotes each."),
         ]),
    dict(kind="cards", num="04", title="Check the themes",
         beats=[
             dict(tts="A I summaries can go wrong. They sound confident, merge two different worries, or miss a small group with a serious point. So I checked the themes before anyone saw them.",
                  say="AI summaries can go wrong. They sound confident, merge two different worries, or miss a small group with a serious point. So I checked the themes before anyone saw them."),
             dict(card=("Read a random sample", "Compare your own reading with the AI's themes"),
                  tts="Tobias, our data analyst, pulled a random sample of responses. I read them myself without looking at the A I's themes, then compared. Where we disagreed, I went back to the full text.",
                  say="Tobias, our data analyst, pulled a random sample of responses. I read them myself without looking at the AI's themes, then compared. Where we disagreed, I went back to the full text."),
             dict(card=("Look for quiet voices", "Ask which rare views might matter most"),
                  say="Then I asked: which views appear rarely but matter, for example from disabled passengers or people with no other way to travel? A small group can still change a decision."),
             dict(card=("Quotes and counts", "Match every quote to a real response; count in your system"),
                  tts="Every quote goes back to the original response, word for word. Counts come from our own spreadsheet, not the chat. A I can invent a quote that sounds exactly right.",
                  say="Every quote goes back to the original response, word for word. Counts come from our own spreadsheet, not the chat. AI can invent a quote that sounds exactly right."),
         ]),
    dict(kind="cards", num="05", title="The briefing note",
         beats=[
             dict(say="Next came the briefing note for Linda, our head of transport, and the councillors who would decide. Two pages, balanced, and honest about what residents actually said."),
             dict(card=("Structure, not the decision", "Background, what people said, options and risks"),
                  tts="I gave the assistant my checked themes and asked: draft a two page briefing with background, what residents said, three options and their risks. No recommendation from the A I.",
                  say="I gave the assistant my checked themes and asked: draft a two page briefing with background, what residents said, three options and their risks. No recommendation from the AI."),
             dict(card=("Argue the other side", "Ask how each option's strongest critic would respond"),
                  say="Then: for each option, what would its strongest critic say? It finds gaps. But the options and advice in the final note are mine, and Linda signs it off."),
             dict(card=("Impartial by design", "Facts and options, no party politics in the wording"),
                  say="I also ask it to flag wording that sounds political or one sided. Public servants advise on the evidence, whoever is in charge. Councillors decide, not me, and certainly not a chatbot."),
         ]),
    dict(kind="cards", num="06", title="Replies to the public",
         beats=[
             dict(say="Once the councillors decided, we owed people an answer: a short summary for everyone who took part, and replies to residents who wrote in with their own questions."),
             dict(card=("You said, we did", "Turn the published decision into a one page summary"),
                  say="I pasted the published decision and asked: write a one page summary in plain English. What people told us, what's changing, what isn't, and why. Clear, kind, no spin."),
             dict(card=("Letter templates", "Plain, warm wording; personal details added in your system"),
                  say="For individual letters, I built plain English templates: thank you for writing, here's what changed, here's who to contact. Names and personal details go in later, inside our own systems only."),
             dict(card=("Cases stay with officials", "Decisions about people are made by people"),
                  tts="Some letters asked for something personal, like help with a travel pass. Those are decisions about people, made by the right officer under the rules. A I may tidy wording, never decide.",
                  say="Some letters asked for something personal, like help with a travel pass. Those are decisions about people, made by the right officer under the rules. AI may tidy wording, never decide."),
         ]),
    dict(kind="cards", num="07", title="Learn and hand over",
         beats=[
             dict(tts="Last stage: learning. Running this with A I taught me a lot, and the next consultation will be someone else's. So I wrote it all down, and I kept learning myself.",
                  say="Last stage: learning. Running this with AI taught me a lot, and the next consultation will be someone else's. So I wrote it all down, and I kept learning myself."),
             dict(card=("Free AI courses", "UK civil servants: Civil Service Learning, basics upwards"),
                  tts="U K civil servants can find free A I courses on Civil Service Learning, from basics to advanced. Councils and other countries have their own training, so ask your learning team.",
                  say="UK civil servants can find free AI courses on Civil Service Learning, from basics to advanced. Councils and other countries have their own training, so ask your learning team."),
             dict(card=("Write the handover", "What worked, what went wrong, prompts worth reusing"),
                  say="I asked: turn my notes into a handover for the next consultation lead. What worked, what didn't, prompts worth reusing, and checks we never skip. Then I edited it."),
             dict(card=("Ask what's missing", "What would a newcomer need that isn't written down?"),
                  say="Finally: you're new to this team and running your first consultation, what would you ask? It spotted that I'd never written down who signs off the Easy Read version."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules I'd pin up in any public office. They work in a council, a government department or an agency, in any country, and with any tool."),
             dict(card=("1   Follow your guidance", "Approved tools only; nothing personal or unpublished"),
                  tts="Rule one: follow your organisation's A I guidance. Use approved tools, and never put personal details, or official information that isn't published, into public A I tools.",
                  say="Rule one: follow your organisation's AI guidance. Use approved tools, and never put personal details, or official information that isn't published, into public AI tools."),
             dict(card=("2   People decide", "Decisions about people and policy stay with officials"),
                  tts="Rule two: people decide. Decisions about residents, cases, permits, benefits or hiring stay with officials and elected members. Legal questions go to your lawyers. A I drafts, people decide.",
                  say="Rule two: people decide. Decisions about residents, cases, permits, benefits or hiring stay with officials and elected members. Legal questions go to your lawyers. AI drafts, people decide."),
             dict(card=("3   Check it, keep it fair", "Facts, quotes and numbers verified; wording impartial"),
                  say="Rule three: check it and keep it fair. Verify every fact, quote and number against the source, and read for balance. If it carries your organisation's name, it's yours."),
         ]),
    dict(kind="title", title="Try one stage", year="",
         sub="Pick one stage of your next piece of work and try it.",
         beats=[
             dict(say="You don't need all of this at once. Pick one stage of your next piece of work, try it with an approved tool, check it, and see what changes."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
