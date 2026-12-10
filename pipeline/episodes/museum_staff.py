"""Episode: AI for Museum and Gallery Staff in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: one loaned object's journey through a new exhibition, seen from every desk it passes. Made-up
#   exhibitions and interpretation officer Elias (presenter, told first person, man around sixty) works at
#   a made-up local museum, Kestlebury Museum and Art Gallery, in a made-up town, Kestlebury. The object is
#   a made-up painted silk weavers' banner, lent by a made-up local family (the Marsh family) for a made-up
#   exhibition, "Threads of Kestlebury". Each card scene is the next place the banner's story goes: the
#   label, the large-print and layered text, access (alt text, audio description, Easy Read, translations),
#   the front desk and digital guide, the school pack, the late opening and social posts, and back to the
#   store for condition checks and the record. Recurring made-up people: Harriet (curator, signs off every
#   fact), Kofi (learning officer) and Bethan (registrar, rights record and loan agreement). No real people;
#   the banner, its history and the exhibition are fictional and the script says so.
#   Name check: web searches for "Kestlebury", "Kestlebury Museum" (2026-12-10) found no place, museum or
#   organisation of that name (only Kestle, Kestle Barton, Kettlestone, Kettleshulme). "Ropewalk" was
#   rejected because a real ropewalk museum exists (Barton-upon-Humber).
#   Different from earlier structures (clock-by-clock day, week, questions at the desk, papers on the desk,
#   in-service questions, stop-by-stop walk, one consultation). Closest relatives: logistics.py (one
#   parcel's journey), fashion_designers.py (one garment), writers.py (one book), librarians.py (requests at
#   the library desk), tour_guides.py (history checking). This one follows one object between museum teams
#   and uses tools new to the channel: Be My AI, Microsoft 365 AI-generated alt text, Smartify, Axiell
#   Intelligence, and the Spectrum standard.
#   Scope (queue note): labels, visitor information, learning resources, accessibility, collections admin
#   and events. Facts on labels come from the collection record and sources checked by the curator, never
#   from AI. Image rights and lenders' terms: check the rights record and loan agreement, ask the rights or
#   legal team (no legal advice). Visitor personal data never goes into unapproved tools. AI-made images
#   are never presented as historical. No prices, statistics or percentages.
#
# Claims and where they were verified (vendor / official sites, checked 2026-12-10 unless noted):
# - Copilot in Word Rewrite: select text, Copilot, Auto Rewrite or describe the change; then replace,
#   insert below or regenerate; may not be included in every subscription or may be limited by the
#   organisation (script: "if your museum has it"):
#   https://support.microsoft.com/en-gb/word/copilot/rewrite-text-with-copilot-in-word
# - Microsoft 365 AI-generated alt text: "Microsoft 365 apps, including Word, and PowerPoint, now offer
#   AI-generated alternative text"; requested from the Alt Text pane (generated automatically on Copilot+
#   PCs); "Users are strongly encouraged to review and revise generated alt text"; can mark as decorative:
#   https://support.microsoft.com/en-US/accessibility/copilot/frequently-asked-questions-about-ai-generated-alt-text
# - Be My Eyes, Be My AI: "describes images and screens using AI, and lets you ask follow-up questions in
#   a chat"; options include Take a picture:
#   https://support.bemyeyes.com/hc/en-us/articles/48284651305489 (feature of the Be My Eyes app:
#   https://apps.apple.com/gb/app/be-my-eyes/id905177575)
# - Smartify "Enhance with AI": personalised tours, object recognition (scan an object), AI translations,
#   text-to-speech from written curatorial content, accessibility enhancements. Script says only that
#   digital guides such as Smartify offer AI translation and text to speech, and that people still check:
#   https://smartify.org/partners/solutions/enhance-with-ai
# - Gemini Notebook (formerly NotebookLM): "Chat with your notebook to get grounded information based on
#   your sources with clear in-line citations"; sources include PDFs, websites, Google Docs:
#   https://support.google.com/gemininotebook/answer/16164461?hl=en
#   (rename verified 2026-12-08 for tour_guides.py:
#   https://blog.google/innovation-and-ai/products/gemini-notebook/notebooklm-gemini-notebook/)
# - Axiell Intelligence in Axiell Collections: optional feature that extracts people, organisations,
#   places and dates from text fields and links them to Wikidata as keywords; users can review matches,
#   "approving or rejecting the match"; contact Axiell for availability (script: "if your system has it"):
#   https://help.collections.axiell.com/en/Topics/AI and Collections.htm
# - Spectrum (Collections Trust): "the UK museum collections management standard", "is not software";
#   procedures include Condition checking and technical assessment, Rights management, Loans in/out:
#   https://collectionstrust.org.uk/spectrum/ (page retrieved 2026-12-09 stored copy, read 2026-12-10)
# - Museums Association AI and Ethics Expert Working Group: exploring ethical considerations of AI in
#   museum practice, producing a resource of "aspirational best practice" (page modified 2026-11-18). Script
#   only says the Museums Association has a working group on AI and ethics:
#   https://www.museumsassociation.org/about/ethics/ai-and-ethics-expert-working-group/blog-why-here-why-now/
#
# Not used: ICO generative AI guidance (no single current staff-facing page verified), ARA / FLAME "AI
#   Preparedness Guidelines for Archivists" (archives-focused), Bloomberg Connects AI features (not
#   checked on vendor site), Canva Magic Write (not re-checked), Seeing AI (not checked), Google Translate
#   (translations are done by people in this script), Gallery Systems / eMuseum AI (not checked).
# Independent fact-check 2026-12-10: all named products and claims re-opened on vendor/official pages;
#   one edit: "Some visitors also use apps like Be My AI" -> "Some visitors use Be My AI, in the Be My Eyes app," (Be My AI is a feature, not an app).

CHANNEL = "AI for Every Job"
PRESENTER = "museum_staff"
VOICE = "am_michael"
EPISODE = "AI for Museum and Gallery Staff in 2026"

SCENES = [
    dict(kind="title", title="AI for Museum Staff", year="2026",
         sub="Labels. Access. Visitors. Learning. Events. Collections.",
         beats=[
             dict(say="Hello, I'm Elias, exhibitions and interpretation officer at Kestlebury Museum and Art Gallery. This autumn we borrowed a painted silk weavers' banner for our new show, Threads of Kestlebury."),
             dict(tts="Let's follow that one banner from desk to desk, from the label to the late opening and back to the store. The museum, the banner and everyone here are made up.",
                  say="Let's follow that one banner from desk to desk, from the label to the late opening and back to the store. The museum, the banner and everyone here are made up."),
             dict(tts="At every desk, A I saved us time. But the history, the rights and our visitors' details stayed firmly with people. I'll show you where we drew those lines.",
                  say="At every desk, AI saved us time. But the history, the rights and our visitors' details stayed firmly with people. I'll show you where we drew those lines."),
         ]),
    dict(kind="cards", num="01", title="The label",
         beats=[
             dict(say="Every story starts with the collection record and the curator's research. For the banner, Harriet, our curator, had the loan record, the family's letters and her own notes from the local archive."),
             dict(card=("Only from the record", "Paste the checked notes; say: use nothing else"),
                  tts="In our approved assistant I pasted Harriet's checked notes and asked: draft a sixty word label using only these notes. Mark any sentence that isn't supported by them.",
                  say="In our approved assistant I pasted Harriet's checked notes and asked: draft a sixty word label using only these notes. Mark any sentence that isn't supported by them."),
             dict(card=("Spot the invented fact", "AI fills gaps with confident, plausible history"),
                  say="The draft was lovely, and it said the banner was stitched by the mill's women weavers. Nothing in the record says that. It sounded right, so it was dangerous. We cut it."),
             dict(card=("The curator signs it off", "Every date, name and place traced to a source"),
                  say="Harriet then checks every date, name and place against the record and her sources. A label carries the museum's name for years. The wording can be drafted; the facts are hers."),
         ]),
    dict(kind="cards", num="02", title="Words on the wall",
         beats=[
             dict(say="A good label works for a ten year old and a retired weaver. So I shaped Harriet's approved text into layers: a headline, a short label, and a longer panel for the curious."),
             dict(card=("Copilot in Word: Rewrite", "Select text, describe the change, then Replace"),
                  say="If your museum has Copilot in Word, select the label and ask: rewrite this in short, warm sentences for families, same facts, no new ones. Then compare line by line, because rewrites can drift."),
             dict(card=("Find the hard words", "Ask which words a young reader won't know"),
                  say="My favourite prompt: which words here would a twelve year old not understand? It flagged warp, weft and guild. We kept them, and added a small glossary on the wall."),
         ]),
    dict(kind="cards", num="03", title="Every visitor, every way",
         beats=[
             dict(say="Then access. Some visitors can't see the banner clearly, some read in another language, and some want easier words. Each version had to say the same true thing."),
             dict(card=("AI alt text in Word", "A first description for web images, always edited"),
                  tts="For our website, Word and PowerPoint can generate alt text for an image. Microsoft itself says to review and revise it. Ours called the banner a flag, so I rewrote it.",
                  say="For our website, Word and PowerPoint can generate alt text for an image. Microsoft itself says to review and revise it. Ours called the banner a flag, so I rewrote it."),
             dict(card=("Audio description drafts", "From your own close looking, tested with visitors"),
                  say="For audio description, I recorded my own close looking: colours, stitches, the tear near the pole. AI turned my notes into a tidy draft, and blind and partially sighted visitors tested it."),
             dict(card=("People make the versions", "Easy Read and translations checked by specialists"),
                  tts="Easy Read and translated versions were made and checked by specialists. Some visitors use Be My A I, in the Be My Eyes app, to describe what's in front of them, so clear labels help everyone.",
                  say="Easy Read and translated versions were made and checked by specialists. Some visitors use Be My AI, in the Be My Eyes app, to describe what's in front of them, so clear labels help everyone."),
         ]),
    dict(kind="cards", num="04", title="At the front desk",
         beats=[
             dict(say="Opening week, the front desk got the same questions again and again. Is there a lift? Can I take photos? Where's the banner? So we built answers everyone could trust."),
             dict(card=("FAQ from the facts sheet", "Visitor services owns the facts; AI tidies the wording"),
                  say="Visitor services keep a facts sheet: opening times, step free routes, photo rules. I asked: turn this into ten short answers for the desk team, using only the sheet."),
             dict(card=("Digital guides", "Smartify offers AI translation and text to speech"),
                  say="Digital guides like Smartify offer AI translations and text to speech built from curators' writing. If you use them, have a fluent speaker check key stops before visitors hear them."),
             dict(card=("Visitor details stay put", "Names, emails and access needs: approved systems only"),
                  tts="Booking emails come with names, phone numbers and access needs. None of that goes into an unapproved chatbot. Replies are drafted from templates, and personal details are added inside our booking system.",
                  say="Booking emails come with names, phone numbers and access needs. None of that goes into an unapproved chatbot. Replies are drafted from templates, and personal details are added inside our booking system."),
         ]),
    dict(kind="cards", num="05", title="The school pack",
         beats=[
             dict(say="Kofi, our learning officer, wanted a pack so visiting classes could explore the banner before they came. He started from Harriet's approved texts, not from the open internet."),
             dict(card=("Gemini Notebook", "Answers based on your sources, with citations"),
                  say="He put the approved label, panel and timeline into Gemini Notebook, which answers from your sources with citations. He asked: suggest five looking questions, with the source for each."),
             dict(card=("Three levels of challenge", "Same activity, simpler and harder versions"),
                  say="Then: give me this drawing activity at three levels, for younger children, older children and confident readers. He changed half of it; he knows what works with thirty excited children."),
             dict(card=("No fake history pictures", "AI images are never shown as how things looked"),
                  tts="One rule Kofi never breaks: no A I pictures of past weavers presented as history. Any illustration is clearly labelled, and real archive images are used only when the rights record allows.",
                  say="One rule Kofi never breaks: no AI pictures of past weavers presented as history. Any illustration is clearly labelled, and real archive images are used only when the rights record allows."),
         ]),
    dict(kind="cards", num="06", title="Late opening and posts",
         beats=[
             dict(say="In November we held a late opening around the banner: a talk, live weaving and music. Events bring a pile of writing, and plenty of photos people want to share."),
             dict(card=("Listing and run sheet", "From your confirmed plan: times, rooms, who does what"),
                  say="From our confirmed plan, I asked: draft a hundred word event listing and a run sheet with times, rooms and who does what. Then the events team checked every time and name."),
             dict(card=("Check the rights first", "Rights record and loan agreement before any post"),
                  tts="Before any post shows the banner, Bethan, our registrar, checks the rights record and the lender's agreement, because loans can set terms on photos. If unclear, ask your rights or legal team.",
                  say="Before any post shows the banner, Bethan, our registrar, checks the rights record and the lender's agreement, because loans can set terms on photos. If unclear, ask your rights or legal team."),
             dict(card=("Captions, not consent", "AI drafts captions; people agree to be shown"),
                  say="AI drafts caption options for each photo, but it can't give permission. Anyone recognisable agreed first, under our photography policy, and children only with a parent's consent."),
         ]),
    dict(kind="cards", num="07", title="Back in the store",
         beats=[
             dict(say="When the show closed, the banner went back to the store before returning to the Marsh family. That's where collections admin comes in: careful, quiet work that keeps the record honest."),
             dict(card=("Tidy condition notes", "Same headings every time; the conservator checks"),
                  say="Our condition notes were scribbled at different times. I asked: put these notes under the same headings, keep every observation, add nothing. Our conservator then compared it with the banner itself."),
             dict(card=("Axiell Intelligence", "Suggests keywords from your text; you approve each"),
                  say="If your system is Axiell Collections, Axiell Intelligence can pull names, places and dates out of your descriptions and suggest keywords. You can review each match, approving or rejecting it."),
             dict(card=("Spectrum is the standard", "Procedures for loans, condition and rights"),
                  tts="In the U K, many museums follow Spectrum, the collections management standard from Collections Trust. It isn't software. A I can help with paperwork, but the procedures and sign offs are people's.",
                  say="In the UK, many museums follow Spectrum, the collections management standard from Collections Trust. It isn't software. AI can help with paperwork, but the procedures and sign offs are people's."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Three rules for any museum or gallery, large or small. The Museums Association has a working group on A I and ethics, so follow that conversation too.",
                  say="Three rules for any museum or gallery, large or small. The Museums Association has a working group on AI and ethics, so follow that conversation too."),
             dict(card=("1   Facts from the record", "Curators check every fact; AI only drafts words"),
                  tts="Rule one: facts come from the collection record and sources checked by a curator, never from A I. It drafts wording. It doesn't know your object's history, and it will invent some.",
                  say="Rule one: facts come from the collection record and sources checked by a curator, never from AI. It drafts wording. It doesn't know your object's history, and it will invent some."),
             dict(card=("2   Respect rights", "Rights record, lender's terms, real images labelled"),
                  tts="Rule two: respect rights. Check the rights record and the lender's agreement before you share an image, ask your rights or legal team when unsure, and never pass A I images off as history.",
                  say="Rule two: respect rights. Check the rights record and the lender's agreement before you share an image, ask your rights or legal team when unsure, and never pass AI images off as history."),
             dict(card=("3   Protect visitors", "No visitor details in unapproved tools"),
                  tts="Rule three: protect visitors. Names, contact details and access needs stay in approved systems, following your museum's A I and data policies. Trust is your collection's best friend.",
                  say="Rule three: protect visitors. Names, contact details and access needs stay in approved systems, following your museum's AI and data policies. Trust is your collection's best friend."),
         ]),
    dict(kind="title", title="Follow one object", year="",
         sub="Pick one object and one desk, and try it.",
         beats=[
             dict(say="You don't need to change everything. Pick one object in your next display, try one step with an approved tool, check it with your curator, and see what it saves you."),
             dict(tts="This channel is A I for Every Job. In every episode we take one profession and show what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. In every episode we take one profession and show what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
