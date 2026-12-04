"""Episode: AI for Content Creators and YouTubers in 2026.
Each scene: kind, number, title, beats. Each beat: say (narration), optional tts (pronunciation override),
optional card (name, description) or tip (text) that appears when the beat starts."""

# Angle: 'one sticky note across the production board'. Made-up creator Zara runs a small made-up channel,
#   Tiny Balcony Garden, and moves one video idea ("five herbs for a shady balcony") across her
#   production board, column by column: Ideas, Script, Edit, Captions, Thumbnail, Upload, and the week
#   after (analytics, Shorts and the admin desk).
#   Different from video_editors.py (client projects; Premiere Paper Edit, Resolve IntelliScript, Descript
#   text editing and Studio Sound, CapCut captions, Frame.io review, Generative Extend), photographers.py
#   (culling, Lightroom, galleries), marketers.py (campaigns; HubSpot, Firefly, Canva Magic Write/Resize,
#   ad platforms), designers.py (Figma, Framer) and writers.py (one book; Gemini Notebook, KDP). New here:
#   Ask Studio, comment summaries, Descript Underlord, YouTube auto captions and automatic dubbing, Canva
#   thumbnail tools, Studio A/B test of titles and thumbnails, the AI-use and paid-promotion declarations,
#   the Audio Library, OpusClip, likeness detection, and the fake engagement policy.
#   Scope (queue note): ideas, scripting, editing workflow, captions, thumbnails and admin. Disclose AI where
#   platforms require; respect copyright (AI and credits do not grant rights); no legal or tax advice
#   (sponsorship contracts, tax and ad-disclosure law go to the platform's rules and a qualified adviser).
#   Your face and voice stay yours; no fake reviews, testimonials or engagement. No prices or statistics.
#
# Claims and where they were verified (vendor and platform help pages, checked 2026-12-04):
# - Ask Studio: AI creative partner in YouTube Studio; brainstorm ideas, title and thumbnail options;
#   answers channel performance and analytics questions; summarises video comments; feedback on scripts and
#   draft/private/unlisted videos; available to most creators globally, not to Made for Kids channels,
#   Official Artist Channels or creators under 18; "Quality and accuracy of responses may vary":
#   https://support.google.com/youtube/answer/16291691?hl=en-JP&ref_topic=9257785
# - Inspiration tab: "Starting August 2026, we are gradually deprecating the Inspiration tab"; help page
#   recommends Ask Studio for brainstorming instead (so the script does not send viewers to Inspiration):
#   https://support.google.com/youtube/answer/15575509?hl=en
# - Descript Underlord: AI co-editor, still in beta; prompt-driven tasks including captions, clips,
#   translation, sound effects and music; filler word removal can be requested by prompt; can overpromise
#   or make wrong assumptions, so check its work; prompts use AI credits (script makes no plan claim):
#   https://help.descript.com/hc/en-us/articles/36803785502221-Underlord-beta-Your-AI-co-editor-in-Descript
# - YouTube Audio Library: royalty-free music and sound effects in YouTube Studio; Creative Commons tracks
#   require crediting the artist in the description:
#   https://support.google.com/youtube/answer/3376882?hl=en
# - Copyright myths: crediting the owner does not grant rights; buying content does not give the right to
#   upload it; not making money doesn't prevent copyright issues:
#   https://support.google.com/youtube/answer/2797449?hl=en
# - Automatic captions "might misrepresent the spoken content due to mispronunciations, accents, dialects,
#   or background noise"; "Always review automatic captions and edit"; edit under Subtitles in Studio:
#   https://support.google.com/youtube/answer/6373554?hl=en
# - Automatic dubbing: translated audio tracks, enabled by default for eligible creators; can set dubs to
#   publish manually to review first; creators can't edit dubs (fix the original language instead);
#   proper nouns, idioms and jargon can be hard to translate; quality may vary by language:
#   https://support.google.com/youtube/answer/15569972?hl=en
# - Canva YouTube Thumbnail Maker: AI tools Magic Edit, Magic Grab, Magic Eraser, Background Remover,
#   Background Generator; thumbnails 1280 x 720: https://www.canva.com/create/youtube-thumbnails/
#   Background Remover "is included with paid plans" (so script says "depending on your plan"):
#   https://www.canva.com/help/background-remover/ ; Magic Edit: https://www.canva.com/help/using-magic-edit/
# - A/B test titles & thumbnails in YouTube Studio: up to 3 variants; desktop only; advanced features must be
#   enabled; not for Shorts; winner decided by watch time share, not click-through rate:
#   https://support.google.com/youtube/answer/16391400?hl=en
# - AI-use disclosure: "We require creators to disclose AI-generated or altered content that seems
#   realistic"; in Studio's Attributes section under "AI use" select Yes or No; scripts, thumbnails, titles,
#   idea generation, caption creation, beauty filters and audio repair don't need disclosure; YouTube may
#   apply an AI label itself:
#   https://support.google.com/youtube/answer/14328491?hl=en&co=GENIE.Platform%3DDesktop
# - Paid promotion: tick "My video contains paid promotion..." in Content declaration; "Creators and brands
#   are responsible for understanding and fully following legal obligations to disclose paid promotion";
#   rules vary by jurisdiction (script says a company sponsored the video, clearly paid promotion):
#   https://support.google.com/youtube/answer/154235?hl=en-GB
# - ChatGPT file uploads (documents and text files, also on Free with limits):
#   https://help.openai.com/en/articles/8555545-file-uploads-faq
# - Claude Projects: workspaces with own chat history, knowledge base and instructions; all users including
#   free accounts: https://support.claude.com/en/articles/9517075-what-are-projects
# - OpusClip: turns long videos into short clips for Shorts, TikTok and Reels; reframes; captions; a
#   vendor "Virality Score"; "you can edit every clip OpusClip generates":
#   https://www.opus.pro/tools/long-video-to-short-video-ai
# - Likeness detection: finds videos where a creator's face appears altered or generated by AI; must be
#   over 18; verification with government ID and selfie video; request removal from Studio:
#   https://support.google.com/youtube/answer/16440338?hl=en
# - Fake engagement policy: buying views, services that inflate views, likes and subscribers, and
#   sub-for-sub are not allowed: https://support.google.com/youtube/answer/3399767?hl=en

CHANNEL = "AI for Every Job"
PRESENTER = "creator"
VOICE = "af_heart"
EPISODE = "AI for Content Creators and YouTubers in 2026"

SCENES = [
    dict(kind="title", title="AI for Content Creators", year="2026",
         sub="One sticky note, across the whole production board.",
         beats=[
             dict(tts="Hi, I'm Zara. I run Tiny Balcony Garden, a small made-up channel about growing food in tiny spaces. I film, edit, make thumbnails, answer emails. I'm the whole team.",
                  say="Hi, I'm Zara. I run Tiny Balcony Garden, a small made-up channel about growing food in tiny spaces. I film, edit, make thumbnails, answer emails. I'm the whole team."),
             dict(say="On my wall there's a production board. Today one sticky note crosses it: five herbs for a shady balcony. Ideas, script, edit, captions, thumbnail, upload, and the week after."),
             dict(tts="One promise first. A I helps me work faster. It never replaces my face, my voice, or my opinions, and it never gives me rights to anyone else's work.",
                  say="One promise first. AI helps me work faster. It never replaces my face, my voice, or my opinions, and it never gives me rights to anyone else's work."),
         ]),
    dict(kind="cards", num="01", title="Ideas: ask the viewers",
         beats=[
             dict(say="Column one, ideas. My best ideas come from viewers, buried in hundreds of comments. So I start by listening, not by asking a robot for trends."),
             dict(card=("Ask Studio", "Built into YouTube Studio: summarises your video comments"),
                  say="Ask Studio is the assistant built into YouTube Studio. I ask: summarise the comments on my last three videos, and list the questions people keep asking. Shady balconies, again."),
             dict(card=("Brainstorm from your data", "Ask Studio suggests ideas, titles and thumbnail options"),
                  say="It can also brainstorm ideas from your channel. The older Inspiration tab is being phased out, so Ask Studio is the place now. It's not for creators under eighteen."),
             dict(card=("Your own gut check", "Ask: what would a total beginner still not know?"),
                  say="Then a gut check in any assistant: here's my idea, five herbs for a shady balcony. What would a beginner still not know after watching? That shapes my outline."),
         ]),
    dict(kind="cards", num="02", title="Script: in my own voice",
         beats=[
             dict(tts="Column two, the script. Viewers come for my voice and my actual balcony. So I write the script myself, and use A I as a tough editor.",
                  say="Column two, the script. Viewers come for my voice and my actual balcony. So I write the script myself, and use AI as a tough editor."),
             dict(card=("Claude Projects", "Keep style notes and past scripts as context"),
                  tts="In a Claude Project, I keep my style notes and three past scripts. Then I paste my draft and ask: where does this stop sounding like me, and where does it drag?",
                  say="In a Claude Project, I keep my style notes and three past scripts. Then I paste my draft and ask: where does this stop sounding like me, and where does it drag?"),
             dict(card=("Sharpen the first ten seconds", "Ask why your hook is weak, then rewrite it yourself"),
                  say="For the opening, I ask: why might a viewer leave in the first ten seconds? It points at the slow part. Then I rewrite the hook myself, out loud."),
             dict(card=("Make a claims list", "Ask which sentences need a source before you film"),
                  tts="Last: list every factual claim that needs a source. Which herbs tolerate shade, which are safe for pets. A I can sound sure and be wrong, so I check each one.",
                  say="Last: list every factual claim that needs a source. Which herbs tolerate shade, which are safe for pets. AI can sound sure and be wrong, so I check each one."),
         ]),
    dict(kind="cards", num="03", title="Edit: the rough cut",
         beats=[
             dict(say="Column three, the edit. I recorded forty minutes of rambling for a twelve minute video. Editing used to eat my weekend. Now the rough cut goes faster."),
             dict(card=("Descript Underlord", "An AI co-editor in beta: ask in plain words"),
                  tts="Descript's Underlord is an A I co-editor, still in beta. I type: remove the filler words, then add captions to the whole video. Each prompt uses A I credits.",
                  say="Descript's Underlord is an AI co-editor, still in beta. I type: remove the filler words, then add captions to the whole video. Each prompt uses AI credits."),
             dict(card=("Watch every cut", "It can make wrong assumptions, so review the whole edit"),
                  say="Descript says Underlord can overpromise or make wrong assumptions. So I watch the whole cut. Once it trimmed the moment my cat knocked over the mint."),
             dict(card=("Music you have rights to", "YouTube Audio Library: credit artists where required"),
                  say="For music, I use the YouTube Audio Library in Studio. Some tracks need the artist credited in the description, and the library gives me the wording to paste."),
             dict(tip="Credit is not permission. Using AI doesn't give you rights to others' work.",
                  tts="Crediting someone doesn't give you the right to use their song, footage, or face. Neither does buying it, or asking an A I to copy it.",
                  say="Crediting someone doesn't give you the right to use their song, footage, or face. Neither does buying it, or asking an AI to copy it."),
         ]),
    dict(kind="cards", num="04", title="Captions and languages",
         beats=[
             dict(say="Column four, captions. Plenty of people watch with the sound off, and captions help viewers who are deaf or hard of hearing. They're worth doing properly."),
             dict(card=("YouTube automatic captions", "A start: review and edit them under Subtitles"),
                  say="YouTube makes automatic captions, and its own help page says to always review them. In Studio, under Subtitles, I fix every herb name. Lemon balm came out as lemon bomb."),
             dict(card=("Automatic dubbing", "For eligible channels: review dubs before they go live"),
                  say="If your channel is eligible, YouTube can add automatic dubs in other languages. I set them to publish manually, so I can listen first. I can't edit a dub directly."),
             dict(card=("Ask a fluent viewer", "Names and jargon are hard to translate: get a check"),
                  say="YouTube warns that names, idioms, and jargon are hard to translate. So I ask a fluent viewer from the community to listen to the Spanish dub before I publish it."),
         ]),
    dict(kind="cards", num="05", title="Thumbnail and title",
         beats=[
             dict(tts="Column five, thumbnail and title. This is the promise I make before anyone clicks. A I helps me design it faster. It shouldn't help me break that promise.",
                  say="Column five, thumbnail and title. This is the promise I make before anyone clicks. AI helps me design it faster. It shouldn't help me break that promise."),
             dict(card=("Canva thumbnail tools", "Background Remover and Magic Edit, by plan"),
                  say="I build thumbnails in Canva. Depending on your plan, Background Remover cuts me out of a photo, and Magic Edit changes parts of an image. The herbs stay real."),
             dict(card=("Studio A/B test", "Test up to three titles or thumbnails on desktop"),
                  say="Then YouTube Studio's A B test. On desktop, with advanced features on, I test up to three thumbnails or titles. Watch time picks the winner, not just clicks."),
             dict(card=("The honesty question", "Ask: does this thumbnail promise more than I deliver?"),
                  say="Then I show an assistant my thumbnail and the video summary and ask: does this promise anything the video doesn't deliver? If yes, I change the thumbnail."),
         ]),
    dict(kind="cards", num="06", title="Upload: the checkboxes",
         beats=[
             dict(say="Column six, upload day. This is where the boring boxes live, and they matter. Get them wrong and you risk your viewers' trust, or worse."),
             dict(card=("Disclose AI use", "Studio asks about realistic AI-made or altered content"),
                  tts="In Studio, there's an A I use question. YouTube requires you to disclose realistic content that's A I generated or altered. A I help with scripts, titles, thumbnails, or captions doesn't.",
                  say="In Studio, there's an AI use question. YouTube requires you to disclose realistic content that's AI generated or altered. AI help with scripts, titles, thumbnails, or captions doesn't."),
             dict(card=("Paid promotion", "Tick the box, then check the law where you live"),
                  say="A seed company sponsored this video. YouTube has a paid promotion checkbox, and says creators must follow the law. Rules vary, so I ask a qualified adviser."),
             dict(card=("Description and chapters", "Upload the transcript and ask for a first draft"),
                  tts="Then I upload the timestamped transcript to Chat G P T and ask: draft a short description and chapter titles with timestamps. I check each timestamp against the video myself.",
                  say="Then I upload the timestamped transcript to ChatGPT and ask: draft a short description and chapter titles with timestamps. I check each timestamp against the video myself."),
             dict(tip="YouTube may add an AI label itself. Be first to say it honestly.",
                  tts="YouTube may also add an A I label itself, for example when its systems detect altered content. I'd rather be the one who says it first, clearly and honestly.",
                  say="YouTube may also add an AI label itself, for example when its systems detect altered content. I'd rather be the one who says it first, clearly and honestly."),
         ]),
    dict(kind="cards", num="07", title="The week after",
         beats=[
             dict(say="Column seven, the week after. The video is live, but the sticky note isn't done. Now I learn from it, reuse it, and catch up on admin."),
             dict(card=("Ask Studio on analytics", "Ask plain questions about your numbers"),
                  say="I ask Ask Studio: where did viewers drop off, and how does this compare with my last herb video? Answers can vary, so I check the graph."),
             dict(card=("OpusClip", "Cuts a long video into Shorts you can edit"),
                  tts="Opus Clip cuts a long video into short clips for Shorts and Reels, with captions. You can edit every clip. Its virality score is the vendor's own guess.",
                  say="OpusClip cuts a long video into short clips for Shorts and Reels, with captions. You can edit every clip. Its virality score is the vendor's own guess."),
             dict(card=("The admin desk", "Draft sponsor emails and plan your calendar"),
                  say="Then admin. I ask an assistant to draft a polite reply to a brand and plan next month's uploads. Contracts and tax go to a qualified adviser, never a chatbot."),
         ]),
    dict(kind="cards", num="★", title="Three rules",
         beats=[
             dict(tts="Three rules for every creator who uses A I, whatever your niche and whatever tools you pick. They protect your channel and the people who watch it.",
                  say="Three rules for every creator who uses AI, whatever your niche and whatever tools you pick. They protect your channel and the people who watch it."),
             dict(card=("1   Say what's real", "Disclose AI where the platform requires it"),
                  tts="Rule one: say what's real. Disclose realistic A I content and paid promotions where the platform requires it. If unsure, ask the platform and an adviser.",
                  say="Rule one: say what's real. Disclose realistic AI content and paid promotions where the platform requires it. If unsure, ask the platform and an adviser."),
             dict(card=("2   Only use what's yours", "Music, footage and faces need rights or permission"),
                  say="Rule two: only use what's yours, or what you have permission for. Other people's music, footage, and faces need rights. A credit line, or a clever prompt, doesn't count."),
             dict(card=("3   Keep it all real", "Your face, your voice, no fake reviews or views"),
                  tts="Rule three: keep it real. No fake reviews or testimonials, and no bought views, which break YouTube's rules. If you're over eighteen, likeness detection can help find A I fakes of your face.",
                  say="Rule three: keep it real. No fake reviews or testimonials, and no bought views, which break YouTube's rules. If you're over eighteen, likeness detection can help find AI fakes of your face."),
         ]),
    dict(kind="title", title="Move one sticky note", year="",
         sub="Pick one column of your board and try AI on it this week.",
         beats=[
             dict(say="You don't need all of this at once. Pick one column, maybe captions or your script, try it on your next video, and keep what sounds like you."),
             dict(tts="This channel is A I for Every Job. Every episode takes one profession and shows what A I can really do for it. Subscribe, and tell us in the comments which job we should cover next.",
                  say="This channel is AI for Every Job. Every episode takes one profession and shows what AI can really do for it. Subscribe, and tell us in the comments which job we should cover next."),
         ]),
]
