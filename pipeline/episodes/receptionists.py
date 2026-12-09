"""Episode: AI for Receptionists and Front Desk Staff in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the questions people say at the front desk. Made-up receptionist Nadia (presenter, told first person)
#   runs the front desk at a made-up shared office building, Fennick Yard: an old warehouse turned into
#   shared offices for a dozen small companies, with a cafe on the ground floor and bookable meeting rooms.
#   Each card scene is one line she hears or says at the desk ("Can I leave a message?", "Sorry, I'm running
#   late", "Is there parking?", "Open on the bank holiday?", "I've forgotten my pass", "Can you cover
#   Friday?", "Can you show me how?"). Recurring made-up people: Owen (building manager, signs off facts and
#   procedures) and Theo (cafe team, covers the desk and learns the new phone system). No real people.
#   Name check: web search for "Fennick Yard" (2026-12-09) found no business or building of that name (only
#   unrelated railway yards and "Fenny's Yard", a historic brickfield record in Newcastle).
#   Non-clinical setting on purpose (no patients). Different from earlier structures (clock-by-clock day,
#   walking tour stop by stop, papers on the desk, in-service questions, browser tabs, shift times).
#   Differs from physiotherapists.py Q5 (clinic reception templates) and hospitality.py (hotel shifts,
#   guest messaging bot, review replies) and admin_assistants.py (inbox/calendar/travel tabs).
#   Scope (queue note): visitor and caller messages, appointment and booking admin, FAQs, signage, handovers
#   and learning. Employer policy first; no personal, patient or client details in unapproved tools;
#   emergencies and security concerns go to people and procedures (scene 05, rule 2). No medical, legal or
#   financial advice. No prices, statistics or percentages.
#   Date check: 26 December 2026 is a Saturday (25 December 2026 is a Friday).
#
# Claims and where they were verified (vendor sites, checked 2026-12-09):
# - Copilot in Outlook drafting: select Draft with Copilot, type a prompt, Generate; change length or tone
#   or regenerate; select Keep it, then edit and send. Eligibility: page says check with your IT admin if
#   you can't access Copilot in Outlook (-> script says "if your desk uses Outlook with Copilot"):
#   https://support.microsoft.com/en-us/office/draft-an-email-message-with-copilot-in-outlook-3eb1d053-89b8-491c-8a6e-746015238d9b
# - Claude Projects: "self-contained workspaces with their own chat histories and knowledge bases"; upload
#   documents to a project's knowledge base; project instructions; available to all users incl. free:
#   https://support.claude.com/en/articles/9517075-what-are-projects
# - Canva Magic Write "can generate copy from a text prompt or by using existing text in your document";
#   rewrite, shorten, continue or change tone; in designs via Quick actions or "/":
#   https://www.canva.com/help/magic-write/
# - Copilot Chat "automatically provides enterprise data protection when you're signed in with" a work or
#   school account; prompts and responses "aren't used to train foundation models":
#   https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
# - Gemini Notebook (formerly NotebookLM): Flashcards or Quizzes "turning information from your sources into
#   interactive study aids", chosen in the Studio panel:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
#   Rename (as verified for earlier episodes): https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
# - Google Translate Conversation mode (live translate): "Translations play out loud on your phone speakers
#   or headphones. Take turns speaking."; only supported languages:
#   https://support.google.com/translate/answer/6142474?hl=en
#
# Not used: Microsoft Bookings (no AI feature needed or verified), visitor-management AI features (none
#   verified), Gemini in Gmail, ChatGPT (role-play is described generically as "the assistant").


CHANNEL = "AI for Every Job"
PRESENTER = "receptionist"
VOICE = "af_bella"
EPISODE = "AI for Receptionists and Front Desk Staff in 2026"

SCENES = [
    dict(kind="title", title="AI for Receptionists", year="2026",
         sub="Messages. Bookings. FAQs. Signs. Handovers. Learning.",
         beats=[
             dict(say="Hi, I'm Nadia. I run the front desk at Fennick Yard, an old warehouse turned into shared offices. Every day, the same questions land on my desk."),
             dict(tts="So this episode is built from seven things people say at reception, and how A I helps me answer them faster, more clearly, and more kindly.",
                  say="So this episode is built from seven things people say at reception, and how AI helps me answer them faster, more clearly, and more kindly."),
             dict(say="I'll be honest about what it must never touch, like security and emergencies. And at the end, three rules for anyone who works a front desk."),
         ]),
    dict(kind="cards", num="01", title="Can I leave a message?",
         beats=[
             dict(say="The phone rings, a courier is waiting, and a caller asks: can I leave a message for the design studio upstairs? My note ends up half a sentence long."),
             dict(card=("Scribble to clear message", "Who it's for, what they need, and how urgent it is"),
                  say="Afterwards I type my rough note into an approved assistant, without names or numbers, and ask: turn this into a clear message. Who it's for, what they need, how urgent."),
             dict(card=("Draft with Copilot", "In Outlook: describe the email, then adjust tone and length"),
                  say="If your desk uses Outlook with Copilot, choose Draft with Copilot and describe the email. You can change the length or tone, keep the draft, and edit it before sending."),
             dict(card=("Read it back", "The name, number and time must match the caller"),
                  tts="Then I add the caller's details myself and read it back. A I tidies wording well, but it can quietly turn Tuesday into Thursday. Everything must match the call.",
                  say="Then I add the caller's details myself and read it back. AI tidies wording well, but it can quietly turn Tuesday into Thursday. Everything must match the call."),
         ]),
    dict(kind="cards", num="02", title="Sorry, I'm running late",
         beats=[
             dict(say="Ten past nine, a visitor rings: sorry, I'm running late for my meeting in room two. The next booking there starts at ten. Booking admin is a daily puzzle."),
             dict(card=("Templates for the usual", "Confirmations, time changes and running-late replies"),
                  say="Once, I asked an assistant: write short, friendly templates for a booking confirmation, a change of time, and a guest running late. I edited them, and now I reuse them."),
             dict(card=("Spot the clash", "Paste the day's bookings and ask what overlaps"),
                  say="On messy days, I paste the room list with company names removed and ask: which bookings overlap, and which room is free from ten to eleven?"),
             dict(card=("The system is the truth", "Change bookings only in your real booking tool"),
                  say="But the booking system is the truth, not the chat. I make every change in our own system, and I never promise a room until I've seen it free there."),
         ]),
    dict(kind="cards", num="03", title="Is there parking?",
         beats=[
             dict(tts="Is there parking? Is there a lift? Can I bring my dog? I answer these all day. So I built a proper answer sheet, and A I helped me write it.",
                  say="Is there parking? Is there a lift? Can I bring my dog? I answer these all day. So I built a proper answer sheet, and AI helped me write it."),
             dict(card=("Facts first, then words", "Owen confirms every answer before anyone uses it"),
                  tts="First I listed the facts myself: the bike store, the nearest public car park, step free entry, opening hours. Owen, our building manager, checked each one. A I only did the wording.",
                  say="First I listed the facts myself: the bike store, the nearest public car park, step free entry, opening hours. Owen, our building manager, checked each one. AI only did the wording."),
             dict(card=("Claude Projects", "Upload reference files and set instructions for a project"),
                  say="In Claude, a project lets you upload reference files and give instructions. I added our approved answer sheet, then asked: reply to this visitor email using only these facts."),
             dict(card=("If it isn't there, say so", "Ask it to flag questions the sheet can't answer"),
                  say="I also tell it: if the answer isn't in the sheet, say so, don't guess. A confident wrong answer about access is worse than: let me check for you."),
         ]),
    dict(kind="cards", num="04", title="Open on the bank holiday?",
         beats=[
             dict(say="Every December somebody asks: are you open on the bank holiday? So now I make the notices early. A sign for the door, and an email to every tenant."),
             dict(card=("Canva Magic Write", "Writes, shortens or changes the tone of text in a design"),
                  say="For signs I use Canva. Its Magic Write can draft text from a prompt or shorten what's there. I ask: make this closure notice fit one sign, in plain words."),
             dict(card=("Short and plain", "One instruction per line, no jargon"),
                  say="For directions, I ask: rewrite these lift directions for someone in a hurry. Short sentences, one instruction per line, no jargon. Then I walk the route myself."),
             dict(card=("Check every date twice", "AI can pair a date with the wrong weekday"),
                  tts="And every date gets checked against a calendar, and with Owen. A I can happily write Monday the twenty sixth when it's a Saturday. A wrong date on a door causes chaos.",
                  say="And every date gets checked against a calendar, and with Owen. AI can happily write Monday the twenty sixth when it's a Saturday. A wrong date on a door causes chaos."),
         ]),
    dict(kind="cards", num="05", title="I've forgotten my pass",
         beats=[
             dict(tts="Some questions are not for A I at all. Someone says: I work here, I've forgotten my pass, can you just let me in? That follows our security procedure, every time.",
                  say="Some questions are not for AI at all. Someone says: I work here, I've forgotten my pass, can you just let me in? That follows our security procedure, every time."),
             dict(card=("Security: the procedure", "Access and ID checks follow your site's rules"),
                  tts="Access, I D checks, a suspicious parcel, someone who won't leave: I follow our procedure and call the right person. No chatbot decides who gets through the door.",
                  say="Access, ID checks, a suspicious parcel, someone who won't leave: I follow our procedure and call the right person. No chatbot decides who gets through the door."),
             dict(card=("Emergencies: people first", "Alarms and incidents go to people and plans"),
                  say="A fire alarm, someone taken ill, a threat: I don't open an app. I follow the emergency plan, call the emergency services when needed, and tell the building manager."),
             dict(card=("Where AI can help", "Turn the approved procedure into a desk checklist"),
                  tts="A I helps before anything happens. Owen gave me our approved procedure, and I asked: turn this into a one page desk checklist without changing any step. He signed it off.",
                  say="AI helps before anything happens. Owen gave me our approved procedure, and I asked: turn this into a one page desk checklist without changing any step. He signed it off."),
             dict(tip="No visitor names, plates or ID details in unapproved tools.",
                  tts="And visitor information stays out of unapproved tools. No names, registration plates, phone numbers or I D details. Your employer's policy says which tools you may use.",
                  say="And visitor information stays out of unapproved tools. No names, registration plates, phone numbers or ID details. Your employer's policy says which tools you may use."),
         ]),
    dict(kind="cards", num="06", title="Can you cover Friday?",
         beats=[
             dict(say="I'm off on Friday, so I asked Theo from the café team: can you cover the desk? He said yes. Now I owe him a handover, not a pile of sticky notes."),
             dict(card=("Copilot Chat at work", "Signed in with a work account: enterprise data protection"),
                  say="We use Copilot Chat, signed in with work accounts, which gives enterprise data protection. That's the tool our employer approved, so that's where my handover gets drafted."),
             dict(card=("Notes into a handover", "Urgent first, then deliveries, bookings and contacts"),
                  say="I paste my notes and ask: turn this into a handover. Urgent items first, then expected deliveries, room bookings, and who to call for what. One page."),
             dict(card=("Ask what's missing", "What would a stand-in need that isn't here?"),
                  say="Then my favourite prompt: you're covering this desk for the first time, what would you ask? It often spots what I forgot, like resetting the meeting room screen."),
         ]),
    dict(kind="cards", num="07", title="Can you show me how?",
         beats=[
             dict(say="Last month we got a new phone system, and Theo asked: can you show me how it works? Honestly, I was still learning too. So we learned together."),
             dict(card=("Gemini Notebook", "Upload the guide, then make flashcards or quizzes"),
                  tts="We uploaded the supplier's user guide to Gemini Notebook, formerly Notebook L M. In its Studio panel it makes flashcards or quizzes from your sources. We still check answers against the guide.",
                  say="We uploaded the supplier's user guide to Gemini Notebook, formerly NotebookLM. In its Studio panel it makes flashcards or quizzes from your sources. We still check answers against the guide."),
             dict(card=("Role-play the hard call", "Practise a caller who is upset or in a hurry"),
                  say="Then we practised calls. I ask the assistant: play an annoyed caller whose parcel went to the wrong floor. Theo answers, and afterwards we ask for feedback on his tone."),
             dict(card=("Google Translate", "Conversation mode: fine for directions, not key info"),
                  say="For visitors who speak another language, Google Translate has a conversation mode that plays translations aloud. Fine for directions. For anything important, use a proper translation or a fluent colleague."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Three rules I'd pin above every front desk. They're short, they work with any tool, and they keep visitors, tenants and you out of trouble."),
             dict(card=("1   Follow the policy", "Approved tools only; no visitor or client details"),
                  tts="Rule one: follow your employer's A I policy. Use only approved tools, and keep personal details of visitors, callers, tenants and clients out of anything that isn't approved.",
                  say="Rule one: follow your employer's AI policy. Use only approved tools, and keep personal details of visitors, callers, tenants and clients out of anything that isn't approved."),
             dict(card=("2   People handle risk", "Security and emergencies follow your procedures"),
                  say="Rule two: people handle risk. Security concerns, access and emergencies go straight to the right person and the agreed procedure, never to a chatbot. People act first."),
             dict(card=("3   Read it back", "Names, numbers, dates and facts, checked by you"),
                  say="Rule three: read it back. Every message, sign and reply gets your own check: names, numbers, dates and facts. If it leaves your desk, it's yours."),
         ]),
    dict(kind="title", title="Answer one question", year="",
         sub="Pick the question you hear most and try it this week.",
         beats=[
             dict(tts="You don't need all of this tomorrow. Pick the question you hear most at your desk, build one good answer with A I, check it, and see how your week feels.",
                  say="You don't need all of this tomorrow. Pick the question you hear most at your desk, build one good answer with AI, check it, and see how your week feels."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
