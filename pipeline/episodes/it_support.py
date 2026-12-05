"""Episode: AI for IT Support and Help Desk Staff in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the classic things a help desk says, one per chapter. Marco, a service desk analyst at a made-up
#   food manufacturer, Kittiwake Foods (head office plus a factory site, an IT team of three: Marco, his
#   manager Priya and infrastructure engineer Sam), walks through one busy week as seven catchphrases:
#   "Can you send a screenshot?" (messy report into a clear ticket), "What changed?" (a troubleshooting
#   plan, logs with personal data removed, comparing devices), "Have you tried restarting?" (self-help
#   knowledge articles in plain language), "I'll write a script" (PowerShell with review, a test machine
#   and least privilege), "We're aware of the issue" (outage status updates), "I've closed your ticket"
#   (resolution notes, handover/escalation notes, repeat issues), "Let me look that up" (learning and
#   certification study). Theme: AI drafts, sorts and explains; analysts decide, test and answer for it.
#   Name check: a web search for "Kittiwake Foods" (2026-12-05) found no trading food company of that
#   name, only pages about the bird and unrelated food firms. All people are made up: Marco, Priya, Sam.
#   Different from earlier episodes: customer_support.py (external customers; Zendesk, Freddy, Intercom,
#   Fin) and software_developers.py (Claude Code, Codex, Cursor, Copilot code review, tests first). Here
#   the tools are Jira Service Management with Rovo, ServiceNow Now Assist, Microsoft Copilot Chat and
#   Copilot in Intune; scripting is admin PowerShell, not product code.
#   Scope (queue note): ticket triage, knowledge-base articles, user communications, scripting with review,
#   and learning. Follow security and AI policy; passwords, MFA codes, recovery keys, secrets and staff or
#   customer personal data never go into unapproved tools; test changes safely. Nothing on bypassing
#   security, hacking, penetration techniques, password cracking or evading controls. Phishing awareness
#   only at a high level ("IT will never ask for your password"). No legal advice. No prices, statistics
#   or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-05; re-opened and confirmed by the
#   independent fact-check the same day, all URLs below fetched directly):
# - Rovo Service Request Helper (Atlassian): "Create a comprehensive summary of a work item"; "Suggest the
#   priority for a work item based on similar work items"; drafts replies based on similar requests;
#   "accessible within Jira, Jira Service Management, Jira Product Discovery, and Confluence":
#   https://support.atlassian.com/rovo/docs/work-with-service-request-helper/
# - Rovo in Jira Service Management "drafts articles from resolved tickets"; a person reviews and publishes:
#   https://www.atlassian.com/software/jira/service-management/product-guide/tips-and-tricks/artificial-intelligence
#   (also https://www.atlassian.com/software/jira/service-management/features/itsm/ai : "Summarize tickets,
#   incident timelines, and knowledge into concise highlights")
# - ServiceNow Now Assist for ITSM: "Knowledge generation: Enables an agent to generate a knowledge article
#   from an incident after proposing a resolution or closing the incident" (review before publishing);
#   "Resolution notes generation: Automatically generates the resolution notes for an incident":
#   https://www.servicenow.com/docs/bundle/xanadu-it-service-management/page/product/now-assist-itsm/concept/exploring-now-assist-itsm.html
# - Microsoft Copilot Chat (formerly Microsoft 365 Copilot Chat): included with eligible Microsoft 365
#   licences; Enterprise Data Protection when signed in with Entra accounts; organisational content must be
#   pasted or uploaded with the prompt. Named as Kittiwake's approved assistant; no other feature claims:
#   https://learn.microsoft.com/en-us/copilot/faq
# - Copilot in Intune: "compare a working/healthy device with a non-working/unhealthy device" covering
#   "compliance policies, hardware, and device configurations"; Copilot must be enabled; "Admins can only
#   access the data that they have permissions to":
#   https://learn.microsoft.com/intune/copilot/troubleshoot-devices
# - PowerShell WhatIf: "writes a message that describes the effects of running the cmdlet without actually
#   performing any action"; only on cmdlets that support it (hence "where a command supports it"):
#   https://learn.microsoft.com/powershell/scripting/developer/cmdlet/common-parameter-names?view=powershell-7.4
#   (risk-mitigation parameters are added only to cmdlets that request confirmation; Get-Command
#   -ParameterName WhatIf lists them)

CHANNEL = "AI for Every Job"
PRESENTER = "it_support"
VOICE = "am_michael"
EPISODE = "AI for IT Support and Help Desk Staff in 2026"

SCENES = [
    dict(kind="title", title="AI for IT Support", year="2026",
         sub="Seven things the help desk always says.",
         beats=[
             dict(say="Hi, I'm Marco. I work on the service desk at Kittiwake Foods, a made-up food manufacturer with a head office, a factory site, and an IT team of three.",
                  tts="Hi, I'm Marco. I work on the service desk at Kittiwake Foods, a made-up food manufacturer with a head office, a factory site, and an I T team of three."),
             dict(say="Every help desk has its catchphrases. Can you send a screenshot? Have you tried restarting? So each chapter today is one thing we say, and the AI habit behind it."),
             dict(say="AI drafts, sorts and explains. People decide, fix and answer for it. And our security policy comes first, so nothing here is about getting around it."),
         ]),
    dict(kind="cards", num="01", title="Can you send a screenshot?",
         beats=[
             dict(say="Monday, eight o'clock. A message from the factory: label printer broken again, help! No line, no error, no printer name. Every help desk knows this ticket."),
             dict(card=("Mess into a ticket", "Where, what happened, since when, and what's blocked"),
                  say="Kittiwake approved Microsoft Copilot Chat, so I paste the message without names and ask: turn this into a ticket with location, symptom, start time and impact, and list what's missing."),
             dict(card=("Questions they can answer", "Three short questions a busy person can reply to"),
                  say="Then: write three short questions for a busy line supervisor. Which printer, what does its screen say, and can you photograph it? Simple questions get fast answers."),
             dict(card=("Rovo in Jira", "Summarises a request and suggests a priority from similar ones"),
                  say="Our desk runs Jira Service Management. Its Rovo Service Request Helper can summarise a work item and suggest a priority based on similar ones. I still set the priority myself."),
         ]),
    dict(kind="cards", num="02", title="What changed?",
         beats=[
             dict(say="Tuesday. Head office laptops can't reach the shared drive since lunch. The best troubleshooting question is still the oldest one: what changed? AI helps me ask it properly."),
             dict(card=("A plan before clicks", "Likely causes, quickest checks first, what each rules out"),
                  say="I describe the symptoms and ask: list the likely causes, order the checks from quickest to slowest, and say what each one rules out. Then I work the list myself."),
             dict(card=("Clean the logs first", "Remove names, emails, addresses and device IDs"),
                  say="Error logs help, but they're full of usernames, emails and network addresses. I strip those out, paste only into approved tools, and ask: explain these errors in plain English."),
             dict(card=("Copilot in Intune", "Compare a working device with a failing one"),
                  say="Our laptops are managed in Microsoft Intune. Where it's enabled, Copilot in Intune can compare a working device with a failing one, including policies, hardware and configuration."),
         ]),
    dict(kind="cards", num="03", title="Have you tried restarting?",
         beats=[
             dict(say="It's a joke because it works. But the same few questions arrive every week, and each one could be a self-help article people find before they ever call us."),
             dict(card=("Draft from a solved ticket", "Rovo or Now Assist drafts it; a person reviews it"),
                  say="Rovo can draft knowledge articles from resolved tickets, and a person reviews and publishes them. If your desk runs ServiceNow, Now Assist can generate an article from an incident."),
             dict(card=("Write for the factory", "Short steps, plain words, one action per line"),
                  say="Then I rewrite for real readers: rewrite this for a factory worker on a shared terminal. One action per line, no jargon, and say what they'll see after each step."),
             dict(card=("Test it on a colleague", "Someone outside IT follows it while you watch"),
                  say="Last, a colleague from finance follows the article while I watch, without help. Wherever they hesitate, the article is wrong, not them. AI can't run that test for me."),
         ]),
    dict(kind="cards", num="04", title="I'll write a script",
         beats=[
             dict(say="Wednesday. Priya wants a list of every laptop that hasn't restarted in a month. Nobody wants to check them one by one, so this is a job for PowerShell.",
                  tts="Wednesday. Priya wants a list of every laptop that hasn't restarted in a month. Nobody wants to check them one by one, so this is a job for Power Shell."),
             dict(card=("Ask, then read every line", "If you can't explain a line, it doesn't run"),
                  say="I ask the assistant for a read-only PowerShell script with a comment on every line. Then I read all of it. If I can't explain a line, it doesn't run.",
                  tts="I ask the assistant for a read-only Power Shell script with a comment on every line. Then I read all of it. If I can't explain a line, it doesn't run."),
             dict(card=("Test machine first", "A test device, WhatIf where supported, then a few"),
                  say="It runs on a test laptop first. For commands that change things, PowerShell's WhatIf, where a command supports it, describes the effects without doing them. Then a small group.",
                  tts="It runs on a test laptop first. For commands that change things, Power Shell's What If, where a command supports it, describes the effects without doing them. Then a small group."),
             dict(card=("Least privilege, no secrets", "Lowest rights needed; no passwords or keys in prompts"),
                  say="It runs with the lowest rights that do the job. Passwords, keys and recovery codes never go in a prompt or a script. And Sam reviews anything that changes settings."),
         ]),
    dict(kind="cards", num="05", title="We're aware of the issue",
         beats=[
             dict(say="Thursday morning, email is down for everyone. The whole company is asking the same question, and the factory needs to know whether orders are affected. Clear updates calm everyone."),
             dict(card=("Status in four lines", "What's affected, what works, workaround, next update"),
                  say="I give Copilot Chat only what we know and ask: write a status update in four lines. What's affected, what still works, any workaround, and when the next update comes."),
             dict(card=("A version for shifts", "Short enough for a screen, and said in person too"),
                  say="Then a shorter version for the screen by the factory canteen. Supervisors also pass it on in person, because not everyone reads email during a shift."),
             dict(card=("Only confirmed facts", "No guessed causes and no promised fix times"),
                  say="The honest limit: AI can fill gaps with confident guesses. So no guessed causes and no promised fix times. Priya approves every all-staff message before it goes out."),
         ]),
    dict(kind="cards", num="06", title="I've closed your ticket",
         beats=[
             dict(say="Closing a ticket feels like the end. But good notes are how the next analyst, or future me, fixes the same problem in minutes instead of an afternoon."),
             dict(card=("Resolution notes", "Now Assist drafts them; Rovo summarises a work item"),
                  say="In ServiceNow, Now Assist can generate resolution notes for an incident. On our Jira desk, Rovo can summarise a work item. Either way, I correct the draft before saving it."),
             dict(card=("A stand-alone handover", "Symptom, cause, what you tried, what's still open"),
                  say="When I escalate to Sam or a supplier, I ask: turn my notes into a handover someone can follow without calling me. Symptom, cause, what I tried, and what's still open."),
             dict(card=("Spot the repeat issues", "Group closed tickets by cause, then check them"),
                  say="Once a month I export closed tickets, without names, and ask: group these by likely cause. The scanner docks keep appearing. That becomes a problem record, not another reset."),
         ]),
    dict(kind="cards", num="07", title="Let me look that up",
         beats=[
             dict(say="Friday. Help desk work keeps changing, and I'm studying for my next certification in the evenings. This is where an assistant feels most like a patient tutor."),
             dict(card=("Explain it three ways", "Simple, technical, then with an example from your desk"),
                  say="When a topic won't stick, like DNS, I ask: explain it simply, then technically, then using our factory as an example. The third version usually makes it click.",
                  tts="When a topic won't stick, like D N S, I ask: explain it simply, then technically, then using our factory as an example. The third version usually makes it click."),
             dict(card=("Quiz me, then check", "Practice questions, checked against the official guide"),
                  say="Then: quiz me with five questions on this topic, one at a time, and explain my mistakes. I check answers against the official study guide, because assistants get things wrong."),
             dict(card=("Practise the hard call", "Role-play a stressed user, then ask for feedback"),
                  say="I practise calls too: play a stressed manager whose laptop died just before a presentation. Afterwards: how did I handle it, and what should I say differently?"),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Seven catchphrases and one busy week on the desk. Here are the three rules underneath all of them, whichever service desk tools and assistants your company approves."),
             dict(card=("1   Secrets stay secret", "Passwords, MFA codes, keys and personal data stay out"),
                  say="Rule one: follow your security and AI policy. Passwords, MFA codes, recovery keys and personal data never go into unapproved tools. And IT never asks users for their password.",
                  tts="Rule one: follow your security and A I policy. Passwords, M F A codes, recovery keys and personal data never go into unapproved tools. And I T never asks users for their password."),
             dict(card=("2   Test before you trust", "Read every line, test safely, use the lowest rights"),
                  say="Rule two: test before you trust. Read every line of a script, run it on a test machine first, use the lowest rights that work, and get a second pair of eyes."),
             dict(card=("3   People own the outcome", "AI drafts; analysts decide, check and sign off"),
                  say="Rule three: people own the outcome. AI can draft the ticket, the article or the update. An analyst decides what's true, what changes and what gets sent, and answers for it."),
         ]),
    dict(kind="title", title="Start with one phrase", year="",
         sub="Pick one habit from this video and try it this week.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one phrase, maybe the screenshot ticket or the closure notes, try it this week, and keep what works."),
             dict(say="This is AI for Every Job, where each episode looks at one kind of work and what AI can honestly do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
