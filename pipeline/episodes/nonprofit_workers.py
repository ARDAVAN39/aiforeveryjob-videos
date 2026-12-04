"""Episode: AI for Nonprofit and Charity Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: from promise to proof. One small grant followed full circle, from reading the funder's guidance,
#   through the bid, donors, volunteers and record keeping, to the honest impact report and the board paper.
#   All names are made up: presenter Owen, coordinator at Tollgate Lane Friends, a small charity running a
#   lunch club and friendly phone calls for older neighbours; the project is a weekly phone friendship service.
#   Scope (queue note): grant drafting workflow, donor communication, volunteer coordination, impact reports
#   and admin. Honest reporting; protect beneficiary data; no legal or financial advice. No prices or statistics.
#
# Tool claims and where they were verified (vendor or official sites, checked 2026-12-04):
# - Claude: upload PDFs and other documents and ask questions about them.
#   https://support.claude.com/en/articles/8241126-upload-files-to-claude
# - Candid's fundraising assistant: suggests foundations based on mission, population served and location;
#   flags eligibility requirements for specific funders or grants; drafts a letter of intent; the fundraiser
#   makes the final decisions.  https://candid.org/blogs/10-ways-to-use-candids-new-fundraising-assistant/
# - National Lottery Heritage Fund guidance on AI in applications: AI may be used, an application will not be
#   rejected just because AI was used; the applicant is responsible for accuracy; advises against using AI to
#   generate the budget and against entering personal information.
#   https://www.heritagefund.org.uk/funding/using-ai
# - Instrumentl Apply: Answer Snippets suggest answers drawn from your uploaded proposals; writing prompts such
#   as Meet Word Count, Simplify and Shorten; Instrumentl does not submit applications.
#   https://help.instrumentl.com/en/articles/9903781-instrumentl-apply-ai-powered-grant-applications
# - Bloomerang Penny: fundraising partner in the giving platform; flags lapsed donors and "drafts what to say
#   next"; "Penny makes suggestions, and the team makes the decisions".  https://bloomerang.com/ai
#   (also https://bloomerang.com/features/ai/)
# - Canva Magic Write: drafts text from a prompt inside a design; Rewrite, Shorten, change tone.
#   https://www.canva.com/help/magic-write/
# - Copilot in Excel: returns charts, PivotTables, summaries, trends or outliers; summarises text such as
#   survey results and identifies themes; page reminds users to review and verify output.
#   https://support.microsoft.com/en-us/excel/copilot/data-insights-with-copilot-in-excel
# - Google Workspace for Nonprofits: the Gemini app is included at no cost.
#   https://support.google.com/nonprofits/answer/16345471?hl=en
#   Skills in the Gemini app ("reusable, custom instructions") are available to all Workspace customers; Gems are
#   being phased out in favour of skills.  https://workspaceupdates.googleblog.com/2026/09/skills-gemini-app-workspace.html
#   (Gemini side panels in Gmail/Docs are listed as Business Standard only, so the script does not claim them.)

CHANNEL = "AI for Every Job"
PRESENTER = "nonprofit"
VOICE = "am_michael"
EPISODE = "AI for Nonprofit and Charity Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Charity Workers", year="2026",
         sub="One grant, full circle: from promise to proof.",
         beats=[
             dict(say="If you work for a charity in 2026, you wear many hats: fundraiser, volunteer manager, report writer, printer fixer. AI can lighten some of that load, carefully."),
             dict(say="I'm Owen, coordinator at Tollgate Lane Friends, a small made up charity running a lunch club and phone calls for older neighbours. We'll follow one grant, from promise to proof."),
             dict(say="Along the way: donors, volunteers, records, reports and board papers. This covers workflow and admin, not legal or financial advice. Then three rules that keep a charity honest."),
         ]),
    dict(kind="cards", num="01", title="Read the funder first",
         beats=[
             dict(say="Step one, before a word of the bid: read the funder. Our project is a weekly phone friendship service, and a local community foundation has opened a grant round."),
             dict(card=("Claude reads the guidance", "Upload the funder's guidance and ask for a checklist"),
                  say="I upload the funder's published guidance as a PDF to Claude and ask: list every eligibility rule, section, word limit and deadline as a checklist, quoting the page.",
                  tts="I upload the funder's published guidance as a P D F to Claude and ask: list every eligibility rule, section, word limit and deadline as a checklist, quoting the page."),
             dict(card=("Candid's assistant", "Suggests funders and flags eligibility requirements"),
                  say="Still looking for funders? Candid has a fundraising assistant. Candid says it can suggest foundations that fit your mission and location, and flag eligibility requirements."),
             dict(card=("Check their AI rules", "Some funders publish their own rules on using AI"),
                  say="Then check whether the funder has rules on AI. The National Lottery Heritage Fund in the UK, for example, accepts AI help but says the applicant is responsible for accuracy.",
                  tts="Then check whether the funder has rules on AI. The National Lottery Heritage Fund in the U K, for example, accepts AI help but says the applicant is responsible for accuracy."),
         ]),
    dict(kind="cards", num="02", title="Draft the bid",
         beats=[
             dict(say="Step two: the first draft. The facts, the need and the plan must come from us. AI helps shape them into clear answers that fit the limits."),
             dict(card=("Answer from your notes", "Your facts, the funder's question, the word limit"),
                  say="I paste one question, our own notes and the word limit, and ask: draft an answer using only these facts, and put a question mark wherever something is missing."),
             dict(card=("Instrumentl Apply", "Suggests answers drawn from your past proposals"),
                  say="Instrumentl, a grant platform, has a tool called Apply. It suggests answers from proposals you have uploaded, and can shorten or simplify a draft to meet a word count.",
                  tts="Instrumental, a grant platform, has a tool called Apply. It suggests answers from proposals you have uploaded, and can shorten or simplify a draft to meet a word count."),
             dict(card=("Read it as the funder", "Ask what is vague, unproven or over-promised"),
                  say="Then I ask the assistant to read the draft as a strict grants officer: what is vague, what is unproven, and where do we promise more than we can deliver?"),
             dict(tip="AI invents figures and sources. Every number must come from your own records.",
                  say="Watch for invented detail. AI can make up figures, research and quotes that sound perfect. Every number comes from our records, and our treasurer builds the budget."),
         ]),
    dict(kind="cards", num="03", title="Ask your supporters",
         beats=[
             dict(say="Step three: while the bid is out, we still need individual donors. Their gifts often cover costs that grants don't, and each one deserves a proper thank you."),
             dict(card=("Draft the winter appeal", "One clear need, one clear ask, in plain words"),
                  say="I give the assistant our real need, what a gift pays for, and our tone, and ask: draft a one page winter appeal, warm and plain, with no exaggeration and no guilt."),
             dict(card=("Bloomerang's Penny", "Flags lapsed donors and drafts what to say next"),
                  say="If your donor database is Bloomerang, its AI partner Penny can flag lapsed donors and draft what to say next. Bloomerang says Penny suggests, and your team decides."),
             dict(card=("Thank-you templates", "Written once, personalised inside your own database"),
                  say="For thank yous, I want short templates: first gift, regular giver, volunteer who also gives. Names and amounts go in later, inside our own database, never a chatbot. Donor details are personal data."),
         ]),
    dict(kind="cards", num="04", title="Find the volunteers",
         beats=[
             dict(say="Step four: people. The phone service needs volunteer callers, who give their time for nothing. Clear, kind communication is how you find them and keep them."),
             dict(card=("Role description", "Tasks, time, training and support, in plain words"),
                  say="I describe the role and ask: write a volunteer role description for a weekly friendship caller, with tasks, time needed, training and support. Short and welcoming."),
             dict(card=("Canva Magic Write", "Drafts and rewrites text inside your poster or post"),
                  say="For the recruitment poster, Canva's Magic Write can draft text inside the design, or rewrite and shorten your own words. The facts and contact details stay ours."),
             dict(card=("Rota messages", "Reminders, cover requests and thank-yous"),
                  say="Then templates for the rota: a reminder the day before, a request for cover, a thank you after the first month. Written once, sent from our own system."),
         ]),
    dict(kind="cards", num="05", title="Keep honest records",
         beats=[
             dict(say="Step five: records. To prove impact later, we have to count properly now: calls made, people reached, feedback gathered. Plain, honest records beat clever guesses."),
             dict(card=("Design the form", "Ask what to record, and what not to collect"),
                  say="I ask: we promised the funder these outcomes, so what is the simplest form to record them? And which personal information should we avoid collecting at all?"),
             dict(card=("Copilot in Excel", "Trends, summaries and charts from your own sheet"),
                  say="Copilot in Excel can answer questions about your data with charts, summaries and trends, and find themes in survey comments. Microsoft says to review and verify what it returns."),
             dict(card=("Remove names first", "Swap people for codes before any analysis"),
                  say="Before any analysis, names, phone numbers and health details come out, and each person becomes a code. Data protection questions go to your charity's lead, not AI."),
         ]),
    dict(kind="cards", num="06", title="Report back honestly",
         beats=[
             dict(say="Step six: the year is over, and the funder wants its report. AI can help us write clearly. It must never help us look better than we were."),
             dict(card=("Draft from your numbers", "Your figures, your outcomes, no added claims"),
                  say="I paste our real figures and the outcomes we promised, and ask: draft the report section by section, using only these numbers, and list anything you could not support."),
             dict(card=("Say what didn't work", "Honest lessons build more trust than spin"),
                  say="Then I ask for an honest section on what did not go to plan, and what we changed. A truthful report builds more trust than a polished one."),
             dict(card=("Stories with consent", "Written permission, anonymised, read by the person"),
                  say="One caller's story brings the report to life. But only with written consent, with names and identifying details changed, and the person reads it before anyone else does."),
             dict(tip="Never inflate impact. Check every figure against your records before it goes.",
                  say="Never let AI round up, stretch or invent your impact. Before it goes, I check every figure against our records, and a trustee reads it too."),
         ]),
    dict(kind="cards", num="07", title="Brief the board",
         beats=[
             dict(say="Step seven: the admin that holds it all together. Trustees need clear papers, meetings need minutes, and policies need reviewing. AI can draft. The board decides."),
             dict(card=("One-page board paper", "Turn a long update into one clear page for trustees"),
                  say="I give the assistant my project update and ask: turn this into a one page board paper, covering what happened, the risks, and the decisions we need."),
             dict(card=("Skills in the Gemini app", "Reusable instructions you set up once for one task"),
                  say="With Google Workspace for Nonprofits, you get the Gemini app, where skills are reusable instructions you set up for one job. Ours turns rough notes into draft minutes."),
             dict(card=("Draft an AI policy", "A starting point for trustees and advisers to check"),
                  say="AI can draft a first version of a policy, like our own rules on AI. But governance, tax, Gift Aid and data protection questions go to trustees and qualified advisers."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before we finish, three rules for every charity worker using AI. They protect the people you serve, the people who fund you, and your good name."),
             dict(card=("1   Protect people's data", "No beneficiary or donor details in unapproved tools"),
                  say="Rule one: protect people's data. Beneficiary and donor details never go into AI tools your charity has not approved. Remove names, and collect only what you truly need."),
             dict(card=("2   Report the truth", "No invented figures, no inflated impact"),
                  say="Rule two: report the truth. AI invents figures, quotes and sources with total confidence. Every claim to a funder or a donor comes from your own records, checked by you."),
             dict(card=("3   People decide", "Trustees and advisers own governance and money"),
                  say="Rule three: people decide. Governance, tax and legal questions belong to your trustees and qualified advisers. And follow each funder's own guidance, including any rules on AI."),
         ]),
    dict(kind="title", title="Start with one step", year="",
         sub="Pick one step from Owen's grant and try it this week.",
         beats=[
             dict(say="You don't need all of this. Pick one step, maybe the funder checklist or your thank you templates, try it this week with no personal data, and build from there."),
             dict(say="You've been watching AI for Every Job. Each episode shows what AI can really do for one line of work. Subscribe, and comment below with the job we should cover next."),
         ]),
]
