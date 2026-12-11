"""Episode: AI for Managing Your Time at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "seven time leaks in one working week, and how to plug each one". Made-up operations coordinator
#   Paolo (man, early thirties, Filipino-British, presenter, told first person) at a made-up small arts
#   centre, Halverby Arts Centre (a theatre and cinema with a cafe): show schedules, box office bookings,
#   volunteer usher rotas, supplier emails. Made-up venue manager Morven (his manager, runs the Monday
#   programme meeting) and made-up box office lead Ifan. Each card scene title starts with the leak:
#   01 the inbox (Prioritize my inbox in Outlook, custom instructions, two inbox slots), 02 the meeting
#   (sort the agenda into decisions vs news, a written update, the organiser decides), 03 the to-do pile
#   (Todoist Ramble voice capture with a preview, ask for a suggested order, he sets priorities),
#   04 the blank page (bullets first, reuse last season's version, check every fact), 05 the hunt (Copilot
#   Chat with a Microsoft Copilot licence over mail, chats, meetings and files; open the original; without
#   a licence only uploaded files, so a tidy shared folder), 06 interruptions (Viva Insights focus plan,
#   batch small questions, a clear status; building safety goes to the duty manager, never an assistant),
#   07 tomorrow's plan (what did I promise today, top three chosen by him, ChatGPT scheduled task reminder).
#   Seven card scenes. AI sorts, drafts and summarises; Paolo checks, decides, and owns deadlines and
#   promises to people.
#   Setting note: the caller suggested an island ferry harbour office, but presentations.py already uses a
#   made-up regional ferry operator (Lanternwick Ferries, winter timetable), so the setting moved to an
#   arts centre with the same kinds of work (schedules, bookings, rotas, supplier emails). No earlier
#   episode is set in a theatre or arts centre (grep "theatre", "arts centre", 2026-12-11).
#   Different from remote_work.py (one remote day by the clock; Slack recaps, Google Calendar focus time,
#   Loom), meetings.py (agenda items for one meeting; consent, AI note takers, recaps), work_emails.py
#   (seven emails; Draft with Copilot, Summary by Copilot, Help me write), admin_assistants.py (handover
#   binder; Summary by Copilot, Schedule with Copilot), managers.py ("Sort your week" card), project_managers,
#   spreadsheets, learning_software and writing_reports. New here: "leaks" as a chapter device, Prioritize
#   my inbox, Todoist Ramble, Viva Insights focus plan, Copilot Chat with and without a Copilot licence,
#   ChatGPT scheduled tasks. Google Calendar focus time deliberately not reused.
#   Name check (2026-12-11): web searches for "Halverby" and for "Halverby Arts Centre" OR "Halverby
#   theatre" OR "Halverby Arts" found no organisation, company, brand or place of that name (only
#   unrelated Haverhill Arts Centre, Hallingby, Halverson surnames). "Brindlemere" was considered and
#   dropped (Brindle- names already used in surveyors.py and school_leaders.py); "Kestlow" dropped as too
#   close to Kestrel Cycles in meetings.py. Paolo, Morven, Ifan, Halverby: not used in pipeline/episodes,
#   log.md or queue.json (grep, 2026-12-11).
#   Presenter look suggestion: man in his early thirties, Filipino-British, short dark hair, open-collar
#   shirt with a lanyard; room: a small arts centre back office with a whiteboard listing the seven leaks,
#   a show poster, a printed rota on a clipboard.
#   Scope (queue note): practical workflow only, no health or wellbeing advice (no stress, burnout, sleep,
#   breaks-for-health or wellbeing claims). Ticket buyers', volunteers' and supplier details only in
#   employer-approved tools. Building safety decisions go to the duty manager, never AI (one line, 06).
#   No prices, statistics or percentages. Vendor features phrased "if your organisation has it".
#
# Claims and where they were verified (vendor sites, pages opened 2026-12-11):
# - Copilot in Outlook, Prioritize my inbox: assigns high, normal or low priority to incoming mail; "a
#   short explanation of why Copilot assigned the priority" in the reading pane; Windows: "select the arrow
#   next to the Copilot button", then Prioritize; custom criteria by person, company or topic in Settings >
#   Copilot > Prioritize; "It does best with phrases" such as "it's from..." or "mentions..."; only mail
#   received after it is turned on; rolling out gradually; applies to Outlook for Microsoft 365 (no licence
#   stated, so the script says "if your organisation has Copilot in Outlook"):
#   https://support.microsoft.com/en-US/Outlook/copilot-outlook/prioritize-my-inbox
# - Todoist Ramble: "a voice-to-tasks feature in Todoist that lets you add tasks by speaking"; captures
#   date and time, project, label, priority; "Ramble captures tasks in a preview mode as you talk", then
#   Add tasks; web, desktop, iOS, Android; Beginner plan has a limited number of sessions per month, Pro and
#   Business unlimited (script: "Free plans get limited sessions"):
#   https://www.todoist.com/help/articles/dictate-to-add-tasks-with-ramble-P1Raq7vVF
#   Beginner is the free plan ("Todoist offers three plans: Beginner (free), Pro, and Business"):
#   https://www.todoist.com/help/articles/todoist-plans-pricing-and-billing-faq-Vq2z0HWL6
# - Viva Insights focus plan: "scheduling up to four hours every day to focus"; "Viva Insights books time
#   on your calendar every day to focus"; morning or afternoon; you choose whether Teams silences
#   notifications during focus time (script names no hours figure):
#   https://support.microsoft.com/en-us/viva/insights/focus-plan-for-viva-insights
# - Copilot Chat with and without a Microsoft Copilot licence: with the licence, work data access is
#   "Full (meetings, emails, chats, files, and more)"; without, "Limited (uploaded files)"; "The features
#   you can use depend on whether your admin has assigned you a Microsoft Copilot add-on license":
#   https://support.microsoft.com/en-au/topic/what-s-the-difference-between-using-copilot-chat-with-or-without-a-microsoft-365-copilot-license-5810b659-fbe0-48ee-9fe6-d731fe86cdeb
# - ChatGPT scheduled tasks: one-time or recurring tasks, including reminders; notifications by push or
#   email; available on Free, Go, Plus, Pro, Business, Enterprise and Edu with limits on active tasks
#   (script: "can send you a reminder at a set time each day", "if your employer approves ChatGPT"):
#   https://help.openai.com/en/articles/10291617-tasks-in-chatgpt
# Not used: Google Calendar focus time (already in remote_work.py); Search in the Microsoft Copilot app
#   (support page did not state what it searches or licence terms); Gemini in Drive (page opened was about
#   Drive projects only); Summary by Copilot, Draft with Copilot, Schedule with Copilot (earlier episodes);
#   any statistics on time lost to email, meetings or interruptions.
# Independent fact-check 2026-12-11: re-fetched all five vendor pages above plus the Todoist plans FAQ and
#   verified Prioritize my inbox (high/normal/low, reason in reading pane, Windows arrow beside Copilot,
#   phrase-style instructions), Ramble (voice to tasks with dates, preview, Beginner = free with limited
#   sessions), Viva focus plan (daily focus time, morning/afternoon, optional Teams silencing), Copilot Chat
#   with/without licence (full mail/chats/meetings/files vs uploaded files only) and ChatGPT tasks. Changed:
#   "short phrases work better" -> "phrases work better" (page says phrases, not short); ChatGPT beat
#   "a reminder at a set time each day" -> "a daily reminder. Exact times need a paid plan." (help page:
#   Free uses flexible morning/afternoon/night windows; exact delivery times need an eligible paid plan).
#   No prices, statistics, health/wellbeing, legal or financial advice found; Halverby flagged as made-up.

CHANNEL = "AI for Every Job"
PRESENTER = "time_manager"
VOICE = "am_adam"
EPISODE = "AI for Managing Your Time at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for Managing Your Time", year="2026",
         sub="Seven time leaks in one working week.",
         beats=[
             dict(tts="Time at work rarely vanishes in one big chunk. It leaks away, ten minutes here, five minutes there. In 2026, A I can help you spot those leaks and plug some.",
                  say="Time at work rarely vanishes in one big chunk. It leaks away, ten minutes here, five minutes there. In 2026, AI can help you spot those leaks and plug some."),
             dict(say="I'm Paolo, operations coordinator at Halverby Arts Centre, a made-up theatre and cinema. I tracked one working week and found seven leaks. Each chapter takes one and plugs it."),
             dict(tts="My deal with A I is simple. It sorts, drafts and summarises. I check its work, choose what comes first, and keep every promise and deadline I give to people.",
                  say="My deal with AI is simple. It sorts, drafts and summarises. I check its work, choose what comes first, and keep every promise and deadline I give to people."),
         ]),
    dict(kind="cards", num="01", title="Leak 1: the inbox",
         beats=[
             dict(say="Leak one: the inbox. I opened email every few minutes, read messages twice, and answered the easy ones first. By lunch, the important ones were still waiting."),
             dict(card=("Prioritize my inbox", "Copilot in Outlook flags high priority mail, with a reason"),
                  say="If your organisation has Copilot in Outlook, Prioritize my inbox marks new mail as high priority and says why. In Outlook for Windows, it's under the arrow beside the Copilot button."),
             dict(card=("Tell it what matters", "Instructions like: it's from Morven, or mentions a show"),
                  say="Then you tell it what counts. My instructions: it's from Morven, our venue manager, or it mentions this week's shows. Microsoft says phrases work better than single words."),
             dict(card=("Two inbox slots a day", "Read and reply in set blocks, then close the tab"),
                  say="The tool doesn't fix the habit, though. I now check mail at nine and two, flagged messages first, and still glance at the rest, because a label can be wrong."),
         ]),
    dict(kind="cards", num="02", title="Leak 2: the meeting",
         beats=[
             dict(say="Leak two: meetings that could have been a message. Our Monday programme meeting ran for an hour, mostly people reading out updates that nobody needed to discuss."),
             dict(card=("Sort the agenda", "Which items need a decision, and which are just news?"),
                  say="I pasted the agenda into Copilot Chat and asked: which items need a group decision, and which are news for a written update? Then I checked its split myself."),
             dict(card=("Send the update instead", "Bullets in, a short written update out"),
                  say="For the news, I ask: turn these bullets into a short team update, keeping every date and owner exactly as written. It goes out Friday, so Monday is only for decisions."),
             dict(card=("Ask before you skip", "The organiser decides what the meeting is for"),
                  say="But I don't quietly skip meetings. I suggested it to Morven, who runs that meeting, and she agreed to a month's trial. The organiser decides, not the assistant."),
         ]),
    dict(kind="cards", num="03", title="Leak 3: the to-do pile",
         beats=[
             dict(say="Leak three: the to-do pile. Sticky notes, a notebook, flagged emails: three lists in three places. Every morning began with working out what I actually had to do."),
             dict(card=("Ramble in Todoist", "Say your tasks out loud; review the list before adding"),
                  tts="Now I use Ramble in To-do-ist. I talk through everything on my mind, and it turns my words into tasks with dates. I review the preview before adding. Free plans get limited sessions.",
                  say="Now I use Ramble in Todoist. I talk through everything on my mind, and it turns my words into tasks with dates. I review the preview before adding. Free plans get limited sessions."),
             dict(card=("Ask for an order", "Sort by deadline, by who's waiting, and by size"),
                  say="Then I ask the assistant: sort these by deadline and by who's waiting on me, and mark anything under ten minutes. It's a suggested order, nothing more."),
             dict(card=("You set the priorities", "AI doesn't know which promise matters most"),
                  tts="I decide the real order. The assistant doesn't know that Eevan, our box office lead, needs the usher rota before he can open bookings. That context lives with me.",
                  say="I decide the real order. The assistant doesn't know that Ifan, our box office lead, needs the usher rota before he can open bookings. That context lives with me."),
         ]),
    dict(kind="cards", num="04", title="Leak 4: the blank page",
         beats=[
             dict(say="Leak four: the blank page. Writing the volunteer briefing or a reply to a supplier, I'd stare at an empty screen for twenty minutes before typing a single useful line."),
             dict(card=("Bullets first", "Rough notes in your own words, then ask for a draft"),
                  say="Now I never start from nothing. I type rough bullets and ask: turn these into a first draft of the volunteer usher briefing, plain English, one page. Editing beats starting."),
             dict(card=("Reuse what worked", "Give it last season's version as the pattern"),
                  say="Even better, I paste last season's briefing and say: use this layout and tone, with these new dates and show times. Our own best writing becomes the template."),
             dict(card=("Check every fact", "Dates, times, names and numbers come from you"),
                  say="Then I check every date, time and name against the schedule. A draft can slip in a wrong weekday or a detail I never gave it. My name goes on it."),
         ]),
    dict(kind="cards", num="05", title="Leak 5: the hunt",
         beats=[
             dict(say="Leak five: hunting for information. Where's the lighting hire quote? Which email had the cafe's new delivery day? I lost real time digging through folders and old chats."),
             dict(card=("Copilot Chat, licensed", "With a Copilot licence it works across mail, chats and files"),
                  say="If your organisation assigns the Microsoft Copilot licence, Copilot Chat can work across your emails, chats, meetings and files. I ask: find the email where our cafe supplier changed the delivery day."),
             dict(card=("Open the original", "A summary of a quote is not the quote"),
                  say="I ask it to point me to the original message or file, then open it. A summary of a quote isn't the quote, and only the real one goes to Morven."),
             dict(card=("Without a licence", "Basic Copilot Chat works with files you upload"),
                  say="Without that licence, Copilot Chat works with files you upload, not your mailbox. So the other fix is old-fashioned: one shared folder per show, with an index page."),
         ]),
    dict(kind="cards", num="06", title="Leak 6: interruptions",
         beats=[
             dict(say="Leak six: interruptions. Quick question, Paolo? Chat pings, phone calls, someone at the office door. Every switch between tasks cost me time just getting back to where I was."),
             dict(card=("Focus plan in Viva", "Books focus time in your calendar every day, if you have it"),
                  say="If your organisation has Viva Insights, its focus plan books focus time in your calendar every day, in the morning or afternoon, and can silence Teams notifications while that time runs."),
             dict(card=("Batch the small asks", "One list of quick questions, answered at set times"),
                  say="For small questions, I keep one running note. At eleven and four, I ask: group these by person and draft short replies. I check them, then send together."),
             dict(card=("Say when you're free", "A clear status beats silence"),
                  say="And I tell people: my status says focus time until eleven. Real emergencies still reach me. Anything about building safety goes straight to the duty manager, never to an assistant."),
         ]),
    dict(kind="cards", num="07", title="Leak 7: tomorrow's plan",
         beats=[
             dict(say="Leak seven: the end of the day. I used to leave with no plan, so the next morning began with twenty minutes of working out where I'd got to."),
             dict(card=("What did I promise?", "Ask for today's commitments from mail and chats"),
                  say="With the Copilot licence, I ask: list anything I promised someone today in email or Teams chat, with who and by when. Then I check it against my notes, because it misses things."),
             dict(card=("Tomorrow's top three", "You pick three, then block time for them first"),
                  say="Next, the assistant suggests three tasks for tomorrow from my list. I choose the final three myself and block time for them in my calendar, before anyone else books my morning."),
             dict(card=("A scheduled nudge", "ChatGPT scheduled tasks can remind you each day"),
                  tts="If your employer approves Chat G P T, its scheduled tasks can send you a daily reminder. Exact times need a paid plan. Mine arrives at half past four and says: write tomorrow's top three.",
                  say="If your employer approves ChatGPT, its scheduled tasks can send you a daily reminder. Exact times need a paid plan. Mine arrives at half past four and says: write tomorrow's top three."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for managing your time at work with A I, whatever job you do, and whichever A I assistant your organisation actually lets you use.",
                  say="Finally, three rules for managing your time at work with AI, whatever job you do, and whichever AI assistant your organisation actually lets you use."),
             dict(card=("1   AI sorts, you decide", "Priorities, deadlines and promises stay yours"),
                  tts="Rule one: A I sorts, you decide. It can rank emails and order lists, but it doesn't know your people. You choose what comes first, and own every deadline you give.",
                  say="Rule one: AI sorts, you decide. It can rank emails and order lists, but it doesn't know your people. You choose what comes first, and own every deadline you give."),
             dict(card=("2   Approved tools only", "Bookings and contact details stay in allowed tools"),
                  say="Rule two: approved tools only. Customer bookings, volunteers' contact details and supplier contracts stay in tools your employer allows. When in doubt, describe the task without the personal details."),
             dict(card=("3   Check before you trust", "Labels, summaries and drafts can be wrong"),
                  say="Rule three: check before you trust. A priority label, a found email or a list of promises can be wrong. Open the original, and read every draft before it goes out."),
         ]),
    dict(kind="title", title="Plug one leak this week", year="",
         sub="Pick the leak that costs you most, and fix just that one.",
         beats=[
             dict(say="You don't need all seven fixes at once. Pick the leak that costs you most, maybe the inbox or the to-do pile, and try one fix for a week."),
             dict(tts="This channel is A I for Every Job. In every episode we take one job and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one job and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
