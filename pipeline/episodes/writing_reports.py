"""Episode: AI for Writing Reports at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "the seven questions your reader will ask". One report, followed from blank page to sign-off.
#   Made-up operations analyst Tala (Filipina, early thirties) at a made-up community leisure trust,
#   Fernmoor Leisure Trust (pools and gyms), writes a board report on whether to open one pool earlier on
#   weekday mornings. Made-up manager Graham signs it off; made-up colleague Oskar owns the booking data
#   (Priya was suggested, but that name is already used in nine earlier episodes, so Oskar is used instead).
#   Each chapter is one reader question: 1 Who is this for? 2 What did you find? (answer first)
#   3 Where is this from? (sources and citations) 4 Can I trust this number? 5 What does the chart show?
#   6 Is it plain English? 7 So what should we do? (executive summary written last; people own the
#   recommendation). Seven card scenes.
#   Name check (2026-12-10): a web search for "Brackenhurst Leisure Trust" found no such organisation, but
#   Brackenhurst is a real place with a real outdoor centre and university campus, so it was dropped.
#   A web search for "Fernmoor" with leisure / pool / trust returned no organisation of that name (only
#   unrelated trusts such as Formby Pool Trust). Tala, Graham, Oskar, Fernmoor: not used before in
#   pipeline/episodes or log.md (grep, 2026-12-10).
#   Different from work_emails.py (one inbox day; Outlook, Gmail, Apple Writing Tools, Grammarly),
#   spreadsheets.py (one messy export to a pivot; Clean Data, Gemini in Sheets, =AI()), presentations.py
#   (one talk; Copilot in PowerPoint, Gamma, Speaker Coach) and data_analysts.py (SQL, BigQuery, Hex).
#   Here: reader questions, Claude Projects, Copilot in Word drafting / rewriting / summarising, Gemini
#   Notebook citations, Copilot in Excel chat mode, Word alt text and Accessibility Checker.
#   Scope (queue note): structuring a report, summarising sources, plain English, charts and executive
#   summaries; every fact and figure checked against the source; confidential data protected; the writer
#   owns the conclusions. No prices, statistics or percentages. No medical, legal or financial advice.
#
# Claims and where they were verified (vendor sites, checked 2026-12-10):
# - Claude Projects: "self-contained workspaces" with their own knowledge base (upload documents, text,
#   files) and project instructions to tailor responses (e.g. tone or role):
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - Copilot in Word: "Start a draft from a prompt, outline, notes, or referenced file"; "Summarize a
#   document, ask questions, or pressure-test ideas"; "Rewrite selected text, adjust tone or make content
#   more concise"; needs an eligible Microsoft 365 subscription or Copilot licence:
#   https://support.microsoft.com/en-gb/word/welcome-to-copilot-in-word
# - Gemini Notebook (formerly NotebookLM, renamed July 2026, as verified for first_90_days.py:
#   https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html):
#   chat gives "grounded information based on your sources with clear in-line citations":
#   https://support.google.com/gemininotebook/answer/16164461
#   "Chat responses in Gemini Notebook only use data from your sources"; select a citation to see the quote
#   in context; "Gemini Notebook can make mistakes ... Be sure to double check it":
#   https://support.google.com/gemininotebook/answer/16179559?hl=en
# - Copilot in Excel: "get insights, generate formulas, create charts and PivotTables"; chat mode keeps
#   responses in the chat (does not change the workbook); "Review, edit, and verify anything Copilot
#   creates before you rely on it"; eligible licence needed:
#   https://support.microsoft.com/en-gb/excel/copilot/frequently-asked-questions-about-copilot-in-excel
# - Gemini in Google Docs: select text, Refine, to rephrase, shorten, elaborate, more formal or casual,
#   bulletize or summarize; eligible Workspace or Google AI plan:
#   https://support.google.com/docs/answer/13951448?hl=en
# - Alt text for charts: don't just say "a bar chart showing sales over time", "convey the insight";
#   automatically generated alt text can be reviewed and edited in the Alt Text pane:
#   https://support.microsoft.com/en-us/topic/df98f884-ca3d-456c-807b-1a1fa82f5dc2
# - Word Accessibility Checker: Review tab > Check Accessibility; errors and warnings with how-to-fix
#   recommendations: https://support.microsoft.com/office/improve-accessibility-with-the-accessibility-checker-a16f6de0-2f39-4a2b-8bd8-5ad801426c7f
#   Missing alt text is an error ("All non-text content has alternative text"):
#   https://support.microsoft.com/en-gb/accessibility/office-accessibility/rules-for-the-accessibility-checker

CHANNEL = "AI for Every Job"
PRESENTER = "writing_reports"
VOICE = "af_bella"
EPISODE = "AI for Writing Reports at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for Writing Reports", year="2026",
         sub="The seven questions every reader will ask.",
         beats=[
             dict(say="A report at work answers questions your reader hasn't asked out loud yet. AI can help you answer them faster, if you stay in charge of the facts."),
             dict(say="Meet Tala, an operations analyst at Fernmoor Leisure Trust, which runs pools and gyms. Both are made up. Her board asks: should one pool open earlier on weekdays?"),
             dict(say="We'll follow her report through the seven questions every reader asks, and see where AI helps, where it doesn't, and what Tala must check herself."),
         ]),
    dict(kind="cards", num="01", title="Who is this for?",
         beats=[
             dict(say="Question one comes before a single word is written: who is this for, and what must they decide? Tala's readers are trustees. Busy, careful, and not pool experts."),
             dict(card=("Name the decision", "One sentence: what the board must decide, and by when"),
                  say="So Tala writes one sentence first: at next month's meeting, the board decides whether the main pool opens earlier on weekdays. Everything else serves that."),
             dict(card=("Interview your reader", "Ask an assistant to play a trustee and list questions"),
                  say="Then she asks an assistant: you're a trustee of a community leisure trust. Before agreeing to earlier opening, what would you want answered? That list becomes her checklist."),
             dict(card=("Claude Projects", "One workspace per report, with your own instructions"),
                  say="If your employer approves it, Claude Projects gives a piece of work its own workspace and instructions, like: readers are non-specialist trustees, so use plain English and short sections."),
         ]),
    dict(kind="cards", num="02", title="What did you find?",
         beats=[
             dict(say="Question two: what did you find? We often write reports in the order we did the work. Readers want the opposite: the answer first, then the reasons."),
             dict(card=("Answer first", "Lead with the finding, then the evidence behind it"),
                  say="So Tala's first paragraph states her main finding in plain words, then the reasons behind it. Background and method move to the back, for anyone who wants detail."),
             dict(card=("Copilot in Word", "Start a draft from your outline, notes or a file"),
                  tts="The trust uses Microsoft three sixty five, so she asks Copilot in Word to start a draft from her outline and her notes file, keeping her headings in her order.",
                  say="The trust uses Microsoft 365, so she asks Copilot in Word to start a draft from her outline and her notes file, keeping her headings in her order."),
             dict(card=("Headings as questions", "Who would swim early? What would it take?"),
                  say="She also asks it to turn each heading into a trustee's question: who would swim early, and what would it take? She keeps what fits and rewrites the rest."),
         ]),
    dict(kind="cards", num="03", title="Where is this from?",
         beats=[
             dict(say="Question three: where is this from? Tala has a members' survey, a staff consultation, emails from swimming clubs and notes from a public meeting. That's a lot to summarise fairly."),
             dict(card=("Gemini Notebook", "Answers from your own sources, with in-line citations"),
                  tts="Her trust also allows Google's Gemini Notebook, formerly Notebook L M. Answers come only from the sources you add, with citations you can select to see each quote in context.",
                  say="Her trust also allows Google's Gemini Notebook, formerly NotebookLM. Answers come only from the sources you add, with citations you can select to see each quote in context."),
             dict(card=("Ask for both sides", "Themes for and against, each with its source"),
                  say="She asks: what are the main themes for and against earlier opening, and which source supports each? A one-sided summary is a real warning sign."),
             dict(card=("Open every citation", "Read the original before you quote anyone"),
                  say="Then she opens each citation and reads the original. Google itself says the tool can make mistakes, so every quote must match the source word for word."),
             dict(tip="Remove names and personal details from comments before any tool sees them.",
                  say="And before uploading anything, she removes members' names, email addresses and other personal details from the comments. Internal data only goes into tools her employer approves."),
         ]),
    dict(kind="cards", num="04", title="Can I trust this number?",
         beats=[
             dict(say="Question four: can I trust this number? Trustees notice a figure that doesn't add up, and one wrong number can sink a good report. Enter her colleague Oskar."),
             dict(card=("Oskar owns the data", "A summary export, with no member names in it"),
                  say="Oskar manages the booking system. He exports a year of early swim bookings, summarised by week and session, with no member names, and explains what each column means."),
             dict(card=("Copilot in Excel", "Ask about the data; chat mode leaves it unchanged"),
                  say="In Copilot in Excel, chat mode leaves the workbook unchanged. She asks: which weekday sessions fill first, and how did that change over the year? Then she checks the answer."),
             dict(card=("Every figure has a home", "Each number in the text points to a cell"),
                  say="Her golden rule: every number in the report points to a cell in Oskar's sheet. AI never types a figure into the text. No cell, no number."),
         ]),
    dict(kind="cards", num="05", title="What does the chart show?",
         beats=[
             dict(say="Question five: what does the chart show? A good chart makes one point a trustee grasps in seconds. If it needs a paragraph to explain, it's the wrong chart."),
             dict(card=("Headline, not label", "Write the message first, then build the chart"),
                  say="From what she found, Tala writes the message first, like: the first session fills up on winter weekdays. Then she asks Copilot for a chart that shows exactly that."),
             dict(card=("Ask how it could mislead", "Axis, scale, missing weeks, hand-picked dates"),
                  say="Next she describes the chart and asks: how could a reader misread this? Does the axis start at zero? Are weeks missing? Did I pick dates that flatter my case?"),
             dict(card=("Alt text with the point", "Say what the chart shows, not just its type"),
                  say="Every chart in Word gets alt text for screen reader users. Microsoft advises giving the insight, not just the chart type. If Word suggests alt text, she edits it."),
             dict(tip="Review, then Check Accessibility: missing alt text shows up as an error.",
                  say="Before sharing, she opens the Review tab and selects Check Accessibility. Missing alt text is listed as an error, with advice on how to fix it."),
         ]),
    dict(kind="cards", num="06", title="Is it plain English?",
         beats=[
             dict(say="Question six: is it plain English? Leisure staff talk about programming, lane allocation and secondary spend. Trustees may not. Tala's draft is accurate, but heavy going."),
             dict(card=("Jargon hunt", "List every term a new trustee might not know"),
                  say="She asks: list every phrase here a new trustee might not understand, with a plain alternative. Then she chooses which swaps to make, and keeps terms the board already uses."),
             dict(card=("Rewrite a paragraph", "Copilot in Word, or Refine in Google Docs"),
                  say="In Copilot in Word, she selects a long paragraph and asks for a shorter, clearer version. In Google Docs, Gemini's Refine option can shorten or rephrase text too."),
             dict(card=("Did the meaning move?", "Might can become will. Some can become most."),
                  say="Then she compares old and new, line by line. Rewrites can quietly change meaning: might becomes will, some becomes most. A caution in her draft must stay a caution."),
         ]),
    dict(kind="cards", num="07", title="So what should we do?",
         beats=[
             dict(say="Question seven: so what should we do? That's the executive summary, and Tala writes it last, once every section is checked. Some trustees will read only this page closely."),
             dict(card=("Summarise the final draft", "Then check each point against its section"),
                  say="She asks Copilot in Word to summarise her finished report in five short points for a board. Then she checks each point against its section, and deletes anything new."),
             dict(card=("What have I missed?", "AI suggests questions. People weigh the answers."),
                  say="An assistant can suggest risks she may have missed, like lifeguard cover or the effect on swimming clubs. But the recommendation is in her own words, from her own evidence."),
             dict(card=("Graham signs it off", "Her manager reviews, challenges and approves it"),
                  say="Finally, her manager Graham reads the whole report, challenges the recommendation and signs it off. Their names are on it, so the conclusions are theirs, not a tool's."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Finally, three rules for any report you write with AI, whether it's for a board, a client or your own team. Tala kept coming back to all three."),
             dict(card=("1   Trace every figure", "Each number and quote checked against its source"),
                  say="Rule one: trace every figure. Each number points to a cell, each quote to the original, each claim to a source. If you can't trace it, take it out."),
             dict(card=("2   Protect the data", "Approved tools only, with names and personal details out"),
                  say="Rule two: protect the data. Internal reports, booking records and survey comments only go into tools your employer approves, with names and personal details removed first."),
             dict(card=("3   You own the conclusions", "AI drafts and tidies. People decide and sign."),
                  say="Rule three: you own the conclusions. AI can structure, summarise and tidy your writing. The findings, the recommendation and the signature belong to you and your manager."),
         ]),
    dict(kind="title", title="Answer one question", year="",
         sub="Try one of the seven on your next report.",
         beats=[
             dict(say="You don't need every tool here. On your next report, pick one question, maybe answer first or tracing every figure, and try it with a tool your employer approves."),
             dict(say="This channel is AI for Every Job. Each episode shows what AI can really do for one job or everyday task. Subscribe, and tell us in the comments which job to cover next."),
         ]),
]
