"""Episode: AI for Working Remotely in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one remote working day, clock by clock, across three time zones. Made-up remote worker Jun works
#   from a small home office in Lisbon as an operations lead for a made-up, fully remote company, Quillmoor,
#   which makes booking software for sports clubs. The team is spread across Toronto, Lisbon and Manila.
#   Recurring made-up people: Dana (Toronto, approves the sign-up page), Rico (leads the Manila support
#   team) and Ana (a new teammate in Toronto, first week). No real people.
#   Name check: web search for "Quillmoor" (2026-12-08) found no company of that name (only place names
#   such as Gillamoor and Pillmoor).
#   Time zones (December, no daylight saving): Lisbon UTC+0, Toronto UTC-5, Manila UTC+8.
#     08:30 Lisbon = 16:30 Manila = 03:30 Toronto ("Toronto is asleep")
#     10:00 Lisbon = 18:00 Manila (Manila support call)
#     13:00 Lisbon = 08:00 Toronto = 21:00 Manila
#     14:00 Lisbon = 09:00 Toronto (Ana starts)
#     17:00 Lisbon = 12:00 Toronto = 01:00 Manila (next day)
#   Different from meetings.py (agenda, consent, action table), work_emails.py (writing emails),
#   first_90_days.py (a new joiner's own onboarding), language_at_work.py, presentations.py,
#   performance_review.py and managers.py (a manager's week): here the viewpoint is one remote worker's
#   day; async status updates, focus time, writing for three time zones, catching up on a missed call,
#   being a remote buddy, a decision log and a handover to the next time zone.
#   Scope (queue note): async updates, focus planning, written communication across time zones, onboarding
#   remotely, keeping track of decisions. Approved tools only for company data; honest about limits.
#   "What AI must not do" moments: don't fake presence or reply as you unseen (03, rule 2), summaries miss
#   doubts and disagreements (01, 07, rule 3), don't use AI to monitor colleagues (05), approved tools
#   only (title, rule 1). Wellbeing kept to routine and boundaries (logging off), no health claims.
#   No legal, tax, employment-law, health or financial advice. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-08):
# - Slack recaps: "Get caught up after some time away from Slack with a customized summary of your unread
#   channels" (Business+, Enterprise+ -> "on some plans"); conversation summaries for channels, DMs and
#   threads, via the "Summarize" button at the top of a thread (Pro, Business+, Enterprise+);
#   translations: "Use AI to translate messages in Slack written in another language" (Business+,
#   Enterprise+ -> "on some plans"): https://slack.com/help/articles/25076892548883-Guide-to-Slack-AI
# - Loom: auto titles from the transcript on all plans; auto summaries and auto chapters "available on
#   Business + AI and Enterprise plans" (-> "on some plans"); need speech/transcript:
#   https://support.atlassian.com/loom/docs/how-auto-titles-summaries-and-chapters-work/
# - Google Calendar focus time: "By default, focus time declines new and existing meetings"; needs an
#   eligible work or school account (Workspace Business Standard/Plus, Enterprise, Education, Nonprofits):
#   https://support.google.com/calendar/answer/11190973?hl=en
# - Google Calendar on the web shows up to three time zones, with custom labels; available to all
#   Workspace customers and personal Google accounts (rollout Sept-Oct 2026):
#   https://workspaceupdates.googleblog.com/2026/09/view-up-to-three-time-zones-in-google-Calendar-on-the-web.html
# - Google Meet "Take notes for me": AI captures notes in a Google Doc; "Google Meet informs all meeting
#   participants that notes are being taken"; "the meeting summary can be incomplete, inaccurate, or not
#   generated"; needs an eligible Workspace edition or Google AI plan:
#   https://support.google.com/meet/answer/14754931?hl=en
# - Notion AI Enterprise Search: answers questions by searching your workspace and connected apps; "it'll
#   always cite its sources"; "available on Business and Enterprise Plans" (-> "on some Notion plans"):
#   https://www.notion.com/help/enterprise-search
#
# Not used: Notion "Q&A" name (help page no longer uses it), Slack scheduled send, Microsoft Teams
#   recap, Zoom AI Companion (already featured in meetings.py; not needed here).

CHANNEL = "AI for Every Job"
PRESENTER = "remote_worker"
VOICE = "am_adam"
EPISODE = "AI for Working Remotely in 2026"

SCENES = [
    dict(kind="title", title="AI for Working Remotely", year="2026",
         sub="One day. Three time zones. Fewer lost messages.",
         beats=[
             dict(say="Hi, I'm Jun. I work from a small home office in Lisbon for Quillmoor, a fully remote company that makes booking software for sports clubs. Quillmoor, my team and I are all made up."),
             dict(say="My team is spread across Toronto, Lisbon and Manila. So today, follow one December working day with me, clock by clock, and see where AI really helps a remote worker."),
             dict(say="And where it doesn't. One note first: no legal, tax or health advice here. And with company data, I only ever use the tools my employer has approved."),
         ]),
    dict(kind="cards", num="01", title="08:30 · Overnight catch-up",
         beats=[
             dict(say="It's half past eight in Lisbon. In Manila it's already half past four in the afternoon, and Toronto is fast asleep. Overnight, my channels quietly filled up."),
             dict(card=("Slack recaps", "A summary of your unread channels, on some plans"),
                  say="On some paid plans, Slack has recaps: a customised summary of the channels I haven't read yet. It gives me the gist before my first coffee is finished."),
             dict(card=("Summarise one thread", "The Summarize button atop a thread, on paid plans"),
                  say="For one long thread, I open it and press summarise at the top. Then I ask myself: does anything here need me, a decision, a question, or my name?"),
             dict(card=("Then read the real thing", "Summaries can flatten doubts and disagreements"),
                  say="Anything that needs me, I read in full. Summaries tend to flatten things. A colleague's polite doubt, or two people quietly disagreeing, can vanish into one tidy bullet point."),
         ]),
    dict(kind="cards", num="02", title="09:15 · Status update",
         beats=[
             dict(say="Next, my written status update. My team is almost never online at the same moment, so a clear written update replaces a daily stand-up meeting."),
             dict(card=("Bullets in, update out", "Done, next, blocked, and one decision I need"),
                  say="I paste my rough notes into our approved assistant and say: turn these into a status update with four headings: done, next, blocked, and one decision I need from someone."),
             dict(card=("Name, question, deadline", "Ask one person directly, with a time in their zone"),
                  say="Then I make the ask sharp. Not, any thoughts? But: Dana, can you approve the new sign-up page by Wednesday noon, Toronto time? One person, one question, one deadline."),
             dict(card=("Loom for a quick demo", "Auto titles; summaries and chapters on some plans"),
                  say="When a screen demo explains it faster, I record a short Loom. Loom can add a title automatically, and on some plans a written summary and chapters, from the transcript."),
         ]),
    dict(kind="cards", num="03", title="10:00 · Protect focus time",
         beats=[
             dict(say="Ten o'clock is my deep work block. At home, the risk isn't a noisy office. It's a steady stream of small pings, all day long, from three time zones."),
             dict(card=("Focus time in Calendar", "Declines meetings in that block, on work accounts"),
                  say="In Google Calendar, on eligible work accounts, I can book focus time. By default it declines new and existing meetings in that block, so the time stays mine."),
             dict(card=("Plan the block", "Ask: what's the smallest piece I can finish?"),
                  say="Before I start, I ask the assistant: here's my task, and I have two hours. What is the smallest piece I can actually finish? That stops me drifting between tabs."),
             dict(card=("Don't fake being online", "No bot replying as you, no tricks to look active"),
                  say="And what AI must not do: pretend I'm there. No bot answering colleagues as me while I'm away, and no tricks to look active. Being honestly offline beats looking busy."),
         ]),
    dict(kind="cards", num="04", title="11:30 · Write across zones",
         beats=[
             dict(say="Writing is most of remote work. My readers live in three cities, and for many of them English is a second or third language. So clarity really matters."),
             dict(card=("Three time zones", "Google Calendar on the web now shows up to three"),
                  say="Google Calendar on the web can now show three time zones side by side. So if I suggest one o'clock Lisbon, I see it's eight in Toronto, and nine at night in Manila."),
             dict(card=("Plain English rewrite", "Short sentences, no idioms, numbers unchanged"),
                  say="Then I ask: rewrite this for colleagues whose first language isn't English. Short sentences, no idioms, no jokes that don't travel, and keep every date and number exactly the same."),
             dict(card=("Translate in Slack", "AI message translation, on some Slack plans"),
                  say="On some Slack plans, colleagues can use AI to translate messages written in another language. Helpful, but I keep instructions plain anyway, because translation can shift the meaning."),
         ]),
    dict(kind="cards", num="05", title="12:30 · The call I missed",
         beats=[
             dict(say="At ten, while I was in focus time, Rico's support team in Manila had their weekly call. It was six in the evening there. I couldn't join, so I catch up now."),
             dict(card=("Take notes for me", "Google Meet notes in a Doc; everyone is told"),
                  say="They use take notes for me in Google Meet. Gemini writes the notes into a Google Doc, and Meet tells everyone in the call that notes are being taken. Consent comes first."),
             dict(card=("Questions, not guesses", "Comment on the notes, then ask the people"),
                  say="Google itself warns that the summary can be incomplete or inaccurate. So I add my questions as comments in the notes, and ask the person who raised each point."),
             dict(card=("Catch up, don't keep watch", "Never use AI to monitor your colleagues"),
                  say="And notes are for catching up, not for keeping watch. Nobody should use AI to track who spoke, who stayed quiet, or who was online. That breaks trust fast."),
         ]),
    dict(kind="cards", num="06", title="14:00 · A new teammate",
         beats=[
             dict(say="At two, it's nine in the morning in Toronto, and Ana starts her first week with us. Nobody can show her round an office, so our written wiki has to."),
             dict(card=("Ask the wiki", "Notion AI searches the workspace and cites sources"),
                  say="Our wiki lives in Notion. On some Notion plans, its AI can search the workspace to answer a question, and cite the pages it used, so Ana can click through and check."),
             dict(card=("A starter FAQ", "Drafted from our own pages, checked by a person"),
                  tts="I also ask our approved assistant to draft a starter F A Q from our own onboarding pages: who to ask, where things live, how we write updates. Then I check every answer.",
                  say="I also ask our approved assistant to draft a starter FAQ from our own onboarding pages: who to ask, where things live, how we write updates. Then I check every answer."),
             dict(card=("A human buddy", "A short call every day in her first week"),
                  say="But AI is not her welcome. I'm her buddy, with a short video call each day in her first week. Outdated pages and unwritten habits need a person to explain them."),
         ]),
    dict(kind="cards", num="07", title="17:00 · Decide, hand over",
         beats=[
             dict(say="Five o'clock. In Toronto it's noon, and in Manila it's one in the morning. Before I log off, I make sure today's decisions and work don't vanish into chat."),
             dict(card=("A decision log entry", "What, why, who decided, the date, a link to the chat"),
                  say="After a long thread, I ask: draft a decision log entry with what we decided, why, the options we dropped, who decided, the date, and a link to the thread."),
             dict(card=("The owner confirms", "AI drafts the record; people make the call"),
                  say="Then the person who made the call confirms it, because a summary can turn an open question into a decision nobody made. AI writes the record. People make decisions."),
             dict(card=("Handover for Manila", "What's done, what's waiting, who to ask"),
                  say="Last, a handover for Rico's team, who start while I sleep: what's done, what's waiting, who to ask. Then notifications off. Logging off on time is part of the job."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Finally, three rules for anyone who works remotely with AI, whatever tools your company uses, and whichever time zone you happen to be working in."),
             dict(card=("1   Approved tools only", "Company and customer data stay in allowed tools"),
                  say="Rule one: approved tools only. Company, customer and colleague information goes only into the tools your employer allows. If you're unsure, ask before you paste anything."),
             dict(card=("2   You read, you reply", "No AI acting as you, and no faking presence"),
                  say="Rule two: you read, you reply. AI can summarise and draft, but it never answers colleagues in your name unseen, and never makes you look online when you're not."),
             dict(card=("3   People confirm", "Check summaries; owners confirm decisions"),
                  say="Rule three: people confirm. Summaries miss doubts and disagreements, so check the source, and let the person who owns a decision confirm it before it goes in the log."),
         ]),
    dict(kind="title", title="Start with one habit", year="",
         sub="Try one idea from my day this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one habit, maybe the four-heading status update or a simple decision log, try it this week, and build from there."),
             dict(say="This channel is AI for Every Job. In every episode we take one job and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
