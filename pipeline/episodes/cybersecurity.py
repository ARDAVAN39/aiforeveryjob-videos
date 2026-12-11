"""Episode: AI for Cybersecurity Analysts in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "seven things people say about AI in the SOC, and what's actually true". Made-up security analyst
#   Yetunde (woman, thirties, presenter, told first person) works in the small in-house security operations
#   team at a made-up housing association, Wrenmoor Housing Group; made-up junior analyst Bram is studying
#   for a certification; made-up duty manager is only mentioned by role. Each card scene opens with one
#   myth ("Myth: ..." in the title), then three cards showing what is true in practice: 01 AI does the
#   triage (incident summaries, a plain-English timeline for the duty manager, a human decides per the
#   incident response plan), 02 just paste the logs (approved tools, data minimised, explain a suspicious
#   script but never rewrite it), 03 it writes the rules (natural language to a draft search, read before
#   running, test and peer review), 04 it writes the report (draft under template headings, executive
#   update, breach notification goes to legal/privacy), 05 no one reads policy (plain-English policy, a
#   phishing awareness quiz from the policy), 06 AI knows the facts (advisory
#   summaries, invented indicators, it can't see your estate, prompt injection at a high level), 07 no time
#   to learn (study mode, Gemini Notebook flashcards, check against official material). Seven card scenes.
#   Different from it_support.py (help-desk catchphrases, tickets, PowerShell scripts, KB articles),
#   security_officers.py (physical patrol), software_developers.py (code tools). Myth-vs-reality as a
#   chapter device not used before on the channel (grep for "Myth" in pipeline/episodes, 2026-12-11).
#   Presenter look suggestion: woman in her thirties, Black British, short natural hair or braids, headset
#   round her neck, navy cardigan over a dark top, lanyard; room: a small SOC with two or three monitors
#   showing dashboards (no readable logs or code), a wall screen with a calm status map, a mug.
#   Name check (2026-12-11): web searches for "Wrenmoor Housing" and "Wrenmoor" found no organisation,
#   company or brand of that name (only unrelated Wrekin Housing Group, Wren House care homes, Warren Moor,
#   Wrenbury). Yetunde, Bram, Wrenmoor: not used in pipeline/episodes (grep, 2026-12-11).
#   Scope (queue note): defensive work only: triage, reports, policies, awareness training, learning. No
#   exploit, malware or attack instructions, no offensive prompts, no "how attackers do X" detail, no
#   payload or code. Real logs with personal data, credentials, secrets or client data never go into
#   unapproved tools. AI suggestions are leads; a human analyst decides containment and escalation and
#   follows the incident response plan. Prompt injection only at a high level, as a reason to treat AI
#   output as untrusted. No legal advice: breach notification decisions go to the legal/privacy team. No
#   prices, statistics or percentages. Vendor tools phrased "if your organisation licenses/uses it".
#   Note for the build: PRESENTER "cyber_analyst" is not yet in character.PRESENTERS.
#
# Claims and where they were verified (vendor and official sites, pages opened 2026-12-11):
# - Copilot in Microsoft Defender incident summary: "Incidents containing up to 100 alerts can be
#   summarized"; summary includes when the attack started, the entity where it started, "A summary of
#   timelines", "The assets involved", "Indicators of compromise (IoCs)"; "available in the Microsoft
#   Defender portal for customers with provisioned access to Security Copilot"; "Review the summary and
#   use the information to guide your investigation and response to the incident":
#   https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-incident-summary
# - Copilot in Defender incident report: "Generate incident report" from the incident page; built from
#   "automatic and manual actions, plus analyst comments and notes"; "requires provisioned access to
#   Security Copilot":
#   https://learn.microsoft.com/en-IN/defender-xdr/security-copilot-m365d-create-incident-report
# - Copilot in Defender script analysis: speeds up "analysis of malicious or suspicious scripts and
#   command lines", helps "assess and identify a script as malicious or benign"; provisioned Security
#   Copilot access; "Review the results". (Script only says it has a script analysis feature; the
#   "explain in plain words" prompt is Yetunde's own, in the approved general assistant.)
#   https://learn.microsoft.com/en-us/defender-xdr/security-copilot-m365d-script-analysis
# - Gemini in Google Security Operations: "Gemini can translate this into a search query to run against
#   UDM events"; check the generated query and click "Run search" only if it meets your requirements;
#   review results to confirm:
#   https://docs.cloud.google.com/chronicle/docs/investigation/generate-udm-search-queries-gemini
#   Overview (natural-language search, case summaries, YARA-L rule drafting via SecOps Chat):
#   https://docs.cloud.google.com/chronicle/docs/secops/gemini-chronicle
# - Microsoft Copilot Chat (formerly Microsoft 365 Copilot Chat): included with eligible Microsoft 365
#   licences; organisational content must be provided with the prompt; protected by Enterprise Data
#   Protection "when you sign in with Microsoft Entra accounts" (script: "signed in with my work account"):
#   https://learn.microsoft.com/en-us/copilot/faq
# - OWASP Top 10 for LLM Applications 2025, LLM01:2025 Prompt Injection: "Indirect prompt injections occur
#   when an LLM accepts input from external sources, such as websites or files":
#   https://genai.owasp.org/llmrisk/llm01-prompt-injection/
# - UK NCSC blog "Prompt injection is not SQL injection (it may be worse)" (8 December 2025): current
#   models "do not enforce a security boundary between instructions and data"; may never be totally
#   mitigated; manage as a residual risk:
#   https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection
# - NIST SP 800-61 Rev. 3 "Incident Response Recommendations and Considerations for Cybersecurity Risk
#   Management: A CSF 2.0 Community Profile" (April 2025; supersedes Rev. 2) (script: "NIST's incident
#   response recommendations"): https://csrc.nist.gov/pubs/sp/800/61/r3/final
# - ChatGPT study mode: "Socratic questioning, hints, and self-reflection prompts"; "Quizzes and
#   open-ended questions"; logged-in users on Free, Plus, Pro, Team:
#   https://openai.com/index/chatgpt-study-mode/
# - Gemini Notebook: upload sources, Studio panel > Flashcards or Quizzes:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
#   "NotebookLM is now Gemini Notebook" (Google blog, Jul 16, 2026; "We're renaming NotebookLM to Gemini
#   Notebook"): https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# Not used: CrowdStrike Charlotte AI, SentinelOne Purple AI, Splunk AI Assistant (not opened this run;
#   kept to two security vendors); Gemini case summary widget details (verified at
#   https://docs.cloud.google.com/chronicle/docs/soar/investigate/working-with-cases/using-the-gemini-case-summary-widget
#   but not needed); CISA AI guidance and NCSC secure AI development guidelines (not opened this run);
#   any statistics on alert volumes or analyst workload; any attack technique, payload or example log.
#
# Fact-check (independent, 2026-12-11): re-opened every source above. Verified: Defender incident summary
#   contents, review guidance and provisioned Security Copilot access; incident report; script analysis
#   (provisioned Security Copilot access); Gemini UDM search generation and "check before Run search";
#   Copilot Chat rename and EDP with Entra sign-in; OWASP LLM01:2025; NCSC blog (8 Dec 2025); NIST SP
#   800-61 Rev. 3 (Apr 2025); ChatGPT study mode; Gemini Notebook flashcards/quizzes and NotebookLM rename.
#   Edits: SecOps overview says "Feature availability depends on your Google SecOps package", so 03 beat
#   now says "has Gemini in Google Security Operations" instead of "uses Google Security Operations";
#   02 script-analysis line now starts "Where licensed," (needs provisioned Security Copilot access).

CHANNEL = "AI for Every Job"
PRESENTER = "cyber_analyst"
VOICE = "af_bella"
EPISODE = "AI for Cybersecurity Analysts in 2026"

SCENES = [
    dict(kind="title", title="AI for Cybersecurity Analysts", year="2026",
         sub="Seven things people say about AI in the SOC.",
         beats=[
             dict(tts="People say a lot of things about A I in security work. Some is hype, some is fear, and some is true. Let's sort out which is which.",
                  say="People say a lot of things about AI in security work. Some is hype, some is fear, and some is true. Let's sort out which is which."),
             dict(say="I'm Yetunde, an analyst in the small security operations team at Wrenmoor Housing Group. The organisation and everyone in it are made up. Each chapter takes one thing people say and checks it."),
             dict(tts="Ground rules first. This is defensive work only: triage, reports, policies, training and learning. A I suggestions are leads. A human analyst decides, and follows the incident response plan.",
                  say="Ground rules first. This is defensive work only: triage, reports, policies, training and learning. AI suggestions are leads. A human analyst decides, and follows the incident response plan."),
         ]),
    dict(kind="cards", num="01", title="Myth: AI does the triage",
         beats=[
             dict(tts="The first thing people say: A I does the triage now, so analysts just click approve. The truth is less dramatic and more useful. It helps me read faster. It doesn't decide.",
                  say="The first thing people say: AI does the triage now, so analysts just click approve. The truth is less dramatic and more useful. It helps me read faster. It doesn't decide."),
             dict(card=("Summarise the incident", "Copilot in Defender, if your organisation licenses it"),
                  tts="If your organisation licenses Security Copilot, Copilot in Microsoft Defender can summarise an incident: when it started, the assets involved, a timeline and indicators. It's a head start, not a verdict.",
                  say="If your organisation licenses Security Copilot, Copilot in Microsoft Defender can summarise an incident: when it started, the assets involved, a timeline and indicators. It's a head start, not a verdict."),
             dict(card=("Plain English for the boss", "Summarise this alert timeline for the duty manager"),
                  say="My favourite prompt: summarise this alert timeline in plain English for the duty manager, in five lines, and list what we still don't know. The unknowns matter as much as the facts."),
             dict(card=("A person decides", "Containment and escalation follow the response plan"),
                  say="Then I decide. Whether to contain, escalate or close is an analyst's call, made by following our incident response plan. Even Microsoft says to review the summary and use it as a guide."),
         ]),
    dict(kind="cards", num="02", title="Myth: just paste the logs",
         beats=[
             dict(tts="Second: just paste the logs into a chatbot. Please don't. Logs are full of names, email addresses, I P addresses and sometimes passwords. Where that text goes really matters.",
                  say="Second: just paste the logs into a chatbot. Please don't. Logs are full of names, email addresses, IP addresses and sometimes passwords. Where that text goes really matters."),
             dict(card=("Approved tools only", "Use what your organisation approves, signed in"),
                  say="At Wrenmoor, the approved assistant is Microsoft Copilot Chat, signed in with my work account, so enterprise data protection applies. Your list may differ. Check it before you paste anything."),
             dict(card=("Cut it down first", "No personal data, credentials, secrets or client data"),
                  say="Even then, I minimise. I paste only the lines I need, with names, credentials, secrets and client details removed. Real logs with personal data never go into unapproved tools."),
             dict(card=("Explain, never rebuild", "Ask what it seems to do, never to change it"),
                  tts="For a suspicious script, I ask: explain in plain words what this appears to do. Where licensed, Copilot in Defender has a script analysis feature too. I never ask an A I to rewrite or improve it.",
                  say="For a suspicious script, I ask: explain in plain words what this appears to do. Where licensed, Copilot in Defender has a script analysis feature too. I never ask an AI to rewrite or improve it."),
         ]),
    dict(kind="cards", num="03", title="Myth: it writes the rules",
         beats=[
             dict(tts="Third: A I writes our detection rules now. Partly true. It can turn a plain question into a draft search. But an untested draft is just a guess with good grammar.",
                  say="Third: AI writes our detection rules now. Partly true. It can turn a plain question into a draft search. But an untested draft is just a guess with good grammar."),
             dict(card=("Ask in plain words", "Gemini in Google SecOps drafts a search query"),
                  tts="If your organisation has Gemini in Google Security Operations, it can turn a question, like show sign-ins to the finance server last night, into a search query. Google says check it before running it.",
                  say="If your organisation has Gemini in Google Security Operations, it can turn a question, like show sign-ins to the finance server last night, into a search query. Google says check it before running it."),
             dict(card=("Read it before it runs", "Right data, right time range, nothing missed"),
                  say="So I read every line: the right data source, the right time range, nothing filtered out by accident. If I can't explain what a query does, it doesn't run."),
             dict(card=("Test, then peer review", "New detections get tested and a second pair of eyes"),
                  say="New detection rules are tested and reviewed by a colleague before they go live, exactly like hand-written ones. A noisy rule wastes everyone's night, and a broken one hides real problems."),
         ]),
    dict(kind="cards", num="04", title="Myth: AI writes the report",
         beats=[
             dict(tts="Fourth: A I writes the incident report now. It drafts it. Somebody still has to make it true, complete and right for the people who read it.",
                  say="Fourth: AI writes the incident report now. It drafts it. Somebody still has to make it true, complete and right for the people who read it."),
             dict(card=("Draft from your notes", "Notes in, a draft under your template headings out"),
                  say="My prompt: turn these incident notes into a draft post-incident report under our template headings. Add nothing that isn't in the notes, and flag the gaps. Then I check every line."),
             dict(card=("The executive update", "What happened, the impact, next steps. No jargon"),
                  say="For leadership: rewrite this as a five-line update for executives. What happened, what it affects, what we've done, and when they'll hear from us next. No jargon and no guessing."),
             dict(card=("Legal calls go to legal", "Breach notification decisions sit with legal and privacy"),
                  tts="Whether an incident must be reported to a regulator, or to the people affected, is not my call, and never the A I's. That goes to our legal and privacy team.",
                  say="Whether an incident must be reported to a regulator, or to the people affected, is not my call, and never the AI's. That goes to our legal and privacy team."),
         ]),
    dict(kind="cards", num="05", title="Myth: no one reads policy",
         beats=[
             dict(tts="Fifth: nobody reads security policies, so why bother? People do read things that are short, clear and about their own job. A I is good at helping with exactly that.",
                  say="Fifth: nobody reads security policies, so why bother? People do read things that are short, clear and about their own job. AI is good at helping with exactly that."),
             dict(card=("Plain-English policy", "Same rules, shorter words, checked by the owner"),
                  say="I paste our approved reporting policy and ask: rewrite this in plain English for staff, keeping every rule. Then the policy owner checks it, because a softened rule is a different rule."),
             dict(card=("Phishing awareness quiz", "Questions written from your own policy"),
                  say="Then: write a ten-question phishing awareness quiz from this policy, explaining each answer. Staff practise spotting a suspicious email and reporting it the way our policy says."),
         ]),
    dict(kind="cards", num="06", title="Myth: AI knows the facts",
         beats=[
             dict(tts="Sixth: the A I said it, so it must be a fact. This is the one that worries me most. A I can be fluent, confident and completely wrong.",
                  say="Sixth: the AI said it, so it must be a fact. This is the one that worries me most. AI can be fluent, confident and completely wrong."),
             dict(card=("Summarise the advisory", "Read a published advisory faster, then go back to it"),
                  say="It's great for a long published advisory from a national cyber agency: summarise this for our team and list the recommended defences. Then I go back and read the original."),
             dict(card=("Check every indicator", "Copy IP addresses and hashes from the source"),
                  tts="Here's why. A I can invent indicators: an I P address or file hash that looks real but isn't in the advisory. Every indicator we use is copied from the original source.",
                  say="Here's why. AI can invent indicators: an IP address or file hash that looks real but isn't in the advisory. Every indicator we use is copied from the original source."),
             dict(card=("It can't see our estate", "It only knows what you give it"),
                  tts="And it can't see our environment. If it says we're affected, that's a guess. Whether we're actually exposed gets checked in our own tools, by an analyst.",
                  say="And it can't see our environment. If it says we're affected, that's a guess. Whether we're actually exposed gets checked in our own tools, by an analyst."),
             dict(tip="Content an AI reads can carry hidden instructions. Treat its output as untrusted.",
                  tts="Attackers can hide instructions in content an A I reads. It's called prompt injection, and the N C S C and O WASP both warn about it. So output stays untrusted until checked.",
                  say="Attackers can hide instructions in content an AI reads. It's called prompt injection, and the NCSC and OWASP both warn about it. So output stays untrusted until checked."),
         ]),
    dict(kind="cards", num="07", title="Myth: no time to learn",
         beats=[
             dict(tts="Last one: there's no time to learn in this job. But A I can turn ten spare minutes into real practice, as long as you check what it teaches you.",
                  say="Last one: there's no time to learn in this job. But AI can turn ten spare minutes into real practice, as long as you check what it teaches you."),
             dict(card=("Study mode", "ChatGPT study mode asks questions and gives hints"),
                  tts="Our junior analyst Bram is studying for a security certification. Study mode in Chat G P T quizzes him with questions and hints, instead of just handing over the answers.",
                  say="Our junior analyst Bram is studying for a security certification. Study mode in ChatGPT quizzes him with questions and hints, instead of just handing over the answers."),
             dict(card=("Flashcards from guidance", "Gemini Notebook turns sources into flashcards"),
                  tts="I load public guidance, like NIST's incident response recommendations, into Gemini Notebook, formerly Notebook L M, and ask for flashcards and quizzes. Internal playbooks stay in approved tools.",
                  say="I load public guidance, like NIST's incident response recommendations, into Gemini Notebook, formerly NotebookLM, and ask for flashcards and quizzes. Internal playbooks stay in approved tools."),
             dict(card=("Check against the source", "Official guidance and exam bodies come first"),
                  tts="And everything gets checked. A I can be confidently wrong about exam topics too, so answers go against the official guidance and the certification body's own material.",
                  say="And everything gets checked. AI can be confidently wrong about exam topics too, so answers go against the official guidance and the certification body's own material."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for every security analyst who uses A I, whatever the size of your team, and whatever tools your organisation approves for the job.",
                  say="Finally, three rules for every security analyst who uses AI, whatever the size of your team, and whatever tools your organisation approves for the job."),
             dict(card=("1   AI suggests, you decide", "Containment, escalation and closure stay human"),
                  tts="Rule one: A I suggests, you decide. Its output is a lead. Containment, escalation and closing an incident are human decisions, made by following your incident response plan.",
                  say="Rule one: AI suggests, you decide. Its output is a lead. Containment, escalation and closing an incident are human decisions, made by following your incident response plan."),
             dict(card=("2   Protect the data", "Approved tools only, with data cut to the minimum"),
                  say="Rule two: protect the data. Logs with personal data, credentials, secrets and client information go only into approved tools, cut down to what the job really needs."),
             dict(card=("3   Verify everything", "Indicators, queries and facts checked at the source"),
                  tts="Rule three: verify everything. Treat A I output as untrusted. Check indicators against the source, test queries before they run, and read every line before a report goes out.",
                  say="Rule three: verify everything. Treat AI output as untrusted. Check indicators against the source, test queries before they run, and read every line before a report goes out."),
         ]),
    dict(kind="title", title="Test one myth this week", year="",
         sub="Pick one idea from this video and try it on your next shift.",
         beats=[
             dict(say="You don't need all of this tomorrow. Pick one thing, maybe a plain-English summary for your duty manager, or a phishing quiz from your own policy, and try it this week."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
