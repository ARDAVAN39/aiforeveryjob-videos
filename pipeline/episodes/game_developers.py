"""Episode: AI for Game Developers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one made-up indie game from pitch to launch, chapter by chapter along game-dev milestones (Pitch,
#   Grey-box, Alpha, Playtest, Localise, Store page, Launch). Made-up programmer Malik (presenter, first
#   person) works at a made-up three-person studio, Kettlewick Games, with Idris (designer, owns every design
#   call) and Mei (artist). The game: Tidecart, a cosy game about delivering parcels across a tidal causeway
#   before the tide comes in. All people, the studio and the game are made up.
#   Name check (web search, 2026-12-10): "Kettlewick" game studio returned no studio of that name (only
#   unrelated Kettle Studios and others); "Tidecart" game returned no game of that name (only Tides,
#   Tideward, Tidewrack, Tidegrid).
#   Different from software_developers.py (generic dev workflow: Claude Code, Codex CLI, Cursor, agents,
#   tests first, stack traces) and content_creators.py (YouTube production board, Ask Studio, Descript,
#   YouTube disclosure). New here: Unity AI Assistant Ask and Agent modes for a throwaway grey-box
#   prototype, Copilot code review as a second opinion (not a sign-off), bug triage, anonymised playtest
#   themes with quotes, DeepL glossary and LQA for localisation, Steam's content survey AI disclosure,
#   art/voice rights, patch notes and review replies.
#   Scope (queue note): prototyping, code review, design docs, playtest notes, localisation drafts and admin.
#   Respect licences, IP and platform rules (scene 06, rule 2); disclose AI content where stores require it
#   (scene 06); protect player data (scenes 04, 07, rule 3). No legal advice: licences, contracts and IP go
#   to the platform's own rules and a qualified adviser. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-10):
# - Unity AI is a set of AI tools for the Unity Editor; Assistant "provides in-Editor guidance to write
#   code, troubleshoot, and automate tasks":
#   https://docs.unity3d.com/6000.4/Documentation/Manual/unity-ai.html
#   Assistant: Ask mode "focuses on explanation and guidance", inspects the project with read-only tools
#   without modifying content; Agent mode "focuses on action", can create, modify or remove objects and
#   assets; actions "respect your permission settings and require approval when needed"; "project-aware":
#   https://docs.unity3d.com/Manual/com.unity.ai.assistant.html
# - Copilot code review: request Copilot under Reviewers on a pull request; comments, often with suggested
#   changes you can apply; by default Copilot leaves a "Comment" review that doesn't count toward required
#   approvals: https://docs.github.com/en/copilot/how-tos/use-copilot-agents/request-a-code-review/use-code-review
# - DeepL glossary: "A glossary allows you to specify translations for words and short phrases"; available
#   on free (stored locally in the browser) and Pro plans:
#   https://support.deepl.com/hc/en-us/articles/360021634540
# - Steam content survey, Generative AI section: concerned with "the use of AI in creating content that
#   ships with your game, and is consumed by players"; Pre-Generated ("during development") and
#   Live-Generated ("while the game is running"); live-generated requires describing guardrails against
#   illegal content; efficiency gains from tools are "not the focus":
#   https://partner.steamgames.com/doc/gettingstarted/contentsurvey
#
# Not used: Valve's Steam news post on how disclosures appear on store pages (page could not be opened in
#   this run, so the script makes no claim about what the store page shows); Unity Generators, JetBrains
#   AI Assistant / Rider, Unreal Engine AI features (not needed); Gemini Notebook (used in many recent
#   episodes; playtest summarising is described with a generic, studio-approved assistant).

CHANNEL = "AI for Every Job"
PRESENTER = "game_developer"
VOICE = "am_michael"
EPISODE = "AI for Game Developers in 2026"

SCENES = [
    dict(kind="title", title="AI for Game Developers", year="2026",
         sub="Pitch. Grey-box. Alpha. Playtest. Localise. Launch.",
         beats=[
             dict(say="If you make games for a living, the game is only half the work. Design docs, bug lists, playtest notes, translations and store pages fill the rest. AI can help there."),
             dict(say="I'm Malik, programmer at Kettlewick Games, a three person indie studio, with Idris, our designer, and Mei, our artist. Today we follow our new game, Tidecart, from pitch to launch."),
             dict(say="Tidecart is a cosy game about delivering parcels across a causeway before the tide comes in. Each chapter is a milestone, and we'll be clear about what AI must never decide."),
         ]),
    dict(kind="cards", num="01", title="Pitch: the design doc",
         beats=[
             dict(say="Pitch. Idris has a notebook full of ideas and a two minute voice memo. Before anyone writes code, we need a short design document the whole team will read."),
             dict(card=("One-page pitch", "Hook, core loop, target player, what makes it different"),
                  say="Paste the notes in and ask: turn this into a one page pitch with the hook, the core loop, the target player, and three things that make Tidecart different."),
             dict(card=("Poke holes in it", "Ask what is vague, missing or contradicts itself"),
                  say="Then ask: what is vague in this design, what contradicts itself, and which questions would a publisher ask first? Idris answers those himself. The ideas stay his."),
             dict(card=("Keep the doc alive", "Feed in decisions; update one section at a time"),
                  say="After each meeting, give it the decisions and ask it to update the right section of the design doc, in the same style. Then a teammate reads the change before it's saved."),
         ]),
    dict(kind="cards", num="02", title="Grey-box: the prototype",
         beats=[
             dict(say="Grey-box. Grey cubes, no art, and one question: is the tide mechanic fun? This code is meant to be thrown away, so speed matters more than beauty."),
             dict(card=("Unity AI Assistant", "Ask mode explains; Agent mode can make changes"),
                  say="We build in Unity. Its Assistant has an Ask mode that explains and inspects the project without changing it, and an Agent mode that can change objects, with approval when needed."),
             dict(card=("Prompt the mechanic", "Water rises on a timer; the cart slows in the shallows"),
                  say="So I ask: make a simple tide that rises on a timer and slows the cart in shallow water, with the speed values exposed so Idris can tweak them."),
             dict(card=("Label it throwaway", "Prototype code never ships without a rewrite"),
                  say="Then we play it for an afternoon. If it's fun, we rebuild it properly. Rushed prototype code never goes into the real game without a rewrite and a review."),
         ]),
    dict(kind="cards", num="03", title="Alpha: review and bugs",
         beats=[
             dict(say="Alpha. The game is playable from start to finish, and the bug list grows every day. This is where an extra pair of eyes on every change really helps."),
             dict(card=("Copilot code review", "Request Copilot as a reviewer on a pull request"),
                  tts="On Git Hub, I can request Copilot as a reviewer on a pull request. It leaves comments, with suggested changes where possible. By default, its review doesn't count as an approval.",
                  say="On GitHub, I can request Copilot as a reviewer on a pull request. It leaves comments, with suggested changes where possible. By default, its review doesn't count as an approval."),
             dict(card=("A teammate approves", "Every merge needs a human who understands it"),
                  say="That review is a second opinion, not a sign off. A teammate still reads every change before it merges, especially save files, controls, and anything touching player data."),
             dict(card=("Triage the bug pile", "Group duplicates and draft clear repro steps"),
                  say="For the bug list, paste in the reports and ask: group the duplicates, and rewrite each with clear steps to reproduce. Then I try every step myself before anyone fixes it."),
         ]),
    dict(kind="cards", num="04", title="Playtest: the notes",
         beats=[
             dict(say="Playtest. A group of players tried Tidecart for an evening. Now we have pages of notes, survey answers and comments, and nobody has time to read them twice."),
             dict(card=("Remove names first", "Strip names, emails and gamer tags before you paste"),
                  say="First, remove names, emails and gamer tags. Player data only goes into tools the studio has approved. Then paste the anonymous notes into the assistant."),
             dict(card=("Find the themes", "Group the feedback, with the players' own words"),
                  say="Ask: group this feedback into themes, and give me two direct quotes for each one. Quotes keep you honest, because a summary can sound sure about things players never said."),
             dict(card=("Watch, don't just read", "What players do matters more than what they say"),
                  say="Then compare the themes with what you saw. One player said the tide felt fair, but we watched her get swept off the bridge four times. The design call stays with Idris."),
         ]),
    dict(kind="cards", num="05", title="Localise: first drafts",
         beats=[
             dict(say="Localise. We want Tidecart in French, German, Japanese and Brazilian Portuguese. Machine translation gives us a quick first draft. It is never the finished text."),
             dict(card=("DeepL glossary", "Fix how names and game terms are always translated"),
                  tts="In Deep L, a glossary lets you set your own translation for words and short phrases. We add our item names and the word for tide cart, so every draft stays consistent.",
                  say="In DeepL, a glossary lets you set your own translation for words and short phrases. We add our item names and the word for tide cart, so every draft stays consistent."),
             dict(card=("Give every line context", "Who says it, where it appears, how much space fits"),
                  say="Strings without context translate badly. Export each line with a note: who says it, where it appears, and how much space there is. A short English word can be long in German."),
             dict(card=("Native speakers decide", "Native review, then check every language in-game"),
                  tts="Then native speakers review every line, and someone checks each language inside the running game. That's called L Q A. It catches cut off text, wrong fonts, and jokes that don't land.",
                  say="Then native speakers review every line, and someone checks each language inside the running game. That's called LQA. It catches cut off text, wrong fonts, and jokes that don't land."),
         ]),
    dict(kind="cards", num="06", title="Store page: be honest",
         beats=[
             dict(say="Store page. It's often the first thing a player sees, and it has to be honest about how the game was made, including any AI content."),
             dict(card=("Draft the description", "Short, specific, and true to what is in the game"),
                  say="Give the assistant your features and ask for a short store description in three versions. Then cut every claim the game can't back up. No invented features, no fake quotes."),
             dict(card=("Steam's AI disclosure", "Content survey: AI content that ships to players"),
                  say="On Steam, the content survey asks about AI content that ships in your game and that players experience. That covers content made during development, and content generated live, which needs guardrails."),
             dict(card=("Art and voice rights", "Read the terms; no voice cloning without consent"),
                  say="Any AI art, music or voice needs rights you can stand behind. Read each tool's terms, never imitate someone else's characters, and never clone an actor's voice without consent."),
             dict(tip="Unsure about a licence, contract or IP? Read the platform rules or ask an adviser.",
                  tts="Rules differ by store and change, so read each platform's current rules yourself. For licences, contracts and I P, talk to a qualified adviser, not a chatbot.",
                  say="Rules differ by store and change, so read each platform's current rules yourself. For licences, contracts and IP, talk to a qualified adviser, not a chatbot."),
         ]),
    dict(kind="cards", num="07", title="Launch and beyond",
         beats=[
             dict(say="Launch day, and the weeks after. Players are in the forums, reviews are coming in, and the first patch is half written. AI can keep the words flowing."),
             dict(card=("Patch notes", "From commit messages to notes a player understands"),
                  say="Give it the list of changes and ask for player-friendly patch notes, grouped into fixes and changes. Then check every line against what actually shipped."),
             dict(card=("Reply, don't argue", "Calm first drafts for angry reviews and posts"),
                  say="For a harsh review, ask for a calm, short reply that thanks the player and explains the fix. I edit it until it sounds like me, and post it myself."),
             dict(card=("Private stays private", "No player emails or messages in unapproved tools"),
                  say="Support emails, private messages and account details stay in the tools the studio approves. If you need help with wording, remove anything that could identify the player first."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Before we finish, three rules from Kettlewick Games. They're pinned above the coffee machine, right next to the launch date nobody wants to talk about."),
             dict(card=("1   Play it yourself", "Every AI change, string and claim gets tested"),
                  say="Rule one: play it yourself. Every line of code, translation and store claim that AI helped with gets tested by a person before players ever see it."),
             dict(card=("2   Respect the rights", "Licences, IP, consent, store rules and disclosure"),
                  tts="Rule two: respect the rights. Check licences and I P, get consent for voices and likenesses, follow each store's rules, and disclose AI content where the store requires it.",
                  say="Rule two: respect the rights. Check licences and IP, get consent for voices and likenesses, follow each store's rules, and disclose AI content where the store requires it."),
             dict(card=("3   Protect the players", "Player data only in tools your studio approves"),
                  say="Rule three: protect the players. Names, emails, chats and payment details never go into tools your studio hasn't approved. Their trust is worth more than any shortcut."),
         ]),
    dict(kind="title", title="Start with one milestone", year="",
         sub="Pick one idea from this video and try it in your next sprint.",
         beats=[
             dict(say="You don't need all of this before your next build. Pick one step, maybe bug triage or your next patch notes, and try it in your next sprint."),
             dict(say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
