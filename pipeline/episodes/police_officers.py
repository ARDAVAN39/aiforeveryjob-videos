"""Episode: AI for Police Officers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one neighbourhood problem, start to finish. Callum Reid, an officer on a made-up
#   neighbourhood team in a made-up place, Harbour Vale, deals with a run of bike thefts from the
#   station car park. Each scene is one step of the same problem: check the rules, the report draft,
#   the shift handover, the victim update, the community post, the residents' meeting, and his own
#   promotion study. All names and places are made up. Country-neutral ("your force", "your policy").
# Named tools, each confirmed on the vendor's own site (December 2026):
# - Axon Draft One (drafts report narratives from body-worn camera audio; "creativity is turned off";
#     [Insert] prompts where details are missing that the officer must fill in manually before
#     submitting; side-by-side review against transcript/footage; officer signs off on accuracy, cannot
#     be submitted without officer review and approval; use recorded in the report's audit trail;
#     agencies can restrict by incident type / charge level, default minor incidents; reports route
#     to supervisors for review; "creativity is turned off to prevent speculation or embellishment"): https://www.axon.com/products/draft-one
#     https://www.axon.com/resources/closer-look-draft-one
# - Microsoft 365 Copilot Chat (uses your work or school account; enterprise data protection when
#     signed in with it; prompts and responses not used to train foundation models):
#     https://support.microsoft.com/en-us/privacy/data-protection-when-using-microsoft-365-copilot-chat-for-work-or-school
# - Copilot in PowerPoint (new presentation from a prompt or from a Word document, uses your
#     organisation's template; may not be included in every subscription or may be restricted by the
#     organisation): https://support.microsoft.com/en-us/topic/create-a-presentation-from-existing-files-beb15deb-3241-4711-a480-9cbd8dc4d755
# - ChatGPT (drafting from scratch, rewriting and tightening, adjusting tone for an audience, length):
#     https://openai.com/academy/writing/
# - Gemini Guided Learning (mode in the Gemini app; asks open-ended questions, breaks problems into
#     steps, interactive quizzes): https://blog.google/products-and-platforms/products/education/guided-learning/
# Queue note honoured: report drafting, admin, training and community communication only. Force
#   policy and law first; officers accountable for every word; personal data of victims, witnesses
#   and suspects never in public chatbots, only force-approved tools; no legal advice. Nothing on
#   investigative tactics, surveillance, facial recognition, predictive policing, use of force, or
#   charging/arrest decisions. AI never decides anything.

CHANNEL = "AI for Every Job"
PRESENTER = "police"
VOICE = "am_adam"
EPISODE = "AI for Police Officers in 2026"

SCENES = [
    dict(kind="title", title="AI for Police Officers", year="2026",
         sub="One neighbourhood problem. From shift notes to the residents' meeting.",
         beats=[
             dict(tts="I'm a neighbourhood officer, and a surprising amount of my job is writing: notes, reports, handovers, updates and posts. In 2026, that paperwork is where A I can genuinely help.",
                  say="I'm a neighbourhood officer, and a surprising amount of my job is writing: notes, reports, handovers, updates and posts. In 2026, that paperwork is where AI can genuinely help."),
             dict(say="So we follow one made up problem. I'm Callum Reid, on a made up neighbourhood team in Harbour Vale, and bikes keep vanishing from the station car park."),
             dict(tts="One firm line first. A I drafts and tidies. It decides nothing. Your force policy and the law come first, and I'm accountable for every word with my name on it.",
                  say="One firm line first. AI drafts and tidies. It decides nothing. Your force policy and the law come first, and I'm accountable for every word with my name on it."),
         ]),
    dict(kind="cards", num="01", title="Check the rules first",
         beats=[
             dict(tts="Step one happens before any prompt. Most forces and departments have their own rules on A I, and they change. So I read ours first, and I ask when I'm unsure.",
                  say="Step one happens before any prompt. Most forces and departments have their own rules on AI, and they change. So I read ours first, and I ask when I'm unsure."),
             dict(card=("Your force's AI policy", "Which tools are approved, and for which kinds of work"),
                  say="Our policy says which tools are approved and for which tasks. If a tool isn't on that list, it doesn't touch police work. Simple as that."),
             dict(card=("Copilot Chat, work sign-in", "Enterprise data protection with your work account"),
                  tts="If your force uses Microsoft three six five, Copilot Chat signed in with your work account comes with enterprise data protection. Even then, policy decides what you may put in it.",
                  say="If your force uses Microsoft 365, Copilot Chat signed in with your work account comes with enterprise data protection. Even then, policy decides what you may put in it."),
             dict(card=("Public chatbots: public only", "Nothing about victims, witnesses or suspects"),
                  say="Public chatbots get public information only. No names, addresses, crime numbers or statements from victims, witnesses or suspects. Ever. That rule shapes every step that follows."),
         ]),
    dict(kind="cards", num="02", title="The first report draft",
         beats=[
             dict(say="Step two: the report. A commuter's bike went from the car park on Tuesday evening, and I took her account with my body worn camera running. Now I owe a clear, accurate report."),
             dict(card=("Axon Draft One", "Drafts a report narrative from body camera audio"),
                  say="Some police agencies use Axon Draft One. It drafts a report narrative from the body worn camera audio. Axon says creativity is turned off, to prevent speculation or embellishment."),
             dict(card=("Fill every [Insert]", "Missing details are flagged for you to add yourself"),
                  say="Where details are missing, the draft leaves bracketed insert prompts. I fill those in myself before it can be submitted, checking against the footage and the transcript."),
             dict(card=("Review, edit, sign", "Your report, your words, your signature"),
                  say="Then I review, edit and sign off on its accuracy, and the use is recorded in the report's audit trail. If the draft says something I didn't see or hear, it goes."),
             dict(tip="Only if your force has approved it, under its policy and local rules.",
                  say="And only if my force has approved it, for the incident types it allows, under local rules. Where policy says so, a supervisor reviews it too. The report is mine, not the software's."),
         ]),
    dict(kind="cards", num="03", title="The shift handover",
         beats=[
             dict(say="Step three: the handover. I'm off for three days, and the late shift needs the picture quickly. My notebook is full of arrows, times and half sentences."),
             dict(card=("Notes into three headings", "What happened, what's done, what's still open"),
                  say="In our approved tool I ask: sort these notes into three headings. What happened, what has been done, and what is still open. Add nothing that isn't in my notes."),
             dict(card=("Spot the gaps", "Ask what a colleague would still need to know"),
                  say="Then: what would a colleague reading this for the first time still need to ask me? That catches the call back I promised and forgot to mention."),
             dict(card=("Read it back", "Check every time and detail against your notes"),
                  say="Then I read it against my original notes, line by line. A tidy summary with one wrong time in it is worse than my messy notebook."),
         ]),
    dict(kind="cards", num="04", title="Updating the victim",
         beats=[
             dict(say="Step four, a few days later: the victim update. The commuter deserves to hear what happens next, in plain words, without jargon and without promises we can't keep."),
             dict(card=("Start from the template", "Your force's approved wording comes first"),
                  say="We have an approved update template. I don't replace it. I start from it, because it was written to meet our policy and our standards for victims."),
             dict(card=("Plain English, no details", "Rewrite generic wording; add the specifics yourself"),
                  say="What I can do is paste a generic paragraph, with no personal details, and ask: rewrite this in plain English for someone who has never dealt with the police."),
             dict(card=("Kind, clear, honest", "Ask: does this promise anything we can't deliver?"),
                  say="Then one more check: does this sound cold, and does it promise anything we can't deliver? Names and crime details go in afterwards, inside our own system."),
         ]),
    dict(kind="cards", num="05", title="The community post",
         beats=[
             dict(say="Step five: the neighbourhood. Residents have noticed the thefts, and the local chat groups are filling up with rumours. A short, calm update helps more than silence."),
             dict(card=("ChatGPT", "Draft from public facts and your force's published advice"),
                  tts="Because this is public information, and our policy allows it, a general assistant like Chat G P T is fine. I give it our published bike security advice and ask for a friendly, short newsletter piece.",
                  say="Because this is public information, and our policy allows it, a general assistant like ChatGPT is fine. I give it our published bike security advice and ask for a friendly, short newsletter piece."),
             dict(card=("Pitch it to the reader", "Commuters, parents, students: adjust the tone"),
                  say="Then I ask: write a shorter version for social media, aimed at commuters, with one clear action from our advice. Same facts, different reader, different length."),
             dict(card=("Facts from the force", "Official advice only; follow your sign-off process"),
                  say="Every fact comes from our force's published advice, never from the chatbot. And nothing goes out until it follows our communications policy and whoever approves posts has signed it off."),
         ]),
    dict(kind="cards", num="06", title="The residents' meeting",
         beats=[
             dict(say="Step six: a residents' meeting at the community hall. People will be frustrated, and they deserve a clear explanation, plus practical things they can do and how to reach us."),
             dict(card=("Copilot in PowerPoint", "A first deck from a prompt or your Word outline"),
                  say="If our licence includes it, Copilot in PowerPoint can build a first deck from a prompt or my Word outline, using our template. Then I cut it down to a few plain slides."),
             dict(card=("Practise tough questions", "Let the assistant play a frustrated resident"),
                  say="Then I ask: play a frustrated resident whose bike was taken, and ask me hard questions. I practise answering calmly, without excuses and without promising results."),
             dict(card=("Know what you can't say", "No case details, no promises, no guesses"),
                  say="Some questions I can't answer in public, like details of an ongoing case. I plan how to say that respectfully. And if I don't know something, I say so and follow up."),
         ]),
    dict(kind="cards", num="07", title="Study for the next step",
         beats=[
             dict(tts="Step seven: me. I'm studying for a promotion exam, alongside shifts and a family. A I can turn spare half hours into proper revision, if I use it carefully.",
                  say="Step seven: me. I'm studying for a promotion exam, alongside shifts and a family. AI can turn spare half hours into proper revision, if I use it carefully."),
             dict(card=("Gemini Guided Learning", "Questions, steps and quizzes instead of answers"),
                  say="Guided Learning in the Gemini app asks open questions, breaks topics into steps, and can quiz me. I bring public study material, like a published guide on leadership."),
             dict(card=("Teach it back", "Explain in your own words, then get corrected"),
                  say="My favourite prompt: I'll explain this leadership model in my own words, now tell me what I missed. If I can teach it back, I actually know it."),
             dict(card=("Law from official sources", "Your syllabus and official guidance decide"),
                  say="But the syllabus, legislation and official guidance come from my force and the exam body. A chatbot can be confidently wrong about law, so it never gets the last word."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Before I go, three rules for every officer using A I. They're short enough to remember on a busy shift, and they protect the public and you.",
                  say="Before I go, three rules for every officer using AI. They're short enough to remember on a busy shift, and they protect the public and you."),
             dict(card=("1   Policy and law first", "Approved tools only, for approved tasks"),
                  tts="Rule one: policy and law come first. Use only tools your force approves, for the tasks it approves. A I never decides anything about a case, a charge or a person.",
                  say="Rule one: policy and law come first. Use only tools your force approves, for the tasks it approves. AI never decides anything about a case, a charge or a person."),
             dict(card=("2   Protect people's data", "Victims, witnesses, suspects: never in public tools"),
                  say="Rule two: protect people's data. Details of victims, witnesses and suspects never go into a public chatbot. When in doubt, leave it out, and ask."),
             dict(card=("3   Your name, your words", "Read, check and own everything you sign"),
                  say="Rule three: your name, your words. Every draft, summary and post is checked by you before it goes anywhere. Officers are accountable for every word. Software is not."),
         ]),
    dict(kind="title", title="Start with one handover", year="",
         sub="Pick one step from this video and try it on your next shift.",
         beats=[
             dict(say="You don't need all of this at once. Pick one step, maybe the handover or a community post, check your force policy, and try it on your next shift."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
