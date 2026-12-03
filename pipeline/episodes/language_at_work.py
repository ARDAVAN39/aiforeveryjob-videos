"""Episode: AI for Learning a New Language at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the ladder. Nora, a project coordinator at a made-up Dublin interior design firm,
#   Fernhill Studio, now part of a made-up German group, Brenner Raum. Half her week has moved
#   into German, so she climbs one rung at a time: small talk, the words of her own job,
#   listening, chat and email, calls, following meetings, and finally presenting.
#   Three rules sit at the top of the ladder. Cross-cutting episode, no single profession.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Gemini Live (talk to Gemini and it responds verbally; interrupt by talking; "Rehearse for
#     important moments"; Gemini mobile app on Android; personal account or work account with
#     access to Gemini Apps; some features rolling out gradually):
#     https://support.google.com/gemini/answer/15274899
# - Google Translate practice (limited beta; Android and iOS; scenarios for goals such as work;
#     listening rounds and speaking with AI to complete tasks; Basic, Intermediate, Advanced;
#     English speakers can learn French, German, Portuguese or Spanish; limited countries;
#     "Generative AI is experimental and can be inaccurate"):
#     https://support.google.com/translate/answer/16475590
# - DeepL Write (spelling, grammar, punctuation; word and sentence alternatives; show changes;
#     German is a supported language):
#     https://www.deepl.com/en/write
#     https://www.deepl.com/en/blog/introducing-deepl-write
# - Duolingo Max Video Call with Lily (Max subscribers only; adjusts to your level; does not
#     correct your grammar; ask her to repeat or slow down; German among the courses):
#     https://blog.duolingo.com/video-call
# - Duolingo Max Roleplay (real-world scenarios, feedback on accuracy and complexity afterwards):
#     https://blog.duolingo.com/duolingo-max
# - Duolingo Explain My Answer (now free for most learners in courses including German;
#     explanations of grammar and vocabulary after select exercises):
#     https://blog.duolingo.com/explain-my-answer-now-free
# - Microsoft Teams live translated captions (Teams Premium or Microsoft Copilot license; if the
#     organizer has one, all participants can use them; accuracy drops with distance from the mic
#     and overlapping speech):
#     https://support.microsoft.com/en-us/office/use-live-captions-in-microsoft-teams-4be2d304-f675-4b57-8347-cbd000a21260
# No immigration, visa, citizenship-test, legal or employment-law content. No promise of fluency:
# AI tutors make mistakes, speech recognition struggles with accents, and real colleagues and
# teachers stay part of the plan. Work terms are checked against the company glossary and real
# documents; confidential work text stays out of unapproved tools.

CHANNEL = "AI for Every Job"
PRESENTER = "language_learner"
VOICE = "af_bella"
EPISODE = "AI for Learning a New Language at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for a Work Language", year="2026",
         sub="Seven rungs, from small talk to presenting.",
         beats=[
             dict(tts="Learning a language for work is different from learning it for a holiday. You need the words of your own job, and in 2026, A I can give you patient practice.",
                  say="Learning a language for work is different from learning it for a holiday. You need the words of your own job, and in 2026, AI can give you patient practice."),
             dict(say="I'm Nora, a project coordinator at Fernhill Studio, a made up design firm in Dublin. A German group bought us last spring, and now half my week happens in German."),
             dict(say="So I treat it like a ladder with seven rungs, from coffee machine small talk up to presenting in a meeting. Real prompts, honest limits, and three rules at the top."),
         ]),
    dict(kind="cards", num="01", title="Rung 1: Small talk",
         beats=[
             dict(say="Rung one is small talk. It sounds easy, but the first minute of a video call was where I froze most often. So I practise it out loud."),
             # source: https://support.google.com/gemini/answer/15274899
             dict(card=("Gemini Live", "Talk out loud and get a spoken reply on your phone"),
                  say="On my Android phone, Gemini Live lets me talk and hear a spoken reply, and I can interrupt just by speaking. Google even suggests it for rehearsing important moments."),
             dict(card=("Set the scene first", "Who you are, your level, and the situation"),
                  say="I open with: you're a friendly colleague in our Munich office. Speak simple German, short sentences, and ask me about my weekend. After five turns, list my mistakes in English."),
             dict(card=("Collect your openers", "Five phrases you can say without thinking"),
                  say="Afterwards I ask for five natural ways to open a call with a colleague, from casual to polite. I learn them by heart, so the first minute stops being scary."),
         ]),
    dict(kind="cards", num="02", title="Rung 2: Your job's words",
         beats=[
             dict(say="Rung two is the vocabulary of your own job. Apps teach you how to order food. Nobody teaches you snag list, site handover, or lead time."),
             dict(card=("Build a word list", "Your tasks in, a table of terms with examples out"),
                  say="I describe my tasks in English and ask: give me the twenty German words a project coordinator in interior design would use most, with an example sentence for each."),
             dict(card=("Check the glossary", "The company's own words beat the chatbot's"),
                  tts="Then the honest step. A I can give a word that's correct, but not the one our company uses. I check every term against Brenner Raum's glossary and real project documents.",
                  say="Then the honest step. AI can give a word that's correct, but not the one our company uses. I check every term against Brenner Raum's glossary and real project documents."),
             # source: https://blog.duolingo.com/explain-my-answer-now-free
             dict(card=("Explain My Answer", "Duolingo explains grammar after a wrong answer"),
                  say="For the grammar under those words, I still do a Duolingo lesson on the bus. Explain My Answer, now free in many courses, explains a mistake after select exercises."),
         ]),
    dict(kind="cards", num="03", title="Rung 3: Listening",
         beats=[
             dict(say="Rung three is listening. Reading German is fine. Real colleagues speak fast, swallow words, and switch topic halfway through a sentence. My ears needed daily training."),
             # source: https://support.google.com/translate/answer/16475590
             dict(card=("Google Translate practice", "Listening and speaking rounds, set to your goal"),
                  tts="The Google Translate app has a practice feature, still a limited beta. You pick a goal like work, then listen to short clips and talk with A I to complete tasks.",
                  say="The Google Translate app has a practice feature, still a limited beta. You pick a goal like work, then listen to short clips and talk with AI to complete tasks."),
             dict(card=("Make it harder slowly", "Pick a level, then step up or down each round"),
                  say="You choose basic, intermediate, or advanced, and after a listening round you can make it harder or easier. Only some languages and countries have it so far, so check first."),
             dict(card=("Real voices too", "Accents in the office differ from app voices"),
                  say="App voices are clear and polite. My colleague from Vienna is neither. So I also listen to public company videos and podcasts in German, and ask colleagues to repeat things."),
         ]),
    dict(kind="cards", num="04", title="Rung 4: Chat and email",
         beats=[
             dict(say="Rung four is writing: team chat messages and short emails. Written German feels safer because I can take my time, but a stiff message can sound rude without me knowing."),
             dict(card=("Write it yourself first", "Your draft, then ask why each change was made"),
                  say="I always write my own draft first. Then I ask: correct this message, keep my words where they're fine, and explain each change in one line of English."),
             # source: https://www.deepl.com/en/write
             dict(card=("DeepL Write", "Corrections, alternatives, and a view of changes"),
                  tts="Deep L Write supports German. It fixes spelling, grammar, and punctuation, offers alternatives for a word or a whole sentence, and can show me exactly what changed.",
                  say="DeepL Write supports German. It fixes spelling, grammar, and punctuation, offers alternatives for a word or a whole sentence, and can show me exactly what changed."),
             dict(card=("Ask about tone", "Too formal, too blunt, or just right?"),
                  say="Then a tone check: would a German colleague find this too formal, too blunt, or fine? Should I use du or Sie with a manager I've only met once?"),
             dict(tip="Client names and project details stay out of tools your company hasn't approved.",
                  say="One warning for every rung. Real work messages contain client names and project details. Paste them only into tools your company has approved, or practise with invented examples."),
         ]),
    dict(kind="cards", num="05", title="Rung 5: Calls",
         beats=[
             dict(say="Rung five is the phone call. No body language, no subtitles, and often a bad line. A supplier calling about a late delivery was my nightmare for weeks."),
             # source: https://blog.duolingo.com/video-call
             dict(card=("Duolingo Video Call", "Low-pressure talk with Lily, Max plan only"),
                  say="With a Duolingo Max plan, Video Call lets me talk with a character called Lily. She adjusts to my level, doesn't correct my grammar, and I can ask her to slow down."),
             # source: https://blog.duolingo.com/duolingo-max
             dict(card=("Roleplay with feedback", "Practise a real scene, then see how you did"),
                  say="Max also has Roleplay, where you act out real world scenes with characters and get feedback afterwards on the accuracy and complexity of what you said."),
             dict(card=("Script the hard call", "Opening line, key questions, polite way out"),
                  say="For a real call, I ask: write a short script for calling a supplier about a late delivery. Include my opening, three questions, and a polite way to ask them to repeat."),
         ]),
    dict(kind="cards", num="06", title="Rung 6: Meetings",
         beats=[
             dict(say="Rung six is following a full meeting. Six people, fast speech, and plenty of internal jokes. Here I need support and practice at the same time."),
             dict(card=("Prepare the agenda", "Likely words and phrases for this meeting"),
                  say="The day before, I give the assistant the public parts of the agenda and ask: which German words and phrases will probably come up? I read them aloud twice."),
             # source: https://support.microsoft.com/en-us/office/use-live-captions-in-microsoft-teams-4be2d304-f675-4b57-8347-cbd000a21260
             dict(card=("Teams translated captions", "Captions in your language, with the right license"),
                  say="In Teams, live translated captions can show the meeting in English, if the organiser or you has Teams Premium or a Microsoft Copilot license. I keep the original captions in sight too."),
             dict(card=("Captions can be wrong", "Accents, distance from the mic, people talking over"),
                  say="Microsoft itself warns captions get less accurate far from the microphone or when people speak at once. Names and accents can confuse them, so I check key decisions with a colleague."),
         ]),
    dict(kind="cards", num="07", title="Rung 7: Presenting",
         beats=[
             dict(say="Rung seven, the top of my ladder: presenting a project update in German. Ten minutes, my own slides, and questions at the end that I can't predict."),
             dict(card=("Simplify your script", "Your words, shorter sentences, easier to say"),
                  say="I write the talk in my own simple German, then ask: shorten these sentences so they're easier to say aloud, and mark any word I'm likely to mispronounce."),
             dict(card=("Rehearse the questions", "Let the assistant play a tough audience"),
                  say="Then I rehearse out loud and say: you're a busy director. Ask me three hard questions about the timeline, one at a time, and wait for my answer."),
             dict(card=("A human listens last", "A colleague or teacher hears the final run"),
                  tts="Speech recognition can mishear my accent, and A I can sound fluent while being wrong. So my final rehearsal is with a German speaking colleague, and my teacher on Thursdays.",
                  say="Speech recognition can mishear my accent, and AI can sound fluent while being wrong. So my final rehearsal is with a German speaking colleague, and my teacher on Thursdays."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="And at the top of the ladder, three rules. Whatever language you're learning and whatever apps you use, they keep your practice honest and your workplace safe."),
             dict(card=("1   Approved tools only", "Confidential work text stays out of other tools"),
                  tts="Rule one: practise with your own words or invented examples. Real work text, with client or colleague details, goes only into A I tools your company has approved.",
                  say="Rule one: practise with your own words or invented examples. Real work text, with client or colleague details, goes only into AI tools your company has approved."),
             dict(card=("2   Real documents decide", "Check terms against the glossary and real files"),
                  say="Rule two: the company decides the words. Check every job term against your glossary, real documents, and colleagues, because a tutor can teach you a correct word nobody uses."),
             dict(card=("3   Speak with humans", "AI can sound fluent and still be wrong"),
                  tts="Rule three: speak with real people every week. A I tutors make mistakes and can sound sure while being wrong. Colleagues and teachers hear what an app misses.",
                  say="Rule three: speak with real people every week. AI tutors make mistakes and can sound sure while being wrong. Colleagues and teachers hear what an app misses."),
         ]),
    dict(kind="title", title="Climb one rung", year="",
         sub="Pick one rung and practise it for ten minutes a day.",
         beats=[
             dict(say="Nobody climbs the whole ladder in a month, and no app makes you fluent. Pick one rung, maybe small talk or your job's words, and practise ten minutes a day."),
             dict(tts="This channel is A I for Every Job. Each episode shows what A I can really do at work. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode shows what AI can really do at work. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
