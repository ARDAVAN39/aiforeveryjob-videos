"""Episode: AI for Construction Managers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one made-up school extension, seven people the site manager writes for (herself, the design team,
#   the subcontractors, the meeting table, the crew, the client and school, the next person).
#   All names are made up: presenter Lucia, Redbank Construction, Elmfield Primary School.
#   Scope (queue note): workflow, admin, communication and learning only. No safety, structural,
#   temporary-works, permit or contractual decisions; no legal advice; no prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Procore "Daily Log Agent": "Turn field photos, emails, video, and voice into completed daily logs";
#   "RFI Agent": "Analyze drawings and data to draft complete, pre-populated RFIs for review";
#   "Schedule Analyst Agent": "Review milestones, logic, and activity relationships to flag sequencing issues
#   and delays"; "Meeting Minutes Publisher Agent": "Capture meeting decisions and identify internal vs.
#   customer action items"; "Lessons Learned Agent": "Mine RFIs, changes, and logs for trends ...";
#   people review and approve drafts.
#   https://www.procore.com/ai/agents  and  https://www.procore.com/ai/agents/rfi
#   (Procore Assist deliberately NOT named: its support page says new activations are paused.
#    https://support.procore.com/products/online/user-guide/project-level/assist/more-about-assist)
# - Fieldwire Field Intelligence: voice-driven task creation and updates; "talk-to-action" reporting turns
#   site updates into structured, shareable reports; AI-powered RFI editing helps refine and structure RFI
#   questions.  https://www.fieldwire.com/ai/
# - Autodesk Assistant in Autodesk Forma (formerly Autodesk Construction Cloud): answers questions about
#   project specifications and shows where in the specs the answer comes from; while reviewing an RFI it can
#   find related specifications; it can summarise meetings / find minutes by topic. Access depends on licence
#   type and user permissions.
#   https://www.autodesk.com/blogs/construction/gcs-meet-autodesk-assistant-a-smart-tool-that-can-help-you-find-answers/
#   https://www.autodesk.com/blogs/construction/7-everyday-construction-tasks-made-faster-with-autodesk-assistant/
#   https://www.autodesk.com/blogs/construction/autodesk-construction-cloud-is-now-autodesk-forma-heres-what-that-means-for-you/
# - Copilot in Microsoft Teams meetings: summarises key discussion points, suggests action items, answers
#   questions during or after the meeting (after the meeting needs transcription); intelligent recap needs
#   Teams Premium or a Copilot licence; does not work in meetings hosted outside your organisation.
#   Script says "with a Copilot licence" (fact-check 2026-12-04). Procore minutes card says internal vs
#   customer actions, not "by owner", to match the vendor wording.
#   https://support.microsoft.com/en-us/office/use-copilot-in-microsoft-teams-meetings-0bf9dd3c-96f7-44e2-8bb8-790bedf066b1
# - Google Translate app, Live translate > Conversation mode (Android steps on the page): translations play
#   aloud, speakers take turns; Face to face split screen.
#   https://support.google.com/translate/answer/6142474?hl=en-GB
# - Claude Projects: workspaces with their own knowledge base (upload documents) and custom instructions;
#   free users can create projects; sharing is Team and Enterprise only.
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - ChatGPT / Claude used only as general assistants for drafting from the user's own text (no specific
#   feature claims).

CHANNEL = "AI for Every Job"
PRESENTER = "construction_manager"
VOICE = "af_heart"
EPISODE = "AI for Construction Managers in 2026"

SCENES = [
    dict(kind="title", title="AI for Construction Managers", year="2026",
         sub="One school extension. Seven people waiting for your words.",
         beats=[
             dict(say="I'm Lucia, a site manager at Redbank Construction, a contractor I made up for this video. Right now we're adding two classrooms to Elmfield Primary, while the school stays open."),
             dict(say="Building is only half my job. The other half is writing, for seven different readers. We take each one in turn, with real tools, real prompts, and honest limits."),
             dict(say="One firm line before we start. Safety, structural, temporary works, permit and contract decisions stay with competent people, official standards and proper advisers. AI helps with the words around them."),
         ]),
    dict(kind="cards", num="01", title="Writing for yourself",
         beats=[
             dict(say="The first reader is me, months from now. The site diary records weather, labour, deliveries, visitors and problems. When questions come up later, everyone turns to it."),
             dict(card=("Voice note to diary", "Talk through the day, get a draft in your diary format"),
                  say="At the end of the day, I record a voice note and ask: turn this into today's diary entry, in my headings, and list anything I left unclear."),
             dict(card=("Procore Daily Log Agent", "Turns photos, emails and voice into a daily log draft"),
                  say="Procore lists a Daily Log Agent that turns field photos, emails, video and voice into completed daily logs. The idea is that a person reviews and approves each one."),
             dict(card=("Fieldwire", "Field Intelligence: voice updates into shareable reports"),
                  say="Fieldwire's AI features, called Field Intelligence, let crews log progress and capture issues by voice, and organise site updates into structured reports you can share."),
             dict(tip="Phone out only when you have stopped in a safe area. Never near moving plant.",
                  say="One habit: use your phone only once you have stopped in a safe area. Never while walking a live area, or while operating or standing near moving plant."),
         ]),
    dict(kind="cards", num="02", title="The design team: RFIs",
         beats=[
             dict(tts="Next reader: the architect and the engineer. When the drawings do not answer a question, I raise an R F I. A vague one comes back late, or with another question.",
                  say="Next reader: the architect and the engineer. When the drawings do not answer a question, I raise an RFI. A vague one comes back late, or with another question."),
             dict(card=("Sharpen the question", "One question, the exact location, what you need by when"),
                  tts="I paste my rough note and ask: rewrite this as one clear R F I question. Name the gridline and drawing, say what is unclear, and keep it neutral. No suggested answer.",
                  say="I paste my rough note and ask: rewrite this as one clear RFI question. Name the gridline and drawing, say what is unclear, and keep it neutral. No suggested answer."),
             dict(card=("Procore RFI Agent", "Drafts pre-populated RFIs from drawings and data, for review"),
                  tts="Procore's R F I Agent analyses drawings and project data to draft pre-populated R F Is for review. Fieldwire also offers A I help to refine and structure R F I questions.",
                  say="Procore's RFI Agent analyses drawings and project data to draft pre-populated RFIs for review. Fieldwire also offers AI help to refine and structure RFI questions."),
             dict(card=("Autodesk Assistant", "In Autodesk Forma: find related specs, with sources"),
                  tts="In Autodesk Forma, formerly Autodesk Construction Cloud, Autodesk Assistant can find specifications related to an R F I and show where the answer came from. Access depends on your licence.",
                  say="In Autodesk Forma, formerly Autodesk Construction Cloud, Autodesk Assistant can find specifications related to an RFI and show where the answer came from. Access depends on your licence."),
             dict(tip="AI words the question. The designer answers it. Never build from an AI guess.",
                  say="And the line that never moves: AI can word the question, but the designer answers it. Nobody on my site builds anything from a chatbot's guess about a detail."),
         ]),
    dict(kind="cards", num="03", title="The subcontractors",
         beats=[
             dict(say="Third reader: the trades. The full programme is a huge chart. The roofer only needs the next three weeks on the roof, and what must be ready first."),
             dict(card=("Three-week look-ahead", "From your programme to a plain list for each trade"),
                  say="I export the next few weeks of the programme and ask: write a three week look ahead for the roofer, in plain sentences, with what must be finished first."),
             dict(card=("Find the clashes", "Ask which activities and deliveries overlap"),
                  say="Then: list any days where two trades need the same area, or two big deliveries arrive together. It catches things tired eyes miss. I still check the programme."),
             dict(card=("Procore Schedule Analyst", "Reviews milestones and logic to flag sequencing issues"),
                  say="Procore also lists a Schedule Analyst Agent that reviews milestones and activity links to flag sequencing issues and delays. The planner and I decide what actually changes."),
         ]),
    dict(kind="cards", num="04", title="Around the meeting table",
         beats=[
             dict(say="Fourth reader: everyone who sat in the progress meeting, and everyone who missed it. Minutes that arrive a week late are minutes nobody acts on."),
             dict(card=("Copilot in Teams", "Summary, action items and questions about the meeting"),
                  say="In Microsoft Teams, with a Copilot licence, Copilot can summarise the discussion, suggest action items, and answer questions like: what did we agree about the scaffold handover date?"),
             dict(card=("Procore Minutes Publisher", "Captures decisions, sorts internal vs customer actions"),
                  say="Procore's Meeting Minutes Publisher Agent captures decisions and separates internal action items from customer ones. Autodesk Assistant can also summarise meetings and find minutes by topic."),
             dict(card=("Check before you send", "Tell people you record. Fix names, dates and owners."),
                  say="Tell everyone before anything is recorded or transcribed. Then read the draft line by line. A summary that gives an action to the wrong firm causes real trouble later."),
         ]),
    dict(kind="cards", num="05", title="The crew: toolbox talks",
         beats=[
             dict(say="Fifth reader, and listener: the crew. Tomorrow's toolbox talk is on working near the school's playground fence. It has to be short, clear, and actually heard."),
             dict(card=("Start from approved papers", "Your risk assessment and method statement, not AI"),
                  say="The content comes from our approved risk assessment and method statement, written by competent people. I paste only those and ask: turn this into a five minute talk."),
             dict(card=("Questions, not a lecture", "Ask for three questions to check people understood"),
                  say="Then: add three questions to check the crew understood, and add no rules that are not in the document. A talk people answer is a talk people remember."),
             dict(card=("Google Translate", "Live translate, Conversation mode for quick chats"),
                  say="For quick chats with workers who speak another language, the Google Translate app has a Live translate conversation mode. For safety briefings, a fluent colleague delivers or checks every word."),
         ]),
    dict(kind="cards", num="06", title="The client and the school",
         beats=[
             dict(say="Sixth reader: the client, who pays for all this, and the school, with parents at the gate every morning. They want clear news, not site jargon."),
             dict(card=("Monthly progress report", "Draft from your diaries, minutes and photo captions"),
                  say="I give an assistant the month's diary entries and minutes and ask: draft a progress report with work done, next month, and open questions. I check every date."),
             dict(card=("A letter for parents", "Delivery times, gate changes, in plain friendly words"),
                  say="For the school newsletter: write a short friendly note for parents explaining that deliveries move to after nine, and the side gate closes next week. The head teacher approves it."),
             dict(card=("Delays and claims: not AI", "Contract matters go to your commercial team"),
                  say="What I never ask a chatbot: whether a delay or a change gives us a claim. That is a contract matter for the commercial team and proper advisers."),
         ]),
    dict(kind="cards", num="07", title="The next person",
         beats=[
             dict(say="The last reader is whoever comes next: the school's caretaker after handover, the next site manager, or me on my next job. This is also where I keep learning."),
             dict(card=("A Claude Project per job", "Approved documents in one place, ask questions"),
                  say="If your company approves it, a Claude Project can hold the documents you add, with custom instructions. I ask: draft a plain handover summary for the caretaker, listing what to check."),
             dict(card=("Lessons learned", "Look back at RFIs and diaries for what to change"),
                  tts="Then: from these R F Is and diary notes, what slowed us down, and what should we change next time? Procore even lists a Lessons Learned Agent for this kind of work.",
                  say="Then: from these RFIs and diary notes, what slowed us down, and what should we change next time? Procore even lists a Lessons Learned Agent for this kind of work."),
             dict(card=("Learn the spec, then check", "Ask for a quiz, confirm in the real document"),
                  say="For my own learning, I ask for ten practice questions on the specification we used most, then check every answer in the real document. AI can misread a clause."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="To finish, three rules for any construction manager using AI. They hold on a small extension or a big build, whatever software your company runs."),
             dict(card=("1   Competent people only", "Safety, structure, temporary works, permits, contracts"),
                  say="Rule one: competent people only. Safety, structural and temporary works, permits and contracts belong to qualified people, official standards and proper advisers. AI never makes those calls."),
             dict(card=("2   Protect project data", "Approved tools only. Follow your company AI policy."),
                  say="Rule two: protect project data. Client details, subcontractor information, drawings and photos of people go only into tools your company approves. Know your AI policy, and follow it."),
             dict(card=("3   Your name, your check", "Read every diary, RFI and report before it goes"),
                  tts="Rule three: your name, your check. Diaries, R F Is, minutes and reports can become evidence later. AI drafts fast and sometimes wrongly, so read every line before it goes.",
                  say="Rule three: your name, your check. Diaries, RFIs, minutes and reports can become evidence later. AI drafts fast and sometimes wrongly, so read every line before it goes."),
         ]),
    dict(kind="title", title="Start with one reader", year="",
         sub="Pick one document and try one idea on your site this week.",
         beats=[
             dict(say="You do not need all seven at once. Pick the reader who costs you most time, try one idea this week, and keep what works."),
             dict(say="This channel is AI for Every Job. Each episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
