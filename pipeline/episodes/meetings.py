"""Episode: AI for Better Meetings at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the episode is built like an agenda. Each card scene is one agenda item in the life of a single
#   meeting: do we need it, agenda and pre-read, consent, notes, recap, action items, fixing the weekly.
#   Three rules sit "at the bottom of the agenda".
#   All names are made up: presenter Karim, project lead at Kestrel Cycles, a made-up bicycle maker, running
#   the weekly Tuesday launch meeting for a new cargo bike; colleagues Ines (design), Tomasz (supply),
#   Priya (marketing).
# Presenter look: Karim, North African man in his late fifties, warm brown skin, bald with a neat grey beard;
#   navy overshirt over a white tee, lanyard; small meeting room with a glass wall, a whiteboard with a
#   hand-written numbered agenda, a conference speaker on the table, a cargo bike poster.
# Scope (queue note): agendas, notes, recaps and action items. Consent before recording or transcribing;
#   follow employer policy; check summaries before sharing. No legal advice: recording and consent rules
#   vary by place and employer, ask the legal or privacy team. Never record or transcribe secretly. No
#   confidential material in unapproved tools. AI notes miss things and misattribute speakers, so a human
#   checks before sharing; decisions and action owners are confirmed by people. No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Microsoft Teams live transcription: "All participants see a notification that the meeting is being
#   transcribed"; organizers and participants from the same organization can start it; participants can
#   hide their identities in captions and transcripts.
#   https://support.microsoft.com/en-us/teams/meetings/start-stop-and-download-live-transcripts-in-microsoft-teams-meetings
# - Teams intelligent recap: AI summaries with notes and follow-up tasks; requires the Teams Premium add-on
#   or a Microsoft Copilot licence; an AI summary needs at least a transcript; content "may be inaccurate,
#   incomplete, or inappropriate".
#   https://support.microsoft.com/en-us/teams/meetings/recap-in-microsoft-teams
#   (Copilot recap: "Be sure to verify your results because AI-generated content could be incorrect."
#    https://support.microsoft.com/en-us/teams/meetings-events/recap-a-teams-meeting)
# - Google Meet "Take notes for me": "Google Meet informs all meeting participants that notes are being
#   taken"; administrators may require explicit consent; notes saved in the organizer's Google Drive;
#   summary includes action items and a Next steps section; summary "can be incomplete, inaccurate, or not
#   generated"; requires an eligible Google Workspace edition or Google AI plan.
#   https://support.google.com/meet/answer/14754931?hl=en&co=GENIE.Platform%3DDesktop
# - Zoom AI Companion meeting summary: host (or co-host via in-meeting controls) starts it, participants can
#   request it; only the host can edit it; it is emailed to participants only if the host chose to share it;
#   licensed users on paid Zoom Workplace plans; admins enable it at account or group level, and users can
#   enable it for their own account unless an admin has locked it (fact-check edit: "if your admin has
#   switched it on" -> "if it's switched on for your account").
#   https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0058013
#   https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0057960
# - Otter Notetaker: joins Zoom, Google Meet and Microsoft Teams meetings, joins "as a participant" (always as
#   a guest), transcribes in real time, "Automated Live Summary".
#   https://help.otter.ai/hc/en-us/articles/4425393298327-Otter-Notetaker-Overview
#   Recording laws vary by location; Notetaker appears as a named participant; the host can remove Notetaker
#   at any time; legal team should confirm what applies.
#   https://help.otter.ai/hc/en-us/articles/39339238308503-Recording-Permissions-with-Otter
# Fact-check 2026-12-04 (independent): all URLs above re-opened and wording confirmed; Teams recap page
#   also says the event "must be at least transcribed"; Otter page says Notetaker "joins as a named participant"
#   and "will always join as a guest participant"; Otter advises consulting legal counsel.
# - ChatGPT and Claude: named only as general assistants, no feature claims.
# Blocked during research (permission not answered, not used): direct fetch of
#   https://support.google.com/meet/answer/14754931 (fetched the ?hl=en&co=GENIE.Platform%3DDesktop variant instead).

CHANNEL = "AI for Every Job"
PRESENTER = "meetings"
VOICE = "am_michael"
EPISODE = "AI for Better Meetings at Work in 2026"

SCENES = [
    dict(kind="title", title="Better Meetings", year="2026",
         sub="One meeting. Seven agenda items. Where AI helps.",
         beats=[
             dict(tts="Most of us spend a big part of every week in meetings, and many could be shorter, sharper, or simply an email. In 2026, A I can help at every stage.",
                  say="Most of us spend a big part of every week in meetings, and many could be shorter, sharper, or simply an email. In 2026, AI can help at every stage."),
             dict(say="I'm Karim, project lead at Kestrel Cycles, a made up bicycle maker. Every Tuesday I run the launch meeting for our new cargo bike. All names here are made up."),
             dict(say="So this episode is built like an agenda. Seven items, from asking whether we need the meeting at all, to notes, recaps, and action items. Then three rules. Item one."),
         ]),
    dict(kind="cards", num="01", title="Item 1: Do we need it?",
         beats=[
             dict(say="Item one is the question nobody asks. Our Tuesday launch meeting started as thirty minutes with four people. Now it's an hour with eleven, and half never speak."),
             dict(card=("Meeting or message?", "Describe the goal, ask if a written update would do"),
                  tts="I describe this week's goal to a general assistant like Chat G P T or Claude and ask: could a written update do this job, or do we truly need to talk live?",
                  say="I describe this week's goal to a general assistant like ChatGPT or Claude and ask: could a written update do this job, or do we truly need to talk live?"),
             dict(card=("Name the decision", "If nothing needs deciding, it may not need a meeting"),
                  say="Next: here is my topic list, which items need a decision and which are only updates? If nothing needs deciding together, the meeting can become a short written note."),
             dict(card=("Right people only", "Ask who must decide, who must know, who can skip"),
                  say="Then I paste the attendee roles, no personal details, and ask: who must be there to decide, who just needs to know, and who could simply read the recap instead?"),
         ]),
    dict(kind="cards", num="02", title="Item 2: Agenda, pre-read",
         beats=[
             dict(say="Item two is the agenda and the pre-read. An agenda that just says launch update invites an hour of wandering. A clear one tells people what to prepare."),
             dict(card=("Topics into questions", "Turn 'frame update' into 'do we approve the frame?'"),
                  say="I ask: rewrite these agenda topics as questions we must answer. Frame supplier update becomes: do we approve the second frame supplier, yes or no? People arrive ready to decide."),
             dict(card=("A timed agenda", "Minutes per item, decisions first, updates last"),
                  say="Then: build a forty minute agenda from these questions, decisions first, with a time and a lead for each item. I adjust the timings myself, because I know the room."),
             dict(card=("One-page pre-read", "Shrink the long report to what people must know"),
                  say="For the pre-read, I give our approved assistant the test report and ask: turn this into one page with three options and the open questions, in plain English."),
             dict(tip="Launch plans are confidential: they go only into tools your employer has approved.",
                  say="Launch dates, costs, and supplier names are confidential. They only go into tools your employer has approved, and if you're not sure, ask before you paste."),
         ]),
    dict(kind="cards", num="03", title="Item 3: Consent first",
         beats=[
             dict(say="Item three comes before anyone presses record. Recording and consent rules vary by place and by employer, so follow your company policy, and ask your legal or privacy team when unsure."),
             dict(card=("Say it in the invite", "Tell people up front if AI notes or a transcript are planned"),
                  tts="I write it in the invite: we plan to use A I notes and a transcript, tell me if you have concerns. I say it again at the start. Never record or transcribe secretly.",
                  say="I write it in the invite: we plan to use AI notes and a transcript, tell me if you have concerns. I say it again at the start. Never record or transcribe secretly."),
             dict(card=("Microsoft Teams", "Everyone sees a notice when transcription starts"),
                  say="In Microsoft Teams, all participants see a notification that the meeting is being transcribed. And people can choose to hide their identity in the captions and transcript."),
             dict(card=("Google Meet  ·  Otter", "Meet tells everyone; Otter's notetaker joins as a guest"),
                  say="Google Meet tells all participants when notes are being taken, and admins can require consent. Otter's notetaker joins as a visible guest, and the host can remove it."),
         ]),
    dict(kind="cards", num="04", title="Item 4: Notes, live",
         beats=[
             dict(say="Item four is the meeting itself. When I take notes, I stop listening. Once everyone has agreed, an assistant takes the notes and I watch faces instead of my keyboard."),
             dict(card=("Take notes for me", "Google Meet notes, saved to the organiser's Drive"),
                  say="If your organisation has an eligible Google Workspace plan, take notes for me in Google Meet saves notes to the organiser's Drive, with a summary and next steps."),
             dict(card=("Otter Notetaker", "Live transcript and summary in Zoom, Meet or Teams"),
                  say="Otter's notetaker can join Zoom, Google Meet, and Teams meetings and transcribe in real time, with a live summary. Use it only if your employer approves."),
             dict(card=("A human for decisions", "One person writes each decision down as it's agreed"),
                  say="I still ask Ines from design to write down each decision in her own words as we agree it. AI notes miss things, and they can mix up who said what."),
         ]),
    dict(kind="cards", num="05", title="Item 5: The recap",
         beats=[
             dict(tts="Item five is the recap, the message that decides whether the meeting mattered. A I gets a draft ready in minutes, but the draft is where the checking starts.",
                  say="Item five is the recap, the message that decides whether the meeting mattered. AI gets a draft ready in minutes, but the draft is where the checking starts."),
             dict(card=("Teams intelligent recap", "AI notes and follow-up tasks from the transcript"),
                  tts="With Teams Premium or a Copilot licence, intelligent recap in Teams gives A I notes and follow up tasks. It needs a transcript, and Microsoft warns the content may be inaccurate.",
                  say="With Teams Premium or a Copilot licence, intelligent recap in Teams gives AI notes and follow-up tasks. It needs a transcript, and Microsoft warns the content may be inaccurate."),
             dict(card=("Zoom AI Companion", "The host starts the summary and can edit it first"),
                  tts="In Zoom, if it's switched on for your account, the host can start a meeting summary with A I Companion, edit it, and then choose whether to share it with participants.",
                  say="In Zoom, if it's switched on for your account, the host can start a meeting summary with AI Companion, edit it, and then choose whether to share it with participants."),
             dict(card=("Check, then send", "Look for missing points and the wrong names"),
                  say="Before I send any recap, I read it against Ines's decision list and ask myself: did it miss anything, credit the wrong person, or turn a maybe into a yes?"),
         ]),
    dict(kind="cards", num="06", title="Item 6: Action items",
         beats=[
             dict(say="Item six is where meetings quietly leak: action items. Everyone leaves thinking someone else said they'd do it. A clear list with real names plugs that leak."),
             dict(card=("Who, what, by when", "Turn the checked notes into a table of tasks"),
                  say="I paste the checked notes and ask: list every action as a table with task, owner, and due date. Mark any task without a clear owner as unassigned, don't guess."),
             dict(card=("Owners say yes", "Each person confirms their task before it's final"),
                  tts="Then I send each owner their line. Tomasz in supply confirms the brake order date himself. A I can suggest an owner, but only people agree to take on work.",
                  say="Then I send each owner their line. Tomasz in supply confirms the brake order date himself. AI can suggest an owner, but only people agree to take on work."),
             dict(card=("Next week's opener", "Start the next agenda with last week's actions"),
                  say="Finally: turn this list into the first item of next Tuesday's agenda, with a quick done, late, or blocked check for each task. That closes the loop."),
         ]),
    dict(kind="cards", num="07", title="Item 7: Fix the weekly",
         beats=[
             dict(say="The last item is the meeting itself. Every few weeks I ask whether our Tuesday launch meeting still earns its hour. Questioning a habit is healthy."),
             dict(card=("Ask the team", "A short anonymous survey on what to change"),
                  say="I ask the assistant to draft a three question survey: what should we stop, start, and keep on Tuesdays? The team answers anonymously, through our usual survey tool."),
             dict(card=("Read the answers", "Group the comments into themes, then decide together"),
                  say="Then I paste the answers, with names removed, and ask: group these into themes and suggest one change to try for a month. The team and I choose together."),
             dict(card=("Shorter by design", "Updates in writing, the meeting for decisions"),
                  say="Our fix was simple. Updates now go in writing on Monday, and Tuesday is twenty five minutes of decisions only. Priya from marketing joins just for her items."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules sit at the bottom of every agenda I write. They matter whichever tool your company uses, and they protect your colleagues as much as you."),
             dict(card=("1   Consent, every time", "Tell people first; never record or transcribe secretly"),
                  say="Rule one: consent first, every time. Tell people before you record or transcribe, never do it secretly, and follow your employer's policy. Rules vary, so ask your legal or privacy team."),
             dict(card=("2   Approved tools only", "Confidential material stays in tools your employer allows"),
                  say="Rule two: approved tools only. Confidential plans, customer details, and personal information stay out of any tool your employer hasn't approved, including free apps on your phone."),
             dict(card=("3   People confirm", "A person checks notes; people confirm decisions and owners"),
                  tts="Rule three: people confirm. A I notes miss things and get names wrong. A person checks every summary before it's shared, and the people involved confirm decisions and action owners.",
                  say="Rule three: people confirm. AI notes miss things and get names wrong. A person checks every summary before it's shared, and the people involved confirm decisions and action owners."),
         ]),
    dict(kind="title", title="Next item: yours", year="",
         sub="Pick one agenda item and try it this week.",
         beats=[
             dict(say="You don't need all seven items next week. Pick one, maybe the agenda or the recap, try it on a meeting you already run, and see how it feels."),
             dict(tts="This channel is A I for Every Job. Each episode shows how A I can help with real work. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode shows how AI can help with real work. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
