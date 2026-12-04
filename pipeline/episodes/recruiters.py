"""Episode: AI for Recruiters in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one requisition, walked across the recruiter's tracker board, column by column. Made-up in-house
#   recruiter Ravi works at a made-up regional bus company, Greenway Buses. The role: a workshop supervisor
#   for the main bus depot; the hiring manager is Joanne, the depot manager. Columns: intake, the ad,
#   sourcing, outreach, screening calls, the panel interview, and the decision and replies.
#   Different from hr.py (one role's whole lifecycle; Greenhouse job post and interview question
#   suggestions, LinkedIn Hiring Assistant, NYC bias audits, EU AI Act, Employee Self-Service, Google
#   Forms): here the recruiter's own desk work, with LinkedIn Recruiter AI-assisted search and messages,
#   Textio, Gem, Calendly and Metaview. No named laws; the script only says rules vary by place and to
#   ask the legal team. Also different from sales.py (one deal), job_seekers.py (30-day sprint),
#   job_interview.py (countdown) and plumbers/work_emails (clock times).
#   Scope (queue note): job ads, sourcing, candidate communication, interview prep. Fair hiring; AI never
#   ranks, rejects or decides; humans review every candidate against the same criteria; candidate data
#   only in approved tools; no legal advice. No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - LinkedIn Recruiter AI-Assisted Search ("Describe hiring needs in conversational language and get custom
#   search filters"; add a job description to the search bar) and AI-Assisted Messages (drafts personalised
#   InMails using the candidate's profile, your company and the job description):
#   https://business.linkedin.com/hire/ai-academy/ai-in-recruiting-tools-features
# - Textio Recruiting ("Generate optimized job posts from just a few details"; Gender meter: "shows you if
#   your language is skewed and how to fix it"):
#   https://textio.com/products/recruiting
# - Gem: AI Custom Token suggests a personalised sentence from the candidate's profile; each recipient's
#   message must be reviewed before sending. Gem AI sourcing gives match scores (mentioned only as "some
#   tools add match scores", treated as hints):
#   https://help.gem.com/external/gem-ai-features-overview
#   https://www.gem.com/product/ai-sourcing  (recruiter reviews and approves each message)
# - Calendly Collective event types ("show only the times when all selected hosts are available"; every
#   host is added to the invite; invitees need no account):
#   https://calendly.com/help/multi-person-scheduling-options-for-your-organization
# - Metaview: AI notetaker that records, transcribes and summarises interviews into structured notes;
#   "Configure candidate opt-out language per jurisdiction":
#   https://www.metaview.ai/interview-notes
# - Claude: named only as a general assistant Greenway has approved; no feature claims. https://claude.ai

CHANNEL = "AI for Every Job"
PRESENTER = "recruiter"
VOICE = "am_michael"
EPISODE = "AI for Recruiters in 2026"

SCENES = [
    dict(kind="title", title="AI for Recruiters", year="2026",
         sub="One requisition, column by column.",
         beats=[
             dict(say="Hi, I'm Ravi. I'm the in-house recruiter at Greenway Buses, a made-up regional bus company. I hire everyone from drivers to engineers, often a dozen roles at once."),
             dict(say="Today I'll open my tracker on one role, a depot workshop supervisor, and walk it column by column, from the intake call to the offer."),
             dict(tts="One promise first. A I drafts, searches and tidies up. It never ranks, rejects or chooses anyone. People do, against the same criteria. And this isn't legal advice.",
                  say="One promise first. AI drafts, searches and tidies up. It never ranks, rejects or chooses anyone. People do, against the same criteria. And this isn't legal advice."),
         ]),
    dict(kind="cards", num="01", title="Intake: the real brief",
         beats=[
             dict(say="It starts with Joanne, the depot manager. Her supervisor retires in the spring. We talk for twenty minutes, and my notes are a mess of half sentences."),
             dict(card=("Notes into a brief", "Messy call notes in; must-haves and open questions out"),
                  say="I paste my notes into Claude, which Greenway has approved, and ask: turn these into a one page brief: must haves, nice to haves, and questions I forgot."),
             dict(card=("Test every must-have", "Ask what each requirement is used for in month one"),
                  say="Then: for each must have, what would this person do with it in month one? Two requirements had no good answer. Joanne and I dropped them together."),
             dict(card=("Four criteria, signed off", "Joanne approves them before the ad goes live"),
                  say="Before the ad goes anywhere, Joanne and I sign off four criteria: leading a team, safety habits, fault finding, and planning work. Everyone is measured on exactly these."),
         ]),
    dict(kind="cards", num="02", title="Draft: the job ad",
         beats=[
             dict(say="Column two: the ad. Our old ads read like contracts. Mechanics skim ads on a phone at break, so this one has to be short, clear and honest."),
             dict(card=("Textio", "Drafts a job post from a few details, flags skewed wording"),
                  tts="Some recruiting teams use Tex tee oh. It can draft a job post from a few details, and its gender meter shows if your wording is skewed, and how to fix it.",
                  say="Some recruiting teams use Textio. It can draft a job post from a few details, and its gender meter shows if your wording is skewed, and how to fix it."),
             dict(card=("A day in the job", "Real shifts, tools and team, not slogans"),
                  say="With any assistant, try: using only this brief, describe a normal shift for this supervisor, with the real hours. Candidates want to picture the job, not read slogans."),
             dict(card=("Read it as an outsider", "Ask what would confuse someone from another industry"),
                  say="Then ask: what would confuse an engineer from a lorry fleet or a rail depot? It spotted three bits of internal jargon. They're gone, and the ad is clearer."),
         ]),
    dict(kind="cards", num="03", title="Source: the search",
         beats=[
             dict(tts="Column three: sourcing. Good supervisors rarely apply. They're too busy running workshops. So I go looking for them, and this is where A I saves me the most typing.",
                  say="Column three: sourcing. Good supervisors rarely apply. They're too busy running workshops. So I go looking for them, and this is where AI saves me the most typing."),
             dict(card=("LinkedIn Recruiter", "AI-assisted search: describe the role in plain words"),
                  tts="In LinkedIn Recruiter, A I assisted search lets me describe the role in everyday language, or paste the job description, and turns it into search filters I can adjust.",
                  say="In LinkedIn Recruiter, AI assisted search lets me describe the role in everyday language, or paste the job description, and turns it into search filters I can adjust."),
             dict(card=("Boolean, explained", "Ask for the search string, and what each part does"),
                  say="For job boards, I ask an assistant: write a boolean string for bus workshop supervisors, and explain each part. If I can't explain it, I don't run it."),
             dict(card=("Scores are only hints", "Search on skills; read every profile the same way"),
                  say="Some tools add match scores. They're only hints, nothing more. I search on skills and experience, and read every profile against the same four criteria."),
             dict(tip="Rules on AI in hiring vary by place. Check with your legal team first.",
                  tts="One caution. Rules on A I in hiring differ between countries, states and cities. Before your team adds any A I tool to hiring, check with your legal team.",
                  say="One caution. Rules on AI in hiring differ between countries, states and cities. Before your team adds any AI tool to hiring, check with your legal team."),
         ]),
    dict(kind="cards", num="04", title="Reach out: one by one",
         beats=[
             dict(tts="Column four: outreach. Candidates spot a mass message in a second. One thoughtful note beats fifty copies, so A I drafts, and I make every single message genuinely personal.",
                  say="Column four: outreach. Candidates spot a mass message in a second. One thoughtful note beats fifty copies, so AI drafts, and I make every single message genuinely personal."),
             dict(card=("AI-assisted messages", "LinkedIn Recruiter drafts an InMail from profile and job"),
                  tts="LinkedIn Recruiter's A I assisted messages draft an In Mail using the candidate's profile, your company and the job description. I rewrite the opening in my own voice, every time.",
                  say="LinkedIn Recruiter's AI assisted messages draft an InMail using the candidate's profile, your company and the job description. I rewrite the opening in my own voice, every time."),
             dict(card=("Gem", "Suggests a personal line; each message is reviewed first"),
                  tts="Our sister company uses Gem. Its A I can suggest a personal sentence from someone's profile, and Gem requires the recruiter to review each message before it goes out.",
                  say="Our sister company uses Gem. Its AI can suggest a personal sentence from someone's profile, and Gem requires the recruiter to review each message before it goes out."),
             dict(card=("Follow up once, kindly", "One short nudge, with an easy way to say no"),
                  say="My follow up prompt: write a two line nudge, friendly, no guilt, and make it easy to say not now. One follow up, then I leave people alone."),
         ]),
    dict(kind="cards", num="05", title="Screen: same questions",
         beats=[
             dict(say="Column five: screening calls. I speak to nine people this week. Fairness starts here: same questions, same order, same notes, whether I liked their profile or not."),
             dict(card=("One question set", "Two questions per criterion, asked of every candidate"),
                  say="I ask an assistant: for each of our four criteria, write two open questions for a phone screen, plus a follow up asking for a real example."),
             dict(card=("A candidate FAQ", "Shifts, process and timings, checked by HR before use"),
                  tts="Candidates ask questions too: shifts, parking, how long the process takes. I draft a short F A Q from our approved policies, and H R checks it before I use it.",
                  say="Candidates ask questions too: shifts, parking, how long the process takes. I draft a short FAQ from our approved policies, and HR checks it before I use it."),
             dict(card=("Data stays in the ATS", "No CVs or call notes in unapproved tools"),
                  tts="Candidate data stays in our applicant tracking system. I never paste a C V into a personal chatbot. And no tool decides who moves forward. Joanne and I do.",
                  say="Candidate data stays in our applicant tracking system. I never paste a CV into a personal chatbot. And no tool decides who moves forward. Joanne and I do."),
             dict(tip="AI never rejects anyone. A person reviews every candidate on the same criteria.",
                  say="So, to be crystal clear: no tool rejects anyone here. A person reviews every single candidate, against the same four criteria, and can explain each decision."),
         ]),
    dict(kind="cards", num="06", title="Panel: kits and notes",
         beats=[
             dict(say="Column six: the panel interview. Four candidates, three busy interviewers, and a depot that never stops. Scheduling used to eat my whole Thursday. Not any more."),
             dict(card=("Calendly", "Collective events show only times when all hosts are free"),
                  say="With Calendly, a collective event type shows only the times when all selected hosts are available. Candidates pick a slot, and every panel member gets the invite."),
             dict(card=("An interview kit", "Who asks what, timings, and topics never to raise"),
                  say="I ask an assistant to build an interview kit: who asks which question, timings, and topics interviewers must never raise, like family plans or age. Joanne edits it."),
             dict(card=("Metaview", "Records interviews and turns them into structured notes"),
                  tts="Some teams use Metaview, an A I note taker that records, transcribes and summarises interviews into structured notes. Interviewers can watch the person, not their keyboard.",
                  say="Some teams use Metaview, an AI note taker that records, transcribes and summarises interviews into structured notes. Interviewers can watch the person, not their keyboard."),
             dict(tip="Tell candidates before you record, offer an opt-out, and check local rules.",
                  say="But recording needs care. Tell candidates beforehand, offer a real opt out, and check local rules. Metaview lets teams set opt out wording by location."),
         ]),
    dict(kind="cards", num="07", title="Close: offer and replies",
         beats=[
             dict(say="Last column: the decision, and the replies. This is where candidates remember you, whether they got the job or not. Good recruiters close every loop, kindly."),
             dict(card=("Debrief on evidence", "Notes grouped by criterion; the panel decides"),
                  tts="Before the debrief, I ask: group each interviewer's notes under our four criteria, quoting the evidence. The panel discusses and decides. Nobody asks the A I who should win.",
                  say="Before the debrief, I ask: group each interviewer's notes under our four criteria, quoting the evidence. The panel discusses and decides. Nobody asks the AI who should win."),
             dict(card=("Offer call talking points", "A clear call plan; pay and terms come from HR"),
                  tts="For the offer, I ask for talking points: start date, the first week, and next steps. Pay and contract details come only from H R and the approved letter.",
                  say="For the offer, I ask for talking points: start date, the first week, and next steps. Pay and contract details come only from HR and the approved letter."),
             dict(card=("Useful, kind rejections", "One real strength and one area to grow, from your notes"),
                  say="For the finalists who missed out: write a warm, honest message with one strength and one area to grow, from my notes only. Then I phone them myself."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Seven columns, one new supervisor, and a lot of messages. Underneath all of it sit three rules. They hold whichever tools your company chooses. Here they are."),
             dict(card=("1   People make the call", "AI never ranks, rejects or chooses a candidate"),
                  tts="Rule one: people make the call. A I can draft, search and summarise. Every decision about a candidate belongs to a named person who can explain it.",
                  say="Rule one: people make the call. AI can draft, search and summarise. Every decision about a candidate belongs to a named person who can explain it."),
             dict(card=("2   Same bar for everyone", "Agreed, job-related criteria for every candidate"),
                  tts="Rule two: the same bar for everyone. Agree job related criteria first, apply them to everyone, and watch A I output for bias. Unsure of the rules? Ask legal.",
                  say="Rule two: the same bar for everyone. Agree job related criteria first, apply them to everyone, and watch AI output for bias. Unsure of the rules? Ask legal."),
             dict(card=("3   Guard candidate data", "Approved tools only, and tell people when you record"),
                  tts="Rule three: guard candidate data. C Vs, notes and recordings live only in approved tools. Tell candidates how their information is used, and follow your retention policy.",
                  say="Rule three: guard candidate data. CVs, notes and recordings live only in approved tools. Tell candidates how their information is used, and follow your retention policy."),
         ]),
    dict(kind="title", title="Start with one column", year="",
         sub="Pick one step from this hire and try it this week.",
         beats=[
             dict(say="You don't need all of this on Monday. Pick one column, maybe the intake brief or a follow up message, try it this week, and keep what works."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
