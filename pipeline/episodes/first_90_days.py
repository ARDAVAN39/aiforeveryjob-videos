"""Episode: AI for Your First 90 Days in a New Job in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: a timeline of one person's first ninety days, told by the new starter himself. Not job hunting and not
#   interviews (earlier episodes): this starts after the offer. Before day one, week one, weeks two to four,
#   month two, every Friday, month three. The theme is learning fast and honestly, never faking competence.
#   All names are made up: presenter Mateo, a new operations coordinator at Orchardline Supplies.
#   Scope: onboarding workflow and learning only. No legal, contract, pay, HR or employment-rights advice;
#   those go to HR, the contract and the employee handbook. No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Gemini Notebook (NotebookLM was renamed Gemini Notebook, July 2026):
#   https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
#   Flashcards and quizzes generated from your sources, with a difficulty setting:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
# - ChatGPT study mode: step-by-step guidance, questions, quizzes and checks of understanding; may make mistakes.
#   https://openai.com/index/chatgpt-study-mode/
# - Copilot in Outlook: summarises an email thread, with numbered citations linking to the source emails.
#   https://support.microsoft.com/office/summarize-an-email-thread-with-copilot-a79873f2-396b-46dc-b852-7fe5947ab640
# - AI in Slack: conversation summaries for channels, DMs and threads; recaps of unread channels; availability
#   depends on plan and on whether admins restrict AI features.
#   https://slack.com/help/articles/25076892548883-Guide-to-AI-in-Slack
# - Claude Projects: upload documents to a project's knowledge base and set project instructions.
#   https://support.claude.com/en/articles/9517075-what-are-projects

CHANNEL = "AI for Every Job"
PRESENTER = "new_starter"
VOICE = "am_adam"
EPISODE = "AI for Your First 90 Days in a New Job in 2026"

SCENES = [
    dict(kind="title", title="Your First 90 Days", year="2026",
         sub="Before day one to the three-month check-in, week by week.",
         beats=[
             dict(say="Hi, I'm Mateo. I recently started as an operations coordinator at Orchardline Supplies, a made-up company. New names, new systems, new acronyms, all at once."),
             dict(say="So this is my ninety day timeline: before day one, the first week, the first month, my first real project, a Friday habit, and the three month check-in with my manager."),
             dict(say="AI helped me learn faster at every stage. It never did the learning for me, or pretended I knew things I didn't. Here's how I used it, and where I stopped."),
         ]),
    dict(kind="cards", num="01", title="Before day one",
         beats=[
             dict(say="Stage one starts before you even get a laptop. The most useful step wasn't opening a chatbot. It was finding out what my new employer allows."),
             dict(card=("Find the AI policy", "Which tools are approved, and what data may go in"),
                  tts="I asked H R: do we have an AI policy, and which tools are approved? Orchardline had one. Personal chatbots were fine for general learning, never for company data.",
                  say="I asked HR: do we have an AI policy, and which tools are approved? Orchardline had one. Personal chatbots were fine for general learning, never for company data."),
             dict(card=("Learn the industry", "General background only, from public information"),
                  say="Before starting, I used a general assistant for public background only: explain how a wholesale supplier manages stock, orders and deliveries, in plain words, for someone new to operations."),
             dict(card=("Contract questions?", "Ask HR or read the handbook, not a chatbot"),
                  tts="Questions about my contract, probation, or pay went to H R and the employee handbook, not to a chatbot. And I didn't paste my offer letter into any AI tool.",
                  say="Questions about my contract, probation, or pay went to HR and the employee handbook, not to a chatbot. And I didn't paste my offer letter into any AI tool."),
         ]),
    dict(kind="cards", num="02", title="Week one: people, plan",
         beats=[
             dict(say="Stage two: week one. Everyone introduces themselves, and you forget half the names by lunch. I needed a picture of the team, and a rough plan."),
             dict(card=("Map who does what", "Roles from the org chart plus your own work notes"),
                  say="I typed roles from the org chart into the approved assistant and asked: group these by team, and show who handles orders, stock and invoices. Work roles only, no gossip or personal details."),
             dict(card=("Draft a 30-60-90 plan", "A first draft your manager reshapes with you"),
                  tts="Then I asked for a thirty sixty ninety day plan for a new operations coordinator. My manager, Priya, rewrote half of it. That was exactly the point.",
                  say="Then I asked for a 30-60-90 day plan for a new operations coordinator. My manager, Priya, rewrote half of it. That was exactly the point."),
             dict(card=("Questions for the 1:1", "What does good look like here by month three?"),
                  tts="Before our first one to one I asked: suggest five questions a new starter should ask their manager in week one. I kept three, including: what does good look like by month three?",
                  say="Before our first 1:1 I asked: suggest five questions a new starter should ask their manager in week one. I kept three, including: what does good look like by month three?"),
          ]),
    dict(kind="cards", num="03", title="Weeks 2-4: the jargon",
         beats=[
             dict(say="Stage three: weeks two to four. Every company has its own language. At Orchardline, people said things like the Monday pick list, and I just nodded."),
             dict(card=("A personal glossary", "Terms from documents you're allowed to use"),
                  say="So I built a glossary. In the approved tool, I asked: list every acronym and internal term in this onboarding guide, with a one line meaning. Then a colleague checked it."),
             dict(card=("Gemini Notebook quizzes", "Flashcards and quizzes made from your own sources"),
                  say="Our company uses Google Workspace, so I tried Gemini Notebook, the tool formerly called NotebookLM. It turns your uploaded sources into flashcards and quizzes, and you choose the difficulty."),
             dict(card=("ChatGPT study mode", "Step-by-step questions that check you understand"),
                  tts="For general ideas, like how reorder points work, I used study mode in Chat G P T. It asks questions instead of handing me answers, so I find out what I don't understand yet.",
                  say="For general ideas, like how reorder points work, I used study mode in ChatGPT. It asks questions instead of handing me answers, so I find out what I don't understand yet."),
         ]),
    dict(kind="cards", num="04", title="Weeks 2-4: long threads",
         beats=[
             dict(say="Stage four, same weeks: I was added to email chains and channels with months of history. Reading everything would take days. Summaries got me started."),
             dict(card=("Copilot in Outlook", "Thread summaries that can cite the source emails"),
                  say="With a Copilot licence, Outlook can summarise a long email thread, and may include numbered citations linking back to the original emails. I always click through on anything that matters."),
             dict(card=("Summaries in Slack", "Catch up on channels and threads you missed"),
                  say="Our warehouse team lives in Slack. Depending on plan and admin settings, AI in Slack can summarise a channel or thread, or recap unread channels after a day away."),
             dict(card=("Then ask a person", "A summary is a starting point, not the full story"),
                  say="But a summary can't tell me why a decision was made. So I'd ask a colleague: I read the thread on the late deliveries. What's the real story?"),
         ]),
    dict(kind="cards", num="05", title="Month two: first project",
         beats=[
             dict(say="Stage five: month two, and my first real deliverable. Priya asked me to rewrite the checklist for damaged deliveries. Now I had to produce, not just absorb."),
             dict(card=("Explain it back first", "Describe the process; ask what you've got wrong"),
                  say="First I explained the process back in my own words and asked: here's my understanding. What questions should I ask the warehouse team to check it? Then I asked them."),
             dict(card=("Claude Projects", "Approved documents plus standing instructions"),
                  say="Orchardline provides Claude, so I made a project, uploaded the approved process documents, and set instructions: short steps for warehouse staff, and flag anything the documents don't say."),
             dict(card=("Your outline, your call", "AI tidies the wording; you own every step"),
                  say="I wrote the outline myself, then asked for clearer wording. AI can be confidently wrong about your company, so every step was checked with the people who do the work."),
         ]),
    dict(kind="cards", num="06", title="Every Friday: a log",
         beats=[
             dict(say="Stage six isn't a date. It's a habit I started in week two: fifteen minutes every Friday afternoon, writing down what I learned and where I got stuck."),
             dict(card=("Learned and stuck", "Your own notes, in your own words, every week"),
                  say="I write the notes myself, in rough bullets. Then I ask: tidy this into three headings, learned, stuck, and next week, without adding anything I didn't write."),
             dict(card=("Spot the patterns", "What keeps coming back after a month of notes?"),
                  say="After a month I pasted my own notes and asked: what keeps coming up in the stuck column? It was supplier codes, every week. So I asked for training."),
             dict(card=("Feed your 1:1s", "Turn stuck points into clear questions to ask"),
                  tts="Before each one to one I ask: turn my stuck points into two clear questions for my manager. Better than saying everything's fine, then struggling quietly for another week.",
                  say="Before each 1:1 I ask: turn my stuck points into two clear questions for my manager. Better than saying everything's fine, then struggling quietly for another week."),
         ]),
    dict(kind="cards", num="07", title="Month three: check-in",
         beats=[
             dict(say="Stage seven: the ninety day check-in. Many companies hold a review around now. This is where those Friday notes pay off, because the evidence is already written down."),
             dict(card=("Your own evidence", "Real examples from your notes, nothing inflated"),
                  say="I gave the assistant my notes and asked: help me list what I delivered, with one real example each. Then I deleted anything that sounded bigger than what actually happened."),
             dict(card=("An honest self-review", "Strengths, gaps, and what you'll do next"),
                  say="Then I asked: based only on these notes, where am I still weak? It named supplier codes and reporting. Saying that first made the conversation with Priya easier."),
             dict(card=("Plan the next 90", "Rework the plan with your manager's feedback"),
                  tts="After the meeting I updated my thirty sixty ninety plan with Priya's feedback, and asked the assistant to turn it into goals for the next quarter. She approved the final version.",
                  say="After the meeting I updated my 30-60-90 plan with Priya's feedback, and asked the assistant to turn it into goals for the next quarter. She approved the final version."),
             dict(tip="Probation, pay or contract questions? Ask HR and check the handbook.",
                  tts="If your review touches probation, pay, or your contract, don't ask a chatbot. Talk to H R, read your contract, and check the employee handbook. Those are the real answers.",
                  say="If your review touches probation, pay, or your contract, don't ask a chatbot. Talk to HR, read your contract, and check the employee handbook. Those are the real answers."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules for anyone starting a new job this year. They kept me out of trouble in my first months, and they matter more than any particular tool."),
             dict(card=("1   Policy before prompts", "Company data only in tools your employer approves"),
                  say="Rule one: policy before prompts. Read the AI policy in week one. Company data and colleagues' details only go into approved tools. And never record anyone without their permission."),
             dict(card=("2   People are the source", "Colleagues and real documents beat any answer"),
                  say="Rule two: people and real documents are the source of truth. An assistant can sound sure about your company and be completely wrong. When it matters, check with the person who knows."),
             dict(card=("3   Learn, don't fake it", "Use AI to understand, never to pretend you know"),
                  say="Rule three: learn it, don't fake it. Use AI to understand faster, not to sound like you know things you don't. Saying I'm still learning that is a strength in month one."),
         ]),
    dict(kind="title", title="Pick one week to start", year="",
         sub="Try one idea from Mateo's timeline in your next week at work.",
         beats=[
             dict(say="You don't need the whole timeline. Pick one idea, maybe the glossary or the Friday log, and try it next week, with your company's approved tools."),
             dict(say="This is AI for Every Job, where each episode shows what AI can honestly do for one kind of work. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
