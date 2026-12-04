"""Episode: AI for Writing Clear Work Emails in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: seven emails from one working day. Farah, partnerships and accounts lead at a made-up tile and
#   stone supplier, Kingfisher Tiles, walks through one day's emails by the clock: the ask with a deadline,
#   the long thread she inherits, bad news to a customer, saying no, following up without nagging, three
#   lines to the managing director, and the angry draft she doesn't send. Each scene shows the prompt she
#   typed, what AI did well, and what she changed. Theme: AI drafts and tightens; she decides what is true
#   and what gets sent. Cross-cutting episode, no single profession.
#   Different from earlier episodes: admin_assistants (inbox triage, scheduling), first_90_days (catching
#   up on threads as a new starter), language_at_work (writing in German), freelancers (Grammarly tone
#   suggestions for a freelancer) and job_seekers (thank-you emails). No overlap in examples or wording.
#   All people and companies are made up: Farah, Danny, Owen Achebe, Lena Ortiz, Kingfisher Tiles,
#   Harlow and Pike Interiors.
#   Scope: writing workflow only. No legal or HR advice; penalties, breach of contract and formal
#   complaints go to the company's complaints process and legal team. No prices or statistics.
#
# Tool claims and where they were verified (vendor sites, checked 2026-12-04):
# - Copilot in Outlook, Draft with Copilot (draft from a prompt; dropdown to change length or tone;
#   review, Keep it, edit, then send; if unavailable, check with your IT admin):
#   https://support.microsoft.com/en-us/office/draft-an-email-message-with-copilot-in-outlook-3eb1d053-89b8-491c-8a6e-746015238d9b
# - Copilot in Outlook, Summary by Copilot (key points of a thread; may include numbered citations that
#   take you to the corresponding email):
#   https://support.microsoft.com/office/summarize-an-email-thread-with-copilot-a79873f2-396b-46dc-b852-7fe5947ab640
# - Chat with Copilot in Outlook: not used. The current support page does not document asking about the
#   open questions in a specific thread, so scene 02 has Farah build that checklist herself:
#   https://support.microsoft.com/en-us/copilot-outlook
# - Copilot in Outlook, Coaching by Copilot ("suggestions on improving the tone, clarity, and reader
#   sentiment"):
#   https://support.microsoft.com/office/email-coaching-with-copilot-in-outlook-91a3cd56-1586-4a31-85c7-2eb8cdb02405
#   Licence: the support pages do not state plan conditions, so the script says "Kingfisher has" and
#   "if your organisation has it".
# - Gemini in Gmail, Help me write (draft from a prompt; refine for tone and clarity with Formalize,
#   Friendly, Shorten; eligible Workspace or Google AI plan; "may suggest inaccurate or inappropriate
#   information"):
#   https://support.google.com/mail/answer/13955415?hl=en
# - Apple Intelligence Writing Tools on Mac (Proofread; Rewrite with Friendly, Professional or Concise;
#   not available in all languages or regions):
#   https://support.apple.com/guide/mac-help/mchldcd6c260
# - Grammarly tone detector (identifies the overall tone of your text) and tone suggestions (sentence
#   rewrites, paid plans only):
#   https://support.grammarly.com/hc/en-us/articles/10674801783309-How-do-Grammarly-s-tone-suggestions-work
# - Claude: named only as a general assistant that Kingfisher has approved; no feature claims.

CHANNEL = "AI for Every Job"
PRESENTER = "email_writer"
VOICE = "af_bella"
EPISODE = "AI for Writing Clear Work Emails in 2026"

SCENES = [
    dict(kind="title", title="Clear Work Emails", year="2026",
         sub="Seven emails from one working day.",
         beats=[
             dict(say="Hi, I'm Farah. I look after partnerships and key accounts at Kingfisher Tiles, a made-up tile and stone supplier. Most days I write more emails than I can count."),
             dict(say="So I'll walk you through seven emails from one working day: asking, catching up, bad news, saying no, chasing, writing upwards, and cooling down before I hit send."),
             dict(say="For each one, you'll see the prompt I typed, what AI did well, and what I changed. AI drafts and tightens. I decide what's true and what gets sent."),
         ]),
    dict(kind="cards", num="01", title="08:40 Ask with a deadline",
         beats=[
             dict(say="Twenty to nine. I need stock counts for a hotel order from our warehouse lead, Danny, by Thursday noon. My own first drafts of asks like this always bury the actual question."),
             # source: https://support.microsoft.com/en-us/office/draft-an-email-message-with-copilot-in-outlook-3eb1d053-89b8-491c-8a6e-746015238d9b
             dict(card=("Draft with Copilot", "Type a prompt in Outlook, then adjust length or tone"),
                  say="Kingfisher has Copilot in Outlook, so I use Draft with Copilot. My prompt: ask Danny for stock counts on the slate range by Thursday noon, friendly, under eighty words."),
             dict(card=("Ask in the first line", "Request and deadline before any background"),
                  say="What it did well: the request and the deadline went into the first line, with the background underneath. Even from the preview, Danny knows what I need."),
             dict(card=("Check every date", "Drafts can add a date or weekday that's wrong"),
                  say="What I changed: it added a date next to Thursday, and the date was wrong. Drafts can mix up dates and weekdays, so I check each one against my calendar."),
         ]),
    dict(kind="cards", num="02", title="09:30 The thread I missed",
         beats=[
             dict(say="Half past nine. A colleague went on leave and handed me a client thread with forty replies about a restaurant refit. The client expects my answer today."),
             # source: https://support.microsoft.com/office/summarize-an-email-thread-with-copilot-a79873f2-396b-46dc-b852-7fe5947ab640
             dict(card=("Summary by Copilot", "Key points, with numbered links back to the emails"),
                  say="Summary by Copilot pulls the key points to the top of the thread, and may add numbered citations that open the original email. I click through on anything that matters."),
             dict(card=("Build your own checklist", "Open questions, who owns them, what was promised"),
                  say="Then I make my own checklist: which questions are still unanswered, who owns each one, and what Kingfisher has already promised. The citations help me find them."),
             dict(card=("Summaries miss things", "Read the latest emails and attachments yourself"),
                  say="The honest limit: the summary missed that the client changed the grout colour in an attachment. So I always read the last few emails and any attachments myself."),
         ]),
    dict(kind="cards", num="03", title="11:00 Delivering bad news",
         beats=[
             dict(say="Eleven o'clock. Porcelain tiles for Harlow and Pike Interiors, a made-up customer, are delayed by a week. With bad news, I tend to waffle or over-apologise."),
             dict(card=("Facts first, from you", "What happened, the new date, what you can offer"),
                  say="So I write the facts myself, in bullets: what happened, the new date confirmed by our logistics team, and what we can offer. AI only works with what I give it."),
             dict(card=("Claude for structure", "One apology, a plain reason, then next steps"),
                  say="Kingfisher approved Claude for work. I paste the bullets, customer name removed, and ask: one apology, a plain explanation, then next steps. No excuses, keep it short."),
             dict(card=("Cut the extra promise", "Delete anything you can't guarantee"),
                  say="What I changed: the draft said this will never happen again. I can't promise that, so I deleted it. Every promise in an email is one someone expects you to keep."),
             dict(tip="Penalties, contract disputes or formal complaints? Follow company process, ask legal.",
                  say="And if a customer mentions penalties or a breach of contract, or makes a formal complaint, I stop drafting. That goes through our complaints process and our legal team."),
         ]),
    dict(kind="cards", num="04", title="13:15 Saying no, nicely",
         beats=[
             dict(say="Quarter past one. A long-standing customer asks us to hold stock for three months without placing an order. The answer is no, and I still want to keep the relationship."),
             dict(card=("Prompt for a kind no", "One reason, one alternative, no grovelling"),
                  say="My prompt: help me say no to holding stock without an order. Give one honest reason, offer one alternative, warm but clear, and apologise no more than once."),
             # source: https://support.apple.com/guide/mac-help/mchldcd6c260
             dict(card=("Apple Writing Tools", "Proofread, or rewrite as Friendly, Professional or Concise"),
                  say="On a Mac with Apple Intelligence, if your company allows it, Writing Tools can proofread a draft or rewrite it as friendly, professional, or concise. Useful for a final pass."),
             dict(card=("Too soft is unclear", "Make sure the no actually reads as a no"),
                  say="What I changed: the friendly version said we might be able to look into it. That reads like a maybe. I rewrote it so the no is clear, and still kind."),
         ]),
    dict(kind="cards", num="05", title="14:30 Follow up, don't nag",
         beats=[
             dict(say="Half past two. An architect, Lena Ortiz, has had our quote for two weeks without replying. Just checking in gets ignored, and as per my last email sounds annoyed."),
             dict(card=("Add something useful", "Give a reason to reply, not just a reminder"),
                  say="My prompt: write a two sentence follow-up to Lena that adds something useful, new samples of the stone she liked, and makes it easy for her to say not now."),
             # source: https://support.google.com/mail/answer/13955415?hl=en
             dict(card=("Help me write in Gmail", "Draft from a prompt, then Formalize, Friendly, Shorten"),
                  say="If your company uses Gmail on an eligible plan, Help me write drafts from a prompt like that, and can refine a draft to sound more formal, friendlier, or shorter."),
             dict(card=("Faster, not careless", "Write short replies yourself; check longer drafts"),
                  say="Replying faster isn't only about drafts. For quick yes or no answers, I write two lines myself. A draft only saves time when checking it is quicker than writing it."),
         ]),
    dict(kind="cards", num="06", title="15:45 Writing to the top",
         beats=[
             dict(say="Quarter to four. Our managing director, Owen Achebe, wants an update on the Harlow and Pike delay. He reads email between meetings, so I get about three lines."),
             dict(card=("Three lines, three jobs", "What happened, what you need, and by when"),
                  say="I paste my messy notes and ask: turn this into three lines. What happened, what I need from Owen, and by when. No adjectives, no background unless he asks."),
             dict(card=("Ask what he'll ask", "What will a busy reader want to know next?"),
                  say="Then: what question will a busy director ask after reading this? It suggested, is the customer likely to leave? I answered that in one more line."),
             dict(card=("Numbers from the source", "Check figures against the system, not the draft"),
                  say="The limit: when AI tidies notes, figures and names can shift. So I checked the order details and dates against our order system, never against the draft."),
         ]),
    dict(kind="cards", num="07", title="17:50 The angry draft",
         beats=[
             dict(say="Ten to six. A customer emailed my team, copying my boss, saying we lied about stock levels. I wrote a reply in about ninety seconds. Not my best work."),
             # source: https://support.microsoft.com/office/email-coaching-with-copilot-in-outlook-91a3cd56-1586-4a31-85c7-2eb8cdb02405
             dict(card=("Coaching by Copilot", "Suggestions on tone, clarity and reader sentiment"),
                  say="Coaching by Copilot in Outlook reviews a draft and suggests changes to tone, clarity, and how the reader might feel. Mine pointed out the sarcasm I thought I'd hidden."),
             # source: https://support.grammarly.com/hc/en-us/articles/10674801783309-How-do-Grammarly-s-tone-suggestions-work
             dict(card=("Grammarly tone check", "Shows the overall tone your text gives off"),
                  say="Grammarly's tone detector does something similar, showing the overall tone of what you wrote. On paid plans, its tone suggestions can also offer rewrites for single sentences."),
             dict(card=("Keep facts, lose blame", "Then wait before you send"),
                  say="My prompt: keep every fact, remove blame and sarcasm, stay firm. Then I waited until morning, checked the stock record myself, and sent a calmer version. I pressed send, not AI."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="Seven emails, one working day. Here are the three simple rules underneath every one of them, whichever email tool or assistant your company gives you."),
             dict(card=("1   Approved tools only", "Confidential and customer data stay out of the rest"),
                  say="Rule one: know your company's AI policy and use only approved tools. Customer details, contracts, and anyone's personal information never go into a tool your employer hasn't approved."),
             dict(card=("2   Check before you send", "Facts, figures, names, dates and every promise"),
                  say="Rule two: check before you send. Every fact, figure, name, date, and promise. Summaries can miss things, and drafts sound confident even when they're wrong."),
             dict(card=("3   Your name, your email", "You press send, and you own every word"),
                  say="Rule three: your name, your email. Don't let AI send anything for you. If your workplace expects you to say AI helped, say so. Either way, you own every word."),
         ]),
    dict(kind="title", title="One email at a time", year="",
         sub="Pick one email you dread and try one prompt.",
         beats=[
             dict(say="Don't change everything tomorrow. Pick one email you dread, like the follow-up or the angry reply, and try one prompt from this video, with your company's approved tools."),
             dict(say="You've been watching AI for Every Job. Every episode takes one kind of work and shows what AI can and can't do for it. Subscribe, and comment which job we should cover next."),
         ]),
]
