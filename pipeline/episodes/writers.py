"""Episode: AI for Writers and Authors in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: 'the life of one book, from spark to shelf'. Made-up novelist Daniel follows his made-up novel
#   The Last Night Train (one night on a 1954 sleeper train crossing the mountains) through research,
#   outline, the human-only first draft, feedback, the pitch packet, the business desk and launch week.
#   Scope (queue note): research, outlining, revision feedback, admin and marketing. The prose stays the
#   writer's own; disclose where required; no legal or copyright advice (agent, publisher, society of authors).
#   No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Google Gemini Notebook (renamed from NotebookLM, July 2026:
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/): chat answers use your uploaded sources and cite direct quotes from them; hover or
#   click a citation to see the quote in context.
#   https://support.google.com/notebooklm/answer/16179559?hl=en
# - Otter: upload previously recorded audio (MP3) for transcription, with timestamps and speaker labels
#   (importing is a Pro/Business/Enterprise feature, also during a trial; script makes no plan claim).
#   https://otter.ai/blog/how-to-convert-mp3-to-text
# - Claude Projects: self-contained workspaces with their own chat history and knowledge base (upload
#   documents) and project instructions; available to all users including free accounts.
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - ProWritingAid Manuscript Analysis: feedback on the entire manuscript covering plot and structure,
#   characters and setting; flags plot holes and inconsistencies; links to exact text locations so the
#   writer edits. https://help.prowritingaid.com/article/318-what-is-manuscript-analysis
# - Amazon KDP content guidelines: publishers must inform KDP of AI-generated content (text, images or
#   translations) when publishing or republishing; AI-generated still applies after substantial edits;
#   AI-assisted content (your own work edited, refined, error-checked with AI) need not be disclosed.
#   https://kdp.amazon.com/en_US/help/topic/G200672390
# - Canva Magic Write: first drafts and captions for social media, rewrite/shorten; free plan with usage
#   limits. https://www.canva.com/features/ai-writing-assistant/
#   Canva book cover / promotional design templates: https://www.canva.com/create/book-covers/
# - ChatGPT / Claude used only as general assistants (questions, options, critique of the writer's own
#   text); no specific feature claims.

CHANNEL = "AI for Every Job"
PRESENTER = "writer"
VOICE = "am_michael"
EPISODE = "AI for Writers and Authors in 2026"

SCENES = [
    dict(kind="title", title="AI for Writers and Authors", year="2026",
         sub="Spark. Research. Outline. Feedback. Pitch. Launch.",
         beats=[
             dict(say="I'm Daniel, a novelist I made up for this video. My book is The Last Night Train, about one sleeper train crossing the mountains in nineteen fifty-four."),
             dict(say="Today we follow that one book from spark to shelf: research, outline, the draft, feedback, the pitch, the business desk and launch week. Real tools and prompts."),
             dict(tts="And one promise up front. The sentences stay mine. A I helps around the writing, never inside it. Your voice is what readers can't get anywhere else.",
                  say="And one promise up front. The sentences stay mine. AI helps around the writing, never inside it. Your voice is what readers can't get anywhere else."),
         ]),
    dict(kind="cards", num="01", title="A spark and a stack",
         beats=[
             dict(say="It started with an old railway timetable from a junk shop. Before writing, I need that world: the carriages, the jobs, the way people spoke."),
             dict(card=("Gemini Notebook", "Ask questions of your own sources, with citations"),
                  tts="Gemini Notebook, formerly Notebook L M, works from sources I upload, like timetables and archive notes. Its answers cite quotes from those sources, so I can check each one.",
                  say="Gemini Notebook, formerly NotebookLM, works from sources I upload, like timetables and archive notes. Its answers cite quotes from those sources, so I can check each one."),
             dict(card=("Otter", "Transcribe a recorded interview, with speaker labels"),
                  say="I interviewed a retired sleeping car attendant, with his permission. Otter can transcribe an uploaded recording with speaker labels, so I can search his stories instead of replaying them."),
             dict(card=("Leads, not facts", "Ask what to look up and where, not what is true"),
                  tts="With Chat G P T or Claude, I ask for leads, not facts. For example: which records might show how a nineteen fifties sleeper train was staffed, and where are they kept?",
                  say="With ChatGPT or Claude, I ask for leads, not facts. For example: which records might show how a nineteen fifties sleeper train was staffed, and where are they kept?"),
             dict(tip="AI can invent facts and quotes. Check every one against a real source.",
                  say="The honest limit: assistants can invent dates, names, and quotes that sound perfect. So every fact goes back to a real source before it reaches my book."),
         ]),
    dict(kind="cards", num="02", title="Mapping the journey",
         beats=[
             dict(tts="Next, the outline. Some writers plan everything, some nothing. I plan enough to know where the train is going, and A I makes a useful sparring partner.",
                  say="Next, the outline. Some writers plan everything, some nothing. I plan enough to know where the train is going, and AI makes a useful sparring partner."),
             dict(card=("Claude Projects", "One workspace for your notes, with your own instructions"),
                  say="I keep a Claude Project for the book, with my character notes and research uploaded. Its instructions say: never write prose for me, only ask questions and offer options."),
             dict(card=("Options, then you choose", "Five ways the middle could turn. You pick."),
                  say="Then I ask: give me five ways the middle could turn, one line each. Most are wrong for my book, but a wrong idea often points to the right one."),
             dict(card=("Timeline check", "Does the plan fit a single night's journey?"),
                  say="The novel happens in one night, so timing matters. I paste my scene list and ask: where does this timeline break, and which scenes couldn't happen in this order?"),
         ]),
    dict(kind="cards", num="03", title="The draft stays mine",
         beats=[
             dict(tts="Now the messy first draft, and here A I stays out completely. The draft is where I discover what the book is about, and nobody can do that for me.",
                  say="Now the messy first draft, and here AI stays out completely. The draft is where I discover what the book is about, and nobody can do that for me."),
             dict(card=("Write it badly, yourself", "Rough sentences are still your sentences"),
                  say="My first draft is clumsy, and that's fine. Clumsy sentences are still mine. If a machine writes them, the book starts to sound like everybody else's."),
             dict(card=("Questions, not paragraphs", "Stuck? Ask what to ask yourself"),
                  say="When I'm stuck, I don't ask for text. I ask: here is my scene summary, what questions should I ask myself about what the attendant wants here?"),
             dict(card=("Quick period checks", "Ask where to look, then confirm in your sources"),
                  say="For small period details, like how sleeping berths were booked, I ask where to look. Then I confirm it in my own sources before it goes in."),
         ]),
    dict(kind="cards", num="04", title="Readers before readers",
         beats=[
             dict(tts="Draft finished. Before my human beta readers see it, I want the obvious problems gone. A I can be a patient first reader, if it gives feedback, not rewrites.",
                  say="Draft finished. Before my human beta readers see it, I want the obvious problems gone. AI can be a patient first reader, if it gives feedback, not rewrites."),
             dict(card=("ProWritingAid", "Manuscript Analysis: plot, characters, setting"),
                  tts="Pro Writing Aid offers Manuscript Analysis. It gives feedback on a whole manuscript, covering plot, characters, and setting, and links to the exact passages, so I make the changes.",
                  say="ProWritingAid offers Manuscript Analysis. It gives feedback on a whole manuscript, covering plot, characters, and setting, and links to the exact passages, so I make the changes."),
             dict(card=("Reader-style questions", "Where did you get bored? What confused you?"),
                  say="I also ask an assistant to answer like a reader: where did you lose interest, what confused you, and which character did you stop believing? No suggested sentences."),
             dict(card=("Continuity hunt", "Names, ages, carriages and times, by chapter"),
                  say="Then a continuity hunt: list every mention of the guard's name, his age, and the carriage he works in, with chapter numbers. It catches slips I miss."),
             dict(tip="Read each tool's data terms. Never paste other people's unpublished work.",
                  say="Before uploading a manuscript, read the tool's data terms. And never paste a friend's chapters, a client's book, or anything confidential into a tool that doesn't allow it."),
         ]),
    dict(kind="cards", num="05", title="The pitch packet",
         beats=[
             dict(say="The book is revised. Now I need an agent: a synopsis, a query letter, and a one line pitch. They can feel harder than the novel."),
             dict(card=("Synopsis skeleton", "A plain summary that you rewrite in your voice"),
                  say="I paste my chapter summaries and ask: turn this into a one page synopsis, in present tense, including the ending. Then I rewrite it in my voice."),
             dict(card=("Query letter critique", "Your draft first. Then ask what is vague or long."),
                  say="For the query letter, I write my draft first, then ask: what is vague, what is too long, and does the opening make an agent read on?"),
             dict(card=("Pitch line options", "Ten one-liners to find the hook, then rewrite"),
                  say="For the one line pitch, I ask for ten options. I dislike most of them, but together they show me the real hook of my book."),
         ]),
    dict(kind="cards", num="06", title="The business desk",
         beats=[
             dict(tts="Writing is also a small business: submissions, deadlines, contracts, and invoices. A I won't run it for you, but it can keep the desk tidy and the questions clear.",
                  say="Writing is also a small business: submissions, deadlines, contracts, and invoices. AI won't run it for you, but it can keep the desk tidy and the questions clear."),
             dict(card=("Submissions tracker", "Agent, date sent, request, reply, follow-up"),
                  say="I asked for a spreadsheet layout to track submissions: the agent, date sent, what they asked for, the reply, and when to follow up. Now nothing slips through."),
             dict(card=("Check the rules first", "Publishers and competitions set their own AI rules"),
                  tts="Publishers, magazines, and competitions can have their own rules about A I use. I read each set of guidelines and my contract, and ask when I'm unsure.",
                  say="Publishers, magazines, and competitions can have their own rules about AI use. I read each set of guidelines and my contract, and ask when I'm unsure."),
             dict(card=("KDP disclosure", "Amazon asks you to inform it of AI-generated content"),
                  tts="If you self-publish with Amazon K D P, it asks you to inform it of A I generated text, images, or translations. Its guidelines say A I assisted editing of your own work doesn't need disclosing.",
                  say="If you self-publish with Amazon KDP, it asks you to inform it of AI-generated text, images, or translations. Its guidelines say AI-assisted editing of your own work doesn't need disclosing."),
             dict(tip="Contracts, rights, copyright: ask your agent, publisher or a society of authors.",
                  say="And no legal advice here, from me or from a chatbot. For contracts, rights, and copyright questions, talk to your agent, your publisher, or a society of authors."),
         ]),
    dict(kind="cards", num="07", title="Launch week",
         beats=[
             dict(tts="Finally, the book is out, and readers need to hear about it. Marketing doesn't come naturally to most writers, so this is where A I can save real time.",
                  say="Finally, the book is out, and readers need to hear about it. Marketing doesn't come naturally to most writers, so this is where AI can save real time."),
             dict(card=("Blurb variations", "Back-cover versions to compare and rewrite"),
                  say="I give the assistant my own blurb and ask for five variations: one shorter, one leading with the mystery, one with the setting. Then I rewrite."),
             dict(card=("Canva", "Magic Write drafts captions; templates for graphics"),
                  say="In Canva, Magic Write can draft social media captions, and I make launch graphics from templates there too. I still edit every caption so it sounds like me."),
             dict(card=("Newsletter and book clubs", "A launch email outline and discussion questions"),
                  say="For my newsletter, I ask for a launch email outline from my notes. Then ten book club questions about the novel, with no spoilers in the first five."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Three rules for every writer who uses A I, whatever you write and whatever tools you choose. They protect your voice, your readers, and your career.",
                  say="Three rules for every writer who uses AI, whatever you write and whatever tools you choose. They protect your voice, your readers, and your career."),
             dict(card=("1   Your words stay yours", "AI asks questions and offers options. You write."),
                  tts="Rule one: your words stay yours. Let A I ask questions, find problems, and offer options. The sentences readers pay for should come from you, and only you.",
                  say="Rule one: your words stay yours. Let AI ask questions, find problems, and offer options. The sentences readers pay for should come from you, and only you."),
             dict(card=("2   Verify everything", "Facts, quotes, dates and names, against real sources"),
                  say="Rule two: verify everything. Every fact, quote, date, and name an assistant gives you is a lead to check, never something you can print as it is."),
             dict(card=("3   Know the rules", "Privacy, contracts, guidelines and disclosure"),
                  tts="Rule three: know the rules. Protect confidential manuscripts, read your contract, follow publisher and competition guidelines, and disclose A I use wherever that is required of you.",
                  say="Rule three: know the rules. Protect confidential manuscripts, read your contract, follow publisher and competition guidelines, and disclose AI use wherever that is required of you."),
         ]),
    dict(kind="title", title="From spark to shelf", year="",
         sub="Pick one idea and try it on your writing this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one step, maybe research from your own sources or a reader-style feedback pass, and try it this week."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
