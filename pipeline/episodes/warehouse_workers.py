"""Episode: AI for Warehouse Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "one early shift, clocked in to clocked out". Made-up acting team leader Andrei (late thirties,
#   presenter, told first person, moved from Romania years ago) at a made-up distribution warehouse,
#   Wrenfold Distribution. Scene titles are clock times on one 06:00-14:00 early shift, and every AI moment
#   happens off the floor: in the shift office before clock-in, in the break room, or at home (site rule:
#   phones in lockers on the floor; sign on the break room wall). Chapters: 05:40 reading a new tote-labelling
#   procedure in Copilot Chat (official text wins, questions to the shift manager); 06:00 briefing in plain
#   English for new starter Tiago, a few everyday sentences in Google Translate, safety only from the site's
#   own induction; 09:00 a two-language WMS/scanner word list checked against the site's training pack;
#   10:20 a near miss written up in the employer's system from his own facts, nothing added; 11:30 a shift
#   swap message sent through the rota process; 12:15 cycle-count spreadsheet (difference column, COUNTIF);
#   13:40 handover in the site template, AI only asked "what would the next shift still need to know?", then
#   face to face; 14:00 clocked out: team leading course study (ChatGPT study mode, Gemini Notebook quizzes)
#   and interview practice. Eight card scenes.
#   Different from logistics.py (one parcel's journey; handover "done / still waiting / watch out", Translate
#   conversation mode and camera, scanner manual quick-start, Onfleet): here it is one worker's clock, not a
#   parcel's route; no conversation mode or camera; handover is a gap check on the site's own template.
#   Different from retail_workers.py (customer questions heard on a shop shift) and security_officers.py
#   (checkpoints of a night patrol).
#   Name check (2026-12-11): web searches for "Wrenfold" and "Wrenfold" distribution / warehouse / logistics
#   found no company, warehouse or place of that name (only unrelated Wrenfolk Ceramics, Wrenbury, Wrenwall).
#   "Tallowmere" was considered and dropped (it is the name of a video game). Andrei, Tiago, Rita, Shona,
#   Kerry and Wrenfold: not used in pipeline/episodes or log.md (grep, 2026-12-11).
#   Scope (queue note): workflow, handovers, learning and safety paperwork only. No AI advice on operating
#   equipment, lifting or safety procedures: safety rules and equipment training come from the employer and
#   official sources (HSE, OSHA named only as where rules come from). Near-miss write-up uses only the
#   worker's own facts, in the employer's system. No colleagues' personal data in AI tools; company-approved
#   tools first. No prices, statistics or percentages. No medical, legal or financial advice.
#
# Claims and where they were verified (vendor and official sites, checked 2026-12-11):
# - Microsoft Copilot Chat: "Message Copilot" box, plus icon > "Upload images and files"; "You can upload
#   multiple images and files to Copilot Chat from your device":
#   https://support.microsoft.com/en-au/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts
# - Google Translate typed text: pick languages, type a complete sentence; "tap Listen" to hear it read aloud:
#   https://support.google.com/translate/answer/6142478
# - Excel COUNTIF: "count the number of cells that meet a criterion", COUNTIF(range, criteria), example with
#   "<>" (not equal to): https://support.microsoft.com/en-us/office/countif-function-e0de10c6-f885-4e71-abb4-1f464816df34
# - ChatGPT study mode: guiding questions, hints, checks understanding, quizzes, can use uploaded notes;
#   "can make mistakes"; graded work should follow your institution's AI policy:
#   https://help.openai.com/en/articles/11780217-chatgpt-study-mode
# - Gemini Notebook (renamed from NotebookLM, 16 July 2026):
#   https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
#   Studio panel > Flashcards or Quizzes, built from your sources:
#   https://support.google.com/gemininotebook/answer/16958963
# - HSE: "Britain's national regulator for workplace health and safety":
#   https://www.gov.uk/government/organisations/health-and-safety-executive/about
# - OSHA: mission "to ensure America's workers have safe and healthful working conditions", by "setting and
#   enforcing standards": https://osha.gov/aboutosha

CHANNEL = "AI for Every Job"
PRESENTER = "warehouse_worker"
VOICE = "am_michael"
EPISODE = "AI for Warehouse Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Warehouse Workers", year="2026",
         sub="One early shift, clocked in to clocked out.",
         beats=[
             dict(say="Warehouse work is physical, but it also comes with words: procedures, handovers, counts, reports and rotas. AI can't lift a box, but it can help with those."),
             dict(say="I'm Andrei, acting team leader on the early shift at Wrenfold Distribution, a made up warehouse. Let's follow one shift together, clocked in to clocked out."),
             dict(say="First, the rule on our break room wall: phones stay in lockers on the floor. Every AI moment today happens on a break, in the office, or at home."),
         ]),
    dict(kind="cards", num="01", title="05:40 Before clock-in",
         beats=[
             dict(say="Five forty, before clock in. There's a new eight page procedure for labelling totes, and I brief the team at six. So I read it in the office."),
             # source: https://support.microsoft.com/en-au/microsoft-365-copilot/add-content-to-microsoft-365-copilot-chat-prompts
             dict(card=("Microsoft Copilot Chat", "Our approved assistant: upload the document, then ask"),
                  say="Our approved assistant is Microsoft Copilot Chat. I uploaded the old and new versions and asked: what changes for pickers? List each change with its page number."),
             dict(card=("The official text wins", "Check every point against the page it came from"),
                  say="Then I opened each page it pointed to and read the real wording. A summary can drop a step. If they disagree, the procedure wins."),
             dict(card=("Questions go to Shona", "Anything unclear goes to the shift manager, not the bot"),
                  say="Two points still didn't make sense, so I wrote them down for Shona, our shift manager. The procedure belongs to the site, and so do the answers."),
         ]),
    dict(kind="cards", num="02", title="06:00 The briefing",
         beats=[
             dict(say="Six o'clock, the team briefing. We have a new starter, Tiago, from Portugal. His English improves every week, but fast warehouse talk at six is hard."),
             dict(card=("Plain English first", "Short sentences, no slang, one idea per line"),
                  say="Earlier I had asked Copilot Chat: rewrite my briefing notes in short, plain sentences, no slang, one idea per line. That helps everyone, not just Tiago."),
             # source: https://support.google.com/translate/answer/6142478
             dict(card=("Google Translate, typed", "Type full sentences; tap Listen to hear them aloud"),
                  say="Afterwards, in the office with Tiago, I typed a few everyday sentences into Google Translate, like when breaks are. Tap Listen, and it reads the Portuguese aloud."),
             dict(card=("Safety stays official", "The site's own induction, trainers and checked translations"),
                  say="But never safety. Safety rules and equipment training come only from Wrenfold's induction and trainers. Rita, who speaks Portuguese, checks anything important. Translation apps make mistakes."),
         ]),
    dict(kind="cards", num="03", title="09:00 What's a short pick?",
         beats=[
             dict(tts="Nine o'clock, first break. Tiago asked what a short pick is. Our W M S, the warehouse management system, is full of words like that. So we made a list.",
                  say="Nine o'clock, first break. Tiago asked what a short pick is. Our WMS, the warehouse management system, is full of words like that. So we made a list."),
             dict(card=("Ask for plain meanings", "Short pick, replen, putaway, pick face, one line each"),
                  tts="In the break room I asked an assistant like Chat G P T: explain these warehouse terms in simple English, one line each: short pick, replen, putaway, pick face.",
                  say="In the break room I asked an assistant like ChatGPT: explain these warehouse terms in simple English, one line each: short pick, replen, putaway, pick face."),
             dict(card=("Our site's meaning wins", "Every system uses words a little differently"),
                  say="Then we checked each line against Wrenfold's training pack. Every system uses words differently, and an assistant only knows the general meaning. Where they differ, our pack wins."),
             dict(card=("Two languages, one check", "Add a Portuguese column, then a fluent colleague checks"),
                  say="I asked it to add a Portuguese column. Rita checked it over lunch and fixed two words. With Shona's OK, it hangs by the scanner chargers."),
         ]),
    dict(kind="cards", num="04", title="10:20 A near miss",
         beats=[
             dict(say="Ten twenty. A pallet shifted on a shelf as someone walked past. Nobody was hurt. I followed the steps we're trained in, and told Shona straight away."),
             # source: https://www.gov.uk/government/organisations/health-and-safety-executive/about
             # source: https://osha.gov/aboutosha
             dict(card=("Report it the site's way", "Your employer's system and process come first"),
                  tts="Near misses go into Wrenfold's own system, as we're trained. Safety rules come from your employer and official bodies like H S E in Britain or Osha in the U S.",
                  say="Near misses go into Wrenfold's own system, as we're trained. Safety rules come from your employer and official bodies like HSE in Britain or OSHA in the US."),
             dict(card=("My facts, clearer words", "Your notes in; ask for clear sentences, nothing added"),
                  say="In the office I wrote my notes first: time, place, what I saw, what I did. Then I asked Copilot Chat: tidy this, add nothing, and list what's missing."),
             dict(card=("No guesses, no names", "Never let it invent details or suggest a cause"),
                  say="I read every line before typing it into our system. AI must never invent details or guess a cause. And colleagues' names stay out of the chat."),
         ]),
    dict(kind="cards", num="05", title="11:30 Lunch: a swap",
         beats=[
             dict(say="Eleven thirty, lunch. My daughter has a school concert on Saturday, and I'm on the rota. I needed a swap, and a message that wasn't a demand."),
             dict(card=("Draft the swap message", "Which shift, what you'd take instead, a polite ask"),
                  say="I asked an assistant: write a short, friendly message asking to swap my Saturday early for any late shift next week, with a reply date."),
             dict(card=("Follow the swap process", "Rota app or form; the manager approves"),
                  say="Then I sent it the Wrenfold way, through our rota app, so Shona could approve it. A friendly message helps, but the manager signs off every swap."),
             dict(card=("Keep others' details out", "No colleagues' names, numbers or reasons in AI tools"),
                  say="Never paste in colleagues' names, phone numbers, or why someone needs time off, especially health reasons. That stays out of AI tools, approved or not."),
         ]),
    dict(kind="cards", num="06", title="12:15 The cycle count",
         beats=[
             dict(say="Twelve fifteen, office, this morning's cycle count. One column for what the system says, one for what we counted. I wanted differences to jump out."),
             dict(card=("Ask for the formula", "Counted minus system, row by row, explained simply"),
                  say="I asked Copilot Chat: in Excel, column B is system stock, column C is our count. Give me a formula for the difference, explained simply."),
             # source: https://support.microsoft.com/en-us/office/countif-function-e0de10c6-f885-4e71-abb4-1f464816df34
             dict(card=("COUNTIF the mismatches", "Count the rows where the difference isn't zero"),
                  tts="Then: how many rows don't match? It suggested count if, which counts cells meeting a condition, here not equal to zero. I checked a few rows by hand.",
                  say="Then: how many rows don't match? It suggested COUNTIF, which counts cells meeting a condition, here not equal to zero. I checked a few rows by hand."),
             dict(card=("The system is the record", "Recounts and adjustments follow the site process"),
                  say="The spreadsheet only shows where to look. Recounts and stock adjustments follow Wrenfold's process, through the inventory team and in the system itself, never through a chatbot."),
         ]),
    dict(kind="cards", num="07", title="13:40 Handing over",
         beats=[
             dict(say="One forty, twenty minutes to go. Kerry runs the late shift and needs to know what's half finished. I fill in Wrenfold's own handover template first."),
             dict(card=("Read it as Kerry would", "Ask: what would the next shift still need to know?"),
                  say="Then I paste it into Copilot Chat and ask: imagine you're the late shift team leader. What questions would you still have after reading this?"),
             dict(card=("Fill the gaps yourself", "The answers come from you, not the assistant"),
                  say="It might ask which aisles still need counting, or whether the late trailer arrived. I add those answers myself. It spots gaps; it doesn't know the facts."),
             dict(card=("Then say it face to face", "Five minutes in person catches what notes miss"),
                  say="Last, I walk Kerry through it in person, near miss included. Notes get skimmed at shift change. Five minutes face to face catches what the page misses."),
         ]),
    dict(kind="cards", num="08", title="14:00 Clocked out",
         beats=[
             dict(say="Two o'clock, clocked out. The team leader job is advertised next month, and I'm doing a team leading course. So at home, AI becomes my study partner."),
             # source: https://help.openai.com/en/articles/11780217-chatgpt-study-mode
             dict(card=("ChatGPT study mode", "Guiding questions and hints, not just answers"),
                  tts="Chat G P T has study mode. Instead of just giving answers, it asks guiding questions, gives hints and checks what I understood. It can make mistakes, so my course materials decide.",
                  say="ChatGPT has study mode. Instead of just giving answers, it asks guiding questions, gives hints and checks what I understood. It can make mistakes, so my course materials decide."),
             # source: https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html
             # source: https://support.google.com/gemininotebook/answer/16958963
             dict(card=("Gemini Notebook", "Flashcards and quizzes from the course materials"),
                  tts="I also add the official course materials to Gemini Notebook, which used to be called Notebook L M. In the Studio panel, it makes flashcards and quizzes from those sources.",
                  say="I also add the official course materials to Gemini Notebook, which used to be called NotebookLM. In the Studio panel, it makes flashcards and quizzes from those sources."),
             dict(card=("Practise the interview", "Real examples from your own shifts, out loud"),
                  say="For the interview, I ask for ten likely team leader questions, then answer aloud with real examples, like this morning's briefing. My coursework, though, I write myself."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="That's one shift, clocked in to clocked out. Here are three rules from our break room wall, for any warehouse and whichever AI tool you use."),
             dict(card=("1   Phones away on the floor", "Breaks, office or home, as your site rules allow"),
                  say="Rule one: phones away on the floor. No phone or AI while operating equipment or working the aisles. Breaks, office or home only, as your site allows."),
             # source: https://www.gov.uk/government/organisations/health-and-safety-executive/about
             # source: https://osha.gov/aboutosha
             dict(card=("2   Safety comes from the site", "Equipment, lifting, procedures: employer and officials"),
                  tts="Rule two: safety comes from the site. Equipment training, lifting and safety procedures come from your employer, your trainers and bodies like H S E or Osha. Never from AI.",
                  say="Rule two: safety comes from the site. Equipment training, lifting and safety procedures come from your employer, your trainers and bodies like HSE or OSHA. Never from AI."),
             dict(card=("3   Approved tools, no names", "Keep colleagues' details out; check every word"),
                  say="Rule three: approved tools first, and keep colleagues' personal details out. Read everything before it goes anywhere. Your name is on the report, the message and the handover."),
         ]),
    dict(kind="title", title="Start with one break", year="",
         sub="Pick one moment from this shift and try it this week.",
         beats=[
             dict(say="Start small. Pick one moment, maybe the word list or the handover check, and try it on your next break. Off the floor, of course."),
             dict(say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do. Subscribe, and comment which job we should cover next."),
         ]),
]
