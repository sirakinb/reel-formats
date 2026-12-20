# Posting checklist

Run this before you tell Aki a reel is ready, and again before posting or scheduling.

## The file
- [ ] 1080x1920, 30 fps, H.264, audio at -14 LUFS.
- [ ] Only one video and one audio stream (`ffprobe`). Zoom and screen recordings can carry a data or chapter track that makes TikTok fail with `tiktok_internal`; remux with `-map 0:v:0 -map 0:a:0 -dn -map_chapters -1 -map_metadata -1`.
- [ ] A 720p `-phone` copy for review. SendUserFile won't deliver files over 30 MB to the phone, so send the phone copy.
- [ ] Re-transcribe around every cut and the last line: no clipped or doubled words.
- [ ] Contact sheet checked:
  - no text in the top 240 px or the bottom 240 px
  - no graphic held longer than about 2.5 s
  - no frozen clip
  - every animation gets about 2 s
- [ ] @sirakinb reels: music bed in, and the Automation Hour card fades in after the last word and holds 3 s (`shared/music-and-end-card.md`).
- [ ] Cover = frame 0, checked in the 3:4 crop (y 240–1680).

## Retention gate (run on the rendered file, not the script)

Scrub the export itself. A first line can change in the edit, and two Dec 2026 reels passed their script check but failed this gate on the file. Every box is a hard stop: fix it before posting.

- [ ] **Frame 0 shows the thing, not a face introducing it.** That means the app moving, the result, the number, or an action already under way. A face only counts if it is reacting or doing something.
- [ ] **Text on screen at frame 0** states the premise in 8 words or fewer, inside the 3:4 crop. It stays up at least until the spoken claim lands, and for lists, tools and RPN it is pinned for the whole reel. Write it as a claim, not a label: "Every AI model in one free app", not "Every AI Model in One App".
- [ ] **The first spoken sentence is the claim, finished by 3 s,** in about 12 words or fewer.
  - It stands alone: no "So", "I've been…", "I'm seeing some people say…", greeting or name.
  - It passes the duh test: if a viewer could answer "duh", rewrite it.
- [ ] **The picture changes by 3 s and again by 6 s:** a cut, a screen cutaway, a punch-in or new text. One-take skits and talk to Claude are exempt if the action or dialogue keeps landing.
- [ ] **The hook's question is answered in the last 3–5 s.** Find the payoff timestamp. If it comes before 70% of the length, re-order or cut what follows it.
- [ ] **The last 3 s are the payoff,** and the reel stops within 1 s of it. Beats escalate, with the biggest last. AI videos and skits end on a frame that cuts back into frame 0.

Score: each failed box takes 1 point off the idea's rubric score (`shared/viral-playbook.md` §1).

## The words
- [ ] Every claim matches the product's own site or docs. Dated claims are re-checked on the posting day.
- [ ] No banned phrases, and no "ship".
- [ ] No real person's likeness unless Aki asked for it, and then only from a public-domain or CC photo, credited in the caption notes.
- [ ] Caption:
  - **@sirakinb:** 3–6 short lines in Aki's voice, then five hashtags. Add "Not financial advice." on trading topics.
  - **PostSocial:** 2–5 sentences ending on a question, plus "free web app", "2 social accounts" and postsocial.xyz.
- [ ] A "comment WORD" CTA has a comment-to-DM automation planned for that post, with Aki's yes (`shared/comment-to-dm.md`). Not on TikTok or YouTube.
- [ ] Sponsored: on-screen #ad, sponsor approval, platform disclosure toggles (`shared/sponsored-posts.md`).
- [ ] AI-content label noted if the reel has Adzo, the avatar, AI video or an AI drama episode (TikTok: `ai_generated: true`).

## Posting through the Post Social MCP
Never post or schedule without Aki's yes for that post. Use `list_social_accounts` to get account IDs; don't hard-code them.

**Uploading media:**
1. `start_media_upload` with `single_part: true`.
2. `curl -H "Expect:" -X PUT --upload-file f.mp4 '<url>'`.
3. `finish_media_upload`.
4. `get_media` until it reads `ready`. This can take a minute, so wait with a background `sleep 45`; don't poll in a loop.

**Before posting:**
- Run `validate_post` first. It catches length limits.
- Schedule with `scheduled_at` in ISO 8601 with a timezone, for example `2026-12-06T09:00:00-05:00`. Use `publish: "now"` only when Aki says now.

**Per platform:**

| Platform | Settings and limits |
|---|---|
| Instagram | `media_type: reel`. Cover: `cover_media_id` (upload the cover JPG) or `cover_time_ms: 0`. |
| TikTok | `delivery_mode: direct` with `privacy_level: PUBLIC_TO_EVERYONE` and `comments_enabled: true` (ask for the audience; never assume). Direct posts can only use a frame as the cover, so use `cover_time_ms: 0`. **Inbox drafts carry no caption**; Aki pastes it in the app. |
| YouTube Shorts | `title` (100 characters max, required) and `privacy_status`. The caption becomes the description. Cover: `cover_media_id` or `cover_time_ms`. Check whether the same video is already on the channel. Since 13 Dec 2026 YouTube posts publish without an approval step; still check `get_post` for the link. |
| Threads | `media_type: video`, 500 characters max: trim hashtags with a per-account `text` override. No cover option, so frame 0 is the cover. |
| X | `media_type: video`, 280 characters max (links count 23): write a short `text` override. Video limit is 2:20. Billed at 5¢ a post, 25¢ with a link. No cover option. |
| LinkedIn | `media_type: video`, `title`, 3,000 characters max. |
| Facebook | **Pages only.** Meta closed posting to personal profiles for all outside apps in 2018. Aki's personal profile, which performs best, already gets every Instagram reel through Instagram's auto-share, so don't post there separately. |

**After posting:**
- Call `get_post` after a minute for the live links. TikTok direct posts often return no link.
- Log the post ID, media ID and live links next to the caption (in the project folder, never in this repo), and add the reel to the project's index.
- At 48 h, log the retention numbers. Post Social doesn't read these yet.
  - **Instagram (Reel insights in the app):** skip rate, average watch time, and the second of the steepest drop on the retention graph.
  - **TikTok Studio:** retention at 3 s, retention at 50% of length, and % watched full video.
  - The steepest drop, and what was on screen at that moment, becomes the next edit note.
- Posts that already went out can't be deleted through Post Social (`cancel_post` only stops unsent ones). Aki deletes them in the apps.
