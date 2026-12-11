"""Episode: AI for Public Speaking at Work in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: "a ladder of audiences, from one listener to a hundred", and every speaking moment has NO slides.
#   Made-up production team leader Renata (early forties, presenter, told first person, Brazilian-British)
#   at a made-up bicycle factory, Tamberlow Cycles. Each card scene title starts with the size of the
#   audience: 1 listener (operations director Dariusz asks an unexpected corridor question: likely
#   questions, answer/reason/next step, ChatGPT Voice role-play and transcript), 6 (the morning stand-up:
#   three points, write for the ear, Word Read Aloud, time it), 15 (a Teams planning meeting:
#   one point plus one example, swap the jargon, Teams Speaker Coach), 25 (a shop-floor briefing: Google
#   Docs voice typing, say the key point twice; safety wording only from
#   the official procedure), 40 (introducing a guest, Ottilie from a cycling charity: facts from the
#   guest, why it matters, say the name right), 60 (Bev's leaving toast: real stories with permission,
#   AI orders but never invents, kindness check), 100 (an online panel: Gemini Live and Claude voice mode
#   rehearsal, "I don't know yet"). Seven card scenes. AI is a sparring partner; the speaker reads the room,
#   tells only true stories and owns the words.
#   Different from presentations.py (one slide talk on a seven-day countdown: decks, Copilot in PowerPoint,
#   Gemini in Slides, Gamma, image rights, speaker notes, PowerPoint Speaker Coach, Prepare for Questions,
#   captions, Accessibility Checker): none of those features are used here and there are no slides. The
#   Teams Speaker Coach used here is the separate Teams meetings feature. Different from meetings.py
#   (agendas, consent, AI note takers, recaps) and job_interview.py (one-week interview countdown, STAR,
#   mock interviews): here it is everyday speaking moments ordered by audience size, a structure device
#   not used before (earlier: weekdays, kit bags, checkpoints, myths, survey stops, months, tabs, shift
#   times, countdowns).
#   Name check (2026-12-11): web searches for "Tamberlow" and "Tamberlow Cycles" OR "Tamberlow bikes" OR
#   "Tamberlow Ltd" found no company, brand or place of that name (only Tamburlaine, Tadlow and real
#   bicycle makers with unrelated names such as Pashley and Roberts). Renata, Dariusz, Ottilie, Bev and
#   Tamberlow: not used in pipeline/episodes or log.md (grep, 2026-12-11).
#   Scope: practical preparation only; no health, anxiety, breathing or medical advice. Never present an
#   AI-made story as a true one; facts about real people come from those people. Company plans, customer
#   names and colleagues' details only in employer-approved tools. Safety content comes from the official
#   procedure, never from an AI rewrite. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor sites, checked 2026-12-11):
# - ChatGPT Voice: Voice icon in the message bar (iOS, Android) or prompt window (web); "you can interrupt
#   or continue speaking while ChatGPT is responding"; "After you end a Voice conversation, its transcript
#   is added to the chat" (may not match exactly); Free has limited access, so "free" is not claimed:
#   https://help.openai.com/en/articles/8400625-voice-mode-faqs (re-verified by fact-check 2026-12-11)
# - Word Read Aloud: "On the Review tab, select Read Aloud", then Play; reading speed and voice in settings:
#   https://support.microsoft.com/en-us/office/listen-to-your-word-documents-with-read-aloud-5a2de7f3-1ef4-4795-b24e-64fc2731b001
# - Speaker Coach in Microsoft Teams meetings: More actions > Language and speech > Turn on Speaker Coach;
#   "private, personalized insight"; "Live insights are only seen by you"; summary report after the
#   meeting; English only; not in channel meetings or Meet now:
#   https://support.microsoft.com/teams/meetings-events/speaker-coach-in-microsoft-teams-meetings
#   Admins can turn it off with the AllowMeetingCoach meeting policy (hence "if your organisation allows
#   it"): https://learn.microsoft.com/en-nz/Microsoftteams/meeting-speaker-coach
# - Google Docs voice typing: Tools > Voice typing, click the microphone; Chrome, Edge and Safari:
#   https://support.google.com/docs/answer/4492226?hl=en
# - Gemini Live: open the Gemini app and tap Live; Android phones and tablets (not in the web app); "you
#   can interrupt it by talking"; use cases include "Practice aloud" and "Rehearse for important moments
#   in a more natural and conversational way": https://support.google.com/gemini/answer/15274899?hl=en
# - Claude voice mode: on Claude mobile (iOS, Android), Claude Desktop and the web, all plans; sound wave
#   icon: https://support.claude.com/en/articles/11101966-use-voice-mode
# Independent fact-check 2026-12-11: every URL above re-fetched and each claim in say/cards/tips matched;
#   Teams admin page also says "Speaker Coach is on by default"; Word page: Read Aloud needs Office 2019,
#   2021 or Microsoft 365 (script names no version). "Tamberlow" re-searched: no real company found.
# Not used: PowerPoint Speaker Coach, Copilot "Prepare for Questions", captions (all in presentations.py);
#   Microsoft Copilot voice (not checked this run); Yoodli (used in job_interview.py).
CHANNEL = "AI for Every Job"
PRESENTER = "public_speaker"
VOICE = "af_heart"
EPISODE = "AI for Public Speaking at Work in 2026"

SCENES = [
    dict(kind="title", title="AI for Public Speaking", year="2026",
         sub="No slides. From one listener to a hundred.",
         beats=[
             dict(tts="Most speaking at work has no slides: a stand-up update, a point in a big meeting, a toast for a colleague. In 2026, A I can be a patient practice partner for all of it.",
                  say="Most speaking at work has no slides: a stand-up update, a point in a big meeting, a toast for a colleague. In 2026, AI can be a patient practice partner for all of it."),
             dict(say="I'm Renata, a production team leader at Tamberlow Cycles, a made up bicycle factory. Today we climb a ladder of audiences, from one listener up to a hundred."),
             dict(tts="One promise first. A I helps me prepare and practise. The words I say, the stories I tell, and the judgement about the room all stay mine.",
                  say="One promise first. AI helps me prepare and practise. The words I say, the stories I tell, and the judgement about the room all stay mine."),
         ]),
    dict(kind="cards", num="01", title="1 listener: the question",
         beats=[
             dict(tts="One listener. Our operations director, Daryush, stops me in the corridor: where are we on the new wheel line? No warning, no slides, and he wants a clear answer.",
                  say="One listener. Our operations director, Dariusz, stops me in the corridor: where are we on the new wheel line? No warning, no slides, and he wants a clear answer."),
             dict(card=("Guess the questions", "Ask what your boss is likely to ask about your work"),
                  say="So I prepare for surprises. I describe my project in general terms and ask: what five questions might a director ask about this, and which would I least like to hear?"),
             dict(card=("Answer, reason, next step", "Three short sentences, not the whole history"),
                  say="Then I practise a pattern: answer, reason, next step. The assistant cuts my rambling reply into those three sentences, and I say them in my own words."),
             # source: https://help.openai.com/en/articles/8400625-voice-mode-faqs
             dict(card=("ChatGPT Voice", "Talk it through out loud, then read the transcript"),
                  tts="Chat G P T Voice lets me speak instead of type. I say: play my director and ask those questions one at a time. A transcript appears afterwards, so I can see where I wandered.",
                  say="ChatGPT Voice lets me speak instead of type. I say: play my director and ask those questions one at a time. A transcript appears afterwards, so I can see where I wandered."),
         ]),
    dict(kind="cards", num="02", title="6 listeners: stand-up",
         beats=[
             dict(say="Six listeners. Every morning we hold a short stand-up beside the assembly line, and I get about a minute. A minute goes very fast when you ramble."),
             dict(card=("Cut it to three points", "Paste your notes and ask which three matter today"),
                  say="I paste my scribbled notes and ask: which three points does the team need today, and what can wait for the noticeboard? Three points fit into a minute, and people remember them."),
             dict(card=("Write for the ear", "Short sentences, the main point first, no brackets"),
                  say="Then: rewrite this to be spoken, not read. Short sentences, the main point first, nothing in brackets. Writing for the ear is different from writing an email."),
             # source: https://support.microsoft.com/en-us/office/listen-to-your-word-documents-with-read-aloud-5a2de7f3-1ef4-4795-b24e-64fc2731b001
             dict(card=("Read Aloud in Word", "Review tab: hear your script before you say it"),
                  say="In Word, Read Aloud on the Review tab reads my script back. If a sentence sounds clumsy in a computer voice, it will in mine too. Then I time it on my phone."),
         ]),
    dict(kind="cards", num="03", title="15 listeners: a meeting",
         beats=[
             dict(say="Fifteen listeners: the monthly planning meeting on Teams, with managers from three sites. I have one idea about the paint shop schedule, and I want to say it clearly."),
             dict(card=("One point, one example", "Shape what you want to say before the call"),
                  say="Before the call I ask: help me say this idea in two sentences, then add the one real example I give you. Which part might confuse people?"),
             dict(card=("Swap the jargon", "Ask which words other teams won't know"),
                  say="Our team has its own words for everything. So I ask: which words here would someone from finance or sales not understand? Then I swap them for plain ones."),
             # source: https://support.microsoft.com/teams/meetings-events/speaker-coach-in-microsoft-teams-meetings
             dict(card=("Speaker Coach in Teams", "Private live tips while you speak, and a report after"),
                  say="Teams has Speaker Coach for meetings, if your organisation allows it. Under More actions, then Language and speech, you turn it on. Its tips are private to you, and a report follows the meeting."),
         ]),
    dict(kind="cards", num="04", title="25 listeners: shop floor",
         beats=[
             dict(say="Twenty five listeners. On Monday I brief the whole shift on a change to how we pack finished bikes. No slides, machines humming, everyone standing."),
             # source: https://support.google.com/docs/answer/4492226?hl=en
             dict(card=("Talk first, then tidy", "Google Docs voice typing: speak your draft, then edit"),
                  say="I draft by talking. In Google Docs, Tools, then Voice typing, turns my speech into text. Then the assistant tidies it into short spoken sentences, keeping my own words where it can."),
             dict(card=("Say the key point twice", "Open with it and close with it, for anyone who drifted"),
                  say="Then I ask where to repeat the main point. On a noisy floor people arrive late or miss a sentence, so I say it at the start and again at the end."),
             dict(tip="Safety steps come from the official procedure, never from an AI rewrite.",
                  tts="One firm rule. Anything about safety comes from our official procedure and the people who own it. A I can help with the words around it, but it never rewrites a safety step.",
                  say="One firm rule. Anything about safety comes from our official procedure and the people who own it. AI can help with the words around it, but it never rewrites a safety step."),
         ]),
    dict(kind="cards", num="05", title="40 listeners: a guest",
         beats=[
             dict(tts="Forty listeners. Ottilee, a trainer from a cycling safety charity, is visiting, and I introduce her at lunchtime. A good introduction is short, and all about the guest.",
                  say="Forty listeners. Ottilie, a trainer from a cycling safety charity, is visiting, and I introduce her at lunchtime. A good introduction is short, and all about the guest."),
             dict(card=("Ask the guest", "Get the facts from them, not from a chatbot"),
                  tts="Assistants can confidently invent job titles and achievements for real people. So I email Ottilee and ask: what would you like me to say about you? Her answer is my only source.",
                  say="Assistants can confidently invent job titles and achievements for real people. So I email Ottilie and ask: what would you like me to say about you? Her answer is my only source."),
             dict(card=("Why should we listen?", "Link the guest to what your audience cares about"),
                  say="I give the assistant her answer and ask for a short introduction that explains why her talk matters to people who ride to work. I cut anything that sounds like an advert."),
             dict(card=("Say the name right", "Ask the person, practise it, never guess"),
                  tts="Names matter most. A I cannot tell me how Ottilee says her own name. So I asked her, wrote it down the way it sounds, and practised it out loud.",
                  say="Names matter most. AI cannot tell me how Ottilie says her own name. So I asked her, wrote it down the way it sounds, and practised it out loud."),
         ]),
    dict(kind="cards", num="06", title="60 listeners: a toast",
         beats=[
             dict(say="Sixty listeners. Bev from the wheel shop is retiring after many years, and I'm giving the leaving speech in the canteen. This is the one where people really listen."),
             dict(card=("Collect real stories", "Ask colleagues for moments, and check they're OK to share"),
                  tts="The good material isn't inside any A I. I ask colleagues for one memory of Bev each, and check every story is fine to tell in front of the canteen.",
                  say="The good material isn't inside any AI. I ask colleagues for one memory of Bev each, and check every story is fine to tell in front of the canteen."),
             dict(card=("Structure, not stories", "Let AI order your material, never invent it"),
                  say="Then I give the assistant my notes and ask for an order: warm opening, two stories, thanks, a toast. If it adds a funny story that never happened, I delete it."),
             dict(card=("The kindness check", "Could any line embarrass Bev or leave someone out?"),
                  say="Finally I ask: could any line embarrass Bev, or forget a team she worked with? A toast is for her, not for the laugh. I decide what stays."),
         ]),
    dict(kind="cards", num="07", title="100 listeners: a webinar",
         beats=[
             dict(say="A hundred listeners. I'm on a short online panel for local manufacturers about training new starters. Three speakers, a host, questions from the chat, and no slides."),
             # source: https://support.google.com/gemini/answer/15274899?hl=en
             dict(card=("Gemini Live", "Rehearse out loud in the Gemini app on Android"),
                  say="Gemini Live, in the Gemini app on Android, is built for conversation; Google suggests it for practising aloud. I say: be the host, introduce me, then ask follow up questions."),
             # source: https://support.claude.com/en/articles/11101966-use-voice-mode
             dict(card=("Claude voice mode", "Spoken practice on your phone, desktop or the web"),
                  say="Claude has a voice mode too, on mobile, desktop and the web. I ask it to play a viewer who disagrees with me, so I practise staying polite and on topic."),
             dict(card=("Say: I don't know yet", "Practise saying it, then really follow up"),
                  say="Someone will ask something I can't answer. So I practise one honest line: good question, I don't know yet, and I'll post the answer after the session. Then I do."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for speaking at work with A I, whether you're talking to one person in a corridor or to a hundred people on a screen.",
                  say="Finally, three rules for speaking at work with AI, whether you're talking to one person in a corridor or to a hundred people on a screen."),
             dict(card=("1   Your stories, true", "Never present an AI-made anecdote as your own"),
                  tts="Rule one: your stories must be true. A I can order your material and polish a line, but every memory and example you tell comes from your own real life.",
                  say="Rule one: your stories must be true. AI can order your material and polish a line, but every memory and example you tell comes from your own real life."),
             dict(card=("2   You read the room", "AI can't see faces, so adjust as you speak"),
                  say="Rule two: you read the room. An assistant cannot see bored faces, a puzzled new starter or a sad colleague. Watch your listeners, and change course when you need to."),
             dict(card=("3   Protect the details", "Plans, names and numbers in approved tools only"),
                  say="Rule three: protect the details. Company plans, customer names and colleagues' personal information only go into tools your employer approves. Practise with general descriptions instead."),
         ]),
    dict(kind="title", title="Say it out loud once", year="",
         sub="Pick your next speaking moment and rehearse it with AI.",
         beats=[
             dict(say="You don't need a big stage for any of this. Take your next stand-up or meeting, cut it to three points, and say it out loud once before you walk in."),
             dict(tts="This channel is A I for Every Job. In every episode we take one job and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one job and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
