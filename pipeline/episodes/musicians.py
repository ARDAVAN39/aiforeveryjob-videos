"""Episode: AI for Musicians and Music Teachers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the episode is built like a song. Each scene is one section of a song form (count-in, verse,
#   chorus, bridge, breakdown, key change, outro), and together they follow one made-up musician's week
#   towards a Saturday gig. Made-up presenter Nina, a gigging pianist and singer who also teaches piano
#   from her home studio, the made-up Fern Street Piano Studio. She is adding her own new song, "Harbour
#   Lights", to the set for Saturday at the made-up venue The Lantern Rooms. Made-up students: Leo (eight,
#   beginner), Priya (a teenager working towards an exam), and Dev (an adult returner).
#   Different from writers.py (one book's life), plumbers.py (clock times), childcare_workers.py
#   (noticeboard pins), recruiters.py (tracker board columns), and managers.py (generic steps).
#   Look for the designer: Nina, mid thirties, short natural curls, small gold hoop earrings, deep green
#   knit jumper, a pencil tucked behind one ear. The room: a cosy home studio with an upright piano,
#   a stack of sheet music, a metronome, a small keyboard and laptop on a desk, a whiteboard with a
#   hand-drawn set list, and fairy lights over a window.
#   Scope (queue note): practice plans, lesson prep, gig admin, promotion and learning theory. Her music
#   stays hers: AI never writes her songs; only upload recordings and scores she owns or may use; platform
#   AI disclosure rules; no legal advice (contracts, copyright, licensing, royalties go to a collecting
#   society / performing rights organisation, a musicians' union or a lawyer). Teachers: no student names,
#   and no recordings of children, in unapproved tools. No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Moises features: Stem Separation ("Solo or mute vocals, drums, bass, or other instruments"); Smart
#   Metronome ("Slow songs down without changing pitch", "add a steady click"); Key & Chord Detection;
#   Pitch & Transpose ("Change the key of a song instantly"); Song Sections.
#   https://moises.ai/features/
# - Moises Chord Finder: shows chords in sync with the song; "it does occasionally make mistakes", so you
#   can edit chords; "upload any song from your device" (script adds its own caution about rights).
#   https://moises.ai/features/chord-finder/
# - Canva Magic Write: "first draft, fast"; writes "social media captions and profile bios"; rewrite;
#   tone or voice. https://canva.com/magic-write/
#   Canva concert poster template claim removed in fact-check (page could not be loaded); script now
#   says only that the poster is designed in Canva.
# - YouTube "Disclosing use of GenAI content": creators must disclose realistic GenAI content, including
#   content that "Creates music that's the main focus of the video"; using GenAI for an outline, script,
#   thumbnail, title or infographic does not need disclosure; a label may appear for AI-generated music.
#   https://support.google.com/youtube/answer/14328491?hl=en
#   (Separate partner guide for music content: https://support.google.com/youtube/answer/17124251?hl=en)
# - ChatGPT / Claude: named only as general assistants; no feature claims.

CHANNEL = "AI for Every Job"
PRESENTER = "musician"
VOICE = "af_heart"
EPISODE = "AI for Musicians and Music Teachers in 2026"

SCENES = [
    dict(kind="title", title="AI for Musicians", year="2026",
         sub="Practice. Theory. Lessons. Gigs. Promotion.",
         beats=[
             dict(say="Hi, I'm Nina, a pianist and singer I made up for this video. I play gigs at weekends and teach piano from my home studio, Fern Street Piano Studio."),
             dict(say="This week I'm adding my new song, Harbour Lights, to Saturday's set at The Lantern Rooms. So this video is built like a song, one section at a time."),
             dict(tts="One promise before the count-in. My music stays mine. A I helps with practice, lessons, and admin. It doesn't write my songs, and it never plays the gig for me.",
                  say="One promise before the count-in. My music stays mine. AI helps with practice, lessons, and admin. It doesn't write my songs, and it never plays the gig for me."),
         ]),
    dict(kind="cards", num="01", title="Count-in: practice plan",
         beats=[
             dict(say="Monday. Five days until the gig, and the bridge of Harbour Lights still trips my left hand. I have forty minutes a day, so I need a real plan."),
             dict(card=("A five-day plan", "Your time, your trouble spots, your gig date"),
                  tts="I tell Chat G P T or Claude: I have forty minutes a day for five days. The bridge is shaky, the ending is new. Build me a daily plan.",
                  say="I tell ChatGPT or Claude: I have forty minutes a day for five days. The bridge is shaky, the ending is new. Build me a daily plan."),
             dict(card=("A tempo ladder", "Start slow, step up only when it's clean twice"),
                  tts="Then I ask for a tempo ladder. Start the bridge well below performance speed, and step up the B P M only after two clean runs in a row.",
                  say="Then I ask for a tempo ladder. Start the bridge well below performance speed, and step up the BPM only after two clean runs in a row."),
             dict(card=("A one-line practice log", "What you played, what broke, what's next"),
                  say="After each session I type one line: what I played, what broke, what's next. Each morning I paste the log and ask: adjust today's plan."),
         ]),
    dict(kind="cards", num="02", title="Verse: theory homework",
         beats=[
             dict(say="Tuesday morning, theory. The bridge borrows a chord from the minor key, and I want to understand why it sounds so good, not just copy the shape."),
             dict(card=("Explain it three ways", "In words, on the keyboard, and in a song you know"),
                  say="I ask: explain modal interchange three ways. Once in plain words, once as notes on the keyboard in C major, and once with a well known song."),
             dict(card=("Quiz me", "Ten questions, one at a time, harder each round"),
                  say="Then: quiz me on two five ones in all twelve keys, one question at a time, answers only after I try. It's like flashcards that talk back."),
             dict(card=("Check it with a human", "Assistants can name notes and chords wrongly"),
                  say="Honest limit: assistants can get note names, chord spellings, and theory wrong, and still sound sure. So I check against a good theory book, and my old teacher."),
         ]),
    dict(kind="cards", num="03", title="Chorus: play along",
         beats=[
             dict(say="Tuesday night. My trio recorded a rough rehearsal of Harbour Lights on a phone. I want to sing over the band without my own piano in the way."),
             dict(card=("Moises", "Separate stems, find chords, slow down without pitch drop"),
                  tts="Moises can separate a recording into stems, so I mute the piano and keep bass and drums. It also slows songs down without changing pitch.",
                  say="Moises can separate a recording into stems, so I mute the piano and keep bass and drums. It also slows songs down without changing pitch."),
             dict(card=("Chord detection, checked", "Detected chords are a draft. Correct them by ear."),
                  say="Its chord finder shows chords along with the song, and Moises itself says it occasionally makes mistakes. So it's a draft, and I correct it by ear."),
             dict(card=("Change the key", "Try the song a tone lower for a tired voice"),
                  say="My voice is tired by the last set, so I try the song a tone lower with the pitch tool. If that feels better, I write it into my chart."),
             dict(tip="Only upload recordings and scores you own or are allowed to use. Read the terms.",
                  say="One caution. Upload only recordings and scores you own or have permission to use, like my band's own rehearsal. And read each tool's terms first."),
         ]),
    dict(kind="cards", num="04", title="Bridge: three students",
         beats=[
             dict(say="Wednesday is teaching day. Three students, three very different levels, and one shared idea for the week: playing with a steady pulse. I plan without names."),
             dict(card=("The young beginner", "A pulse game, a five-note piece, a reward chart"),
                  say="For an eight year old beginner I ask: give me three short games about steady pulse, one with clapping, one at the keyboard, and a five note practice tune."),
             dict(card=("The exam teenager", "A warm-up, scale goals, and a mock exam run"),
                  say="For a teenager working towards an exam: a thirty minute lesson with a warm-up, scale targets, and a mock run of one piece. I check it against the syllabus."),
             dict(card=("The adult returner", "Short goals, a song they love, less pressure"),
                  say="For an adult coming back after twenty years, I ask for a gentle four week plan built around a song they love, with short, realistic goals."),
         ]),
    dict(kind="cards", num="05", title="Breakdown: notes home",
         beats=[
             dict(say="After lessons come the words: practice notes for home, messages to parents, and the odd tricky email. These used to eat up all my Wednesday evenings."),
             dict(card=("A practice sheet", "Clear steps a child can follow without you"),
                  say="I type my rough lesson notes and ask: turn this into a practice sheet an eight year old can follow alone. Five minutes a day, three steps, simple words."),
             dict(card=("Progress notes", "Your observations, made clear and encouraging"),
                  say="For an end of term note, I write what I actually saw, then ask for help making it clear and encouraging. The observations are mine, never the assistant's."),
             dict(card=("The tricky message", "Missed lessons or practice worries, kindly said"),
                  say="When lessons keep getting missed, I ask: help me write a friendly message to a parent that restates my cancellation policy, warm but clear. Then I edit it."),
             dict(tip="No student names, photos or recordings of children in unapproved tools.",
                  tts="And one firm rule for teachers. No student names, no photos, and no recordings of children go into A I tools unless your school or studio has approved them.",
                  say="And one firm rule for teachers. No student names, no photos, and no recordings of children go into AI tools unless your school or studio has approved them."),
         ]),
    dict(kind="cards", num="06", title="Key change: gig admin",
         beats=[
             dict(say="Thursday, the gig becomes a business. Set timing, a run sheet, emails to the venue, and an invoice from last month that still hasn't been paid."),
             dict(card=("Set list timing", "Song lengths in, two sets out, with a buffer"),
                  say="I paste my songs with rough lengths and ask: split these into two forty five minute sets, open strong, put Harbour Lights mid second set, and leave buffer."),
             dict(card=("Run sheet and venue email", "Load-in, sound check, sets, breaks, contacts"),
                  say="Then a run sheet for the band: load-in, sound check, set times, breaks, and who to call. And a short email confirming those times with The Lantern Rooms."),
             dict(card=("A polite payment chase", "Firm and friendly, with your own invoice details"),
                  say="For the late invoice I ask for a polite reminder, and I add the invoice number and dates myself. I check every figure before I send."),
             dict(tip="Contracts, royalties, copyright: ask your union, collecting society or a lawyer.",
                  say="No legal advice here, from me or a chatbot. For contracts, royalties, licensing, or copyright, ask your musicians' union, your performing rights organisation, or a lawyer."),
         ]),
    dict(kind="cards", num="07", title="Outro: spread the word",
         beats=[
             dict(say="Friday. A gig only works if people come. Many musicians dread promotion, so the assistant does the first draft, and I make it sound like me."),
             dict(card=("Poster and captions", "Canva Magic Write drafts captions and bios"),
                  say="I design the poster in Canva, and its Magic Write tool drafts social captions from my notes. I rewrite every line so it sounds like me."),
             dict(card=("Newsletter and EPK bio", "Short, long and one-line bio versions"),
                  tts="For my newsletter, I ask for an outline from my gig notes. Then I give it my own bio and ask for short, long, and one line versions for my E P K.",
                  say="For my newsletter, I ask for an outline from my gig notes. Then I give it my own bio and ask for short, long, and one line versions for my EPK."),
             dict(card=("Know the platform rules", "Disclose realistic AI content, like AI music"),
                  tts="If you post music online, learn each platform's rules. YouTube asks creators to disclose realistic A I generated content, including A I music that's the main focus of a video.",
                  say="If you post music online, learn each platform's rules. YouTube asks creators to disclose realistic AI-generated content, including AI music that's the main focus of a video."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Saturday, sound check done. Before I play, three rules for every musician and music teacher who uses A I, whatever you play and whatever tools you choose.",
                  say="Saturday, sound check done. Before I play, three rules for every musician and music teacher who uses AI, whatever you play and whatever tools you choose."),
             dict(card=("1   Your music stays yours", "AI plans, explains and drafts. You write and play."),
                  tts="Rule one: your music stays yours. Let A I plan your practice, explain theory, and draft the admin. The songs and the playing should come from you.",
                  say="Rule one: your music stays yours. Let AI plan your practice, explain theory, and draft the admin. The songs and the playing should come from you."),
             dict(card=("2   Respect the rules", "Others' recordings, platform rules, real advice"),
                  say="Rule two: respect rights and rules. Don't upload others' recordings or scores without permission, follow platform disclosure rules, and take legal questions to the right people."),
             dict(card=("3   Protect your students", "No names or recordings of children in unapproved tools"),
                  say="Rule three: protect your students. Keep names, photos, and recordings of children out of unapproved tools, and check every note before it reaches a family."),
         ]),
    dict(kind="title", title="Play it again", year="",
         sub="Pick one section and try it this week.",
         beats=[
             dict(say="You don't need the whole song at once. Pick one section, maybe a tempo ladder or a student practice sheet, and try it before your next lesson or gig."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
