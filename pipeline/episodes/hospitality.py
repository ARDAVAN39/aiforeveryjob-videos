"""Episode: AI for Hotel and Hospitality Workers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: around the clock. One 24-hour day at a made-up twelve-room seaside hotel, the Saltmarsh Inn:
#   night audit, an early check-out, the housekeeping board, the guest inbox, a new starter,
#   review replies, and a late arrival in another language. Each scene is one moment of the day.
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Microsoft Copilot Chat (enterprise data protection when signed in with a work or school account;
#     prompts and responses "aren't used to train foundation models"):
#     https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
# - DeepL document translation (Word, PowerPoint, PDF and more; translated document keeps its
#     original formatting): https://www.deepl.com/en/blog/transform-document-translation-deepl
# - Google Translate camera translation (Translate app: tap Camera, point at text):
#     https://support.google.com/translate/answer/6142483
# - Google Translate conversation mode ("Translations play out loud... Take turns speaking"):
#     https://support.google.com/translate/answer/6142474
# - Canary Technologies AI Guest Messaging (automates most inquiries; when it can't answer it
#     "automatically redirects the message to your team"; automatic translations):
#     https://canarytechnologies.com/products/ai-guest-messaging
# - Claude file uploads (PDF, DOCX and more; files in a chat or a project):
#     https://support.claude.com/en/articles/8241126-upload-files-to-claude
# - Gemini web app + Business Profile ("Draft or delete replies to customer feedback"; personal Google
#     Account only, not for owners/managers of more than one verified profile, 18+, web app only):
#     https://support.google.com/business/answer/17142585
# - ChatGPT: named only as a general assistant, no feature claims.
# No legal advice: refunds, compensation, liability and data-protection questions go to the manager and
# hotel policy. Guest data never goes into public tools. Allergens: the kitchen and labels decide.
# Safety and legal notices in other languages are checked by a fluent speaker.

CHANNEL = "AI for Every Job"
PRESENTER = "hospitality"
VOICE = "am_michael"
EPISODE = "AI for Hotel and Hospitality Workers in 2026"

SCENES = [
    dict(kind="title", title="AI for Hospitality", year="2026",
         sub="One made-up hotel. Twenty-four hours. Where AI helps.",
         beats=[
             dict(tts="Hotel work never stops. Guests message at midnight, reviews land at lunch, and someone always arrives late speaking another language. In 2026, A I can carry some of that load.",
                  say="Hotel work never stops. Guests message at midnight, reviews land at lunch, and someone always arrives late speaking another language. In 2026, AI can carry some of that load."),
             dict(say="So we spend one full day at a made up hotel, the Saltmarsh Inn, twelve rooms by the sea, from the night audit to a late arrival before midnight."),
             dict(tts="Two promises before we start. Guest data stays protected, and A I never gives legal advice or makes promises for the hotel. Your policy and your manager decide those.",
                  say="Two promises before we start. Guest data stays protected, and AI never gives legal advice or makes promises for the hotel. Your policy and your manager decide those."),
         ]),
    dict(kind="cards", num="01", title="2 a.m. Night audit",
         beats=[
             dict(say="Two in the morning. Priya is on nights at the Saltmarsh. The audit balances, but her log is pure scribble: a noisy room, a broken ice machine, a lost key card."),
             # source: https://support.microsoft.com/en-US/Privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
             dict(card=("Copilot Chat at work", "Work sign-in adds enterprise data protection"),
                  tts="If the hotel uses Microsoft three sixty five, Copilot Chat with her work sign in includes enterprise data protection. Microsoft says those prompts and responses aren't used to train its foundation models.",
                  say="If the hotel uses Microsoft 365, Copilot Chat with her work sign in includes enterprise data protection. Microsoft says those prompts and responses aren't used to train its foundation models."),
             dict(card=("Notes into a handover", "Urgent items first, then follow-ups and who owns them"),
                  say="She pastes her notes, with names and room numbers removed, and asks: turn this into a handover for the morning team. Urgent first, then follow ups, then who owns each one."),
             dict(card=("Read it before you send", "Check nothing was dropped or invented"),
                  say="Then she reads it against her own log. Summaries can quietly drop the one thing that mattered, like the guest who asked for a six o'clock wake up call."),
             dict(tip="Never paste guest names, room numbers, ID or card details into public AI tools.",
                  tts="Here is the rule for the whole day. Guest names, room numbers, passport or I D details and card numbers never go into public A I tools. Use only what your hotel approves.",
                  say="Here is the rule for the whole day. Guest names, room numbers, passport or ID details and card numbers never go into public AI tools. Use only what your hotel approves."),
         ]),
    dict(kind="cards", num="02", title="6 a.m. Early check-out",
         beats=[
             dict(say="Six in the morning. A guest checks out early, and unhappy. A wedding party kept him awake, and he wants to know what the hotel will do about it."),
             dict(card=("Calm words, fast", "A short, sincere follow-up with no excuses or blame"),
                  tts="After he leaves, Priya asks an assistant like Chat G P T or Claude: write a short, sincere follow up to a guest kept awake by noise. No excuses, no blame, warm tone.",
                  say="After he leaves, Priya asks an assistant like ChatGPT or Claude: write a short, sincere follow up to a guest kept awake by noise. No excuses, no blame, warm tone."),
             dict(card=("No promises in the draft", "Refunds and compensation are the manager's call"),
                  say="She deletes any line that offers a refund, a discount or a free night. Compensation and refund disputes follow hotel policy, and the duty manager decides, not a chatbot."),
             dict(card=("Log it for the day team", "One clear note in the hotel's own system"),
                  tts="Last, she adds a one line note in the hotel's own P M S, the property management system, so the manager sees it before the guest calls back.",
                  say="Last, she adds a one line note in the hotel's own PMS, the property management system, so the manager sees it before the guest calls back."),
         ]),
    dict(kind="cards", num="03", title="8 a.m. Housekeeping board",
         beats=[
             dict(say="Eight o'clock. Tomasz runs housekeeping. Seven departures, an early arrival, two stay overs, and one housekeeper off sick. The board needs a plan before nine."),
             dict(card=("Plan the order", "Early arrivals first; flag what might not finish"),
                  say="Without room numbers, he describes the workload and asks: help me plan the order for two housekeepers, early arrival first, and flag anything that might not be ready by three."),
             # source: https://www.deepl.com/en/blog/transform-document-translation-deepl
             dict(card=("DeepL for the checklist", "Translates a whole file and keeps its formatting"),
                  tts="His team speaks four languages. Deep L can translate a whole Word or P D F checklist and keep its formatting. Then a fluent colleague checks the steps for chemicals and safety.",
                  say="His team speaks four languages. DeepL can translate a whole Word or PDF checklist and keep its formatting. Then a fluent colleague checks the steps for chemicals and safety."),
             # source: https://support.google.com/translate/answer/6142483
             dict(card=("Translate with the camera", "Point the Translate app at a handwritten note"),
                  say="When a housekeeper leaves a handwritten note in her own language, the Google Translate app can translate it through the camera. Fine for a quick note, not anything official."),
         ]),
    dict(kind="cards", num="04", title="11 a.m. Guest messages",
         beats=[
             dict(say="Eleven o'clock, and the inbox is busy. Is breakfast still on? Can I park a van? Is there a lift? The same ten questions, over and over, all morning."),
             # source: https://canarytechnologies.com/products/ai-guest-messaging
             dict(card=("Canary AI Guest Messaging", "Answers common questions; passes the rest to staff"),
                  tts="Hotels using Canary Technologies can switch on its A I guest messaging. Canary says it automates most guest inquiries, and redirects the message to your team when it can't answer.",
                  say="Hotels using Canary Technologies can switch on its AI guest messaging. Canary says it automates most guest inquiries, and redirects the message to your team when it can't answer."),
             dict(card=("Feed it true answers", "Parking, lift and breakfast facts kept current"),
                  say="Whatever tool you use, it is only as good as the facts you give it. Keep the hotel's answers on parking, the lift and breakfast times current and approved."),
             dict(card=("Allergens: ask the kitchen", "The kitchen and the labels decide, never a bot"),
                  say="Then a guest asks: is the breakfast granola nut free? That message goes to a person. Allergens are decided by the kitchen and the product labels, never by a bot."),
         ]),
    dict(kind="cards", num="05", title="2 p.m. The new starter",
         beats=[
             dict(say="Two in the afternoon. Jade starts on reception tomorrow. The manager has a thick standards folder, and no time to sit with her for a whole shift."),
             # source: https://support.claude.com/en/articles/8241126-upload-files-to-claude
             dict(card=("Quiz from the folder", "Upload the hotel's guide and ask for questions"),
                  say="If the hotel approves it, the manager uploads the reception guide to Claude and asks: write ten quiz questions on check in, key cards and the fire procedure, with answers."),
             dict(card=("Role-play a hard guest", "Practise a booking that can't be found"),
                  say="Jade can practise too. Prompt: play a tired guest whose booking we can't find. Be realistic, then tell me what I did well and what to say differently."),
             dict(card=("The trainer has final say", "Fire and safety steps come from the hotel"),
                  say="The honest limit: an assistant can get details wrong. Fire, security and cash handling steps come from the hotel's own procedures and the trainer, and those always win."),
         ]),
    dict(kind="cards", num="06", title="4 p.m. Review replies",
         beats=[
             dict(say="Four o'clock. Three new reviews. One loves the sea view, one is lukewarm, and one is the noisy wedding guest, with one star and a very long paragraph."),
             # source: https://support.google.com/business/answer/17142585
             dict(card=("Gemini review replies", "Connect your Business Profile; it drafts replies"),
                  say="Google says that once you connect your Business Profile to the Gemini web app, Gemini can draft replies to reviews. It needs a personal Google account and only one profile."),
             dict(card=("Thank, own it, invite back", "Specific and short; no booking details in public"),
                  say="For the angry review, ask: thank them, acknowledge the noise without excuses, say what changed, and invite them back. Never mention room numbers or booking details in public."),
             dict(card=("Escalate the serious ones", "Injury, theft or legal threats go to the manager"),
                  say="If a review mentions injury, theft or a legal threat, don't reply from a draft. Send it to the manager. That is a policy decision, not a writing task."),
         ]),
    dict(kind="cards", num="07", title="11 p.m. Late arrival",
         beats=[
             dict(say="Eleven at night, full circle. A couple from Brazil arrive after a delayed flight, exhausted, with little English. Priya is back on nights, and speaks no Portuguese."),
             # source: https://support.google.com/translate/answer/6142474
             dict(card=("Conversation mode", "Take turns speaking; translations play out loud"),
                  say="Google Translate's conversation mode lets them take turns speaking, and the translation plays out loud. Breakfast times, the Wi-Fi and the way to their room take a minute."),
             dict(card=("A checked welcome sheet", "Translated in advance, checked by a fluent speaker"),
                  tts="Better still, prepare ahead. The welcome sheet already exists in Portuguese, translated with Deep L weeks ago, then checked by a fluent speaker, because the fire exit instructions are on it.",
                  say="Better still, prepare ahead. The welcome sheet already exists in Portuguese, translated with DeepL weeks ago, then checked by a fluent speaker, because the fire exit instructions are on it."),
             dict(card=("Know when to get help", "Medical or safety issues: a person, not an app"),
                  say="And if something serious comes up, a medical need or a safety worry, translation is not enough. Follow the hotel's emergency procedure and get a person who can help."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="That's twenty four hours at the Saltmarsh Inn. Before we finish, three rules for anyone in hospitality using A I, at the desk, on the floor or in the back office.",
                  say="That's twenty four hours at the Saltmarsh Inn. Before we finish, three rules for anyone in hospitality using AI, at the desk, on the floor or in the back office."),
             dict(card=("1   Protect guest data", "No names, rooms, IDs or card details in public tools"),
                  say="Rule one: protect guest data. Names, room numbers, passport and card details stay out of public tools. Use the hotel's approved systems, and describe the situation, not the person."),
             dict(card=("2   Policy, not the bot", "Refunds, liability and data law go to your manager"),
                  tts="Rule two: policy, not the bot. A I gives no legal advice. Refund disputes, liability and data protection questions go to your manager and your hotel's policy.",
                  say="Rule two: policy, not the bot. AI gives no legal advice. Refund disputes, liability and data protection questions go to your manager and your hotel's policy."),
             dict(card=("3   A person checks it", "Allergens, safety notices and replies get human eyes"),
                  say="Rule three: a person checks it. Allergens come from the kitchen and labels. Safety and legal notices in other languages are checked by a fluent speaker. Every reply gets read."),
         ]),
    dict(kind="title", title="Start with one shift", year="",
         sub="Pick one moment from this day and try it this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one moment from the day, maybe the night handover or the review replies, and try it on your next shift."),
             dict(tts="This channel is A I for Every Job. Each episode shows what A I can really do for one profession. Subscribe, and comment which job we should cover next.",
                  say="This channel is AI for Every Job. Each episode shows what AI can really do for one profession. Subscribe, and comment which job we should cover next."),
         ]),
]
