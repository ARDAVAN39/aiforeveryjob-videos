"""Episode: AI for Flight Attendants and Cabin Crew in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: a rotation diary. Made-up cabin crew member Rosa, at a made-up airline, Larkhaven Air, walks
#   through one four-day rotation and the days around it: ten days out (recurrent study), the commute
#   (language practice), the night before (packing), the Lisbon layover, home (roster admin), days off
#   (routines) and the next step (a senior crew application). Scenes are labelled by days of the trip,
#   not by flight phase (pilots.py uses Preflight/Taxi/Takeoff/...) and not by the clock
#   (hospitality.py is 24 hours in a hotel). Nothing happens on duty: AI stays off the aircraft.
#   Name check: web search for "Larkhaven Air" OR "Larkhaven Airways" (2026-12-07) found no airline of
#   that name. ("Kestrel Air" was rejected: Kestrel Aviation is a real operator.) Rosa is made up.
#   Scope (queue note): study, language practice, roster admin, wellbeing routines and learning. Study is
#   quizzing from your own notes only; AI never explains emergency procedures or safety equipment; the
#   manual and trainers win. No passenger data or confidential airline documents in unapproved tools.
#   Rest, flight time limits and contracts go to crew rostering or the union. Fatigue and sleep go to the
#   airline's fatigue process, occupational health or a doctor. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-07):
# - NotebookLM renamed Gemini Notebook ("It's the same standalone product", 16 July 2026):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
#   (also listed: https://workspaceupdates.googleblog.com/2026/07/notebooklm-now-gemini-notebook.html)
# - Gemini Notebook flashcards and quizzes generated from the sources you upload, difficulty easy, medium
#   or hard: https://support.google.com/gemininotebook/answer/16958963 and
#   https://blog.google/technology/google-labs/notebooklm-app-quizzes-flashcards/
# - Google Translate Practice: "limited beta", listening and speaking sessions tailored to level and goals;
#   English speakers learning French, German, Portuguese or Spanish (and others learning English):
#   https://support.google.com/translate/answer/16475590 and
#   https://blog.google/products/translate/language-learning-live-translate/
# - ChatGPT Voice: talk and hear spoken replies on web, iOS and Android; you can ask ChatGPT to speak a
#   different language during a conversation: https://help.openai.com/en/articles/9617425-chatgpt-voice-mode-faq
# - Gemini trip planning: builds an itinerary grouped by neighbourhood from one request; page says
#   "Check responses": https://gemini.google/discover/ai-trip-planner/
# - Google Translate camera: point the camera at text; small, unclear or stylised text may not translate
#   accurately: https://support.google.com/translate/answer/6142483
# - Claude and ChatGPT otherwise named only as general assistants, no feature claims.
# - Fact-check 2026-12-07: all claims above re-opened and confirmed; "handwritten summaries" changed to
#   "study summaries" (handwriting/image sources not verified for Gemini Notebook).

CHANNEL = "AI for Every Job"
PRESENTER = "flight_attendant"
VOICE = "af_bella"
EPISODE = "AI for Flight Attendants and Cabin Crew in 2026"

SCENES = [
    dict(kind="title", title="AI for Cabin Crew", year="2026",
         sub="Study. Phrases. Packing. Layover. Roster. Days off.",
         beats=[
             dict(tts="Cabin crew life runs on rosters, early alarms and hotels in other time zones. A I can help with the study and admin around the flying, never with the flying itself.",
                  say="Cabin crew life runs on rosters, early alarms and hotels in other time zones. AI can help with the study and admin around the flying, never with the flying itself."),
             dict(say="I'm Rosa, cabin crew at Larkhaven Air, an airline we made up. Follow me through one four-day rotation, from training prep to a Lisbon layover and days off."),
             dict(say="One rule up front. Safety procedures, emergency equipment and medical questions come from your airline's manuals and trainers, never a chatbot. AI only helps around the edges."),
         ]),
    dict(kind="cards", num="01", title="Ten days out: recurrent",
         beats=[
             dict(say="Ten days before the trip, I have recurrent training. I study from the notes my airline gave me, and use AI for one thing: quizzing me."),
             dict(card=("Gemini Notebook", "Formerly NotebookLM: flashcards and quizzes from your notes"),
                  tts="Gemini Notebook, formerly Notebook L M, builds flashcards and quizzes from the sources you add, at easy, medium or hard. I add my own study summaries, not the airline's manuals.",
                  say="Gemini Notebook, formerly NotebookLM, builds flashcards and quizzes from the sources you add, at easy, medium or hard. I add my own study summaries, not the airline's manuals."),
             dict(card=("One question at a time", "Wait for my answer, then show me what I missed"),
                  say="In an approved assistant, I paste my own notes and say: quiz me one question at a time, wait for my answer, then tell me what I missed."),
             dict(card=("Check every card", "If a card disagrees with the manual, the manual wins"),
                  say="Then I check every card against my notes, because a wrong card learned well does harm. If anything disagrees with the manual, the manual wins."),
             dict(tip="AI never explains emergency drills or equipment. Your trainers and manual do.",
                  say="And I never ask a chatbot to explain emergency drills or safety equipment. Those are learned from the manual, practised with trainers, and checked in the real training room."),
         ]),
    dict(kind="cards", num="02", title="Commute: phrase practice",
         beats=[
             dict(say="On the train to the airport, I practise languages. Larkhaven flies to Lisbon and Madrid, and a few warm words in a passenger's own language go a long way."),
             dict(card=("Translate Practice", "Listening and speaking sessions set to your level"),
                  say="The Google Translate app has a Practice feature, still a limited beta, with listening and speaking sessions tailored to your level and goals. For now it covers only some languages."),
             dict(card=("ChatGPT Voice role-play", "Ask it to speak Spanish and play a passenger"),
                  tts="With Chat G P T Voice I talk out loud and can ask it to speak Spanish. My prompt: play a passenger choosing a drink, speak slowly, then correct my mistakes.",
                  say="With ChatGPT Voice I talk out loud and can ask it to speak Spanish. My prompt: play a passenger choosing a drink, speak slowly, then correct my mistakes."),
             dict(card=("Check with a fluent colleague", "Your airline's approved phrases come first"),
                  say="Before I use a new phrase on board, I check it with a fluent colleague and our airline's approved phrases. AI can sound right and still be slightly off."),
         ]),
    dict(kind="cards", num="03", title="Night before: the bag",
         beats=[
             dict(say="The night before sign-on, I pack. Four days, two climates, early starts. I used to forget something every trip, so now an assistant helps me keep one list I reuse."),
             dict(card=("A reusable packing list", "Trip length, weather and plans in; a checklist out"),
                  say="I type: four-day trip, two nights in Lisbon, cool and rainy forecast, one gym session, one dinner out. Make me a packing checklist I can tick off and reuse."),
             dict(card=("Airline items first", "Uniform and documents follow your airline's own list"),
                  say="Uniform, ID and required documents follow my airline's own checklist, not the assistant's guess. I add those lines myself, straight from the crew portal, at the very top."),
             dict(card=("Set the reminders", "Passport, chargers, alarm: a few timed nudges"),
                  say="Then I set a few phone reminders from the finished list: passport check tonight, chargers in the bag, alarm set twice. It saves a panicked morning."),
         ]),
    dict(kind="cards", num="04", title="Layover in Lisbon",
         beats=[
             dict(say="Day two: the layover in Lisbon. After my rest, I have a free afternoon. AI is a handy source of ideas, as long as I check the details myself."),
             dict(card=("Gemini trip ideas", "A plan grouped by neighbourhood from one request"),
                  say="Google shows the Gemini app building a trip plan grouped by neighbourhood. I ask: a relaxed four-hour afternoon near the city centre, mostly walking, with one good café stop."),
             dict(card=("Check official sources", "Opening hours and transport on the official sites"),
                  say="Then I check each suggestion on the venue's own website and the city's transport site. Opening hours change, places close, and Google itself says to check responses."),
             dict(card=("Translate the menu", "Point the Translate camera at a menu or a sign"),
                  say="At lunch, I point the Google Translate camera at the menu. It works best on clear print. For allergies, I ask the staff directly, not the app."),
             dict(tip="Follow your airline's layover and security guidance, whatever an app suggests.",
                  say="And I follow my airline's layover and security guidance, and I tell the crew where I'm going. Those rules come from the airline, whatever an app suggests."),
         ]),
    dict(kind="cards", num="05", title="Home: roster admin",
         beats=[
             dict(say="Day four, home again, and the roster admin is waiting: swaps, requests, next month's bids. AI helps me write clearly. It does not tell me what the rules allow."),
             dict(card=("A polite swap request", "Rough notes into a short, clear email to crewing"),
                  say="I type rough notes and ask: turn this into a short, polite email to crewing asking to swap my duty on the twelfth. I add my details myself."),
             dict(card=("Sort your own priorities", "What matters this month, ranked before you bid"),
                  say="Before bidding, I list what matters this month: a family birthday, a course, early finishes. The assistant helps me rank my own priorities, then I bid in the official system."),
             dict(card=("Rules go to the experts", "Rest and flight time limits: rostering or union"),
                  say="Questions about rest, flight time limits or my contract never go to a chatbot. I ask the crew rostering team, or my union rep. They know the real rules."),
         ]),
    dict(kind="cards", num="06", title="Days off: reset",
         beats=[
             dict(say="Then three days off. After early starts, I want simple routines, not a new lifestyle. AI is good at the boring planning that makes days off feel lighter."),
             dict(card=("Easy meals, one list", "A few simple meals and one shopping list"),
                  say="I ask: plan four easy meals I can cook on Sunday, plus packable lunches for my next trip, and give me one shopping list. Nothing fancy, just less thinking."),
             dict(card=("A days-off checklist", "Laundry, admin, people you love, and real rest"),
                  say="Then a checklist for my days off: laundry, uniform to the cleaner, one admin hour, a call with my sister, and an afternoon with no plans."),
             dict(card=("Tiredness: real help", "Your airline's fatigue process and occupational health"),
                  say="If I'm worried about tiredness or sleep, a chatbot is the wrong place. I use my airline's fatigue reporting process, occupational health, or my doctor."),
         ]),
    dict(kind="cards", num="07", title="Next step: senior crew",
         beats=[
             dict(say="Finally, learning and growth. I want to apply for a senior cabin crew role one day. AI can help me prepare, as long as every word stays true."),
             dict(card=("Shape the application", "Your real examples into clear, honest answers"),
                  say="I write real examples in rough notes, like calming a nervous passenger. Then I ask: shape these into clear answers, using only my facts. Nothing invented."),
             dict(card=("Practise the interview", "The assistant plays the panel, one question at a time"),
                  say="Next, I ask it to play the interview panel: ask me six questions for a senior cabin crew role, one at a time, then tell me which answers sounded vague."),
             dict(card=("Grow the people skills", "Practise kind, clear feedback for a new colleague"),
                  say="I also use it as a coach for people skills: how do I give kind, clear feedback to a new colleague? The airline's course teaches the rest."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Finally, three rules for cabin crew using AI. They protect your passengers, your colleagues and your career, whichever assistant you decide to use on your days off."),
             dict(card=("1   The manual wins", "Safety, emergency and medical: manuals and trainers"),
                  say="Rule one: the manual wins. Safety, emergency procedures and medical questions belong to your airline's manuals, your trainers and qualified people. AI never replaces them, or explains them."),
             dict(card=("2   Protect the data", "No passenger details or airline documents in unapproved apps"),
                  say="Rule two: protect the data. No passenger names, seat numbers or confidential airline documents in unapproved tools. Your airline's policy decides which tools you may use."),
             dict(card=("3   Ask the real experts", "Rosters, contracts, fatigue: rostering, union, health"),
                  say="Rule three: ask the real experts. Rosters, flight time limits, contracts and fatigue belong with your rostering team, your union and occupational health, not a chatbot's best guess."),
         ]),
    dict(kind="title", title="Start with one leg", year="",
         sub="One quiz, one phrase, or one reusable packing list.",
         beats=[
             dict(say="You don't need all of this on your next trip. Pick one idea, maybe phrase practice on your commute or a reusable packing list, and try it this week."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
