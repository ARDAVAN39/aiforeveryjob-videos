"""Episode: AI for Insurance Brokers and Agents in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one client's file, opened tab by tab over a policy year. Made-up broker Hamish (presenter, first
#   person, male, account executive) works at a made-up four-person high-street brokerage, Pennyfold
#   Insurance Brokers. The client: made-up Esther, who runs a dog-grooming salon and is opening a second one.
#   Recurring made-up colleague: Kit, a trainee account handler. Each chapter is a divider tab in Esther's
#   client file: Tab 1 the enquiry, Tab 2 the fact-find meeting, Tab 3 the policy wording (explained to
#   Kit, internal only), Tab 4 renewal season, Tab 5 the claim call (a burst pipe), Tab 6 care and
#   complaints, Tab 7 learning and CPD. Seven card scenes, then Three rules.
#   Name check: a web search for "Pennyfold Insurance" broker (2026-12-10) returned no firm of that name
#   (only unrelated brokers such as Policybee, Howden, Jensten, Keegan & Pennykid). Hamish, Esther and Kit
#   are made up; no surnames.
#   Different from earlier structures (departures board in travel_agents.py, weld passes in welders.py,
#   consultation stages in civil_servants.py, milestones in game_developers.py, months in landscapers.py,
#   listing journey in real_estate_agents.py, month-end in accountants.py, matter file in lawyers.py,
#   ticket queue in customer_support.py). New to the channel: ChatGPT study mode ("Study and learn") for
#   CPD, Copilot in Word "Chat with Copilot about your document" with references, Copilot in Outlook
#   "Summary by Copilot", Copilot in Teams meeting summary and action items, the FCA Consumer Duty's
#   consumer understanding outcome and FG21/1 on customers in vulnerable circumstances, and the US
#   state-based system of insurance regulation (NAIC). No broker system named.
#   Scope (queue note): client emails, meeting notes, policy-document summaries for staff, renewals admin
#   and learning. No financial, legal or insurance advice; the video never says what cover anyone should
#   buy. Recommendations, suitability, choosing an insurer and claims decisions stay with authorised /
#   licensed people and the insurer. Wording summaries are for internal understanding only and are checked
#   against the actual wording; they never go to a client as a statement of cover. Client personal data
#   only in firm-approved tools. Follow the regulator's rules. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-10):
# - Copilot in Outlook: "Summary by Copilot" (or "Summarize") at the top of a thread; "Copilot will scan
#   the thread to look for key points and create a summary for you"; may include numbered citations that
#   link to the related emails (script says "may add"): https://support.microsoft.com/topic/a79873f2-396b-46dc-b852-7fe5947ab640
#   Draft with Copilot: type a prompt, "Copilot will draft a message for you", then change length and tone;
#   AI-generated content may be inaccurate, review it:
#   https://support.microsoft.com/en-us/outlook/welcome-to-copilot-in-outlook
# - Copilot in Teams meetings: "summarizes key discussion points, including who spoke and what they said";
#   "suggests action items and answers any questions you have"; live transcription needed to prompt it
#   about the meeting afterwards; licence via Microsoft Copilot or Teams Premium (intelligent recap):
#   https://support.microsoft.com/en-us/office/use-copilot-in-microsoft-teams-meetings-0bf9dd3c-96f7-44e2-8bb8-790bedf066b1
# - Copilot in Word: "Summarize this document"; ask questions about the document; Copilot can show
#   references to the parts of the document it used; if the answer isn't in the document it generates
#   content from the underlying model; needs Copilot in the subscription and enabled by the organisation:
#   https://support.microsoft.com/en-gb/word/copilot/chat-with-copilot-about-your-word-document
# - ChatGPT study mode: turned on from the "+" menu (search "Study") or by typing @study (current help
#   article; the launch post's "tools menu > Study and learn" is outdated); guiding questions, step by step
#   explanations, quizzes and practice questions with feedback:
#   https://help.openai.com/en/articles/11780217-study-mode-faq and https://openai.com/index/chatgpt-study-mode/
# - FCA Consumer Duty: "A firm must act to deliver good outcomes for retail customers"; consumer
#   understanding outcome: information customers can understand, at the right time, so they can make
#   informed decisions: https://www.fca.org.uk/firms/consumer-duty/about
#   (Script: "the FCA's Consumer Duty expects firms to give customers information they can
#   understand.")
# - FCA FG21/1, guidance on the fair treatment of vulnerable customers (Feb 2021): staff should understand
#   how their role affects fair treatment of customers in vulnerable circumstances; systems "to note and
#   retrieve information about a customer's needs"; FCA found some customers had to repeat their needs to
#   several staff: https://www.fca.org.uk/publications/good-and-poor-practice/delivering-vulnerable-customers
# - NAIC: governed by the chief insurance regulators of the states, DC and territories; the US has a
#   "state-based system of insurance regulation"; NAIC Model Bulletin on the Use of AI Systems by Insurers
#   adopted Dec 4, 2023 (not named in script; script only says rules come from your state's insurance
#   department): https://content.naic.org/article/naic-members-approve-model-bulletin-use-ai-insurers
#
# - Claims: the insurer decides the claim; loss adjusters investigate and assess for the insurer (script:
#   "The insurer decides the claim, often helped by a loss adjuster"), general industry fact, no advice.
#
# Fact-check (independent, 2026-12-10): 12 claims verified, 3 edits: Outlook citations softened to "may add"
#   (support page says summaries "may" include citations); study mode access changed from "tools menu as
#   Study and learn" to "plus menu" per current OpenAI help article (card description updated too);
#   "insurer and their loss adjuster decide the claim" -> "insurer decides the claim, often helped by a
#   loss adjuster".
#
# Not used (could not verify or not suitable):
# - Applied Epic AI (Renewal Insights, prefill, renewal recommendations): vendor pages found, but the
#   features are region-specific or marketing with statistics and cross-sell framing; left out.
# - ChatGPT study mode help article (help.openai.com/en/articles/11780217) could not be opened; the
#   openai.com announcement was used instead. Plan availability is not mentioned in the script.
# - Copilot in Outlook "coaching" (tone, clarity): separate support page not opened; not mentioned.
# - FCA rules on CPD hours, the Financial Ombudsman Service and complaint time limits: not named, to avoid
#   regulatory specifics; script says follow your firm's complaints procedure and your regulator's rules.

CHANNEL = "AI for Every Job"
PRESENTER = "insurance_broker"
VOICE = "am_adam"
EPISODE = "AI for Insurance Brokers and Agents in 2026"

SCENES = [
    dict(kind="title", title="AI for Insurance Brokers", year="2026",
         sub="Enquiry. Fact-find. Wording. Renewal. Claim. Care. Study.",
         beats=[
             dict(say="If you work as an insurance broker or agent, the advice is the job. But emails, meeting notes, renewals and paperwork can swallow your week. That's where AI helps."),
             dict(say="I'm Hamish, from Pennyfold Insurance Brokers, a small high street firm. Today we open one client file, tab by tab: Esther, who runs a dog grooming salon and is opening a second."),
             dict(say="Each tab is a moment in her year with us. And at every step I'll say what AI must never do: advise, recommend, or decide a claim. That stays with qualified people."),
         ]),
    dict(kind="cards", num="01", title="Tab 1: The enquiry",
         beats=[
             dict(say="Tab one: the enquiry. Esther's email thread has grown to twelve messages, with her accountant and landlord copied in. Somewhere in there is what she needs."),
             dict(card=("Summary by Copilot", "Copilot in Outlook pulls the key points from a thread"),
                  say="In Outlook, the Summary by Copilot button sits at the top of the thread. It pulls out key points, and may add numbered links to the emails they came from."),
             dict(card=("Questions, not answers", "Ask what you still need to know before the meeting"),
                  say="Then I ask: what do I still need to find out before our meeting? List questions only, no suggestions about cover. That conversation is for me and Esther."),
             dict(card=("Draft the reply", "Book the meeting, set an agenda, keep your own voice"),
                  say="Then Copilot drafts a short reply booking the meeting, with a simple agenda. I make it shorter, change the tone so it sounds like me, and send it myself."),
         ]),
    dict(kind="cards", num="02", title="Tab 2: The fact-find",
         beats=[
             dict(say="Tab two: the fact-find meeting. I learn how the new salon will work: staff, equipment, opening hours, and what worries Esther most. I want to listen, not scribble."),
             dict(card=("Copilot in Teams", "Summarises the discussion and suggests action items"),
                  say="We meet on Teams, and I ask Esther first if I can transcribe it, following our firm's policy. Copilot can summarise who said what and suggest action items."),
             dict(card=("Check against your notes", "Fix anything missed before it goes on file"),
                  say="Then I check the summary against my own notes. Did it catch the second hydraulic table she's buying? Summaries miss things, and a fact-find with gaps is a problem."),
             dict(card=("Needs stay human", "Suitability and recommendations are your job"),
                  say="Deciding what suits Esther, and recommending anything, is regulated work for authorised, qualified people. AI tidies the notes. It does not do the thinking, and it does not advise."),
         ]),
    dict(kind="cards", num="03", title="Tab 3: Wording for Kit",
         beats=[
             dict(say="Tab three: the policy wording. Kit, our trainee account handler, answers Esther's day to day questions. He asks me how this insurer's business interruption section is laid out."),
             dict(card=("Chat with the document", "Copilot in Word summarises and shows where it looked"),
                  say="In Word, Copilot can summarise a document or answer questions about it, showing references to the parts it used. So Kit asks: where are the definitions and the exclusions?"),
             dict(card=("A map, not a verdict", "Internal training only, never a statement of cover"),
                  say="That gives Kit a map of the wording, for our own understanding inside the firm. It never goes to a client, and it never decides whether something is covered."),
             dict(card=("Back to the wording", "Every point is checked against the actual text"),
                  say="Then we open the real wording together and check every point. If an answer isn't in the document, Copilot may fill the gap from general knowledge. That's when it goes wrong."),
         ]),
    dict(kind="cards", num="04", title="Tab 4: Renewal season",
         beats=[
             dict(say="Tab four: renewal season. Esther's policy is one of dozens renewing in the same few weeks. The advice is mine, but the admin around it can be lighter."),
             dict(card=("What changed this year?", "Turn your file notes into a renewal checklist"),
                  say="I ask our approved assistant: from these file notes, list what has changed since last year, as questions to confirm. New salon, new staff, new equipment. Esther confirms each one."),
             dict(card=("Plain-English letters", "Clear, short, in a form the client understands"),
                  tts="In the U K, the F C A's Consumer Duty expects firms to give customers information they can understand. So I ask: rewrite my renewal letter in plain English, without jargon.",
                  say="In the UK, the FCA's Consumer Duty expects firms to give customers information they can understand. So I ask: rewrite my renewal letter in plain English, without jargon."),
             dict(card=("Your words, your advice", "AI never compares quotes or picks an insurer"),
                  say="But the substance of that letter is mine. AI does not compare quotes, choose an insurer, or decide what Esther buys. It only helps me say it clearly."),
         ]),
    dict(kind="cards", num="05", title="Tab 5: The claim call",
         beats=[
             dict(say="Tab five: the claim call. A pipe bursts overnight and floods the new salon. Esther rings me at eight in the morning, upset, with photos and a dozen questions."),
             dict(card=("Call notes into steps", "Turn rough notes into a clear list of next steps"),
                  say="After the call, I paste my rough notes into our approved assistant and ask: turn this into a calm list of next steps, and the facts the insurer will ask about."),
             dict(card=("Never promise an outcome", "The insurer decides the claim, not you, not AI"),
                  say="I check every line and remove anything that sounds like a promise. The insurer decides the claim, often helped by a loss adjuster. Neither AI nor I can say what will be paid."),
             dict(card=("A note for the team", "So nobody asks her to repeat it all"),
                  say="Then I ask for a short internal note for Kit. If Esther calls while I'm out, he knows what happened, and she doesn't have to tell the whole story again."),
         ]),
    dict(kind="cards", num="06", title="Tab 6: Care and complaints",
         beats=[
             dict(say="Tab six: care and complaints. Some clients are going through a hard time when they call, like Esther after the flood. Getting this right matters."),
             dict(card=("Customers in difficulty", "The FCA expects firms to note needs and act on them"),
                  tts="The F C A's guidance on vulnerable customers says staff should understand how their role affects fair treatment, and firms should record needs so people don't keep repeating them.",
                  say="The FCA's guidance on vulnerable customers says staff should understand how their role affects fair treatment, and firms should record needs so people don't keep repeating them."),
             dict(card=("Practise the hard call", "Role-play an upset caller with no real details"),
                  say="For training, I ask an assistant to play a made up, upset caller after a flood. Kit practises listening, slowing down, and saying I'll find out, instead of guessing."),
             dict(card=("Complaints follow the procedure", "AI can tidy the wording; your firm handles it"),
                  say="A complaint follows our firm's complaints procedure and the person responsible for it. AI may help tidy a letter's wording. It never decides whether a complaint is upheld."),
             dict(tip="In the US, rules come from your state insurance department. Know yours.",
                  say="In the United States, insurance is regulated state by state, so your rules come from your state's insurance department. Wherever you work, know your regulator's rules."),
         ]),
    dict(kind="cards", num="07", title="Tab 7: Learning and CPD",
         beats=[
             dict(say="Tab seven: learning. Brokers keep studying their whole career, for exams and professional development. Kit is starting his first qualification, and I'm brushing up on cyber cover."),
             dict(card=("ChatGPT study mode", "Guiding questions, step by step, then quizzes"),
                  tts="In Chat G P T, you can switch on study mode from the plus menu. Instead of handing over answers, it asks guiding questions, works step by step, and quizzes you.",
                  say="In ChatGPT, you can switch on study mode from the plus menu. Instead of handing over answers, it asks guiding questions, works step by step, and quizzes you."),
             dict(card=("Explain it back", "Teach the topic to the AI and ask what you missed"),
                  say="Kit's favourite prompt: I'll explain how an excess works, in my own words. Tell me what I got wrong or left out. It shows quickly what you really understand."),
             dict(card=("Check the source", "Course material and the regulator's site come first"),
                  say="But AI can be wrong and still sound sure, and rules differ between countries. Check answers against your official course material and your regulator's own website."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Finally, three rules for every broker and agent using AI. They protect your clients, your firm and your licence, whichever tools your firm uses today."),
             dict(card=("1   Advice stays licensed", "Recommendations and claims decisions stay with people"),
                  say="Rule one: advice stays with licensed, qualified people. AI never recommends cover, judges suitability, picks an insurer or decides a claim. It helps with the admin around them."),
             dict(card=("2   Client data, approved tools", "Personal details only where your firm allows"),
                  say="Rule two: client data goes only into tools your firm has approved. Know your firm's AI policy, leave out what you don't need, and never paste a client file into a free app."),
             dict(card=("3   The wording wins", "Check summaries against the policy and the rules"),
                  say="Rule three: the wording wins. Every summary, letter and note is checked against the actual policy and your regulator's rules. If your name is on it, read it first."),
         ]),
    dict(kind="title", title="Open one tab", year="",
         sub="Pick one idea from this video and try it this week.",
         beats=[
             dict(say="You don't need all seven tabs at once. Pick one, maybe the email summary or your renewal letters, try it this week with an approved tool, and build from there."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
