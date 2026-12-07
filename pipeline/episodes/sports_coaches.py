"""Episode: AI for Sports Coaches in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one training session, one season. Made-up head coach Rosa (late twenties) coaches at a made-up
#   community club, Kingfisher Basketball Club: an adult women's team, plus an under-12 mixed squad she
#   helps run with volunteer assistant coach Sam. Each chapter is named after a phase of a training session
#   and covers a different coaching job across the season: Warm-up (season and session plans), Skill drill
#   (adapting drills for ages, abilities, space and kit), Small-sided game (team and parent messages,
#   translation checked by a fluent speaker), Match day (rotas and volunteers in the team app), Film session
#   (video workflow, only with club policy and consent), Time-out (deliberately AI steps back: injuries,
#   safeguarding, children's data), Cool-down (reflection, coaching qualification study, a funding bid).
#   Closing scene is "Final whistle" (fitness_trainers.py already closes on "Cool-down").
#   Name check: a web search for "Kingfisher Basketball Club" (2026-12-07) found no basketball club of that
#   name (only an unrelated Kingfisher Korfball Club in a Medway council directory and a high school in
#   Kingfisher, Oklahoma). All people are made up: Rosa, Sam, and the parent and player mentioned.
#   Different from fitness_trainers.py (one-to-one personal training, "Set 1..7", client enquiries,
#   intake forms, check-ins, content). Here: team coaching, a whole club season, volunteers, parents,
#   children, with Spond, Veo, Hudl Assist, Google Docs translation, ChatGPT and Claude Projects.
#   Scope (queue note): session plans, drills, team communication, video review workflow and admin. No
#   medical or injury advice; no injury, rehab, concussion, nutrition or training-load advice: those go to
#   first aiders, medical professionals and the sport's governing body guidance. Safeguarding first: club
#   safeguarding policy and welfare officer. Children's names, photos, video and health information never go
#   into unapproved tools; filming children follows club and governing body rules with consent. AI never
#   picks the team or judges a player. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-07):
# - Spond: helps "ensure that everyone confirms their participation"; "actively chases up responses";
#   coaches "keep in touch with your team, other coaches, and guardians"; subgroups that communicate
#   exclusively with each other. No AI claimed for Spond in the script:
#   https://www.spond.com/group-admin-coaches/
# - Veo (basketball): "AI-powered basketball camera that records full-court games automatically";
#   follow-cam "automatically tracks the play"; "No camera operator"; "Share games with a single click".
#   The page says nothing about consent, so consent comes from club policy and governing body rules:
#   https://www.veo.com/sport/basketball
# - Hudl Assist (basketball): "our team of professional analysts breaking down your film"; reports incl.
#   shot chart, box score, stats; each stat links to its video clip. The script says analysts, not AI,
#   and gives no time-saving figures:
#   https://www.hudl.com/en_gb/products/assist/basketball
# - Google Docs: Tools > Translate document; "A translated copy of your document will open in a new
#   window": https://support.google.com/docs/answer/187189?hl=en
# - ChatGPT data controls: Settings > Data controls > "Improve the model for everyone" can be switched off;
#   Temporary Chats are not used to improve models:
#   https://help.openai.com/en/articles/7730893-data-controls-faq-for-chatgpt
# - Claude Projects: "self-contained workspaces with their own chat histories and knowledge bases"; upload
#   documents to the knowledge base; project instructions; available to all users incl. free accounts:
#   https://support.claude.com/en/articles/9517075-what-are-projects.md
#
# Not used (could not verify or not suitable):
# - Canva Magic Write (help pages failed to load), TeamSnap AI (no vendor page found), Microsoft Copilot
#   (not needed). Veo AI analysis/stat features beyond recording were not checked, so not claimed.

CHANNEL = "AI for Every Job"
PRESENTER = "sports_coach"
VOICE = "af_heart"
EPISODE = "AI for Sports Coaches in 2026"

SCENES = [
    dict(kind="title", title="AI for Sports Coaches", year="2026",
         sub="Plans. Drills. Messages. Match day. Film. Learning.",
         beats=[
             dict(say="Coaching is the best part of the week. But behind every session there is planning, messages, rotas and forms, and that is usually done late at night. AI can take some of that load."),
             dict(tts="I'm Rosa, head coach at Kingfisher Basketball Club. I coach our adult women's team, and with our volunteer assistant Sam, I help run the under twelves.",
                  say="I'm Rosa, head coach at Kingfisher Basketball Club. I coach our adult women's team, and with our volunteer assistant Sam, I help run the under-12s."),
             dict(say="This video runs like a training session, from warm-up to cool-down. Each phase is a different coaching job. And yes, there is a time-out where AI sits on the bench."),
         ]),
    dict(kind="cards", num="01", title="Warm-up: plan the season",
         beats=[
             dict(say="Warm-up: plan the season. Before the first ball bounces, you need a shape for the year. Two teams, one hall, Tuesday and Thursday nights, and a league fixture list."),
             dict(card=("A season outline", "Blocks of weeks, each with one clear focus"),
                  say="Ask an assistant: here are our fixtures and training nights. Split the season into blocks, each with one focus, like defence, then fast breaks, then set plays."),
             dict(card=("A Project for the club", "Keep your coaching style and rules in one place"),
                  say="In Claude, a Project can hold files and instructions. Add the club's coaching approach and your session template, so every plan starts the Kingfisher way."),
             dict(card=("You know the players", "The plan bends to the people in front of you"),
                  say="But AI has never seen your players. If half the team is tired after exams, or the new girls need confidence, you change the plan. That judgement is yours."),
         ]),
    dict(kind="cards", num="02", title="Skill drill: adapt it",
         beats=[
             dict(say="Skill drill: adapt it. You have a passing drill you love. Now make it work for twelve women, then for fourteen ten-year-olds, half a court, and eight balls."),
             dict(card=("Same drill, new players", "Ask for easier and harder versions of one drill"),
                  say="Try: \"Here is my three-person weave. Give me an easier version for beginners and a harder one for experienced players, with one coaching point each.\""),
             dict(card=("Space and kit limits", "Tell it the court, the balls and the cones you have"),
                  say="Be honest about the hall: half a court, eight balls, a bag of cones. Ask it to fit the drill to that, with no one standing in a queue too long."),
             dict(card=("Fun for the under-12s", "Turn drills into games with a simple story"),
                  tts="For the under twelves, ask it to turn dribbling practice into a game, like pirates guarding treasure. You test it in the hall, and keep what the kids enjoy.",
                  say="For the under-12s, ask it to turn dribbling practice into a game, like pirates guarding treasure. You test it in the hall, and keep what the kids enjoy."),
         ]),
    dict(kind="cards", num="03", title="Small-sided: messages",
         beats=[
             dict(say="Small-sided game: messages. Good teams talk. So do good clubs. Every week there are notes to players, parents and volunteers, and each one needs the right tone."),
             dict(card=("Clear and kind", "Paste your rough note, ask for a warmer version"),
                  say="Write the facts in a rush, then ask: \"Make this clear and kind for parents. Training moves to the school hall on Thursday, same time. Bring water and indoor shoes.\""),
             dict(card=("Translate, then check", "Docs can translate; a fluent speaker checks it"),
                  say="Some families speak Polish at home. In Google Docs, Tools, then Translate document, makes a translated copy. Before it goes out, a fluent club member reads it through."),
             dict(card=("Hard news, your voice", "Use AI to plan the words, then talk in person"),
                  say="Telling a player she is not starting this weekend? AI can help you plan what to say. But say it yourself, face to face, never in a group chat."),
         ]),
    dict(kind="cards", num="04", title="Match day: rotas",
         beats=[
             dict(say="Match day: rotas. A home game needs a scorer, a timekeeper, someone on the door, drivers for the under-12s, and a first aider. Volunteers make the club work."),
             dict(card=("Spond for availability", "Players and parents reply; it chases the slow ones"),
                  say="A team app like Spond helps everyone confirm if they can come, and it chases up the people who have not replied. You stop chasing parents one text at a time."),
             dict(card=("A fair rota", "Ask for a rota that shares the jobs around"),
                  say="Then ask an assistant: \"Here are the jobs and our volunteers' first names. Make a rota for six home games, so nobody does the scorebook every week.\""),
             dict(card=("AI never picks the team", "Selection and playing time stay with the coach"),
                  say="One thing it never does is pick the team or decide minutes. Selection is about people, effort and fairness. That stays with you, and with your club's policy."),
         ]),
    dict(kind="cards", num="05", title="Film session: video",
         beats=[
             dict(say="Film session: video. Watching games back is one of the best ways to learn. But film of people, especially children, comes with real responsibility, so we handle it with care."),
             dict(card=("Veo films on its own", "An AI camera that follows play with no operator"),
                  tts="Veo makes an A I camera that records full-court games automatically. It follows the play, so nobody has to stand behind it. Then you share the game with your team.",
                  say="Veo makes an AI camera that records full-court games automatically. It follows the play, so nobody has to stand behind it. Then you share the game with your team."),
             dict(card=("Hudl Assist breakdowns", "Analysts tag your film into stats linked to clips"),
                  say="With Hudl Assist, professional analysts break down your game film into a box score and shot chart, and each stat links to its clip. A starting point for your review."),
             dict(card=("Policy and consent first", "Follow club and governing body rules on filming"),
                  tts="Only film if your club policy allows it, with consent. For the under twelves, follow your governing body's rules, and never put their video into an unapproved app.",
                  say="Only film if your club policy allows it, with consent. For the under-12s, follow your governing body's rules, and never put their video into an unapproved app."),
             dict(tip="Film shows what happened. It never decides who is good enough.",
                  say="And remember, stats and clips show what happened in one game. They never judge a player. Use them to start a conversation, not to end one."),
         ]),
    dict(kind="cards", num="06", title="Time-out: AI on the bench",
         beats=[
             dict(say="Time-out: AI on the bench. This is the part where AI sits down. Some coaching jobs need trained people and proper guidance, not a chatbot giving confident answers."),
             dict(card=("Injuries go to people", "First aiders and medical professionals, not AI"),
                  say="A rolled ankle, a knock to the head, a player who feels unwell. That goes to your first aider and medical professionals, and your governing body's guidance. Never ask AI."),
             dict(card=("Safeguarding first", "Club policy and the welfare officer, every time"),
                  say="If something worries you about a child's welfare, follow your safeguarding policy and talk to the club welfare officer straight away. Do not type it into a chatbot."),
             dict(card=("Protect players' data", "No children's names, photos or health info in AI"),
                  tts="Keep children's names, photos and health details out of A I tools your club has not approved. In Chat G P T, you can switch off Improve the model for everyone in Data controls.",
                  say="Keep children's names, photos and health details out of AI tools your club has not approved. In ChatGPT, you can switch off Improve the model for everyone in Data controls."),
         ]),
    dict(kind="cards", num="07", title="Cool-down: learn and grow",
         beats=[
             dict(say="Cool-down: learn and grow. After the session, and after the season, there is time to think. What worked, what did not, and what you want to learn next."),
             dict(card=("Reflect after sessions", "Talk through your notes; ask what to try next"),
                  say="After training, type three quick notes and ask: \"Help me reflect. What went well, what should I change next week?\" No player names needed, just the session."),
             dict(card=("Study for your badge", "Quiz yourself for your coaching qualification"),
                  say="Studying for your next coaching qualification? Paste in your own course notes and ask it to quiz you, one question at a time. Your course materials stay the final word."),
             dict(card=("Admin: the funding bid", "A first draft of a grant form or a kit order"),
                  say="The club needs new balls and a second hoop. Give AI the funder's questions and your facts, and ask for a first draft. Then the committee checks every word."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before the final whistle, three rules from Kingfisher. Sam and I pinned them up in the kit cupboard, next to the first aid box and the cones."),
             dict(card=("1   The coach decides", "AI never picks the team or judges a player"),
                  say="Rule one: the coach decides. AI can draft plans and messages, but selection, playing time and how you see a player are human calls, made fairly and in person."),
             dict(card=("2   Safety from people", "Injuries and safeguarding go to trained people"),
                  say="Rule two: safety comes from people. Injuries go to first aiders and medical professionals. Worries about a child go to your welfare officer and your safeguarding policy."),
             dict(card=("3   Guard the children", "Their names, photos and video stay in approved tools"),
                  say="Rule three: guard the children. Names, photos, video and health details only go into tools your club has approved, and filming follows your club and governing body rules."),
         ]),
    dict(kind="title", title="Final whistle", year="",
         sub="Pick one phase from this video and try it this week.",
         beats=[
             dict(say="You do not need all of this by next training. Pick one phase, maybe a kinder parent message or an easier drill for beginners, and try it this week."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
