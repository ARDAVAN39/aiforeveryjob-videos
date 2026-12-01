"""Episode: AI for Librarians in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

CHANNEL = "AI for Every Job"
PRESENTER = "librarian"
VOICE = "af_bella"
EPISODE = "AI for Librarians in 2026"

SCENES = [
    dict(kind="title", title="AI for Librarians", year="2026",
         sub="Seven requests. One week at the desk.",
         beats=[
             dict(tts="I'm a librarian. In one week at my branch, people ask me everything: where is this article, is this true? In 2026, A I helps with much of it.",
                  say="I'm a librarian. In one week at my branch, people ask me everything: where is this article, is this true? In 2026, AI helps with much of it."),
             dict(say="Instead of a tool tour, I'll follow seven requests that crossed the desk at a made up branch, Alder Street Library, from reference questions to the board report."),
             dict(tts="You'll hear real example prompts and honest limits: where A I gets things wrong, and what stays a librarian's job. Three rules at the end. Here's the first request.",
                  say="You'll hear real example prompts and honest limits: where AI gets things wrong, and what stays a librarian's job. Three rules at the end. Here's the first request."),
         ]),
    dict(kind="cards", num="01", title="Help me find sources",
         beats=[
             dict(say="Request one. A student, let's call her Maya, says: I need sources for my essay on housing. That's a reference interview waiting to happen. Her real question is narrower."),
             dict(card=("Prepare the interview", "Ask for good follow-up questions, not the answer"),
                  say="Before my shift, I ask an assistant: what open questions help a student narrow a broad topic like housing? It suggests asking about place, period, and the assignment."),
             dict(card=("Primo Research Assistant", "Plain-language questions, answers linked to library sources"),
                  say="If your library has turned on Primo Research Assistant, it takes plain language questions and returns an overview linked to sources in the library's index. Maya still reads them."),
             # Verified: https://exlibrisgroup.com/announcement/ex-libris-primo-research-assistant-is-now-available-for-primo-institutions/
             dict(card=("Draft a research guide", "A starter outline that you check, link and finish"),
                  say="Afterwards I ask: outline a one page guide on researching local housing, with search terms and source types. Then I add our real databases and test every link."),
             dict(tip="Describe the question, never the patron. No names in AI tools.",
                  tts="Notice what I typed: the topic, never Maya's name or details. Patron questions and identities stay private. Use only tools your library approves, and follow its A I policy.",
                  say="Notice what I typed: the topic, never Maya's name or details. Patron questions and identities stay private. Use only tools your library approves, and follow its AI policy."),
         ]),
    dict(kind="cards", num="02", title="Where is this article?",
         beats=[
             dict(say="Request two is becoming common. A man hands me a reading list a chatbot gave him. Three articles look perfect, but he can't find them anywhere."),
             dict(card=("Search, then search again", "Catalogue, databases, and the journal's own archive"),
                  say="I search our catalogue, our databases, and the journal's own website. Two of the three do not exist. The authors and journal are real. The articles are invented."),
             dict(card=("Explain why it happens", "Chatbots can make up citations that look real"),
                  tts="Open A I's own help page says Chat G P T can make up quotes or citations. So I explain kindly: he did nothing wrong. The tool produced something that looks like a reference.",
                  say="OpenAI's own help page says ChatGPT can make up quotes or citations. So I explain kindly: he did nothing wrong. The tool produced something that looks like a reference."),
             # Verified: https://help.openai.com/en/articles/8313428-does-chatgpt-tell-the-truth
             dict(card=("Find the real thing", "Use the topic to locate genuine sources"),
                  say="Then we turn it into a real search. His topic was sound, so we find two genuine articles, and I show him how to check a citation before trusting it."),
         ]),
    dict(kind="cards", num="03", title="Is this AI answer right?",
         beats=[
             dict(tts="Request three comes from a teacher: could you run a session on checking A I answers? Information literacy was always our job. Now it has a new chapter.",
                  say="Request three comes from a teacher: could you run a session on checking AI answers? Information literacy was always our job. Now it has a new chapter."),
             dict(card=("Check it exists", "Title, author, journal and year, then the DOI or link"),
                  tts="Lesson one: every citation must lead somewhere. Search the exact title, check the author and journal, and follow the D O I. If nothing turns up, treat it as invented.",
                  say="Lesson one: every citation must lead somewhere. Search the exact title, check the author and journal, and follow the DOI. If nothing turns up, treat it as invented."),
             dict(card=("Gemini Notebook", "Answers only from sources you add, with citations"),
                  say="Lesson two: use tools that show their work. Gemini Notebook answers only from sources you add, with clickable citations to each passage. Students check each one."),
             # Verified: https://support.google.com/notebooklm/answer/16179559?hl=en
             dict(card=("AI Insights", "EBSCO summaries help you judge if an article fits"),
                  tts="Lesson three: summaries help you decide, not cite. Ebsco's A I Insights highlights an article's key points, so you can judge relevance. Then you read it before quoting it.",
                  say="Lesson three: summaries help you decide, not cite. EBSCO's AI Insights highlights an article's key points, so you can judge relevance. Then you read it before quoting it."),
             # Verified: https://about.ebsco.com/resources/ai-insights-ebsco
         ]),
    dict(kind="cards", num="04", title="Catalogue these, please",
         beats=[
             dict(say="Request four is from our cataloguer, Sam. A donated box of local history books has arrived, and many have no existing record to copy. The backlog keeps growing."),
             dict(card=("Draft the description", "From the title page, contents and blurb you supply"),
                  say="Sam types in the title page, contents, and back cover text, then asks: draft a short summary and suggest subject keywords for a public library catalogue. It's a starting point."),
             dict(card=("Check the authorities", "Every name and subject against authority files"),
                  tts="But A I can invent headings that look official. So Sam checks every name and subject against the authority files, and builds the M A R C record by the rules.",
                  say="But AI can invent headings that look official. So Sam checks every name and subject against the authority files, and builds the MARC record by the rules."),
             dict(card=("WorldCat de-duplication", "OCLC machine learning, guided by cataloguers"),
                  tts="At a bigger scale, O C L C uses machine learning to find duplicate records in World Cat, trained with labelling help from the cataloguing community. Even there, people guide the work.",
                  say="At a bigger scale, OCLC uses machine learning to find duplicate records in WorldCat, trained with labelling help from the cataloguing community. Even there, people guide the work."),
             # Verified: https://www.oclc.org/en/news/announcements/2025/ai-worldcat-deduplication.html
             dict(tip="A draft is never a record. A cataloguer checks every field first.",
                  say="The rule is simple: a draft is never a record. A trained cataloguer checks every field before it goes live, because bad metadata hides books from the people looking."),
         ]),
    dict(kind="cards", num="05", title="What's on this month?",
         beats=[
             dict(tts="Request five: a parent asks what's on for teenagers this month. Honestly, not much. So our team plans a new series, and A I helps with planning and promotion.",
                  say="Request five: a parent asks what's on for teenagers this month. Honestly, not much. So our team plans a new series, and AI helps with planning and promotion."),
             dict(card=("Brainstorm the series", "Themes, formats, and what each session needs"),
                  say="I ask: suggest six low cost after school sessions for teenagers at a small branch library, with materials and staff needed. We pick two, and add our own."),
             dict(card=("Canva Magic Write", "Drafts copy from a prompt, inside your design"),
                  say="In Canva, Magic Write drafts text from a prompt inside your design. I ask for a poster line for a teen comic club, then rewrite it in our voice."),
             # Verified: https://www.canva.com/help/magic-write/
             dict(card=("Check before printing", "Date, time, room, booking link and contrast"),
                  tts="Then I check what A I cannot know: the right date, time, room, and booking link. And the text must be large, with strong contrast, so everyone can read it.",
                  say="Then I check what AI cannot know: the right date, time, room, and booking link. And the text must be large, with strong contrast, so everyone can read it."),
         ]),
    dict(kind="cards", num="06", title="Can I read it in Polish?",
         beats=[
             dict(say="Request six: a regular asks whether our new opening hours notice comes in Polish. Many neighbours read another language first, and some people need simpler English."),
             dict(card=("Draft the translation", "ChatGPT or Claude can produce a first draft"),
                  tts="I paste the notice, which has no personal details, into an approved assistant like Chat G P T or Claude, and ask for a Polish version. It's a quick first draft.",
                  say="I paste the notice, which has no personal details, into an approved assistant like ChatGPT or Claude, and ask for a Polish version. It's a quick first draft."),
             # Verified: https://docs.claude.com/en/docs/build-with-claude/multilingual-support
             dict(card=("A fluent speaker checks", "Someone who reads Polish reviews it first"),
                  say="But a notice is a promise. So a colleague who speaks Polish reviews it before it goes up. Machine translation can get dates, tone, or library terms wrong."),
             dict(card=("Plain-language version", "Shorter sentences, plus alt text for images"),
                  say="I also ask for a plain language English version with short sentences, and alt text for the picture on our website. Then I read it aloud to check it."),
         ]),
    dict(kind="cards", num="07", title="Board report by Friday",
         beats=[
             dict(say="Request seven is from my manager: the quarterly board report, due Friday. Plus a meeting room policy update, and twenty unanswered emails. Admin is part of the job too."),
             dict(card=("Copilot in Word", "Drafts from notes; you check every figure"),
                  say="In Word, on eligible plans, Copilot drafts from notes or reference files. I ask for a two page board report from our programme notes, then check every figure against our records."),
             # Verified: https://support.microsoft.com/en-us/copilot-word
             dict(card=("Policy and email drafts", "Clearer wording, with the rules left unchanged"),
                  say="For the room policy, I ask: rewrite this in plain, friendly language without changing any rules. For emails, I ask for short, polite replies, then edit each one."),
             dict(card=("Copyright? Ask the expert", "Your library's policy and copyright officer"),
                  say="When a patron asks about copying or copyright, I don't ask a chatbot for a legal answer. I point to our library's policy and check with our copyright officer."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Finally, three rules for every librarian using A I. They protect your patrons, your collection, and the trust people place in the library, whatever tools you use.",
                  say="Finally, three rules for every librarian using AI. They protect your patrons, your collection, and the trust people place in the library, whatever tools you use."),
             dict(card=("1   Protect patron privacy", "No names, borrowing records or questions in AI"),
                  tts="Rule one: protect patron privacy. No names, borrowing records, or patron questions go into A I tools. Follow your library and institution's A I policy, and use approved tools.",
                  say="Rule one: protect patron privacy. No names, borrowing records, or patron questions go into AI tools. Follow your library and institution's AI policy, and use approved tools."),
             dict(card=("2   Check every source", "Citations, summaries and translations"),
                  tts="Rule two: check every source. When A I gives you a citation, summary, or translation, confirm it before you pass it on. It's what we teach patrons to do.",
                  say="Rule two: check every source. When AI gives you a citation, summary, or translation, confirm it before you pass it on. It's what we teach patrons to do."),
             dict(card=("3   You have the last word", "Records, guides and notices you stand behind"),
                  tts="Rule three: the librarian has the last word. A I drafts records, guides, and notices. You check them against your standards and knowledge, and you stand behind them.",
                  say="Rule three: the librarian has the last word. AI drafts records, guides, and notices. You check them against your standards and knowledge, and you stand behind them."),
         ]),
    dict(kind="title", title="Start with one request", year="",
         sub="Pick one request from Alder Street and try it this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one request from our week at Alder Street, maybe the research guide or translated notice, and try it at your desk."),
             dict(tts="This channel is A I for Every Job. Each episode shows what A I can really do for one profession. Subscribe, and tell us in the comments which job to cover next.",
                  say="This channel is AI for Every Job. Each episode shows what AI can really do for one profession. Subscribe, and tell us in the comments which job to cover next."),
         ]),
]
