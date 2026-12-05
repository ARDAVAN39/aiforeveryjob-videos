"""Episode: AI for Making Presentations at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: a countdown to one real-feeling talk. Leila, communications and training lead at a made-up
#   regional ferry operator, Lanternwick Ferries, has seven days to prepare a ten-minute talk for the
#   quarterly all-staff meeting about the new winter timetable and a new booking system. Each chapter is
#   one day: Day 7 the brief (AI interviews her: audience, purpose, time; the one-sentence message),
#   Day 6 the outline (minutes per section, what to cut, manager checks scope), Day 5 first draft slides
#   (Copilot in PowerPoint from a Word file, Gemini in Google Slides, Gamma; confidential data), Day 4
#   pictures and image rights, Day 3 speaker notes in her own words and checking every figure, Day 2
#   rehearsal (Speaker Coach) and tough questions (Copilot's Prepare for Questions skill, role-play),
#   then talk day and the day after (live captions, Accessibility Checker and alt text, follow-up).
#   Theme: AI drafts and rehearses with you; you check every fact, respect image rights and own the words.
#   Name check: a web search for "Lanternwick Ferries" (2026-12-05) found no company of that name, only
#   real operators with unrelated names (Pentland, Orkney, NorthLink, Wightlink). All people are made up:
#   Leila, her manager Owen, operations director Ruth.
#   Different from earlier episodes: consultants.py did storylines/pyramid principle/action titles and a
#   readout; meetings.py did agendas, consent and recaps; spreadsheets.py did formulas, pivots and
#   charts; work_emails.py did email drafting and tone. Here: one talk from request to follow-up, with
#   rehearsal, Q&A prep, image rights and accessibility as the new ground.
#   Scope (queue note): outlining, slides, speaker notes and rehearsal; check every fact and figure;
#   respect image rights (no legal advice: "follow your brand and licensing rules; ask your brand or
#   legal team"); protect confidential data (approved tools only; unannounced plans and booking numbers
#   stay out of other tools). No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-05):
# - Microsoft Copilot Chat as the company's approved assistant (no feature claims beyond chatting about
#   pasted text): https://learn.microsoft.com/en-us/copilot/faq
# - Copilot in PowerPoint creates a new presentation from a prompt or from a Word document; Word Styles
#   help it map the structure; starting from your organisation's template keeps its theme; if the
#   organisation requires a Brand Kit you select it and Copilot applies it; may not be included in your
#   subscription or may depend on organisation settings ("where it's enabled"):
#   https://support.microsoft.com/en-us/copilot-powerpoint
# - Gemini in Google Slides: generate new slides from a prompt ("generated using your current theme"),
#   refer to Drive files with @, generate images; "requires an eligible Google Workspace or Google AI
#   plan" (hence "on eligible plans"): https://support.google.com/docs/answer/14355071?hl=en
#   (image generation also: https://support.google.com/docs/answer/16443280?hl=en)
# - Gamma: "Paste directly if your outline exists in text form", preview, edit in the editor, PowerPoint
#   export (.pptx): https://gamma.app/explore/content/guides/how-do-i-turn-my-outline-into-a-deck-using-ai
# - Copilot in PowerPoint can create custom visuals; for uploaded images you must have the rights and
#   permissions, including consent from everyone depicted; review AI output, it may be inaccurate;
#   "Prepare for Questions" skill: "Analyze presentations to identify potential weak points and
#   anticipate audience questions"; Windows, Mac and web:
#   https://support.microsoft.com/en-us/powerpoint/edit-with-copilot-in-powerpoint
#   (FAQ: Copilot "is also able to generate images using the content on slides"; content "can be
#   inaccurate": https://support.microsoft.com/powerpoint/frequently-asked-questions-about-copilot-in-powerpoint)
# - Copilot adds speaker notes ("Copilot will generate speaker notes"), for all slides or the current
#   slide; keep or discard; requires Copilot in your subscription and enabled by the organisation:
#   https://support.microsoft.com/en-US/PowerPoint/copilot/add-speaker-notes-to-your-presentations-using-copilot
# - Speaker Coach (Slide Show > Rehearse with Coach): feedback on pacing, filler words, reading slide
#   text aloud and more; rehearsal report at the end; "Your speech is sent to Microsoft"; English only:
#   https://support.microsoft.com/powerpoint/rehearse-your-slide-show-with-speaker-coach
# - PowerPoint live captions/subtitles: Slide Show tab > Subtitle Settings; needs a microphone and a
#   reliable internet connection (cloud speech service):
#   https://support.microsoft.com/office/present-with-real-time-automatic-captions-or-subtitles-in-powerpoint-68d20e49-aec3-456a-939d-34a79e8ddd5f
# - Google Slides captions while presenting; microphone on and an active internet connection:
#   https://support.google.com/docs/answer/9109474
# - PowerPoint Accessibility Checker (Review > Check Accessibility); PowerPoint generates alt text for
#   some images, "Always check the autogenerated alt texts"; unique descriptive slide titles:
#   https://support.microsoft.com/office/make-your-powerpoint-presentations-accessible-to-people-with-disabilities-6f7772b2-2f33-4bd2-8ca7-dae3b2b3ef25
#
# Independent fact-check (2026-12-05), each re-opened on the vendor page:
# - Name: "Microsoft 365 Copilot Chat is now named Microsoft Copilot Chat" (learn.microsoft.com/en-us/copilot/manage;
#   the /copilot/faq page could not be opened). Script's "Microsoft Copilot Chat" is current.
# - Copilot in PowerPoint from a Word file: confirmed; Word styles help structure; page recommends starting
#   from the organisation's template (narration changed "with" -> "starting from our company template");
#   Brand Kit via "Select brand"; needs Copilot in the subscription and enabled by the organisation.
# - "Prepare for Questions" skill name and description confirmed verbatim; image rights incl. consent confirmed;
#   Copilot image generation confirmed; Windows, Mac and web.
# - Speaker notes: View > Notes > "Generate speaker notes for all slides" / current slide; Keep it or Discard.
# - Speaker Coach: Slide Show > Rehearse with Coach; pacing, filler words, reading slide text and more;
#   report after each rehearsal; "speech utterances are sent to Microsoft".
# - Gemini in Slides: new slides "using your current theme", reference Drive files, image generation;
#   "requires an eligible Google Workspace or Google AI plan".
# - Gamma: paste outline, edit in editor, .pptx export (gamma.app guide; help.gamma.app could not be opened).
# - Captions: PowerPoint Slide Show > Subtitle Settings, mic, reliable internet; Google Slides captions need
#   mic on and internet. Accessibility Checker (Review > Check Accessibility); auto alt text for photos,
#   stock images and icons, "Always check the autogenerated alt texts".

CHANNEL = "AI for Every Job"
PRESENTER = "presenter_coach"
VOICE = "af_bella"
EPISODE = "AI for Making Presentations at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for Presentations", year="2026",
         sub="Seven days to a ten-minute talk.",
         beats=[
             dict(say="Hi, I'm Leila, communications and training lead at Lanternwick Ferries, a made-up regional ferry company. Seven days from now, I'm presenting at our quarterly all-staff meeting."),
             dict(say="Ten minutes on the new winter timetable and our new booking system. So this episode is a countdown, from the first request to the follow-up the day after."),
             dict(say="AI helps me outline, draft, rehearse and prepare. But every fact and figure gets checked, image rights are respected, and confidential data stays in approved tools."),
         ]),
    dict(kind="cards", num="01", title="Day 7: The brief",
         beats=[
             dict(say="Day seven. Owen, my manager, asks for ten minutes on the winter changes at the all-staff meeting. Before opening any slides, I need to understand the job."),
             dict(card=("Let AI interview you", "Audience, purpose, time, and what people must do after"),
                  say="We use Microsoft Copilot Chat, so I ask: interview me about this talk, one question at a time. Who's listening, what must they do afterwards, and what worries them?"),
             dict(card=("Know the room", "Deck crew, booking office, café staff, managers on video"),
                  say="My answers surprise me. The room is deck crew, booking staff, cafe staff, and managers joining by video. Most care about one question: what changes for my shifts?"),
             dict(card=("One sentence", "The single thing people should remember next week"),
                  say="Then I ask: help me say the whole talk in one sentence. We land on: from January, fewer winter sailings, and every booking goes through one new system."),
         ]),
    dict(kind="cards", num="02", title="Day 6: The outline",
         beats=[
             dict(say="Day six. Ten minutes is shorter than it feels, and first drafts try to say everything. So today is structure and cutting, before any design."),
             dict(card=("Outline with minutes", "Sections, a time for each, and the point of each one"),
                  say="I paste my sentence and notes and ask: build an outline for ten minutes, with a time for each section and the single point each section makes."),
             dict(card=("Ask what to cut", "What could go in a handout instead of on stage?"),
                  say="Next: what here could be a handout instead? It suggests moving the full list of sailing times to a printed sheet. The talk keeps what people must hear."),
             dict(card=("Owen checks the scope", "Your manager confirms the outline before you build"),
                  say="Then I send Owen the outline, not slides. Five minutes of his feedback now saves a day of redesign. AI can't tell me what my manager actually expects."),
         ]),
    dict(kind="cards", num="03", title="Day 5: First draft slides",
         beats=[
             dict(say="Day five. The outline becomes slides. These tools give me a decent first draft fast, so my time goes into what I'll say, not lining up boxes."),
             dict(card=("Copilot in PowerPoint", "A draft deck from a Word file, using your template"),
                  say="I write the outline in Word, using heading styles so the structure carries over, then ask Copilot in PowerPoint to create a presentation from that file, starting from our company template."),
             dict(card=("Gemini in Google Slides", "New slides from a prompt, in your current theme"),
                  say="On Google Workspace, Gemini in Google Slides can, on eligible plans, generate new slides from a prompt in your current theme, and refer to files in Drive."),
             dict(card=("Gamma", "Paste an outline, edit the deck, export to PowerPoint"),
                  say="Tools like Gamma turn a pasted outline into a deck you can edit and export to PowerPoint. Only use one if your company has approved it for work files."),
             dict(tip="Unannounced timetables and booking numbers are confidential: approved tools only.",
                  say="The timetable isn't public yet, and our booking numbers are confidential. So those details only go into tools Lanternwick approved, and anything not yet announced stays off the slides."),
         ]),
    dict(kind="cards", num="04", title="Day 4: Pictures and rights",
         beats=[
             dict(say="Day four. My draft is all text, and ferries are photogenic. But pictures are where well-meaning people get into trouble, so I follow a simple order."),
             dict(card=("Our own photos first", "Company library, with permission from anyone shown"),
                  say="First, our own photo library, like the harbour at dawn. If a colleague's face is visible, I ask them first. No permission, no photo, however good it looks."),
             dict(card=("Licensed, not borrowed", "Licensed stock only, never images found online"),
                  say="Next, licensed stock our company already uses. Never a picture from a search result, or another designer's work. Microsoft's own rule for Copilot uploads: you need the rights."),
             dict(card=("AI images, labelled", "Only where brand rules allow, and say it's AI-made"),
                  say="Copilot in PowerPoint and Gemini in Slides can generate images. I use one only where our brand rules allow, never of real people, and the caption says it's AI-generated."),
             dict(tip="Not sure you can use an image? Ask your brand or legal team. Don't guess.",
                  say="This isn't legal advice, and rules differ between companies and countries. So follow your brand and licensing rules, and if you're unsure, ask your brand or legal team."),
         ]),
    dict(kind="cards", num="05", title="Day 3: Notes and numbers",
         beats=[
             dict(say="Day three. The slides look good now. Today is about what I actually say over them, and making sure every number on screen is right."),
             dict(card=("Notes in your own words", "Draft notes, then rewrite them the way you talk"),
                  say="Copilot can generate speaker notes for every slide. I treat them as a starting point and rewrite each one the way I talk: short prompts, not paragraphs to read out."),
             dict(card=("Tick every figure", "Each time and date against the source timetable"),
                  say="Then every figure: sailing times, dates, the go-live day. I tick each one against the official timetable file from Ruth, our operations director. AI drafts can quietly change numbers."),
             dict(card=("The plain words test", "Ask what a new deckhand wouldn't understand"),
                  say="Last: which words here would a new deckhand not understand? It flags booking system jargon. I swap those for plain words, or explain them out loud."),
         ]),
    dict(kind="cards", num="06", title="Day 2: Rehearse and Q&A",
         beats=[
             dict(say="Day two. Reading notes in my head isn't rehearsing. I need to say it out loud, time it, and hear the hard questions before the room asks."),
             dict(card=("Rehearse with Coach", "Speaker Coach: pace, filler words, reading the slides"),
                  say="PowerPoint's Speaker Coach listens while I practise. It flags my pace, filler words, and reading slides aloud, then gives a report. My speech goes to Microsoft, so check your policy."),
             dict(card=("Prepare for Questions", "A Copilot skill: weak points and likely questions"),
                  say="Copilot in PowerPoint has a skill called Prepare for Questions. It looks for weak points and anticipates audience questions. It found my gap: what happens to existing bookings?"),
             dict(card=("Play the tough crowd", "Role-play a worried colleague, then check your answers"),
                  say="Then: play a tired deckhand worried about shift changes, and push back. I practise answering, and anything I'm unsure about, I check with Ruth instead of trusting AI."),
         ]),
    dict(kind="cards", num="07", title="Talk day and the day after",
         beats=[
             dict(say="Talk day. Managers at the other harbour join on video, and some colleagues are hard of hearing. So accessibility isn't a final polish. It's part of the plan."),
             dict(card=("Live captions", "PowerPoint subtitles or Google Slides captions as you speak"),
                  say="PowerPoint can show live captions as I speak, set up under Subtitle Settings on the Slide Show tab. Google Slides has captions too. Both need a microphone and internet."),
             dict(card=("Accessible slides", "Accessibility Checker, slide titles, reviewed alt text"),
                  say="Before sharing the deck, I run the Accessibility Checker. PowerPoint can suggest alt text for some pictures, but Microsoft says to check it, so I rewrite each one myself."),
             dict(card=("A one-page follow-up", "Key changes, dates, where to ask, checked before sending"),
                  say="The day after, I give Copilot Chat my notes and the questions people asked, and ask for a one-page follow-up. I recheck the dates, Owen reads it, then it goes out."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="One talk, one week of preparation. Here are the three rules underneath every step, whichever slide tools and AI assistants your company has approved for you."),
             dict(card=("1   Check every figure", "Each number and date against the original source"),
                  say="Rule one: check every fact and figure. Dates, times and numbers go back to the original source before they reach a slide, your notes, or the follow-up."),
             dict(card=("2   Respect image rights", "Own or licensed, with consent from the people shown"),
                  say="Rule two: respect image rights. Use your own or licensed pictures, get consent from anyone shown, label AI images, and ask your brand or legal team when unsure."),
             dict(card=("3   Protect the data", "Unannounced plans and numbers: approved tools only"),
                  say="Rule three: protect confidential data. Unannounced plans, internal numbers and personal details only go into approved tools. And it's your name on the talk, so own every word."),
         ]),
    dict(kind="title", title="Start seven days out", year="",
         sub="Pick one step from the countdown and try it on your next talk.",
         beats=[
             dict(say="You don't need every tool. Next time you're asked to present, try one step, maybe the AI interview or the hard questions, and keep what helps."),
             dict(say="This is AI for Every Job, where each episode looks at one kind of work and what AI can honestly do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
