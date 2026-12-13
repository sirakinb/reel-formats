# News carousel (@pentridgemedia / @pentridge.media)

**Gift pack:** "Do your whole 2026 business review in one hour with these 7 prompts" (keyword PLAN):
![Gift pack carousel](../examples/news-carousel/gift-pack.jpg)

**News templates** (cover, quote, numbers, timeline, end card) on a launch with no people in it:
![News drop carousel](../examples/news-carousel/news-drop.jpg)

**What it is:** a daily 6–10 slide photo carousel at 1080x1350 for Pentridge's news account, modeled step by step on a large AI-news carousel account's system, in the Pentridge look. Slide 1 is a photo-title cover (real image in the top 840 px, a brand badge, the P-mark rule, a Bebas headline fitted to 2–4 lines). The body slides prove the story with real receipts: highlighted filing or page screenshots, verbatim quote cards, dated timelines, number rows, real replies. The last slide is the end card with the account line, "AI moves fast. We'll tell you what matters for your business.", and a purple "+ FOLLOW" pill. The reader is a smart friend who has used ChatGPT and nothing else; every post has to pass the send test (what would someone type when they forward it?).

**Use it when:** every day on Instagram @pentridgemedia and TikTok @pentridge.media, weekends included. Weekdays are news picked from that morning's scored shortlist. Weekends are evergreen gift packs (prompts, a guide) built and approved on Friday. At least 1 post in 3 should be a gift.

**Approved example:** running since 7 Dec 2026. News posts so far: the Senate hearing reacts (the account's first post), the Fortnite AI backlash, a governor's AI pause, Nvidia's late 10-Q and TIME's Person of the Year. Gift packs: the 2027 plan (PLAN, 12 Dec) and holiday customer replies (REPLY, 13 Dec). Everything is in `reels/aas-style/proto/out/<slug>/`, logged in `reels/aas-style/tracker.csv`.

**Template:** `reels/aas-style/proto/` (not bundled in this skill).
- `build.py`: HTML slides rendered to PNG and JPEG with headless Chrome, plus `contact.jpg`, a swipe-through `preview.mp4` and `caption.txt`. Every colour and size lives here; don't retype them.
- `carousels.json`: one entry per carousel. Slide types: `cover`, `shot` (screenshot with highlights), `quote`, `pq`, `timeline`, `tweets`, `doc` (prompt card), `gift`, `end`. `*word*` turns a phrase purple; `tease` sets the next-slide teaser.
- `assets/`: fonts, the Pentridge P mark and brand badges. `gifts/`: the gift text drafts.
- Spec and decisions: `reels/aas-style/SYSTEM.md`, `NEEDS.md`; calendar and shortlists: `PLAN.md`.

## Steps
1. **Shortlist** (morning): find stories with Treg and web search, then score each 1–5 on the turn, who cares, the hero image, receipts and size. Build at 19 of 25 or more, with size at least 3. Aki picks; if nothing scores, a built backup goes out (keep 2 ready).
2. **Fact sheet:** open every source. Anything in quote marks is verbatim from a page you opened; live counts are a floor ("550+ likes"); rumours are labelled as rumours.
3. **Slides:** copy an entry of the same format in `carousels.json` (Receipt: `nvidia-10q`; Internet reacts: `fortnite-all-in-ai`; Drop: `gemini-live-translate`; Pack: `gift-plan-2027`). One accent per slide: purple marks the company, the number or the twist.
4. **Render:** `uv run --with pillow python build.py <slug>`. Output lands in `out/<slug>/`.
5. **Review the contact sheet:** every screenshot proves what its slide says, text reads at phone size, no kicker tags above headlines, no emoji.
6. **Caption:** 1–3 plain sentences ending on the best detail; for gifts, "Comment WORD and we'll DM you [the thing], ready to paste."; then `Source:` (outlets and dates) and `Photos:` (a credit for every image); then 3–5 hashtags.
7. **Gift posts (Instagram only):** write the gift as a Google Doc in the Pentridge gifts folder, viewable by anyone with the link. Set a Post Social `create_automation` on the keyword, scoped to the one post (`shared/comment-to-dm.md`), with the link in the message text and the button, and test it from a personal account before the post goes live. TikTok gets the same slides as a regular post, minus the gift slide, with every prompt in the caption. Never send TikTok viewers to Instagram.
8. **Post** only after Aki's yes, through the Post Social MCP: JPEG slides to Instagram, a photo carousel to TikTok, 6 PM ET during warm-up. Log it in `tracker.csv` and add 24-hour and 7-day numbers from `get_post_analytics`.

## Notes
- **Real people:** this account may use real news and press photos of public figures, credited on the `Photos:` line. Never generated, edited or faked likenesses, and never private people. The rest of this skill keeps the no-likeness rule.
- **Formats:** Internet reacts (~25%), Receipt (~30%), Pack (1 in 3), Drop (big launches within 24 h), Saga turn (the next turn of a story people follow). Skip weekly roundups.
- **Keywords:** one plain word, 3–12 letters, never reused while an automation is live. Say it's automated on the slide and in the DM. Never ask for emails or tags. No follow gate until Post Social supports it.
- **Look:** black, Pentridge purple #7c52ff, Bebas Neue headlines, Geist body, Geist Mono handle. No "ship" unless it's part of a real name.
- The November prototypes (`ipo-below`, `openworks`, `claim-chatgpt`) are stale. Don't reuse them.
