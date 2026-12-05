"""Episode: AI for Spreadsheets at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one inherited workbook, opened one tab at a time. Joanna, operations coordinator at Bluebell Linen,
#   a made-up laundry service for hotels and cafés, inherits the monthly delivery report from Dev (moved to
#   another team). Each card scene is one tab of that workbook: the mystery formula, the raw import, the new
#   column, the pivot table, one honest chart, the note for Martin (managing director), and a new "Checks"
#   tab where she tries to break her own workbook. Three rules close it, "short enough for a sticky note".
#   Audience: ordinary office workers who live in Excel or Google Sheets, not analysts.
#   Different from data_analysts (SQL, BigQuery, Python, Hex, Power BI, analysis plans): no SQL or code,
#   everyday spreadsheet tasks (explaining an inherited formula, TRIM/DATEVALUE/Remove Duplicates, a
#   plain-English formula, the Sheets AI function for text labels, pivot totals matching row counts, hand
#   counts and a tiny test sheet). Different from meetings (agenda items) and work_emails (clock times).
#   All names are made up: Joanna, Dev, Martin, Bluebell Linen, "Anchor Inn".
#   Scope (queue note): formulas, cleaning data, summaries and charts. Check every number; protect
#   confidential data; no financial advice (scene 06 tip and rule 3). No prices, statistics or percentages.
#
# Tool claims and where they were verified (vendor sites, independently re-checked 2026-12-05):
# - Copilot in Excel explains a formula (select a cell or name one, e.g. D3, ask it to explain; it also
#   explains formulas it creates; "review, edit, and verify anything Copilot creates"):
#   https://support.microsoft.com/topic/understanding-formulas-with-copilot-7838fb47-7309-4dac-ba7a-8080cb75ee06
# - Copilot in Excel availability: "might not be included with your Microsoft 365 subscription or available
#   based on your organization's settings" -> script says "if your organisation has Copilot in Excel";
#   creates and edits charts and PivotTables, performs calculations and applies formulas:
#   https://support.microsoft.com/en-us/copilot-excel
# - Copilot charts and PivotTables from a prompt (example prompts "Create a line chart showing change over
#   time. Show data labels..." and "Create a PivotTable with the sum of sales, with month in rows..."):
#   https://support.microsoft.com/en-us/excel/copilot/visualize-your-data-with-copilot-in-excel
# - Clean Data in Excel: "AI-based Clean Data feature", "available to Copilot customers"; finds inconsistent
#   text (case, punctuation), number formats (text vs number) and extra spaces; shown as suggestions;
#   gradually rolling out, not in all regions; Excel for the web and Windows -> script says "rolling out to
#   Copilot customers":
#   https://support.microsoft.com/en-us/excel/clean-data-in-excel
# - Remove Duplicates, TRIM, DATEVALUE ("Converts a date represented by text to a serial number"), and
#   "Create a backup copy of the original data in a separate workbook":
#   https://support.microsoft.com/en-us/excel/top-ten-ways-to-clean-your-data
# - Gemini in Google Sheets: creates formulas, charts, pivot tables; fix formula errors by hovering over the
#   error cell and clicking Fix; "requires an eligible Google Workspace or Google AI plan"; "may suggest
#   inaccurate or inappropriate information"; not financial advice:
#   https://support.google.com/docs/answer/14356410?hl=en
# - Google Sheets AI function (=AI() or =Gemini(); prompt plus optional range; summarise, categorise text;
#   eligible Workspace or Google AI plan -> script says "on eligible plans"; may be inaccurate):
#   https://support.google.com/docs/answer/15877199
# - ChatGPT data analysis: upload Excel or CSV files, it writes and runs Python, creates charts:
#   https://help.openai.com/en/articles/8437071-data-analysis-with-chatgpt
# - Claude: upload CSV and other files for data analysis and visualization; review outputs:
#   https://support.claude.com/en/articles/12111783-create-and-edit-files-with-claude
# Deliberately NOT used: Excel's COPILOT() function. Microsoft's page says "Starting September 14, 2026, the
#   COPILOT function is no longer available in Microsoft Excel":
#   https://support.microsoft.com/en-us/excel/copilot-function

CHANNEL = "AI for Every Job"
PRESENTER = "spreadsheet_worker"
VOICE = "af_heart"
EPISODE = "AI for Spreadsheets at Work"

SCENES = [
    dict(kind="title", title="AI for Spreadsheets", year="2026",
         sub="Formulas. Cleaning. Pivots. Charts. Checking.",
         beats=[
             dict(say="Meet Joanna, operations coordinator at Bluebell Linen, a made-up laundry service for hotels and cafés. Last week she inherited the monthly delivery report. Seven tabs, no instructions, due Friday."),
             dict(say="We'll open that workbook one tab at a time: a mystery formula, a messy import, a new column, a pivot table, a chart, and a note for her boss."),
             dict(say="This is for people who live in Excel or Google Sheets but aren't analysts. AI makes the work faster. It doesn't make the numbers right. You do."),
         ]),
    dict(kind="cards", num="01", title="Tab 1: Mystery formula",
         beats=[
             dict(say="Tab one. Cell F2 holds a long formula written by Dev, who has moved to another team. It counts late deliveries, and nobody knows exactly how.",
                  tts="Tab one. Cell F two holds a long formula written by Dev, who has moved to another team. It counts late deliveries, and nobody knows exactly how."),
             dict(card=("Ask Copilot to explain", "Select the cell, ask what the formula does and how"),
                  say="If your organisation has Copilot in Excel, select the cell and ask: explain the formula in F2, step by step, in plain English. It walks through each part.",
                  tts="If your organisation has Copilot in Excel, select the cell and ask: explain the formula in F two, step by step, in plain English. It walks through each part."),
             dict(card=("Gemini in Sheets", "Hover over a formula error, then click Fix"),
                  say="In Google Sheets with Gemini, on an eligible plan, you can hover over a cell showing an error and click Fix. Read the suggested change before accepting it."),
             dict(card=("Paste the formula only", "No customer rows, just the formula and column headers"),
                  say="No Copilot or Gemini? Paste just the formula and column headers into an assistant your employer approves. Ask: what does this count, and when would it go wrong?"),
             dict(tip="An explanation can be wrong too. Check it against three rows you work out by hand.",
                  say="An explanation can sound sure and still be wrong. So work out three rows yourself and see if the formula agrees. And if Dev is around, ask him."),
         ]),
    dict(kind="cards", num="02", title="Tab 2: Raw import",
         beats=[
             dict(say="Tab two is the raw CSV export from the delivery system. The same café appears three ways, some rows are doubled, and half the dates are stored as text.",
                  tts="Tab two is the raw C S V export from the delivery system. The same café appears three ways, some rows are doubled, and half the dates are stored as text."),
             dict(card=("Copy first", "Keep the original export untouched in its own file"),
                  say="First, save the original export as its own file, and never edit it. If a cleaning step goes wrong, you can start again from there."),
             dict(card=("Clean Data in Excel", "Finds inconsistent text, number formats and extra spaces"),
                  say="Excel has an AI feature called Clean Data, rolling out to Copilot customers. It spots inconsistent text, like Anchor Inn in capitals, numbers stored as text, and extra spaces."),
             dict(card=("Ask for the steps", "Duplicates, TRIM, and DATEVALUE for dates stored as text"),
                  say="For the rest, ask an assistant: how do I remove duplicate rows, trim spaces, and turn dates stored as text into real dates? Expect Remove Duplicates, TRIM and DATEVALUE.",
                  tts="For the rest, ask an assistant: how do I remove duplicate rows, trim spaces, and turn dates stored as text into real dates? Expect Remove Duplicates, trim, and date value."),
         ]),
    dict(kind="cards", num="03", title="Tab 3: The new column",
         beats=[
             dict(say="Tab three. Martin, the managing director, wants a new column: was each delivery on time? She knows what she wants. She just doesn't know the formula."),
             dict(card=("Describe it in plain English", "Say which columns hold what, and the exact rule"),
                  say="So she describes it: C is the delivery date, D the promised date. Write a formula that says Late if C is over a day after D, otherwise On time."),
             dict(card=("Copilot  ·  Gemini", "Both can write the formula inside your sheet"),
                  say="Copilot in Excel and Gemini in Google Sheets can both create formulas from a prompt like that. Copilot can also explain how its formula works."),
             dict(card=("The AI function in Sheets", "=AI() sorts text, like driver notes, into categories"),
                  say="For text, Google Sheets has an AI function on eligible plans. Ask it to label each driver note: damaged, missing, or wrong address. Spot check the labels, because it can misread notes.",
                  tts="For text, Google Sheets has an A I function on eligible plans. Ask it to label each driver note: damaged, missing, or wrong address. Spot check the labels, because it can misread notes."),
         ]),
    dict(kind="cards", num="04", title="Tab 4: The pivot table",
         beats=[
             dict(say="Tab four turns a thousand rows into something readable: deliveries and late deliveries for each customer, week by week. That's what a pivot table is for."),
             dict(card=("Ask for the pivot", "Name the rows, the columns and the number you want"),
                  say="Joanna asks Copilot: create a PivotTable with the count of deliveries, customers in rows, and weeks in columns. Gemini in Google Sheets builds pivot tables from a prompt too.",
                  tts="Joanna asks Copilot: create a pivot table with the count of deliveries, customers in rows, and weeks in columns. Gemini in Google Sheets builds pivot tables from a prompt too."),
             dict(card=("Totals must match", "Grand total equals the row count in the clean tab"),
                  say="First check: the pivot's grand total must equal the number of rows in the clean data. If not, something was filtered out, counted twice, or lost."),
             dict(card=("Learn it once", "Have an assistant talk you through it by hand"),
                  say="And once, build the same pivot by hand, with an assistant talking you through each step. Then, when the AI version looks odd, you'll know where to look."),
         ]),
    dict(kind="cards", num="05", title="Tab 5: One honest chart",
         beats=[
             dict(say="Tab five needs one chart for the report. Not five, just one. The question is simple: are late deliveries going up or down, week by week?"),
             dict(card=("Describe the chart", "A line for change over time, bars to compare groups"),
                  say="Copilot can create a chart you describe, like a line chart of late deliveries by week, with data labels. Lines show change over time; bars compare customers."),
             dict(card=("Check the axis", "Bars start at zero; label units and the date range"),
                  say="Then check it. Bars should start at zero, or small differences look huge. Label what is counted and the dates. A chart can mislead without one wrong number."),
             dict(card=("Title says the point", "For example: Late deliveries fell in week 4"),
                  say="Finally, a title that says the point, like: late deliveries fell in week four. If the chart doesn't clearly show that, change the title, not the data."),
         ]),
    dict(kind="cards", num="06", title="Tab 6: Note for Martin",
         beats=[
             dict(say="Tab six is the part Martin actually reads: a short note in plain English. AI is good at turning tables into sentences. It isn't good at being careful."),
             dict(card=("Share the summary only", "Pivot numbers, not customer rows or invoices"),
                  say="Joanna pastes only the summary table, no customer rows or invoices, into her company's approved assistant: write five plain sentences for a busy director on what changed and why."),
             dict(card=("ChatGPT  ·  Claude", "Upload a file for analysis, only if your employer allows"),
                  say="ChatGPT and Claude can also analyse an uploaded spreadsheet and draw charts. Only with files your employer allows. Customer and personal data stay out of unapproved tools.",
                  tts="Chat G P T and Claude can also analyse an uploaded spreadsheet and draw charts. Only with files your employer allows. Customer and personal data stay out of unapproved tools."),
             dict(card=("Tick every number", "Trace each figure in the note back to the pivot"),
                  say="Then she prints the draft and ticks every number against the pivot table. AI summaries can round, swap, or invent a figure, and still sound perfectly confident."),
             dict(tip="Describe what happened. Prices, budgets and money decisions go to Martin and finance.",
                  say="One more limit. The note describes what happened. It doesn't recommend prices, budgets or investments, and neither should the AI. Those decisions belong to Martin and finance."),
         ]),
    dict(kind="cards", num="07", title="Tab 7: Break it on purpose",
         beats=[
             dict(say="Tab seven is new. Joanna calls it Checks. Before anything goes to Martin, she tries to break her own workbook. Better she finds the mistake than he does."),
             dict(card=("Hand-count one customer", "Filter one customer, count rows, compare with the pivot"),
                  say="Check one: filter the clean data to a single customer, count the deliveries yourself, and compare that with the pivot. Then repeat for one week."),
             dict(card=("A tiny test sheet", "Ten made-up rows where you know every right answer"),
                  say="Check two: a tiny test sheet. Ten made-up rows with a blank, a duplicate, and a date typed as text. You know every answer, so any miss means a wrong formula."),
             dict(card=("Ask how it could fail", "When would this formula give a wrong answer?"),
                  say="Check three: ask the assistant, when would this formula give a wrong answer? Watch for blank cells, extra spaces, and new rows added outside the range."),
             dict(tip="Add a Notes tab: where the data comes from, the cleaning steps, and the checks.",
                  say="Last, a notes tab: where the data comes from, every cleaning step, and these checks. Next month's report starts from there, not from a mystery."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules to finish, whatever spreadsheet you use and whichever AI is built into it. They're short enough for a sticky note on your monitor."),
             dict(card=("1   Check every number", "Totals, test rows and hand counts before you share"),
                  say="Rule one: check every number. AI can write a wrong formula, pick the wrong range, or misread a total. Hand counts, matching totals and test rows catch a lot."),
             dict(card=("2   Protect the data", "Customer, personal and confidential data: approved tools only"),
                  say="Rule two: protect the data. Customer names, invoices and personal details only go into tools your employer approved. When in doubt, share the formula, not the rows."),
             dict(card=("3   Report, don't advise", "Describe the numbers; money decisions stay with people"),
                  say="Rule three: report, don't advise. Let AI help you describe what the numbers show. Decisions about money, prices or investments stay with the people responsible."),
         ]),
    dict(kind="title", title="One tab at a time", year="",
         sub="Pick one tab from this video and try it this week.",
         beats=[
             dict(say="You don't need all seven tabs. Start with one: ask AI to explain a formula you've never understood, then check its answer against three rows by hand."),
             dict(say="This channel is AI for Every Job. Each episode shows what AI really does for one kind of work. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
