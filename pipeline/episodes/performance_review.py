"""Episode: AI for Your Performance Review in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "the review folder". Presenter Theo, a customer operations team lead at Tessendale, a made-up online
#   homeware company (web search 2026-12-08 found no company of that exact name). Made-up manager Marisol and
#   peer Dev. Each card scene is one tab of a folder he keeps all year: wins as they land, evidence, the
#   self-review (drafted, then read with a sceptical manager's eye), rehearsing the talk,
#   feedback for others (peer and upward),
#   next year's goals, and if it goes badly (seven tabs). Three rules close. Told from the EMPLOYEE's side.
#   Different from managers.py (1:1s and feedback from the manager's side), first_90_days.py (weekly Friday
#   log and 90-day check-in), job_interview.py (countdown to an interview), hr.py, career_change.py,
#   work_emails.py and meetings.py: this one follows the tabs of a year-round review folder.
# Presenter look (suggestion): Theo, man in his early thirties, warm brown skin, short twists or close-cropped
#   hair, neat beard; smart-casual knit polo or overshirt with no logo; in a quiet corner of an open-plan
#   customer operations office: a desk with a labelled ring binder / folder with coloured tab dividers, a
#   laptop, a headset on a stand, sticky notes, a small plant, a wall planner. (Nothing about appearance in
#   narration.)
# Scope (queue note): gathering evidence, self-assessment drafts, preparing for the conversation, giving and
#   receiving feedback, setting goals. No pay or salary negotiation advice (pay -> company process, ask
#   manager or HR). No legal advice (unfair review -> company review policy, HR, union rep, independent
#   adviser, in general terms). Company AI policy and approved tools; no customer or colleagues' personal
#   data in unapproved tools. Ratings and feedback are human judgement. No prices, statistics or percentages.
#
# Claims and where they were verified (checked 2026-12-08):
# - Copilot Chat with work data: "When Copilot can access your work data, it can pull from your emails,
#   files, meetings, and chats to support your request":
#   https://learn.microsoft.com/en-us/training/modules/unlock-productivity-unleash-creativity-ai-powered-chat/3-optimize-workflow-work-mode-chat
#   Script says "if your company provides Microsoft Copilot with work data" (no licence claim).
#   Organisational use under enterprise data protection, prompts/responses not used to train foundation
#   models (background only, not stated in script):
#   https://learn.microsoft.com/en-us/copilot/microsoft-365/enterprise-data-protection
# - Gemini in Gmail side panel: "Gemini can get information on reservations, flights, packages, and other
#   emails sent to your inbox"; summarise threads, draft, search; "requires an eligible Google Workspace or
#   Google AI plan": https://support.google.com/mail/answer/14355636
# - ChatGPT for writing: drafting, "turning rough notes into clear communication", revise for "clarity,
#   flow, tone, and length"; treat output "as a draft you'll review": https://openai.com/academy/writing
# - Claude voice mode: spoken conversations, Claude answers out loud; all plans; mobile, desktop and web:
#   https://support.claude.com/en/articles/11101966-use-voice-mode
# - Lattice Evidence-based Review Drafts (Lattice AI Agent): drafts open-text answers from 1:1s, feedback,
#   goals, growth areas, updates and prior reviews; cites sources; works for self, upward and downward
#   reviews; must be enabled by an admin; cannot select ratings or submit:
#   https://help.lattice.com/hc/en-us/articles/41402232721943-Evidence-based-Reviews-Overview
#   https://lattice.com/blog/introducing-evidence-based-review-drafts
# Not used: Workday (not verified), Copilot in Viva Goals (retired), ChatGPT voice (help page would not open).

CHANNEL = "AI for Every Job"
PRESENTER = "reviewee"
VOICE = "am_adam"
EPISODE = "AI for Your Performance Review in 2026"

SCENES = [
    dict(kind="title", title="AI for Your Review", year="2026",
         sub="Evidence. Self-review. The talk. Feedback. Goals.",
         beats=[
             dict(tts="Performance review season. A form to fill in, a whole year to remember, and one conversation that feels huge. A I can help you prepare, if you feed it the truth.",
                  say="Performance review season. A form to fill in, a whole year to remember, and one conversation that feels huge. AI can help you prepare, if you feed it the truth."),
             dict(say="I'm Theo, a customer operations team lead at Tessendale, an online homeware company. Both of us are made up. This is the review folder I keep all year."),
             dict(tts="One thing first. A I doesn't know what you did this year, and it will happily invent achievements. It never decides your rating either. People do. Let's open the folder.",
                  say="One thing first. AI doesn't know what you did this year, and it will happily invent achievements. It never decides your rating either. People do. Let's open the folder."),
         ]),
    dict(kind="cards", num="01", title="Tab 1: Wins, as they land",
         beats=[
             dict(say="Tab one is for wins, written the day they happen. In December nobody remembers March. So when something goes well, I spend two minutes on it, straight away."),
             dict(card=("Two lines, same day", "What happened, and what changed because of it"),
                  say="Line one: what happened. Line two: what changed because of it. For example: rewrote the refunds macro, and customers stopped writing back to ask what happens next."),
             dict(card=("Talk it, then tidy it", "A voice note turned into a short, plain entry"),
                  say="On busy days I record a voice note on the walk home, paste the transcript, and ask: turn this into two plain lines, keep my facts, add no details."),
             dict(card=("Keep the misses too", "What went wrong, and what you learned from it"),
                  say="The misses go in too, like the weekend rota I planned badly, and what I changed afterwards. An honest folder makes an honest review, and managers notice."),
         ]),
    dict(kind="cards", num="02", title="Tab 2: Find the evidence",
         beats=[
             dict(tts="Tab two is evidence. My notes are never complete, so I search my own work for proof, using only the tools my company approves, after reading its A I policy.",
                  say="Tab two is evidence. My notes are never complete, so I search my own work for proof, using only the tools my company approves, after reading its AI policy."),
             dict(card=("Copilot Chat, work data", "Can search your own email, files, chats and meetings"),
                  say="If your company provides Microsoft Copilot with work data, it can pull from your emails, files, meetings and chats. I asked: find messages this year thanking my team."),
             dict(card=("Gemini in Gmail", "Ask questions about what's in your inbox"),
                  say="If your company uses Google Workspace with Gemini switched on, Gemini in Gmail can find information in your inbox. Try: when did we agree the new returns process?"),
             dict(card=("Open the source", "A summary is a pointer, not proof"),
                  say="Then open every result yourself. A summary can merge two projects, or credit you with a colleague's work. The original email or report is your evidence."),
         ]),
    dict(kind="cards", num="03", title="Tab 3: The self-review",
         beats=[
             dict(say="Tab three is the self-review form. I paste in the form's questions and my folder notes, with customer details removed, and ask which notes answer which question."),
             dict(card=("ChatGPT  ·  Claude", "Plain wording and structure, from facts you supply"),
                  tts="Then Chat G P T or Claude writes a first draft in plain, first person sentences. The instruction that matters most: use only my notes, and invent nothing at all.",
                  say="Then ChatGPT or Claude writes a first draft in plain, first person sentences. The instruction that matters most: use only my notes, and invent nothing at all."),
             dict(card=("Lattice review drafts", "If enabled, drafts from 1:1s, goals and feedback"),
                  tts="If your company runs reviews in Lattice and an admin has turned it on, its A I agent can draft answers from one to ones, goals and feedback there, citing sources.",
                  say="If your company runs reviews in Lattice and an admin has turned it on, its AI agent can draft answers from 1:1s, goals and feedback there, citing sources."),
             dict(card=("How do you know?", "Ask AI to read it as a sceptical manager"),
                  say="Finally: read this as my sceptical manager, and flag every claim with no example behind it. Last year it caught improved team morale. Nice idea, zero evidence."),
         ]),
    dict(kind="cards", num="04", title="Tab 4: Rehearse the talk",
         beats=[
             dict(say="Tab four is the conversation itself. Reading a form is one thing. Hearing your manager say something critical, out loud, is another. So I practise first."),
             dict(card=("Claude voice mode", "A spoken practice partner, on phone or computer"),
                  say="Claude's voice mode lets me talk and hear answers out loud. I say: play my manager, raise one fair criticism about my reporting, then wait for my reply."),
             dict(card=("Hear it, then pause", "Listen, breathe, and ask for an example"),
                  say="The skill I'm practising is the pause. Hear the criticism, breathe, and ask: can you give me an example? Then repeat back what I heard, before explaining."),
             dict(card=("Questions to bring", "What would good look like next year?"),
                  say="I also prepare questions. What would excellent look like in my role next year? What should I stop doing? Questions like that turn a verdict into a plan."),
             dict(tip="Pay follows your company's process. Ask your manager or HR how it works.",
                  tts="One thing I don't rehearse with A I is pay. Pay and grading follow your company's own process, so ask your manager or H R how it works where you are.",
                  say="One thing I don't rehearse with AI is pay. Pay and grading follow your company's own process, so ask your manager or HR how it works where you are."),
         ]),
    dict(kind="cards", num="05", title="Tab 5: Feedback for others",
         beats=[
             dict(say="Tab five works the other way round. Review season also means writing feedback for peers, and sometimes for my own manager. That deserves the same care."),
             dict(card=("Your judgement first", "Write what you saw before AI touches it"),
                  say="I write my rough opinion first, in my own words. The judgement must be mine. The assistant only helps me say it clearly, never decides what I think."),
             dict(card=("Specific, kind, useful", "One moment, its effect, and one suggestion"),
                  say="For a peer like Dev, I ask: make this specific and kind. One real moment, the effect it had, and one suggestion. No judgements about his personality."),
             dict(card=("Upward, with care", "Feedback for your manager: concrete and calm"),
                  say="Upward feedback is harder. I ask: make this honest but calm, about actions, not character. Like: more notice on rota changes would help the team plan."),
             dict(tip="Keep colleagues' names and personal details out of unapproved tools.",
                  say="And keep colleagues' names and personal details out of any tool your company hasn't approved. Initials are enough for wording help. The final text is yours."),
         ]),
    dict(kind="cards", num="06", title="Tab 6: Next year's goals",
         beats=[
             dict(tts="Tab six is next year. Reviews usually end with goals, and vague ones like be more strategic are hard to meet and harder to prove. A I can sharpen them.",
                  say="Tab six is next year. Reviews usually end with goals, and vague ones like be more strategic are hard to meet and harder to prove. AI can sharpen them."),
             dict(card=("From vague to clear", "What, by when, and how you'll know it's done"),
                  say="Prompt: turn be more strategic into two clear goals for a customer operations lead, each with what, by when, and how we'll know it's done."),
             dict(card=("A learning plan", "Small weekly steps towards one new skill"),
                  say="One goal is better reporting, so I asked for a learning plan: one hour a week, starting with spreadsheet basics, plus a small practice task each month."),
             dict(card=("Agreed, not assigned", "Goals become real when you both agree them"),
                  say="Those drafts go into the conversation, not straight into the system. My manager, Marisol, rewrote one completely. Goals only work when you both agree them."),
         ]),
    dict(kind="cards", num="07", title="If it goes badly",
         beats=[
             dict(say="The last tab, which I hope stays thin: if a review goes badly. A surprise rating, or feedback that feels unfair. First, don't argue in the moment."),
             dict(card=("Notes, same day", "What was said, as plain facts, while it's fresh"),
                  tts="That evening, write down what was said, as plain facts. A I can tidy those notes into a timeline, but the content must be exactly what happened.",
                  say="That evening, write down what was said, as plain facts. AI can tidy those notes into a timeline, but the content must be exactly what happened."),
             dict(card=("Ask to understand", "Calm questions for a follow-up conversation"),
                  say="Then prepare for a follow up meeting. Prompt: help me ask calmly for specific examples, and what improvement would look like. Understand first, then disagree."),
             dict(card=("Get real support", "HR, a union rep, or an independent adviser"),
                  tts="If it still feels unfair, read your company's review policy, and talk to H R, a union rep if you have one, or an independent adviser. Not a chatbot.",
                  say="If it still feels unfair, read your company's review policy, and talk to HR, a union rep if you have one, or an independent adviser. Not a chatbot."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules close the folder. They work whatever tools your company uses, whatever your form looks like, and whether your review is next week or next year."),
             dict(card=("1   Only what happened", "No invented wins, no borrowed credit"),
                  say="Rule one: only what happened. Every claim in your review should point back to a note, an email or a result. If you can't prove it, delete it."),
             dict(card=("2   Policy before pasting", "Approved tools, no customer or colleague data"),
                  tts="Rule two: policy before pasting. Check your company's A I rules, use the tools it approves, and keep customer data and colleagues' details out of everything else.",
                  say="Rule two: policy before pasting. Check your company's AI rules, use the tools it approves, and keep customer data and colleagues' details out of everything else."),
             dict(card=("3   People decide", "Your rating comes from people, not a prompt"),
                  tts="Rule three: people decide. A I helps you prepare, write and rehearse. Your rating, and the feedback you give others, come from human judgement. Own every word.",
                  say="Rule three: people decide. AI helps you prepare, write and rehearse. Your rating, and the feedback you give others, come from human judgement. Own every word."),
         ]),
    dict(kind="title", title="Open your folder today", year="",
         sub="Two lines about one win. Start today.",
         beats=[
             dict(say="You don't need all seven tabs this week. Start with one: two lines about something that went well today. By review season, your evidence will be waiting."),
             dict(tts="This channel is A I for Every Job. Each episode takes one job, or one part of working life, and shows what A I can really do. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode takes one job, or one part of working life, and shows what AI can really do. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
