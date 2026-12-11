"""Episode: AI for Learning New Software at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one learner's first fortnight with a new system, told as a forward diary (day 1, 2, 3, 4, week two,
#   day 8, day 10). Made-up office manager Gloria (early sixties, decades on an old in-house system) at a
#   made-up family-run builders' merchant, Hollowbeck Building Supplies, moves to a new cloud ordering and
#   invoicing system (deliberately unnamed) plus Microsoft 365. Made-up outside IT contractor Clive sets the
#   rules and a training copy; made-up colleague Yusuf (trade counter) is taught by Gloria on day 10.
#   Chapters: 1 map the jobs and ask IT what is approved; 2 learn from the vendor's public help PDF with
#   citations; 3 screenshot-and-ask "where is that button" (crop and cover private details first);
#   4 practice tasks on a training copy with made-up data; 5 cheat sheet: old way / new way, shortcuts, one
#   formula explained; 6 troubleshooting an error message safely and writing a clear ticket; 7 teaching a
#   colleague and checking the guide against the screen. Seven card scenes.
#   Name check (2026-12-11): a web search for "Brimcote" returned the real place Bramcote and a trade mark
#   journal entry, so it was dropped. Web searches for "Hollowbeck" and "Hollowbeck" builders merchants /
#   timber / building supplies returned no business or organisation of that name (only Hollenbeck Hollow and
#   Hollowville, unrelated places). Gloria, Clive, Yusuf, Hollowbeck: not used before in pipeline/episodes or
#   log.md (grep, 2026-12-11). Not on the caller's list of names to avoid.
#   Different from spreadsheets.py (one workbook, tab by tab; formulas, pivots), presentations.py (countdown
#   to one talk), first_90_days.py (a new job, not a new tool), it_support.py (the helpdesk side) and
#   writing_reports.py (reader questions). Here: the learner's side of a software change; formulas are one
#   card only.
#   Scope (queue note): getting started in a new tool, help docs, practice tasks, shortcuts, formulas and
#   troubleshooting; official documentation first; follow IT policy; never paste credentials or company
#   data into unapproved tools. No prices, statistics or percentages. No medical, legal or financial advice.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-11):
# - Microsoft Copilot Chat ("The Microsoft 365 Copilot Chat app is now called Microsoft Copilot Chat":
#   https://learn.microsoft.com/copilot/overview): plus icon in the compose box > "Upload images and
#   files"; you can ask questions about uploaded images:
#   https://support.microsoft.com/en-au/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts
# - Snipping Tool: Windows logo key + Shift + S opens the snipping overlay; crop, pen, highlighter, shapes;
#   text actions can "Quick redact any email addresses or phone numbers in the snip":
#   https://support.microsoft.com/en-us/windows/use-snipping-tool-to-capture-screenshots-00246869-1843-655f-f220-97299b865f6b
# - Gemini Notebook (current name; formerly NotebookLM, renamed July 2026:
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/): PDF and web URLs are supported sources:
#   https://support.google.com/gemininotebook/answer/16215270?hl=en-GB
#   "grounded information based on your sources with clear in-line citations"; "Gemini Notebook can make
#   mistakes": https://support.google.com/gemininotebook/answer/16164461
# - Claude Projects: upload documents to a project's knowledge base; project instructions tailor responses:
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - ChatGPT study mode: Socratic questions, hints, knowledge checks; "may result in some inconsistent
#   behavior and mistakes": https://openai.com/index/chatgpt-study-mode/
#   (How to switch it on is not described in the script; the help article could not be fetched.)

CHANNEL = "AI for Every Job"
PRESENTER = "learning_software"
VOICE = "af_heart"
EPISODE = "AI for Learning New Software at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for Learning Software", year="2026",
         sub="One office manager. One new system. Two weeks.",
         beats=[
             dict(say="New software at work can feel like driving a stranger's car. AI can be a patient guide, if you learn with it instead of letting it drive."),
             dict(say="Meet Gloria, office manager at Hollowbeck Building Supplies, a family run builders' merchant. Both are made up. After decades on the old system, she's getting a new one."),
             dict(say="Orders and invoices are moving to a new cloud system, and email to Microsoft 365. We'll follow her first fortnight, day by day, with honest limits.",
                  tts="Orders and invoices are moving to a new cloud system, and email to Microsoft three sixty five. We'll follow her first fortnight, day by day, with honest limits."),
         ]),
    dict(kind="cards", num="01", title="Day 1: What is it for?",
         beats=[
             dict(say="Day one. Gloria doesn't click everything yet. First she wants the big picture: what does this system do, which jobs move into it, and what has the company approved?"),
             dict(card=("Map the jobs", "List your weekly tasks, then mark which ones move"),
                  say="She lists her week: taking trade orders, chasing deliveries, raising invoices, month end statements. Then she marks which jobs move to the new system, and which stay."),
             dict(card=("Ask IT what's approved", "Which AI tools, which data, and where the help lives"),
                  say="Next she emails Clive, the outside IT contractor. Which AI tools may I use, what data can go into them, and where is the official help?",
                  tts="Next she emails Clive, the outside I T contractor. Which A I tools may I use, what data can go into them, and where is the official help?"),
             dict(card=("Microsoft Copilot Chat", "Clive's answer: the approved assistant for work"),
                  say="Clive's answer: use Microsoft Copilot Chat, signed in with your work account. Customer details and account numbers stay out of every other tool. Written down."),
         ]),
    dict(kind="cards", num="02", title="Day 2: Read the manual",
         beats=[
             dict(say="Day two: the manual. The software company publishes a getting started guide as a PDF. It's long, and Gloria learns best by asking it questions.",
                  tts="Day two: the manual. The software company publishes a getting started guide as a P D F. It's long, and Gloria learns best by asking it questions."),
             dict(card=("Gemini Notebook", "Answers from the sources you add, with citations"),
                  say="Where your employer allows it, Google's Gemini Notebook, formerly NotebookLM, suits this. Add the vendor's public guide as a source, and answers come from it, with citations.",
                  tts="Where your employer allows it, Google's Gemini Notebook, formerly Notebook L M, suits this. Add the vendor's public guide as a source, and answers come from it, with citations."),
             dict(card=("Ask like a beginner", "How does an order become an invoice, step by step?"),
                  say="She asks: explain in plain steps how a trade order becomes an invoice in this system. Which screens will I see? Then she asks what each unfamiliar word means."),
             dict(card=("Open the citation", "Read the page it came from before you trust it"),
                  say="She clicks each citation and reads the page it points to. Google says Gemini Notebook can make mistakes, and an answer is only as good as its source."),
             dict(tip="Claude Projects works similarly: add the public guide, then set instructions.",
                  say="Claude Projects works in a similar way: upload the guide to a project and add instructions, like: I'm new to this, explain simply. Public documents only."),
         ]),
    dict(kind="cards", num="03", title="Day 3: Where's the button?",
         beats=[
             dict(say="Day three. Gloria knows exactly what she wants to do: a credit note for some returned timber. She just can't find the button. Every new system hides something."),
             dict(card=("Snipping Tool", "Windows key, Shift and S to capture part of the screen"),
                  say="On Windows, she presses the Windows key, Shift and S to open the Snipping Tool, and captures only the part of the screen she needs, not the whole desktop."),
             dict(card=("Crop and cover first", "No customer names, account numbers or passwords"),
                  say="Before sharing, she crops tight and covers anything private: names, account numbers, login screens. Snipping Tool can quickly redact email addresses and phone numbers, not everything."),
             dict(card=("Ask with the picture", "Upload the clean screenshot to Copilot Chat"),
                  say="Then she uploads the clean screenshot to Copilot Chat and asks: I want to raise a credit note. Where should I look on this screen? If unsure, she checks the guide."),
         ]),
    dict(kind="cards", num="04", title="Day 4: The practice copy",
         beats=[
             dict(say="Day four. Gloria wants practice first. Clive has set up a training copy of the system, where mistakes cost nothing and nobody gets a wrong invoice."),
             dict(card=("Training copy only", "Practise where a mistake can't reach a customer"),
                  say="If your system has no training copy, ask IT how to practise safely. Never experiment on live orders. Gloria labels all her practice records clearly.",
                  tts="If your system has no training copy, ask I T how to practise safely. Never experiment on live orders. Gloria labels all her practice records clearly."),
             dict(card=("Invent the customers", "Made-up names, made-up orders, nothing real"),
                  say="She asks Copilot Chat: write ten practice tasks for a builders' merchant ordering system, with made up customers, like returning damaged plasterboard. Then she works through them."),
             dict(card=("Quiz me", "Or ChatGPT study mode, where your employer allows it"),
                  say="Where ChatGPT is approved, its study mode asks you questions and checks your understanding. Gloria's firm uses Copilot, so she simply asks it: quiz me, one question at a time.",
                  tts="Where Chat G P T is approved, its study mode asks you questions and checks your understanding. Gloria's firm uses Copilot, so she simply asks it: quiz me, one question at a time."),
         ]),
    dict(kind="cards", num="05", title="Week 2: My cheat sheet",
         beats=[
             dict(say="Week two begins. Gloria has a notebook full of scribbles. Time to turn them into one page she can pin beside her screen: her own personal cheat sheet."),
             dict(card=("Old way, new way", "A table: what I used to do, and where it lives now"),
                  say="She lists her old habits and asks Copilot Chat for a two column table: what I did on the old system, and where that lives now. The guide fills the gaps."),
             dict(card=("Five shortcuts", "Only the ones you use, each checked in the official help"),
                  say="She asks for keyboard shortcuts, then keeps only five she'll really use, each checked in the official help. A shortcut an assistant invents is worse than none."),
             dict(card=("Explain this formula", "One inherited formula, in plain words"),
                  say="The monthly export lands in Excel with a formula she inherited. She asks Copilot to explain it in plain words, then tests it on a figure she can check by hand."),
         ]),
    dict(kind="cards", num="06", title="Day 8: Error on screen",
         beats=[
             dict(say="Day eight, and a red message: invoice could not be posted, period closed. Gloria's old instinct says ring someone. Her new instinct: read it slowly first."),
             dict(card=("Ask for possible causes", "Type the error message, not the customer details"),
                  say="She types the exact message into Copilot Chat, without customer details, and asks: what could cause this, and what safe things can I check myself? It suggests checking the invoice date."),
             dict(card=("Safe steps only", "No passwords, no settings, no commands you don't get"),
                  say="Her rule is safe steps only. She never pastes a password, never changes settings, and never runs a command or script she doesn't understand, however confident the answer sounds."),
             dict(card=("A clear ticket for Clive", "What you did, what you saw, what you tried, when"),
                  say="The date looks right, so she raises a ticket. Copilot tidies her notes into what she did, the exact message, what she tried, and when. Clive fixes it before lunch."),
             dict(tip="Genuine IT staff shouldn't need your password. If asked, stop and ring IT yourself.",
                  say="Genuine IT staff shouldn't need your password. If anyone asks for it, or a pop up demands it, stop and ring IT on a number you already know.",
                  tts="Genuine I T staff shouldn't need your password. If anyone asks for it, or a pop up demands it, stop and ring I T on a number you already know."),
         ]),
    dict(kind="cards", num="07", title="Day 10: Teach Yusuf",
         beats=[
             dict(say="Day ten. Yusuf, who runs the trade counter, starts on the new system next week. Teaching is the best test of learning, so Gloria offers to show him."),
             dict(card=("Turn notes into a guide", "Her cheat sheet becomes a one-page team guide"),
                  say="She asks Copilot to turn her cheat sheet and ticket notes into a one page guide for counter staff: short steps, plain words, and the system's own button names."),
             dict(card=("Check it on screen", "Click through every step before you share it"),
                  say="Then she clicks through every step in the training copy. Two steps are in the wrong order, and one button has a different name. She fixes them herself."),
             dict(card=("Learn side by side", "He drives, she watches, both note what's unclear"),
                  say="With Yusuf, she lets him drive while she watches. Anything that confuses him goes into the guide. A fortnight in, the woman who dreaded the change is the person everyone asks."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Finally, three rules Gloria keeps on a sticky note, for learning any new software at work, whether it's an ordering system, a spreadsheet, or a phone app."),
             dict(card=("1   Official help first", "The vendor's guide and IT outrank any AI answer"),
                  say="Rule one: official help first. The vendor's documentation and your IT team outrank any chatbot. When an answer and the guide disagree, the guide wins.",
                  tts="Rule one: official help first. The vendor's documentation and your I T team outrank any chatbot. When an answer and the guide disagree, the guide wins."),
             dict(card=("2   Follow IT policy", "Approved tools only. No passwords or company data."),
                  say="Rule two: follow your IT policy. Use approved tools only, and never paste passwords, account numbers, or customer and company data into a tool your employer hasn't approved.",
                  tts="Rule two: follow your I T policy. Use approved tools only, and never paste passwords, account numbers, or customer and company data into a tool your employer hasn't approved."),
             dict(card=("3   Practise safely", "Training copies and made-up data, never live records"),
                  say="Rule three: practise safely. Use a training copy and made up examples. Mistakes are how everyone learns, as long as they never reach a real customer."),
         ]),
    dict(kind="title", title="Learn one screen a day", year="",
         sub="Pick one step from Gloria's fortnight and try it.",
         beats=[
             dict(say="You don't need to master a new system in a week. Pick one step from Gloria's fortnight, maybe the cheat sheet or the practice tasks, and try it with your next new tool."),
             dict(say="This channel is AI for Every Job. Each episode, we take one job or everyday task and show what AI can honestly do. Subscribe, and tell us in the comments which job to cover next."),
         ]),
]
