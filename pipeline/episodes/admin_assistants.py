"""Episode: AI for Administrative Assistants in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the desk binder. Bea, assistant to Tomas Reyes at a made-up small architecture practice,
#   Larkspur Studio, is going on leave and writes the handover binder for whoever covers her desk.
#   Each scene is one tab: Inbox, Calendar, Meetings, Travel, Documents and templates,
#   Requests and forms, Cover notes. Three rules sit at the back of the binder.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Copilot in Outlook, Summary by Copilot (key points, numbered citations to each email):
#     https://support.microsoft.com/en-us/outlook/summarize-an-email-thread-with-copilot-in-outlook
# - Copilot in Outlook, Schedule with Copilot (invite from a thread: title, agenda, thread attached,
#     participants added; review and edit before sending):
#     https://support.microsoft.com/en-us/outlook/welcome-to-copilot-in-outlook
# - Gemini in Gmail ("Synthesize long email threads into concise bullet points", action items,
#     "refine existing drafts for tone and clarity"; eligible Workspace or Google AI plan):
#     https://support.google.com/mail/answer/14355636
# - Copilot in Teams meeting recap ("whether you were mentioned and any action items assigned";
#     "AI-generated content could be incorrect"):
#     https://support.microsoft.com/en-US/teams/meetings-events/recap-a-teams-meeting
# - Google Meet "Take notes for me" (notes in Google Docs, organizer's Drive, attached to the
#     Calendar event; sharing setting controls access; admins may require consent):
#     https://support.google.com/meet/answer/14754931
# - Copilot in Word (first draft from a prompt, outline, notes or reference files; rewrite, change tone):
#     https://support.microsoft.com/en-us/copilot-word
# - Claude projects (knowledge base, custom instructions per project):
#     https://support.claude.com/en/articles/9517075-what-are-projects
# - Microsoft Copilot Chat with work sign-in (enterprise data protection; prompts and responses
#     "aren't used to train foundation models"):
#     https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
# - ChatGPT: named only as a general assistant, no feature claims.
# No legal, HR or financial advice: expenses and purchases are workflow only; finance and company policy
# decide what is allowed, HR owns anything about contracts or pay. Entry rules and travel advice come
# from official sources. A human checks everything before it is sent; dates and time zones are checked
# against the calendar.

CHANNEL = "AI for Every Job"
PRESENTER = "admin_assistant"
VOICE = "af_heart"
EPISODE = "AI for Administrative Assistants in 2026"

SCENES = [
    dict(kind="title", title="AI for Admin Assistants", year="2026",
         sub="One desk binder. Seven tabs. Where AI helps.",
         beats=[
             dict(tts="Every good administrative assistant keeps a binder that explains how the office really runs. In 2026, almost every tab in mine has a page about A I.",
                  say="Every good administrative assistant keeps a binder that explains how the office really runs. In 2026, almost every tab in mine has a page about AI."),
             dict(say="I'm Bea, assistant to Tomas Reyes at Larkspur Studio, a small made up architecture practice. I'm on leave next month, so I'm writing the binder for my cover."),
             dict(say="We'll open it one tab at a time, from the inbox to the cover notes, with real prompts, honest limits, and three rules at the back. Tab one."),
         ]),
    dict(kind="cards", num="01", title="Tab 1: Inbox",
         beats=[
             dict(say="Tab one is the inbox, mine and the shared one Tomas lets me manage. On Monday mornings it mixes client threads, planning office replies, and supplier quotes."),
             # source: https://support.microsoft.com/en-us/outlook/summarize-an-email-thread-with-copilot-in-outlook
             dict(card=("Copilot in Outlook", "Pulls the key points out of a long email thread"),
                  tts="Our firm has Copilot in Microsoft three sixty five, so on a long client thread I select Summary by Copilot. It pulls out the key points, sometimes with numbered citations linking to the emails.",
                  say="Our firm has Copilot in Microsoft 365, so on a long client thread I select Summary by Copilot. It pulls out the key points, sometimes with numbered citations linking to the emails."),
             # source: https://support.google.com/mail/answer/14355636
             dict(card=("Gemini in Gmail", "Bullet-point summaries, action items, better drafts"),
                  tts="If your office uses Google Workspace, Gemini in G mail can turn a long thread into short bullet points, list the action items, and refine a reply for tone and clarity.",
                  say="If your office uses Google Workspace, Gemini in Gmail can turn a long thread into short bullet points, list the action items, and refine a reply for tone and clarity."),
             dict(card=("Sort before you reply", "Subject lines in, ask what needs your manager today"),
                  say="I triage by pasting subject lines only, then asking: which of these need Tomas today, which can I answer myself, and which can wait until Thursday? I make the final call."),
             dict(tip="Approved tools only. Client and personal details stay out of anything else.",
                  say="One warning for the whole binder. Use only the tools your employer approves, and follow its data rules. Client details and personal information never go into anything else."),
         ]),
    dict(kind="cards", num="02", title="Tab 2: Calendar",
         beats=[
             dict(say="Tab two is the calendar, the part of this job nobody notices until it goes wrong. Tomas juggles site visits and client reviews, and one partner works from Singapore."),
             # source: https://support.microsoft.com/en-us/outlook/welcome-to-copilot-in-outlook
             dict(card=("Schedule with Copilot", "Turns an email thread into a draft meeting invite"),
                  say="Schedule with Copilot in new Outlook creates an invitation from an email thread. It adds a title and agenda, attaches the thread, and invites the people on it. I review before sending."),
             dict(card=("Give it the constraints", "List the rules, then ask for three options"),
                  say="For tricky weeks I spell out the rules: nothing before nine, site visit Tuesday, Friday afternoon free. Then I ask: suggest three slots for a ninety minute design review."),
             dict(card=("Check every time zone", "AI can get dates, days and time zones wrong"),
                  tts="The honest limit: A I can get dates, weekdays, and time zones wrong, especially around clock changes. The calendar is the source of truth, so I check every suggested time there.",
                  say="The honest limit: AI can get dates, weekdays, and time zones wrong, especially around clock changes. The calendar is the source of truth, so I check every suggested time there."),
         ]),
    dict(kind="cards", num="03", title="Tab 3: Meetings",
         beats=[
             dict(tts="Tab three is meetings. A I note takers earn their place here, but always tell people before notes are taken, follow company rules, and keep sensitive staff meetings off the record.",
                  say="Tab three is meetings. AI note takers earn their place here, but always tell people before notes are taken, follow company rules, and keep sensitive staff meetings off the record."),
             # source: https://support.microsoft.com/en-US/teams/meetings-events/recap-a-teams-meeting
             dict(card=("Copilot in Teams", "Meeting recap, including action items assigned"),
                  tts="In Teams, Copilot can recap a meeting, including whether you were mentioned and any action items assigned. Microsoft's own help page warns that A I generated content could be incorrect.",
                  say="In Teams, Copilot can recap a meeting, including whether you were mentioned and any action items assigned. Microsoft's own help page warns that AI generated content could be incorrect."),
             # source: https://support.google.com/meet/answer/14754931
             dict(card=("Take notes for me", "Google Meet saves notes to Docs, linked to the event"),
                  say="In Google Meet, take notes for me saves notes to a Google Doc in the organiser's Drive, attached to the calendar event. The sharing setting decides who can open it."),
             dict(card=("Notes into actions", "Who does what by when, checked with the owners"),
                  say="Afterwards I ask: turn these notes into a table of actions, owners, and deadlines, and flag anything unclear. Then I check names and dates with the people involved."),
         ]),
    dict(kind="cards", num="04", title="Tab 4: Travel",
         beats=[
             dict(say="Tab four is travel. Next month Tomas visits a client in Lisbon for two days of site meetings. Booking goes through our company travel process, but the planning is mine."),
             dict(card=("Confirmations to itinerary", "One clean page from flights, hotel and meetings"),
                  say="I paste flight times, the hotel address, and the meeting list, without booking references, and ask: make a one page itinerary in local time, and mark any gaps clearly."),
             dict(card=("Compare the options", "Ask for trade-offs, then book within policy"),
                  say="For choices, I ask: compare flying out that morning with flying the evening before, thinking about rest and the first meeting. Our travel policy and Tomas decide."),
             dict(card=("Check official sources", "Entry rules and travel advice change, so verify"),
                  tts="I never trust A I for entry requirements, visas, or travel advice, because those change. I check official government and airline websites, and Tomas confirms anything uncertain.",
                  say="I never trust AI for entry requirements, visas, or travel advice, because those change. I check official government and airline websites, and Tomas confirms anything uncertain."),
         ]),
    dict(kind="cards", num="05", title="Tab 5: Docs and templates",
         beats=[
             dict(tts="Tab five is documents and templates: letters, agendas, project briefs, the visitor welcome pack. Offices rebuild these again and again, which is where A I helps most.",
                  say="Tab five is documents and templates: letters, agendas, project briefs, the visitor welcome pack. Offices rebuild these again and again, which is where AI helps most."),
             # source: https://support.microsoft.com/en-us/copilot-word
             dict(card=("Copilot in Word", "First drafts from notes, outlines or reference files"),
                  say="Copilot in Word can create a first draft from a prompt, an outline, my notes, or reference files. It can also rewrite a paragraph to be shorter or change its tone."),
             dict(card=("Build a template once", "Headings, placeholders, and a note under each one"),
                  say="For recurring documents, I ask: turn this old meeting agenda into a reusable template, with placeholders in square brackets and a one line note under each heading."),
             # source: https://support.claude.com/en/articles/9517075-what-are-projects
             dict(card=("Claude  ·  ChatGPT", "A project with your style guide, if your firm approves"),
                  tts="If your company approves Claude, a project can hold your style guide and instructions, so drafts start in the house voice. Chat G P T is another option. Either way, check every fact.",
                  say="If your company approves Claude, a project can hold your style guide and instructions, so drafts start in the house voice. ChatGPT is another option. Either way, check every fact."),
         ]),
    dict(kind="cards", num="06", title="Tab 6: Requests and forms",
         beats=[
             dict(say="Tab six covers requests and forms: expense claims, purchase requests, room bookings, and setting up a new starter. Lots of small steps, and every one is easy to forget."),
             dict(card=("Expenses: the workflow", "A checklist of receipts and steps, not decisions"),
                  say="After Lisbon, I ask: make a checklist for submitting a travel expense claim, covering receipts, dates, and project codes. I compare it with our real policy. Finance decides what's allowed."),
             dict(card=("Purchase requests", "Clear wording for what, why, and who approves"),
                  say="For a purchase request, I give the facts and ask: write a short, plain justification for a new large format printer. Suppliers provide the quotes, and people approve it."),
             dict(card=("New starter checklist", "Desk, logins, pass, welcome, an owner for each"),
                  tts="For a new starter, I ask for a first week checklist: desk, laptop, building pass, welcome lunch, with an owner for each step. Anything about contracts or pay belongs to H R.",
                  say="For a new starter, I ask for a first week checklist: desk, laptop, building pass, welcome lunch, with an owner for each step. Anything about contracts or pay belongs to HR."),
         ]),
    dict(kind="cards", num="07", title="Tab 7: Cover notes",
         beats=[
             dict(say="The last tab is the one I'm writing now: cover notes for whoever sits here while I'm away. Most of us leave this tab until the final afternoon."),
             # source: https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
             dict(card=("Copilot Chat at work", "Work sign-in adds enterprise data protection"),
                  say="We use Copilot Chat signed in with work accounts. Microsoft says that includes enterprise data protection, and prompts and responses aren't used to train foundation models."),
             dict(card=("Interview me", "Let the assistant ask what a newcomer would need"),
                  say="My favourite prompt: you're covering my desk for two weeks, so interview me one question at a time about what you'd need to know. It asks things I'd never write down."),
             dict(card=("Out-of-office and FAQs", "Draft the auto-reply and a who-to-ask list"),
                  say="Then I draft my out of office reply and a short list of who to ask for what. I read every line, because my cover will trust this page."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="And at the back of the binder sit three rules. Whatever tools your office uses, they keep you, your manager, and everyone you write to safe."),
             dict(card=("1   Approved tools only", "Confidential and personal data stays in approved tools"),
                  tts="Rule one: use only the A I tools your employer approves, and follow its data rules. Confidential, client, and personal information stays out of anything that hasn't been cleared.",
                  say="Rule one: use only the AI tools your employer approves, and follow its data rules. Confidential, client, and personal information stays out of anything that hasn't been cleared."),
             dict(card=("2   A human checks first", "Nothing is sent, booked or filed unread"),
                  say="Rule two: a human checks before anything leaves. No email, invite, itinerary, or form goes out until you've read it. Your name is on it, and so is your manager's."),
             dict(card=("3   Check dates and times", "Days, dates and time zones are easy to get wrong"),
                  tts="Rule three: check every date, time, and time zone yourself. A I can sound certain about a Thursday that is really a Wednesday. The calendar decides, not the chatbot.",
                  say="Rule three: check every date, time, and time zone yourself. AI can sound certain about a Thursday that is really a Wednesday. The calendar decides, not the chatbot."),
         ]),
    dict(kind="title", title="Start with one tab", year="",
         sub="Pick one tab and try it at your desk this week.",
         beats=[
             dict(say="You don't need the whole binder on day one. Pick one tab, maybe the inbox or meeting notes, try it for a week, and add a page once it works."),
             dict(tts="This channel is A I for Every Job. Each episode takes one profession and shows what A I can really do. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode takes one profession and shows what AI can really do. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
