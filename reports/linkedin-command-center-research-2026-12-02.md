# LinkedIn post research: "one command center, not one more assistant"

Prepared 2026-12-02 for Ilan Manassen. Draft planned for Thu 03.12. Read-only research: nothing posted, messaged or written to any board.

## TL;DR

- Post it **in English** on Thursday. Keep the Hebrew version for its own post about two weeks later, as a clean test on your own account.
- The draft's skeleton is already right: a specific incident, a specific number (45) and one punchline ("Better prompts didn't fix it. One memory did."). The fixes are small. Cut the abstract tagline, say you're not an engineer, name the tool you live in, add one image, and end with a question people can answer with a number.
- Posts that sound most like your draft's *architecture* (shared memory, one context file, a log of rules written after mistakes) scored lowest in the sample. Posts that tell a story about *what the assistant does for one person* scored highest. Lead with the 3 November story, not the system.

## Method

- 30 Google SERP queries (Bright Data `marko_serp_json`), 18 English and 12 Hebrew. 6 returned empty. Google returned its `goto` redirect links, and I resolved them to 125 unique LinkedIn post URLs.
- 65 on-theme posts were scraped with the LinkedIn posts dataset, and 64 returned text. **61 posts dated 2026** were analysed (3 late-2025 posts and 1 empty record were excluded).
- Engagement = likes + 2 × comments. Eng/1K = engagement per 1,000 author followers. LinkedIn does not expose impressions, so reach itself is not measured.
- HE/EN: discovery runs over 18 Israeli profiles (Jun–Dec 2026). 5 failed (dead page or bad input). Reposts were filtered out so that only each author's own posts count.

## 1. The posts (61, sorted by engagement)

| # | Author (LinkedIn id) | Date | Lang | Likes | Comments | Eng | Followers | Eng/1K | Words | List | Media | Hook (first ~70 chars) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | [charlie-hills](https://www.linkedin.com/posts/charlie-hills_i-built-an-ai-2nd-brain-with-obsidian-and-activity-7451932687239602177-NMTf) | 2026-04-20 | EN | 1007 | 425 | 1857 | 266,279 | 7.0 | 121 | Y | image | I built an AI 2nd brain with Obsidian and Claude Code. Here's how to b |
| 2 | [tomazaria](https://www.linkedin.com/posts/tomazaria_%D7%90%D7%A0%D7%99-%D7%91%D7%95%D7%A0%D7%94-%D7%A1%D7%95%D7%9B%D7%9F-ai-%D7%A9%D7%9E%D7%A0%D7%94%D7%9C-%D7%9C%D7%99-%D7%90%D7%AA-%D7%94%D7%A2%D7%A1%D7%A7-%D7%94%D7%95%D7%90-%D7%A2%D7%95%D7%96%D7%A8-activity-7416898080609927168-Uq6z) | 2026-01-13 | HE | 304 | 256 | 816 | 2,030 | 402.0 | 424 | Y | image | אני בונה סוכן AI שמנהל לי את העסק - הוא עוזר אישי, אבל גם הבוס, מנהל פ |
| 3 | [mikemurchison](https://www.linkedin.com/posts/mikemurchison_my-relationship-with-my-computer-has-changed-activity-7428180049792512000-e-na) | 2026-02-13 | EN | 448 | 47 | 542 | 19,382 | 28.0 | 174 | Y | video | My relationship with my computer has changed more in the last month th |
| 4 | [jaindl](https://www.linkedin.com/posts/jaindl_4-files-save-me-2-hours-a-day-20-minutes-activity-7493659408900575232-YS7H) | 2026-08-13 | EN | 130 | 88 | 306 | 77,868 | 3.9 | 288 | Y | image | 4 files save me 2 hours a day. (20 minutes to set up) Every morning us |
| 5 | [jaindl](https://www.linkedin.com/posts/jaindl_i-built-an-ai-chief-of-staff-in-20-minutes-activity-7524454297263132673--zGc) | 2026-11-06 | EN | 160 | 72 | 304 | 77,868 | 3.9 | 223 | Y | image | I built an AI Chief-of-Staff in 20 minutes. Now I barely login to Clau |
| 6 | [bar-shealtiel-ai](https://www.linkedin.com/posts/bar-shealtiel-ai_%D7%90%D7%AA%D7%9D-%D7%9C%D7%90-%D7%A6%D7%A8%D7%99%D7%9B%D7%99%D7%9D-%D7%9C%D7%93%D7%A2%D7%AA-%D7%9C%D7%AA%D7%9B%D7%A0%D7%AA-%D7%9B%D7%93%D7%99-%D7%9C%D7%91%D7%A0%D7%95%D7%AA-%D7%9C%D7%A2%D7%A6%D7%9E%D7%9B%D7%9D-activity-7490637717278679040-4MgO) | 2026-08-05 | HE | 159 | 43 | 245 | 29,528 | 8.3 | 544 | Y | image | אתם לא צריכים לדעת לתכנת כדי לבנות לעצמכם עובד AI בתוך Microsoft 365.  |
| 7 | [frankrgillen](https://www.linkedin.com/posts/frankrgillen_ai-claudecode-obsidian-activity-7463206036708077568-4oHI) | 2026-05-21 | EN | 177 | 22 | 221 | 14,804 | 14.9 | 180 | Y | image | 🧠 Just configured my Salesforce Second Brain 🧠 I built an AI-powered s |
| 8 | [lara-smithva](https://www.linkedin.com/posts/lara-smithva_ive-tried-almost-every-project-management-activity-7419038336704634880-z9BE) | 2026-01-19 | EN | 45 | 85 | 215 | 6,261 | 34.3 | 318 |  | none | I’ve tried almost every project management tool out there. And I kept  |
| 9 | [aiconsulting](https://www.linkedin.com/posts/aiconsulting_%D7%A2%D7%95%D7%93-%D7%93%D7%95%D7%92%D7%9E%D7%94-%D7%9C%D7%A9%D7%99%D7%9E%D7%95%D7%A9-%D7%94%D7%90%D7%99%D7%A9%D7%99-%D7%A9%D7%9C%D7%99-%D7%91-claude-code-activity-7446451649398628353-JfjK) | 2026-04-05 | HE | 103 | 52 | 207 | 4,350 | 47.6 | 331 |  | image | עוד דוגמה לשימוש האישי שלי ב- Claude Code. איך אתם עוקבים ומנהלים את ה |
| 10 | [dana-israeli-bb522b1a1](https://www.linkedin.com/posts/dana-israeli-bb522b1a1_%D7%A0%D7%99%D7%94%D7%95%D7%9C-%D7%96%D7%99%D7%9B%D7%A8%D7%95%D7%9F-%D7%95%D7%A7%D7%95%D7%A0%D7%98%D7%A7%D7%A1%D7%98-%D7%91-claude-code-activity-7475794954837979136-jI6L) | 2026-06-25 | HE | 153 | 15 | 183 | 4,890 | 37.4 | 102 |  | image | הטעות הראשונה שאנשים עושים עם Claude Code: הם מתייחסים אליו כמו לעוד צ |
| 11 | [doncrowley](https://www.linkedin.com/posts/doncrowley_i-stopped-using-the-claude-app-this-week-activity-7443263122662117377-FVte) | 2026-03-27 | EN | 103 | 30 | 163 | 3,420 | 47.7 | 196 | Y | image | I stopped using the Claude app this week. Entirely. Instead, I built w |
| 12 | [alono88](https://www.linkedin.com/posts/alono88_%D7%9E%D7%AA%D7%97%D7%99%D7%9C%D7%99%D7%9D-%D7%9C%D7%A2%D7%91%D7%95%D7%93-%D7%A2%D7%9D-%D7%A7%D7%9C%D7%95%D7%93%D7%A7%D7%95%D7%93-%D7%A9%D7%9E%D7%97%D7%99%D7%9D-%D7%9E%D7%94%D7%91%D7%99%D7%A6%D7%95%D7%A2%D7%99%D7%9D-activity-7447197079837536258-5lli) | 2026-04-07 | HE | 128 | 10 | 148 | 3,760 | 39.4 | 47 | Y | none | - מתחילים לעבוד עם קלודקוד - שמחים מהביצועים הנהדרים - מוסיפים סקילז ו |
| 13 | [aiforexecutives-chiefaileader](https://www.linkedin.com/posts/aiforexecutives-chiefaileader_how-i-built-an-ai-chief-of-staff-that-remembers-activity-7520227691296522241-nWXL) | 2026-10-25 | EN | 95 | 14 | 123 | 610,217 | 0.2 | 430 | Y | image | How I Built an AI Chief of Staff That Remembers Everything (So I Don't |
| 14 | [chonchua](https://www.linkedin.com/posts/chonchua_aiworkflow-claudecode-vibecoding-activity-7441536684695130112-E0h8) | 2026-03-22 | EN | 106 | 7 | 120 | 5,967 | 20.1 | 337 | Y | image | ⚡ 𝐈 𝐛𝐮𝐢𝐥𝐭 𝐚 𝐩𝐞𝐫𝐬𝐨𝐧𝐚𝐥 𝐀𝐈 𝐨𝐩𝐞𝐫𝐚𝐭𝐢𝐧𝐠 𝐬𝐲𝐬𝐭𝐞𝐦 𝐢𝐧 𝐮𝐧𝐝𝐞𝐫 2 𝐡𝐨𝐮𝐫𝐬. ⚡ Not a pro |
| 15 | [amit-arora-539120a](https://www.linkedin.com/posts/amit-arora-539120a_i-built-%F0%9D%97%A0%F0%9D%97%B2%F0%9D%97%BF%F0%9D%98%82-a-personal-ai-assistant-activity-7524115729894277121-CjaL) | 2026-11-05 | EN | 97 | 7 | 111 | 3,772 | 29.4 | 483 | Y | image | I built 𝗠𝗲𝗿𝘂, a personal AI assistant that runs on your computer. No t |
| 16 | [amitshafnir](https://www.linkedin.com/posts/amitshafnir_%D7%94%D7%91%D7%A2%D7%99%D7%94-%D7%A2%D7%9D-%D7%94%D7%96%D7%99%D7%9B%D7%A8%D7%95%D7%9F-%D7%A9%D7%9C-%D7%A1%D7%95%D7%9B%D7%A0%D7%99-ai-%D7%94%D7%99%D7%90-%D7%9C%D7%90-%D7%A9%D7%94%D7%9D-%D7%A9%D7%95%D7%9B%D7%97%D7%99%D7%9D-activity-7481601764639641600-g1oZ) | 2026-07-11 | HE | 45 | 24 | 93 | 13,219 | 7.0 | 189 |  | image | הבעיה עם הזיכרון של סוכני AI היא לא שהם שוכחים. היא שאתם צריכים להגיד  |
| 17 | [ai-every-time](https://www.linkedin.com/posts/ai-every-time_ai-future-innovation-activity-7507447286088740864-zU7j) | 2026-09-20 | EN | 87 | 3 | 93 | 42,232 | 2.2 | 494 | Y | image | How To Build A Chief-Of-Staff Agent In Claude Code. 𝗕𝗲𝗰𝗼𝗺𝗲 𝗯𝗲𝘁𝘁𝗲𝗿 𝗮𝘁 𝗔 |
| 18 | [danielboaronux](https://www.linkedin.com/posts/danielboaronux_%D7%97%D7%99%D7%91%D7%A8%D7%AA%D7%99-%D7%90%D7%AA-claude-code-%D7%9Cgrok-bot-%D7%90%D7%A0%D7%99-%D7%A8%D7%A7-%D7%9B%D7%AA%D7%91%D7%AA%D7%99-activity-7523996217547255808-9Ft3) | 2026-11-05 | HE | 51 | 19 | 89 | 8,166 | 10.9 | 235 | Y | video | חיברתי את Claude Code לGrok Bot. אני רק כתבתי לו בצ'אט. כל השאר קרה על |
| 19 | [mkashef](https://www.linkedin.com/posts/mkashef_openclaw-and-hermes-promised-the-ai-command-activity-7450182540876853248-b58R) | 2026-04-15 | EN | 56 | 15 | 86 | 5,008 | 17.2 | 448 | Y | image | OpenClaw and Hermes promised the AI command center. I built one inside |
| 20 | [zvi-fried](https://www.linkedin.com/posts/zvi-fried_%D7%9C%D7%90-%D7%94%D7%91%D7%A0%D7%AA%D7%99-%D7%90%D7%99%D7%9A-ai-agents-%D7%A2%D7%95%D7%91%D7%93%D7%99%D7%9D-%D7%91%D7%90%D7%9E%D7%AA-%D7%A2%D7%93-%D7%A9%D7%A7%D7%A8%D7%90%D7%AA%D7%99-activity-7423646435276914688-zqkA) | 2026-02-01 | HE | 66 | 9 | 84 | 5,933 | 14.2 | 324 | Y | image | לא הבנתי איך AI Agents עובדים באמת עד שקראתי את זה המאמר "Cognitive Ar |
| 21 | [kpearson](https://www.linkedin.com/posts/kpearson_chief-of-staff-playbook-activity-7430783925658013697-_oxJ) | 2026-02-21 | EN | 59 | 4 | 67 | 7,452 | 9.0 | 228 |  | image | Hot take: the fastest way to “learn AI” is just to build something. I  |
| 22 | [ryandebenham](https://www.linkedin.com/posts/ryandebenham_chatgpt-wasnt-cutting-it-as-my-personal-activity-7416501762477588480-t_8w) | 2026-01-12 | EN | 38 | 14 | 66 | 6,776 | 9.7 | 243 | Y | image | ChatGPT wasn’t cutting it as my personal assistant or coach. So I buil |
| 23 | [dvir-arad-595bb86b](https://www.linkedin.com/posts/dvir-arad-595bb86b_%D7%91%D7%9B%D7%9C-%D7%A4%D7%A2%D7%9D-%D7%A9%D7%90%D7%A0%D7%99-%D7%9E%D7%A8%D7%90%D7%94-%D7%9C%D7%9E%D7%99%D7%A9%D7%94%D7%95-%D7%90%D7%AA-%D7%90%D7%A0%D7%93%D7%99-%D7%94%D7%A2%D7%95%D7%96%D7%A8-%D7%A9%D7%91%D7%A0%D7%99%D7%AA%D7%99-activity-7506287127081648128-6sle) | 2026-09-17 | HE | 29 | 13 | 55 | 2,499 | 22.0 | 318 |  | image | בכל פעם שאני מראה למישהו את אנדי, העוזר שבניתי לעצמי, עולה אותה שאלה:  |
| 24 | [aghaffar](https://www.linkedin.com/posts/aghaffar_saw-this-on-threads-today-claude-is-activity-7415608905944227840-pjDJ) | 2026-01-10 | EN | 31 | 10 | 51 | 14,707 | 3.5 | 305 | Y | image | Saw this on Threads today 👇 “Claude is the closest thing to a personal |
| 25 | [richardajmann](https://www.linkedin.com/posts/richardajmann_lovevibecoding-ai-nocode-activity-7445506061303922689-uxSQ) | 2026-04-02 | EN | 44 | 3 | 50 | 2,976 | 16.8 | 197 |  | image | Yesterday I posted about our new "AI mind-powered" nerdle game. A lot  |
| 26 | [alipilehvar](https://www.linkedin.com/posts/alipilehvar_how-i-built-an-ai-second-brain-using-claude-activity-7456697603162906624-sOGk) | 2026-05-03 | EN | 48 | 0 | 48 | 3,177 | 15.1 | 74 |  | image | Just published my latest piece on building an AI Second Brain using Cl |
| 27 | [mjoaoferreira2](https://www.linkedin.com/posts/mjoaoferreira2_i-built-my-own-chief-of-staff-using-claude-activity-7418948083599851522-5a-L) | 2026-01-19 | EN | 39 | 4 | 47 | 1,433 | 32.8 | 156 | Y | image | I built my own Chief of Staff using claude code! As someone juggling m |
| 28 | [akshat-kharbanda](https://www.linkedin.com/posts/akshat-kharbanda_as-per-my-last-email-is-corporate-for-activity-7452575591167471616-PChq) | 2026-04-22 | EN | 22 | 8 | 38 | 50,118 | 0.8 | 182 | Y | none | "As per my last email" is corporate for "can you read." I decided my A |
| 29 | [benvjones](https://www.linkedin.com/posts/benvjones_building-the-context-layer-activity-7470328112665235456-MBOv) | 2026-06-10 | EN | 30 | 2 | 34 | 1,804 | 18.8 | 416 | Y | image | I've been using Claude Code as a PM since February. Developing one hab |
| 30 | [anna-melnova](https://www.linkedin.com/posts/anna-melnova_over-the-past-year-ai-has-gone-from-a-chatbot-activity-7479833421075173377-pSno) | 2026-07-06 | EN | 18 | 8 | 34 | 4,164 | 8.2 | 336 | Y | image | Over the past year, AI has gone from a chatbot to the operating system |
| 31 | [hod-y](https://www.linkedin.com/posts/hod-y_%D7%91%D7%A0%D7%99%D7%AA%D7%99-50-%D7%A1%D7%95%D7%9B%D7%A0%D7%99-ai-%D7%91%D7%A0%D7%95%D7%A9%D7%90%D7%99%D7%9D-%D7%A9%D7%95%D7%A0%D7%99%D7%9D-%D7%91%D7%97%D7%A6%D7%99-%D7%A9%D7%A0%D7%94-activity-7505849243698503680-YY8q) | 2026-09-16 | HE | 11 | 11 | 33 | 7,841 | 4.2 | 176 |  | none | בניתי 50 סוכני AI בנושאים שונים בחצי שנה האחרונה. חלקם לעבודה, חלקם לד |
| 32 | [johnpaulnarowski](https://www.linkedin.com/posts/johnpaulnarowski_obsidian-as-an-ai-powered-second-brain-with-activity-7450676501773045760-NHI9) | 2026-04-16 | EN | 24 | 2 | 28 | 3,328 | 8.4 | 147 |  | image | I've been using Obsidian + Claude Code as my "second brain" for a few  |
| 33 | [nikhil-achale-b398aa195](https://www.linkedin.com/posts/nikhil-achale-b398aa195_ai-buildinpublic-claudecode-activity-7485316678679994368-pN-o) | 2026-07-21 | EN | 22 | 2 | 26 | 587 | 44.3 | 221 |  | video | I built my own JARVIS. Meet GWEN — a voice-first, always-on AI assista |
| 34 | [sawyer-middeleer](https://www.linkedin.com/posts/sawyer-middeleer_someone-asked-me-how-my-personal-ai-operating-activity-7501363091918512128-TqyD) | 2026-09-03 | EN | 12 | 7 | 26 | 5,920 | 4.4 | 259 |  | image | Someone asked me how my personal AI operating system works. Well, here |
| 35 | [yuval-avidani-87081474](https://www.linkedin.com/posts/yuval-avidani-87081474_%D7%94%D7%93%D7%91%D7%A8-%D7%A9%D7%94%D7%9B%D7%99-%D7%97%D7%A1%D7%A8-%D7%9C%D7%99-%D7%91%D7%A2%D7%91%D7%95%D7%93%D7%94-%D7%A2%D7%9D-ai-%D7%96%D7%94-%D7%96%D7%99%D7%9B%D7%A8%D7%95%D7%9F-%D7%95%D7%94%D7%91%D7%A0%D7%94-activity-7495851738365706240-zdXA) | 2026-08-19 | HE | 18 | 4 | 26 | 30,939 | 0.8 | 360 | Y | image | הדבר שהכי חסר לי בעבודה עם AI זה זיכרון והבנה אמיתית של כלי ה-AI. הנה  |
| 36 | [renata-thealignmentlabai](https://www.linkedin.com/posts/renata-thealignmentlabai_i-built-my-own-crm-with-ai-in-about-30-minutes-activity-7514003029256302592--csr) | 2026-10-08 | EN | 19 | 2 | 23 | 5,985 | 3.8 | 147 |  | none | I built my own CRM with AI in about 30 minutes. It reads my sent email |
| 37 | [viksohoni](https://www.linkedin.com/posts/viksohoni_the-ai-operating-system-a-new-way-for-ceos-activity-7517427616392589312-Udaf) | 2026-10-18 | EN | 20 | 1 | 22 | 2,054 | 10.7 | 161 |  | image | The closed-loop of "data-insight-decision-action-learning" enabled by  |
| 38 | [parikshitpruthi](https://www.linkedin.com/posts/parikshitpruthi_i-accidentally-built-a-second-brain-with-activity-7472517068794540032-GCTv) | 2026-06-16 | EN | 12 | 5 | 22 | 12,134 | 1.8 | 378 | Y | image | I accidentally built a second brain with Claude Code Here's the exact  |
| 39 | [andrewdun](https://www.linkedin.com/posts/andrewdun_as-ai-agents-move-from-answering-questions-activity-7524427405315440640-m486) | 2026-11-06 | EN | 21 | 0 | 21 | 4,768 | 4.4 | 88 |  | image | As AI agents move from answering questions to taking action, the level |
| 40 | [nathan-c-holland](https://www.linkedin.com/posts/nathan-c-holland_ai-agents-exposed-our-product-management-activity-7497884216383303680-DG9p) | 2026-08-25 | EN | 16 | 2 | 20 | 2,288 | 8.7 | 189 |  | image | Multiple AI agents were writing code for us around the clock. Our prod |
| 41 | [joeyjflores](https://www.linkedin.com/posts/joeyjflores_ai-claude-chiefofstaff-activity-7511066935216758784-9ryu) | 2026-09-30 | EN | 16 | 2 | 20 | 7,128 | 2.8 | 526 |  | none | I've felt the need to get more organized lately, so two days ago I sta |
| 42 | [boonkgim](https://www.linkedin.com/posts/boonkgim_ai-claudecode-aiagents-activity-7513745825445867520-6jLQ) | 2026-10-07 | EN | 14 | 2 | 18 | 4,184 | 4.3 | 475 | Y | image | "How do I setup Claude Code or Codex as my personal assistant?" This i |
| 43 | [giladlivnat](https://www.linkedin.com/posts/giladlivnat_dreaming-ai-aiagent-activity-7515637575131480065-c2iW) | 2026-10-13 | HE | 12 | 3 | 18 | 6,487 | 2.8 | 436 | Y | image | סוכני AI התחילו לזכור, וזה פתח דלת לסוג חדש של מתקפה שרוב הצוותים עוד  |
| 44 | [senkorasic](https://www.linkedin.com/posts/senkorasic_boris-cherny-the-person-who-built-claude-activity-7515477233231306752-2pxP) | 2026-10-12 | EN | 15 | 1 | 17 | 2,565 | 6.6 | 52 |  | video | Boris Cherny — the person who built Claude Code — stopped prompting hi |
| 45 | [justin-p-barnett](https://www.linkedin.com/posts/justin-p-barnett_i-built-a-personal-ai-assistant-for-myself-activity-7442212074396536833-uG3v) | 2026-03-24 | EN | 14 | 1 | 16 | 4,587 | 3.5 | 180 |  | image | I built a personal AI assistant for myself. A guide that knows my cale |
| 46 | [anand-kaliappan-ai-solutions-architect](https://www.linkedin.com/posts/anand-kaliappan-ai-solutions-architect_aiautomation-claudecode-businessautomation-activity-7458365786898972673-wZpg) | 2026-05-08 | EN | 10 | 1 | 12 | 3,934 | 3.1 | 149 |  | video | I gave Claude Code access to my entire operating system. In 48 hours,  |
| 47 | [jennyrichards](https://www.linkedin.com/posts/jennyrichards_claude-is-the-best-chief-of-staff-ive-ever-activity-7503180522202894336-KuYp) | 2026-09-08 | EN | 11 | 0 | 11 | 1,903 | 5.8 | 250 |  | none | Claude is the best chief of staff I've ever had. Debate me. It holds e |
| 48 | [stevenc81](https://www.linkedin.com/posts/stevenc81_running-many-claude-code-sessions-feels-like-activity-7527402064898064384-7SbD) | 2026-11-14 | EN | 5 | 3 | 11 | 4,958 | 2.2 | 75 |  | video | Running many Claude Code sessions feels like I am managing many teams  |
| 49 | [drewdil](https://www.linkedin.com/posts/drewdil_joining-a-product-team-means-waiting-months-activity-7508216187890143233-9xMf) | 2026-09-22 | EN | 9 | 1 | 11 | 9,096 | 1.2 | 69 |  | none | Joining a product team means waiting months for external system access |
| 50 | [varun-pratap-bhardwaj-7ab63742](https://www.linkedin.com/posts/varun-pratap-bhardwaj-7ab63742_stop-prompting-your-ai-agents-build-loops-activity-7476872337452097536-LWZk) | 2026-06-28 | EN | 8 | 1 | 10 | 1,567 | 6.4 | 248 |  | video | 8 seconds. That's how long it took an AI agent to read a malicious not |
| 51 | [sheng-yi](https://www.linkedin.com/posts/sheng-yi_shared-memory-made-our-agents-smarter-it-activity-7490963621162876928-7STA) | 2026-08-06 | EN | 6 | 2 | 10 | 4,414 | 2.3 | 149 |  | none | Shared memory made our agents smarter. It didn't make them organized.  |
| 52 | [yehuda-stone-all-about-data](https://www.linkedin.com/posts/yehuda-stone-all-about-data_agenticai-contextengineering-aiagents-activity-7517662566232547328-1QZ0) | 2026-10-18 | EN | 8 | 0 | 8 | 1,641 | 4.9 | 381 | Y | image | WEEK 1 / Lessons from Building Worldforge: Designing a Context Layer f |
| 53 | [adkomyagin](https://www.linkedin.com/posts/adkomyagin_anyone-else-getting-cognitive-overload-from-activity-7515804979081777152-h7jP) | 2026-10-13 | EN | 5 | 1 | 7 | 2,391 | 2.9 | 378 | Y | image | Anyone else getting cognitive overload from dozens of AI agents and ta |
| 54 | [ohad-zadok](https://www.linkedin.com/posts/ohad-zadok_%D7%9C%D7%A4%D7%A0%D7%99-%D7%9B%D7%9E%D7%94-%D7%A9%D7%91%D7%95%D7%A2%D7%95%D7%AA-%D7%94%D7%91%D7%A0%D7%AA%D7%99-%D7%A9%D7%90%D7%A0%D7%99-%D7%97%D7%95%D7%A9%D7%91-%D7%A2%D7%9C-%D7%96%D7%99%D7%9B%D7%A8%D7%95%D7%9F-activity-7466024786171703298-sIIK) | 2026-05-29 | HE | 7 | 0 | 7 | 3,414 | 2.1 | 339 | Y | image | לפני כמה שבועות הבנתי שאני חושב על זיכרון של AI Agents לא נכון. ניסיתי |
| 55 | [tony-bacellar-670a6a](https://www.linkedin.com/posts/tony-bacellar-670a6a_how-i-turned-claude-code-into-my-personal-activity-7479556137852243968--t2J) | 2026-07-05 | EN | 6 | 0 | 6 | 2,592 | 2.3 | 145 |  | image | Just read a great tutorial from Matt Paige on turning Claude Code into |
| 56 | [terezrijkenberg](https://www.linkedin.com/posts/terezrijkenberg_how-to-build-your-own-ai-chief-of-staff-in-activity-7524380267738832896-dZQx) | 2026-11-06 | EN | 4 | 1 | 6 | 17,152 | 0.3 | 143 |  | image | On a AI Amplified 30-day Challenge call, a business owner asked me a s |
| 57 | [laurencevenskus](https://www.linkedin.com/posts/laurencevenskus_claudecode-aioperations-smallbusiness-activity-7458114177862275073-ZXaj) | 2026-05-07 | EN | 3 | 0 | 3 | 495 | 6.1 | 230 |  | image | Every AI agent/system in our business starts with one file. CLAUDE.md  |
| 58 | [tinotriste](https://www.linkedin.com/posts/tinotriste_are-you-still-prompting-ai-like-its-2024-activity-7513134723343290369-3GKO) | 2026-10-06 | EN | 1 | 0 | 1 | 9,407 | 0.1 | 224 | Y | image | Are you still prompting AI like it's 2024? We paste longer prompts. We |
| 59 | [shane-sylvester-a350b52a2](https://www.linkedin.com/posts/shane-sylvester-a350b52a2_my-agent-keeps-a-file-called-instincts-nine-activity-7498294667638116352-U7RI) | 2026-08-26 | EN | 0 | 0 | 0 | 153 | 0.0 | 223 |  | image | My agent keeps a file called instincts. Nine entries. Every one of the |
| 60 | [aigrev](https://www.linkedin.com/posts/aigrev_create-a-custom-gpt-or-claude-project-in-activity-7512013081569509376-vItm) | 2026-10-03 | EN | 0 | 0 | 0 | 92 | 0.0 | 110 |  | video | https://lnkd.in/g_VKPjrb Stop explaining your work to AI in every new  |
| 61 | [nhial](https://www.linkedin.com/posts/nhial_work-os-the-operating-system-for-your-career-activity-7479308064546807808-LwcW) | 2026-07-04 | EN | 0 | 0 | 0 | 1,105 | 0.0 | 353 | Y | none | Work OS: the operating system for your career. Run your work with AI,  |

## 2. Patterns: top 15 vs bottom 15 (ranked by Eng/1K)

| Feature | Top 15 | Bottom 15 |
|---|---|---|
| Median engagement | 120 | 10 |
| Median Eng/1K | 32.8 | 0.8 |
| Median author followers | 3,760 | 9,096 |
| Median length (words) | 318 | 223 |
| First-person opening ("I…", "אני…", "בניתי…") | 53% | 20% |
| Ends with a question | 47% | 27% |
| Names a tool (Claude, ChatGPT, Obsidian, monday, Slack…) | 80% | 67% |
| Image / video / text only | 11 / 2 / 2 | 9 / 2 / 4 |
| Hebrew | 5 of 15 | 2 of 15 |
| Uses lists/arrows | 9 | 8 (no difference) |

Across all 61 posts:
- **Media.** Image posts had a median Eng/1K of 7.0 (n=43), video 6.5 (n=8) and text-only 3.3 (n=10). Text-only posts got about half.
- **Length.** 150–250 words had the highest median Eng/1K (8.85, n=20), followed by 250–350 (8.2). Under 150 words scored 3.8 and over 350 words 2.9. Your 120–180 target is at the low edge of the best band.
- **Ending with a question.** Median Eng/1K was 7.4 with a question vs 5.8 without (n=20 vs 41).
- **"Mistake/I realised" framing on its own** did *not* help (3.5 vs 6.5). What matters is a mistake told as a concrete scene. An abstract lesson does not work.
- **Lists vs prose.** Lists raised absolute engagement (median 84 vs 20.5), driven by big how-to accounts. Per follower, the difference is negligible (7.0 vs 5.9). For a 1.8K account, prose story is fine.

**Hook types that won**
1. *"I built my own X" with a named assistant and a life outcome.* Examples: [tomazaria](https://www.linkedin.com/posts/tomazaria_%D7%90%D7%A0%D7%99-%D7%91%D7%95%D7%A0%D7%94-%D7%A1%D7%95%D7%9B%D7%9F-ai-%D7%A9%D7%9E%D7%A0%D7%94%D7%9C-%D7%9C%D7%99-%D7%90%D7%AA-%D7%94%D7%A2%D7%A1%D7%A7-%D7%94%D7%95%D7%90-%D7%A2%D7%95%D7%96%D7%A8-activity-7416898080609927168-Uq6z) (HE, ADHD story, 304 likes / 256 comments on 2,030 followers, Eng/1K 402), [Dvir Arad's "Andy"](https://www.linkedin.com/posts/dvir-arad-595bb86b_%D7%91%D7%9B%D7%9C-%D7%A4%D7%A2%D7%9D-%D7%A9%D7%90%D7%A0%D7%99-%D7%9E%D7%A8%D7%90%D7%94-%D7%9C%D7%9E%D7%99%D7%A9%D7%94%D7%95-%D7%90%D7%AA-%D7%90%D7%A0%D7%93%D7%99-%D7%94%D7%A2%D7%95%D7%96%D7%A8-%D7%A9%D7%91%D7%A0%D7%99%D7%AA%D7%99-activity-7506287127081648128-6sle) and GWEN. This matches your own "Her name is Pepper" (57/8).
2. *Behaviour change in one line.* "I stopped using the Claude app this week. Entirely." ([doncrowley](https://www.linkedin.com/posts/doncrowley_i-stopped-using-the-claude-app-this-week-activity-7443263122662117377-FVte), Eng/1K 47.7). "4 files save me 2 hours a day." (jaindl, 306 engagement).
3. *A non-developer's permission slip.* "Claude Code, not only for programmers" (amitayboneh, 251), "you don't need to code" (bar-shealtiel, 245), "As someone juggling…" (mjoaoferreira2, Eng/1K 32.8).
4. *A named mistake people recognise.* "The first mistake people make with Claude Code: treating it like another chat" (Dana Israeli, 183, Eng/1K 37.4).

**Hook types that lost.** These are the posts thematically closest to your draft:
- [Sheng Yi, "Shared memory made our agents smarter. It didn't make them organized."](https://www.linkedin.com/posts/sheng-yi_shared-memory-made-our-agents-smarter-it-activity-7490963621162876928-7STA): 10 engagement on 4,414 followers.
- [Laurence Venskus, "Every AI agent in our business starts with one file. CLAUDE.md"](https://www.linkedin.com/posts/laurencevenskus_claudecode-aioperations-smallbusiness-activity-7458114177862275073-ZXaj): 3 engagement.
- [Shane Sylvester, "My agent keeps a file called instincts. Nine entries. Every one of them is a scar."](https://www.linkedin.com/posts/shane-sylvester-a350b52a2_my-agent-keeps-a-file-called-instincts-nine-activity-7498294667638116352-U7RI): this is nearly your rules log, and it got 0 engagement (153 followers).
- adkomyagin's "cognitive overload from dozens of AI agents" (7) and stevenc81's "managing many Claude Code sessions" (11).

Read together: the *system* is not the story. In the losing posts the system is the protagonist. In the winners a person is, and something happened to them.

## 3. English or Hebrew?

**Your own data** (1,831 followers):

| Post | Lang | Likes / comments | Engagement | Eng/1K |
|---|---|---|---|---|
| Elevate NYC | EN | 72 / 20 | 112 | 61 |
| #EvolveTLV roundtable (23.06) | HE | 64 / 8 | 80 | 44 |
| "Her name is Pepper" | EN | 57 / 8 | 73 | 40 |
| Other 2026 EN posts | EN | 9–72 likes | — | — |

You have only one Hebrew post, and it was an event post (tagged people, local event). That cannot separate language from format.

**Bilingual Israeli creators** (own posts, Jun–Dec 2026):

| Creator | Followers | HE (n, median eng) | EN (n, median eng) | Read |
|---|---|---|---|---|
| Gilad Livnat (product/AI) | 6,487 | 6, 47.5 (mean 85) | 3, 21 (mean 93) | HE higher median, EN equal mean; best EN 177/33 vs best HE 155/51 |
| Dvir Arad (AI builder, "Andy") | 2,499 | 7, 58 | 1, 2 | EN post was a recommendation, not comparable |
| Zvi Fried | 5,933 | 6, 18.5 | 1, 8 | EN post a 9-word joke |

The other 11 Israeli AI-practitioner profiles I sampled (Dana Israeli, Amit Shafnir, Yuval Avidani, Alon O., Ohad Zadok, Hod Y., Tom Azaria, Amitay Boneh, Bar Shealtiel, Daniel Boaron, Yaniv Golan) posted **almost only in Hebrew** in this period. That is a signal in itself: the Israeli "I built my own AI assistant" conversation happens in Hebrew.

**Within the theme sample**, Hebrew posts (n=13) had a median engagement of 89 and a median Eng/1K of 10.9. English posts (n=48) had 24.5 and 4.65. Hebrew is about 2.3× per follower. This is biased upward, because Hebrew posts were found through Hebrew queries, where Google surfaces the popular ones.

**Public data.** No quantitative study of Hebrew vs English reach on LinkedIn turned up. What exists is qualitative: Israeli LinkedIn guides say Hebrew hashtags are barely searched (linkedin-master.co.il), one guide notes Hebrew is not among LinkedIn's official interface languages (unverified), and creators note that Hebrew reaches a local audience that would not engage in English. The query for Israel's LinkedIn member count returned nothing.

**Verdict: English for Thursday.**
1. *Audience you want for this post.* It is a story about how a monday.com comms manager runs AI. Colleagues abroad, international comms peers and journalists are the readers who matter for your role. Your Israeli followers read English, but the reverse is not true.
2. *Your own record.* Your two best English posts (112, 73) bracket your one Hebrew post (80). With n=1 there is no evidence that Hebrew beats English *for you*.
3. *Counter-evidence, stated plainly.* In this niche, Hebrew posts by Israeli practitioners earn about 2× more per follower, and the local scene is active in Hebrew. If the goal were maximum comments from your Israeli network, Hebrew would be the bet.
4. *How to settle it.* Publish the Hebrew version as its own post about two weeks later (same story, not a translation, not in the comments). Compare likes + 2×comments with Thursday's. That gives you a clean n=1 vs n=1 on the same story.

Do not put both languages in one post. It halves the readability for both audiences and LinkedIn shows only the first lines.

## 4. What I changed and why

1. **Kept the hook.** A dated, specific incident ("On 3 November… Neither knew the other had") is exactly what the winners do.
2. **Added "I work in communications, not engineering."** It is true, it is the non-developer permission slip that drove 3 of the top 15, and it tells readers why to listen to you specifically.
3. **Named the tool: "every monday.com board".** 80% of top posts name a tool, and you work there, so it is natural rather than promotional. *Optional:* drop it if you want to avoid any whiff of brand plug.
4. **Changed "agent" to "assistant"** throughout for one consistent noun. The draft switched between them.
5. **Kept "There are 45 now." and "Better prompts didn't fix it. One memory did."** These are the specific number and the punchline, your two strongest lines.
6. **Rewrote the abstract tagline.** "That's the shift from managing your AI to having AI that helps you manage yourself" became "I used to spend my time managing my AI. Now it helps me manage myself." It is the same idea, said in the first person and in the past/present contrast the winners use.
7. **Changed the closing question.** The original, "When did you realise…", assumes the reader already had the realisation. The new one, "How many AI assistants are you running right now, and do they know about each other?", can be answered with a number by anyone. Answerable questions get comments, and posts ending in a question scored 7.4 vs 5.8 Eng/1K.
8. **Length 160 words.** This is inside your 120–180 target and near the best-performing 150–250 band.
9. **Add one image.** Text-only posts got about half the engagement per follower of image posts. Suggestions: a redacted screenshot of the rules log showing a few dated lines, or a simple before/after sketch (many chats vs one hub). No emoji, no bullet lists.
10. **Optional, not in the text.** If you are comfortable, a one-line nod to Pepper ("the same assistant some of you met as Pepper") links to your second-best post. Named assistants (Andy, GWEN, Pepper) consistently outperform unnamed "agents". I left it out because it is not in the draft.

## 5. Revised post: English (160 words)

```
On 3 November, two of my AI assistants drafted a message to the same colleague, about the same thing. Neither knew the other had.

That's when I saw what I had actually built: a handful of smart assistants, each in its own chat, with no shared memory. I work in communications, not engineering.

So I moved everything to one place.

One file holds every monday.com board and channel ID. One file holds the context: people, projects, what's in flight. One log holds the rules, each written on the day something went wrong. There are 45 now.

The change that mattered most was the simplest. Before any assistant drafts or sends anything, it checks that shared log. After, it writes one line.

Better prompts didn't fix it. One memory did.

I used to spend my time managing my AI. Now it helps me manage myself.

How many AI assistants are you running right now, and do they know about each other?
```

## 6. Revised post: Hebrew

```
ב-3 בנובמבר, שני עוזרי AI שלי ניסחו הודעה לאותו קולגה, על אותו עניין. אף אחד מהם לא ידע שהשני כבר עשה את זה.

שם הבנתי מה בעצם בניתי: כמה עוזרים חכמים, כל אחד בצ'אט משלו, בלי שום זיכרון משותף. ואני איש תקשורת, לא מפתח.

אז העברתי הכול למקום אחד.

קובץ אחד מחזיק את כל המזהים של הבורדים במאנדיי ושל הערוצים. קובץ אחד מחזיק את הקונטקסט: אנשים, פרויקטים, מה פתוח כרגע. ולוג אחד מחזיק את החוקים, כל חוק נכתב ביום שמשהו השתבש. יש כבר 45.

השינוי הכי משמעותי היה גם הכי פשוט: לפני שעוזר מנסח או שולח משהו, הוא בודק בלוג המשותף. אחרי, הוא כותב בו שורה אחת.

פרומפטים טובים יותר לא פתרו את זה. זיכרון אחד כן.

פעם ביליתי את הזמן בלנהל את ה-AI שלי. היום הוא עוזר לי לנהל את עצמי.

כמה עוזרי AI אתם מריצים היום, והאם הם בכלל יודעים אחד על השני?
```

Notes on the Hebrew: it uses "קולגה", "קונטקסט", "בורדים", "לוג" and "פרומפטים" the way Israeli tech people say them, and "מאנדיי" in prose. "ואני איש תקשורת, לא מפתח" reads more naturally as an aside than a literal translation of "I work in communications". The question uses the plural "אתם", which is standard on Israeli LinkedIn.

## 7. Data gaps

- 61 posts analysed. 6 of 30 SERP queries returned nothing, and Google ranking favours already-popular posts, so the sample skews toward winners.
- Engagement is likes and comments only. Impressions and reach are not available from public scraping, and reposts were not counted.
- Bilingual comparison is thin: only 3 creators posted in both languages, with 1–3 English posts each. 5 profile lookups failed (Hillel Fuld, Eden Shochat, Gigi Levy-Weiss, Adi Soffer Teeni, and one Yaniv Golan post).
- Your own English baseline is a range (9–72 likes). With no median, "your typical English post" is not pinned down.
- No public, quantitative Hebrew-vs-English reach study was found, and Israel's LinkedIn member count was not retrieved.
- Language detection is by script ratio, and the list/mistake/question flags are regex-based. They are good for direction but not precise.

Raw data: `/tmp/claude-0/-home-user-BrieFing/8d4088dd-3440-58a6-9deb-216c67d51e84/scratchpad/li-research/` (posts.json, profposts*.json, rows2.json, table.md). The scratchpad is temporary.
