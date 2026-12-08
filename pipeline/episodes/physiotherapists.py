"""Episode: AI for Physiotherapists in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: the in-service session. Made-up physiotherapist Mateo (Latino, late thirties) works at a made-up
#   small outpatient MSK clinic, Brackenford Physio. He runs the clinic's Wednesday lunchtime in-service
#   training on AI, and each card scene is one question a colleague asked him there: Priya (clinic owner),
#   Joel (newly qualified physio), Ama (physio who runs the back class) and Ffion (receptionist). No real
#   people. Name check: a web search for "Brackenford" physio / physiotherapy clinic (2026-12-08) found no
#   clinic of that name.
#   Different from earlier structures (day shift, working week, the round, one garment, review folder, one
#   module week by week, rotation diary, noticeboard, sticky note, client questions): questions asked at one
#   in-service training session, by colleagues, told first person by the presenter.
#   Scope (queue note): admin, letters, exercise-sheet formatting, CPD and patient-information drafts only.
#   AI never assesses, diagnoses, picks exercises, sets loads or dosage, or interprets scans. The physio
#   chooses every exercise and dose; AI only formats his own choices. Patient-identifiable information only
#   in employer-approved tools. Professional body, regulator and employer policy first. No medical, legal
#   or financial advice. No prices, statistics or percentages.
#
# Claims and where they were verified (checked 2026-12-08):
# - CSP "Artificial Intelligence (AI) principles in action" (last reviewed 15 November 2025): physios
#   "remain accountable for care decisions, even when they are supported by AI"; AI should never replace
#   clinical judgement; recognise incorrect outputs; generative AI can "hallucinate":
#   https://www.csp.org.uk/professional-clinical/professional-guidance/ai-use-physiotherapy
# - HCPC is the UK regulator for physiotherapists; HCPC says it wants registrants to use AI "safely and
#   ethically in line with our standards" (23 July 2026). Script only says the regulator's standards
#   still apply; it does not cite a specific HCPC AI guidance document:
#   https://www.hcpc-uk.org/news-and-events/news/2026/new-research-into-the-use-of-artificial-intelligence-within-health-and-care-professions/
# - APTA policy: supports "the ethical development and integration of artificial intelligence that
#   reduces administrative burden":
#   https://www.apta.org/apta-and-you/leadership-and-governance/policies/ethical-and-effective-integration-of-artificial-intelligence-across-physical-therapist-practice-education-and-research
# - Microsoft Word readability statistics (Flesch Reading Ease, Flesch-Kincaid Grade Level), Home >
#   Editor > Document stats in Word for Microsoft 365:
#   https://support.microsoft.com/office/get-your-document-s-readability-and-level-statistics-85b4969e-e80a-4777-8dd3-f7fc3c8b3fd2
# - NHS England guidance on AI-enabled ambient scribing products (England): for settings implementing an
#   assured product; users must "review and approve any product outputs prior to further actions";
#   tell patients and give them the chance to object:
#   https://www.england.nhs.uk/long-read/guidance-on-the-use-of-ai-enabled-ambient-scribing-products-in-health-and-care-settings
# - NotebookLM renamed Gemini Notebook (16 July 2026):
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/
#   Flashcards or Quizzes from your sources in the Studio panel:
#   https://support.google.com/gemininotebook/answer/16958963?hl=en
# - ChatGPT study mode: step-by-step guidance with "knowledge checks: quizzes and open-ended questions":
#   https://openai.com/index/chatgpt-study-mode/
#
# Not used: named ambient scribe products (Dragon Copilot already featured in doctors.py and nurses.py, and
#   no physiotherapy-specific vendor claim was confirmed), exercise-prescription software AI features
#   (not verified), named translation tools.

CHANNEL = "AI for Every Job"
PRESENTER = "physiotherapists"
VOICE = "am_michael"
EPISODE = "AI for Physiotherapists in 2026"

SCENES = [
    dict(kind="title", title="AI for Physiotherapists", year="2026",
         sub="One in-service session. Seven questions from the team.",
         beats=[
             dict(say="Hi, I'm Mateo, a physiotherapist at Brackenford Physio, a small outpatient clinic for muscle and joint problems. The clinic, my colleagues and I are all made up."),
             dict(say="Every Wednesday lunchtime we run an in-service training session. Last week it was my turn, and the topic was AI. My colleagues came with seven sharp questions.",
                  tts="Every Wednesday lunchtime we run an in-service training session. Last week it was my turn, and the topic was A I. My colleagues came with seven sharp questions."),
             dict(say="Before we start: this is about admin, letters, exercise sheet layout, learning and leaflets. No clinical advice. Assessment, diagnosis and treatment choices stay with the physio, every time."),
         ]),
    dict(kind="cards", num="01", title="Q1: Where do we start?",
         beats=[
             dict(say="Priya, who owns the clinic, asked first. Where do we even start? My answer: not with a tool. With the rules we already work under."),
             dict(card=("The CSP principles", "You stay accountable, even when AI supports you"),
                  say="In the UK, the Chartered Society of Physiotherapy has published principles on AI. A key line: physios remain accountable for care decisions, even when AI supports them.",
                  tts="In the U K, the Chartered Society of Physiotherapy has published principles on A I. A key line: physios remain accountable for care decisions, even when A I supports them."),
             dict(card=("Your regulator's standards", "HCPC in the UK; your licensing board elsewhere"),
                  say="Our regulator, the HCPC, expects us to use AI in line with its standards. In the US, the American Physical Therapy Association backs AI that reduces administrative burden.",
                  tts="Our regulator, the H C P C, expects us to use A I in line with its standards. In the U S, the American Physical Therapy Association backs A I that reduces administrative burden."),
             dict(card=("A one-page clinic policy", "Which tools, which jobs, and what never goes in"),
                  say="So Priya and I agreed to write a one page clinic policy: which tools we may use, for which jobs, and what must never go into them. Patient details top that list."),
         ]),
    dict(kind="cards", num="02", title="Q2: The exercise sheet",
         beats=[
             dict(say="Joel, our newly qualified physio, asked about home exercise sheets. His are accurate, but crowded. Can AI make them easier for patients to follow at home?",
                  tts="Joel, our newly qualified physio, asked about home exercise sheets. His are accurate, but crowded. Can A I make them easier for patients to follow at home?"),
             dict(card=("You choose, it formats", "Your exercises, sets and reps; AI only does the layout"),
                  say="Yes, with one firm line. Joel chooses every exercise, the sets, the reps and how often. AI never picks them. It only lays out what he has already decided.",
                  tts="Yes, with one firm line. Joel chooses every exercise, the sets, the reps and how often. A I never picks them. It only lays out what he has already decided."),
             dict(card=("A prompt that works", "Large print, one exercise per box, plain words"),
                  say="He types his own list, with no patient name, and asks: lay this out as a large print sheet, one exercise per box, my wording kept, with space for a drawing."),
             dict(card=("Check every line", "Nothing added, nothing dropped, nothing changed"),
                  say="Then he checks it against his notes, line by line. AI sometimes adds a helpful extra exercise or changes a number. Anything he didn't write comes straight out.",
                  tts="Then he checks it against his notes, line by line. A I sometimes adds a helpful extra exercise or changes a number. Anything he didn't write comes straight out."),
             dict(tip="AI never picks exercises or sets the dose. It only formats your choices.",
                  say="So the rule on our wall says: AI never picks exercises or sets the dose. It only formats your choices. The plan is clinical, and clinical belongs to the physio.",
                  tts="So the rule on our wall says: A I never picks exercises or sets the dose. It only formats your choices. The plan is clinical, and clinical belongs to the physio."),
         ]),
    dict(kind="cards", num="03", title="Q3: Leaflets people read",
         beats=[
             dict(say="Ama runs our Thursday back class. She asked about leaflets. Ours were written years ago, and some patients told her, politely, that they gave up after page one."),
             dict(card=("A plain English draft", "Short sentences, everyday words, same meaning"),
                  say="She pastes in our own approved leaflet and asks: rewrite this in plain English, short sentences, everyday words, and do not add any new advice. Then she checks the meaning."),
             dict(card=("Word's reading-level check", "Editor, then Document stats, shows readability"),
                  say="To check how hard it reads, Word for Microsoft 365 has readability statistics. On the Home tab, choose Editor, then Document stats. It gives a reading ease and grade level.",
                  tts="To check how hard it reads, Word for Microsoft 365 has readability statistics. On the Home tab, choose Editor, then Document stats. It gives a reading ease and grade level."),
             dict(card=("Translations: draft only", "Clinical content goes to an approved translator"),
                  say="Some patients prefer another language. An AI translation is only a rough draft. Anything clinical goes through the professional translation service our clinic approves, and the clinic signs it off.",
                  tts="Some patients prefer another language. An A I translation is only a rough draft. Anything clinical goes through the professional translation service our clinic approves, and the clinic signs it off."),
         ]),
    dict(kind="cards", num="04", title="Q4: Letters and notes",
         beats=[
             dict(say="Priya came back with the big one. Letters. Discharge summaries, letters to doctors, reports for employers. They eat into our evenings. Can AI write them for us?",
                  tts="Priya came back with the big one. Letters. Discharge summaries, letters to doctors, reports for employers. They eat into our evenings. Can A I write them for us?"),
             dict(card=("Templates, not patients", "Build the structure with no names or details"),
                  say="It can help build the template. I ask: suggest clear headings for a discharge letter to a family doctor, short and easy to scan. No patient, no details, just structure."),
             dict(card=("Real details: approved", "Fill letters in the clinic's own record system"),
                  say="The real letter is written in our clinic's own record system, never a public chatbot. If our approved system has no AI, I write it myself. That's fine.",
                  tts="The real letter is written in our clinic's own record system, never a public chatbot. If our approved system has no A I, I write it myself. That's fine."),
             dict(card=("Ambient scribes", "Only if approved; tell patients; review every word"),
                  say="Some services use ambient scribes that draft notes from a session. In England, NHS guidance says patients should be told, and clinicians must review and approve every output.",
                  tts="Some services use ambient scribes that draft notes from a session. In England, N H S guidance says patients should be told, and clinicians must review and approve every output."),
         ]),
    dict(kind="cards", num="05", title="Q5: The front desk",
         beats=[
             dict(say="Ffion runs our reception, so her question was practical. Emails, the class timetable, the newsletter. Which of those can AI help with, and which can't it touch?",
                  tts="Fee-on runs our reception, so her question was practical. Emails, the class timetable, the newsletter. Which of those can A I help with, and which can't it touch?"),
             dict(card=("Reply templates", "Booking, cancellation and parking emails, reused"),
                  say="She asks for a set of reply templates: how to book, how to cancel, where to park, what to wear. Written once, checked by Priya, then reused, with no patient details."),
             dict(card=("Classes and newsletter", "Timetables and posts with no patient stories"),
                  say="For Ama's Pilates class she asks: write a friendly post announcing a new Tuesday evening class, with the time and how to book. No photos or stories of patients."),
             dict(card=("Symptoms go to a physio", "Reception passes clinical questions on, AI never answers"),
                  say="But if someone emails about pain or a new symptom, no chatbot answers it, and nor does Ffion. It goes to a physio the same day, following our clinic's process.",
                  tts="But if someone emails about pain or a new symptom, no chatbot answers it, and nor does Fee-on. It goes to a physio the same day, following our clinic's process."),
         ]),
    dict(kind="cards", num="06", title="Q6: CPD that sticks",
         beats=[
             dict(say="Joel asked about his own learning. He wants to keep up with new research and build his CPD portfolio, without spending every single Sunday on it.",
                  tts="Joel asked about his own learning. He wants to keep up with new research and build his C P D portfolio, without spending every single Sunday on it."),
             dict(card=("Gemini Notebook", "Flashcards and quizzes from sources you upload"),
                  say="Google's NotebookLM is now called Gemini Notebook. He uploads a guideline he's allowed to use, and its Studio panel makes flashcards or a quiz from it. Then he checks the original.",
                  tts="Google's Notebook L M is now called Gemini Notebook. He uploads a guideline he's allowed to use, and its Studio panel makes flashcards or a quiz from it. Then he checks the original."),
             dict(card=("ChatGPT study mode", "Step by step questions instead of quick answers"),
                  say="ChatGPT has a study mode that asks him questions step by step and checks his understanding. He uses it to revise anatomy before a course, then checks his textbook.",
                  tts="Chat G P T has a study mode that asks him questions step by step and checks his understanding. He uses it to revise anatomy before a course, then checks his textbook."),
             dict(card=("Reflection in your words", "AI suggests headings; the thinking is yours"),
                  say="For a CPD entry, he writes his own reflection first, then asks: suggest headings and questions I've missed. The learning and the words stay his, because that's the point.",
                  tts="For a C P D entry, he writes his own reflection first, then asks: suggest headings and questions I've missed. The learning and the words stay his, because that's the point."),
         ]),
    dict(kind="cards", num="07", title="Q7: What can't it do?",
         beats=[
             dict(say="Priya closed with the question I'd hoped for. What can't it do? Quite a lot, and I want every physio watching to hear this part clearly."),
             dict(card=("It can't see the patient", "No assessment, no diagnosis, no reading of scans"),
                  say="It can't see how someone moves, feel a joint, or watch their face when it hurts. So it never assesses, diagnoses, or interprets a scan. That's our job."),
             dict(card=("Red flags go to people", "Your judgement and the proper pathway, straight away"),
                  say="If something worries me, a red flag or a patient who isn't improving, I use my training and our clinic's pathway, and talk to a colleague or doctor. Never a chatbot."),
             dict(card=("Confident, sometimes wrong", "Check every fact, reference and number"),
                  say="And it can be confidently wrong. It can invent a reference or change a number without warning. So nothing leaves our clinic until a physio has read and checked it."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(say="We ended the session with three rules, now pinned in the staff room. They work with any tool, and they keep our patients, and us, safe."),
             dict(card=("1   The physio decides", "Assessment, exercises and dose stay with you"),
                  say="Rule one: the physio decides. Assessment, diagnosis, the exercises and the dose are all clinical judgement. AI can format and tidy your work. It never chooses.",
                  tts="Rule one: the physio decides. Assessment, diagnosis, the exercises and the dose are all clinical judgement. A I can format and tidy your work. It never chooses."),
             dict(card=("2   Approved tools only", "Patient details never go into unapproved AI"),
                  say="Rule two: protect patient information. Anything that could identify a patient goes only into tools your employer has approved. Everything else is anonymous or made up."),
             dict(card=("3   Rules, then tools", "Your regulator, the CSP and your employer's policy"),
                  say="Rule three: rules first, tools second. Your regulator, your professional body and your employer's policy come before any app. And you check every word you sign."),
         ]),
    dict(kind="title", title="Session closed", year="",
         sub="Pick one question and try it this week.",
         beats=[
             dict(say="You don't need all seven by Monday. Pick one, maybe a clearer exercise sheet layout or a reply template, check it's allowed where you work, and try it this week."),
             dict(say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
