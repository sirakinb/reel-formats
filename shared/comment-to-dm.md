# Comment-to-DM

"Comment WORD and I'll send you the link" works on Instagram and Facebook Pages through a Post Social automation. Threads gets a public reply only, and TikTok and YouTube can't do it at all, so their captions need a different CTA. Set one up only with Aki's yes: it messages real people.

## Standing approval (19 Dec 2026)
Aki approved comment-keyword CTAs with a Post Social automation for **Instagram list posts** (`formats/save-list.md`): one keyword per post, scoped to that post. Still show Aki the keyword, the DM text and the link with the post for its yes before scheduling. Other post types still need a separate yes.

## Scope it to one post
An automation without `platform_post_id` answers that keyword on **every** post on the account. Always attach it to the one post:
1. Create it with `create_automation` and `is_active: false` while the post is still scheduled.
2. Once the post is live, read the post's Instagram media id from `get_post`, then call `update_automation` with `platform_post_id` and `is_active: true`.
3. If no one will be around at posting time, a one-time scheduled task can do step 2. Its prompt must say: never turn the automation on without a `platform_post_id`.

## Plain link
- `keywords: ["word"]`, `match_mode: "word"`, `repeat_mode: "once"`.
- `dm_message` (short, uses `{username}`) and one `dm_buttons` entry with the link.
- `comment_reply: "Check your DMs"` (public, posted after the DM).

## Email first (lead capture)
Turn on `collect_email: true`. The flow:
1. The first DM goes out with one button (`opening_button`, e.g. "Send me the link"). Tapping it opens Meta's 24-hour messaging window.
2. Post Social asks `email_prompt`. Say what the email is for: "You'll also get my emails about building with AI, and you can unsubscribe any time."
3. `reward_message` goes out with the link buttons.

Emails are saved on Post Social contacts (`list_contacts`). To send them on to a newsletter, connect beehiiv or Mailchimp on the Post Social Integrations page, then set `lead_destinations`. Aki connects these; never ask for an API key in chat.

`require_follow: true` (Instagram only) adds a follow check before the link. Don't use it unless Aki asks.

## Check it
- `get_automation` shows each matched comment, whether the DM went out, the stage reached, and the email collected.
- `list_automations` shows `paused` when the month's free people or the monthly DM limit is used up.
