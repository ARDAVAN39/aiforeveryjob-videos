"""Episode: AI for Auto Mechanics in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Named tools, each confirmed on the vendor's own site (December 2026):
# - AutoLeap AIR (AI receptionist: answers calls, books into the AutoLeap calendar, call summaries
#     and transcripts in the AIR Portal; page says it places "appointment requests" on the calendar): https://autoleap.com/air/
# - Claude Projects (upload documents to a project knowledge base, project instructions):
#     https://support.claude.com/en/articles/9517075-what-are-projects
# - Claude file uploads (images and PDFs):
#     https://support.claude.com/en/articles/8241126-what-kinds-of-documents-can-i-upload-to-claude
# - ChatGPT file and photo uploads ("Add photos or files"; JPEG, PNG, PDF): https://openai.com/academy/working-with-files/
# - Gemini app photo uploads: https://support.google.com/gemini/answer/14903178?hl=en&co=GENIE.Platform%3DDesktop
# - Shopmonkey Reviews Manager, "AI Suggested Response" (editable; replies public on Google Business Profile):
#     https://support.shopmonkey.io/hc/en-us/articles/38742948914836-CRM-Essentials-Reviews-Manager
# - Gemini Live camera sharing ("turn on your camera to show Gemini what you see and talk about it"):
#     https://support.google.com/gemini/answer/15274899?hl=en-gb (Android and iOS pages both document it;
#     mobile app only, not the web app)

CHANNEL = "AI for Every Job"
PRESENTER = "mechanic"
VOICE = "am_michael"
EPISODE = "AI for Auto Mechanics in 2026"

SCENES = [
    dict(kind="title", title="AI for Auto Mechanics", year="2026",
         sub="One clunk. One repair order. From the phone call to the follow-up.",
         beats=[
             dict(tts="I run a small independent garage. I spend my days under cars, but also talking, writing and explaining. That is where A I earns its keep in 2026.",
                  say="I run a small independent garage. I spend my days under cars, but also talking, writing and explaining. That is where AI earns its keep in 2026."),
             dict(say="Instead of a tool list, we follow one repair order through my made up shop, Copperleaf Garage. A customer, Rosa, rings about a clunk when she turns."),
             dict(say="Box by box, from booking to follow up, with real prompts and honest limits. A technician and the manufacturer's information diagnose the car, never a chatbot."),
         ]),
    dict(kind="cards", num="01", title="The phone call",
         beats=[
             dict(say="It starts with a call I can't take, because I'm under a car. Rosa's message: there's a clunk from the front when I turn into my driveway. That's all."),
             # Verified: https://autoleap.com/air/
             dict(card=("AutoLeap AIR", "AI receptionist: answers calls, adds appointment requests"),
                  tts="If your shop runs AutoLeap, its A I receptionist, AutoLeap Air, answers calls at any hour, puts appointment requests on its calendar, and saves a call summary and transcript.",
                  say="If your shop runs AutoLeap, its AI receptionist, AutoLeap AIR, answers calls at any hour, puts appointment requests on its calendar, and saves a call summary and transcript."),
             dict(card=("Better booking questions", "What to ask a driver before the car arrives"),
                  say="No receptionist? Ask once and keep the answer: what should I ask a driver who hears a clunk when turning? Which side, what speed, since when?"),
             dict(card=("Her words, kept clean", "Turn a rambling call note into one clear concern"),
                  say="Then I paste my scribbled call note and ask: rewrite this as a one line customer concern, in her words, without guessing a cause. Her exact words matter later."),
             dict(tip="No names, phone numbers, plates or VINs in public AI tools. Shop rules first.",
                  tts="One habit before anything else. Rosa's name, phone number, plate and V I N stay in the shop system. Public chatbots get the symptom and the vehicle type, nothing more.",
                  say="One habit before anything else. Rosa's name, phone number, plate and VIN stay in the shop system. Public chatbots get the symptom and the vehicle type, nothing more."),
         ]),
    dict(kind="cards", num="02", title="Plan the diagnosis",
         beats=[
             dict(say="Monday morning, the car is in the bay. I test drive it with Rosa's words in my head, and come back with a page of greasy, half readable notes."),
             dict(card=("Tidy the test drive", "Greasy shorthand into a clear list, nothing added"),
                  say="I type them in as they are and ask: turn these into a clear list. What I heard, when, at what speed, on which lock. Add nothing."),
             dict(card=("What else could it be?", "A checklist to compare with the service info"),
                  say="Then: list common causes of a front clunk on turning, and what to rule out first. It's a reminder list. The service information decides the actual steps."),
             dict(card=("Service info decides", "Procedures, specs and diagrams from the maker"),
                  say="Every test procedure, torque figure and wiring diagram comes from the manufacturer's service information or our repair database. A chatbot can invent a spec that sounds perfectly real."),
             dict(tip="AI never sets a torque spec, a test step or a safety procedure. You do.",
                  tts="And no safety shortcuts. Lifting, airbags, high voltage on hybrids and E Vs: follow the manufacturer's procedure and your training, every time. A chatbot is not a procedure.",
                  say="And no safety shortcuts. Lifting, airbags, high voltage on hybrids and EVs: follow the manufacturer's procedure and your training, every time. A chatbot is not a procedure."),
         ]),
    dict(kind="cards", num="03", title="Read the long bulletin",
         beats=[
             dict(say="Searching, I find a technical service bulletin that might match Rosa's car. It's long and dense, full of model years and part numbers, so care matters."),
             dict(card=("Summarise, then read it", "Which cars, which build dates, what the fix involves"),
                  tts="If your licence allows it, paste the T S B and ask: which vehicles and build dates does this cover, and what does the fix involve? Then read it all.",
                  say="If your licence allows it, paste the TSB and ask: which vehicles and build dates does this cover, and what does the fix involve? Then read it all."),
             # Verified: https://support.claude.com/en/articles/9517075-what-are-projects
             dict(card=("Claude Projects", "Keep the shop's own documents in one place to ask"),
                  say="Claude Projects let you upload documents and set instructions. I keep our own checklists and owner's manuals there, and ask: where's the jacking point section?"),
             dict(card=("Check the page yourself", "Ask where it says so, then open that page"),
                  tts="Always finish with: which section says that? Then open that page. A I can mix up model years, and a bulletin for the wrong build date is worse than none.",
                  say="Always finish with: which section says that? Then open that page. AI can mix up model years, and a bulletin for the wrong build date is worse than none."),
         ]),
    dict(kind="cards", num="04", title="Explain the estimate",
         beats=[
             dict(say="I find the cause myself: a worn lower ball joint. Now the hard part: explaining it so Rosa really understands, without jargon and without pressure."),
             dict(card=("Plain-English explanation", "What it is, why it matters, what we'll do"),
                  say="I ask: explain a worn lower ball joint to someone with no car knowledge, in three short sentences: what it does, why it matters, what we'll replace."),
             # Verified: https://openai.com/academy/working-with-files/
             # Verified: https://support.claude.com/en/articles/8241126-what-kinds-of-documents-can-i-upload-to-claude
             # Verified: https://support.google.com/gemini/answer/14903178?hl=en&co=GENIE.Platform%3DDesktop
             dict(card=("Photo, with a caption", "Upload the worn part and ask for a clear caption"),
                  tts="In Chat G P T, Claude, or the Gemini app, I upload a photo of the worn joint, no plate in frame: write a two sentence caption pointing out the wear.",
                  say="In ChatGPT, Claude, or the Gemini app, I upload a photo of the worn joint, no plate in frame: write a two sentence caption pointing out the wear."),
             dict(card=("Now, or can it wait?", "Your judgement first, then AI helps with the words"),
                  say="If something can wait, I decide that, not the assistant. Then it helps me word it honestly: what needs doing now, what we'll watch, and why."),
             dict(tip="Prices and labour times come from your shop system, never a chatbot.",
                  say="One firm line. Estimate numbers come from my shop system and parts supplier. I never ask a chatbot for prices, labour times, or warranty coverage."),
         ]),
    dict(kind="cards", num="05", title="Write it up properly",
         beats=[
             dict(say="Rosa approves, and the joint is replaced to the manufacturer's procedure. Then comes the part we all rush at six o'clock: the repair order write up."),
             dict(card=("Concern, cause, correction", "Shorthand turned into the three Cs"),
                  say="I paste my shorthand and ask: rewrite this as concern, cause, and correction, in plain sentences. Use only what I wrote, and add no steps."),
             dict(card=("Service history summary", "A short story of the car from past invoices"),
                  say="Then I take her past invoices, with the personal details removed, and ask: summarise this car's service history in five lines, and list anything that's due soon."),
             dict(card=("Read it like an auditor", "Every line must match what was really done"),
                  say="Before saving, I read every line against what I really did. A write up claiming a step I skipped is a problem for the customer, and for me."),
         ]),
    dict(kind="cards", num="06", title="After she drives away",
         beats=[
             dict(say="Rosa drives home, and the clunk is gone. But the job isn't quite finished. A good follow up and a reply to her review keep customers coming back."),
             dict(card=("A short follow-up text", "Friendly, specific, and easy to answer"),
                  say="I ask: write a short, friendly text for a week after a front suspension repair. Ask if the noise is gone, and invite her to call if anything feels different."),
             # Verified: https://support.shopmonkey.io/hc/en-us/articles/38742948914836-CRM-Essentials-Reviews-Manager
             dict(card=("AI Suggested Response", "Shopmonkey drafts review replies you can edit"),
                  tts="In Shopmonkey's Reviews Manager, A I Suggested Response drafts a reply to a Google review, which you can edit. Replies are public, so I make it sound like me.",
                  say="In Shopmonkey's Reviews Manager, AI Suggested Response drafts a reply to a Google review, which you can edit. Replies are public, so I make it sound like me."),
             dict(card=("The unhappy review", "Calm, no blame, and take it offline"),
                  say="For an angry review, ask: draft a calm reply that thanks them, doesn't argue, and invites them to call me. Never post customer details or job specifics publicly."),
         ]),
    dict(kind="cards", num="07", title="Keep learning",
         beats=[
             dict(tts="Cars change fast, with more hybrids, E Vs and driver assistance systems coming through the door. A I can make the quiet hours a better time to learn.",
                  say="Cars change fast, with more hybrids, EVs and driver assistance systems coming through the door. AI can make the quiet hours a better time to learn."),
             dict(card=("Learn the new scan tool", "Upload its manual and ask where things are"),
                  tts="New scan tool? Upload its P D F manual and ask: how do I record live data, and where are the O B D readiness monitors? Then try it on a car.",
                  say="New scan tool? Upload its PDF manual and ask: how do I record live data, and where are the OBD readiness monitors? Then try it on a car."),
             # Verified: https://support.google.com/gemini/answer/15274899?hl=en-gb
             dict(card=("Gemini Live", "Turn on the camera and talk about what you see"),
                  say="In Gemini Live on your phone, turn on your camera and talk about what you see. On a break, point it at a training diagram: explain this step by step."),
             dict(card=("Training comes first", "Proper, certified training for high-voltage work"),
                  tts="But a chatbot is a study partner, not a qualification. High voltage work needs proper training and the right equipment. Use A I to revise, not to replace the course.",
                  say="But a chatbot is a study partner, not a qualification. High voltage work needs proper training and the right equipment. Use AI to revise, not to replace the course."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for every mechanic using A I, in a shop of any size. They protect your customers, your technicians, your safety, and your good name.",
                  say="Finally, three rules for every mechanic using AI, in a shop of any size. They protect your customers, your technicians, your safety, and your good name."),
             dict(card=("1   Protect the customer", "No names, numbers, plates or VINs in public tools"),
                  tts="Rule one: protect the customer. Names, phone numbers, plates and V I Ns stay in the shop system. Follow shop rules, and give a chatbot only the symptom.",
                  say="Rule one: protect the customer. Names, phone numbers, plates and VINs stay in the shop system. Follow shop rules, and give a chatbot only the symptom."),
             dict(card=("2   Maker's info decides", "Specs, diagrams and procedures from the source"),
                  tts="Rule two: the manufacturer's information decides. Torque specs, wiring diagrams, procedures and bulletins come from the real source. An A I answer is a reminder, never a reference.",
                  say="Rule two: the manufacturer's information decides. Torque specs, wiring diagrams, procedures and bulletins come from the real source. An AI answer is a reminder, never a reference."),
             dict(card=("3   No safety shortcuts", "Lifting, airbags and high voltage, by the book"),
                  tts="Rule three: no safety shortcuts. Lifting, airbags, brakes and high voltage are done by trained people, by the book. A I helps with the words, not the wrench.",
                  say="Rule three: no safety shortcuts. Lifting, airbags, brakes and high voltage are done by trained people, by the book. AI helps with the words, not the wrench."),
         ]),
    dict(kind="title", title="Try it on one repair order", year="",
         sub="Pick one step for the next car in your bay.",
         beats=[
             dict(say="Pick one step from Rosa's repair order, maybe the plain English estimate or the three Cs write up, and try it on the next car in your bay."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
