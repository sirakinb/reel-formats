# Launch carousel (TikTok)

**The three that passed 1,000 plays on @postsocial.ai:**

Claude Duet launch (1,331 plays, 36 saves):
![Claude Duet winner](../examples/launch-carousel/winner-duet.jpg)

"Claude is terrible at social media. 3 projects to fix it" (1,161 plays, 56 saves, 15 shares):
![3 projects winner](../examples/launch-carousel/winner-terrible.jpg)

"Stop posting by hand" (1,058 plays):
![Stop posting winner](../examples/launch-carousel/winner-stop.jpg)

**What the template makes** (`reels/carousels/gen.py`):
![Template: Anthropic theme](../examples/launch-carousel/template-claude-duet.jpg)
![Template: OpenAI theme](../examples/launch-carousel/template-chatgpt.jpg)

**What it is:** a 7–10 slide TikTok photo carousel at 1080x1350. Slide 1 hooks with a big-name launch or a contrarian line, the middle teaches something useful, and PostSocial shows up as the tool that makes it work, near the end. The slides wear the **launching lab's look** (Anthropic's cream, clay orange and serif for Duet), not PostSocial black.

**Use it when:** a major lab launches something (news lane), or any week with no news (evergreen lane: "how to post to 8 apps from [ChatGPT / Grok / Muse / Claude Code / your own agent]").

**Platform:** TikTok first. Carousels beat every reel there (stats in `reels/stats/`). On Instagram, post reels instead.

## The two lanes
| Lane | Hook on slide 1 | Middle | When |
|---|---|---|---|
| News | "[Lab] just launched [thing]." with the lab's logo | What it is (2 slides), then how to use it to grow, step by step | Within 24–48 h of the launch |
| Evergreen | "[Agent] can post to all 8 of your apps." or a contrarian line ("Claude is terrible at social media") | Setup steps or "3 projects to fix it" with copy-paste instructions | 2–3 a week between launches |

The "3 projects" carousel got the most saves and shares because it gave copy-paste value. Every carousel needs at least one slide someone would save.

## Ecosystems and themes
| Ecosystem | Theme in `gen.py` | Connector story (only claim what postsocial.xyz/docs/connect lists) |
|---|---|---|
| Anthropic (Claude, Claude Code) | `anthropic` | Claude and Claude Code connect over MCP |
| OpenAI (ChatGPT, Codex) | `openai` | ChatGPT connector, Codex |
| Google (Gemini) | `google` | Check the docs first: Gemini isn't on the connect list today |
| Meta (Muse) | `meta` | Meta Muse plugs in with one key |
| xAI (Grok) | `xai` | Grok is on the connect list |
| Open source (Hermes, OpenClaw, Nous) | `opensource` | Hermes, OpenClaw |
| PostSocial's own news | `postsocial` | Any |

## Steps
1. **Confirm the launch** in the browser on the lab's own page: name, date, who can use it, what it does. Never write a slide from memory.
2. **Pick the lane and write the slide list** in a data file, `reels/carousels/data/<slug>.json`. Copy `data/claude-duet.json` (news) or `data/chatgpt-posts-everywhere.json` (evergreen).
   - Slide types: `hook`, `features`, `diagram`, `step` (with a real screenshot from `reels/playbook/public/shots` and a crop), `list` (caveats), `cta`.
   - Put the lab's logo in `lab_logo` and the product icon in `assets/`.
3. **Render:** `python3 gen.py data/<slug>.json`. This writes `out/<slug>/slide-NN.png`, `contact.jpg` and `caption.txt`.
4. **Review the contact sheet.** Check that every screenshot really shows what its slide says (don't caption a Claude screen as ChatGPT).
5. **Caption:** 2–5 sentences ending on a question, 8–12 hashtags, free web app, 2 social accounts, link in bio.
6. **Add it** to `ready-to-post/build.py` (Carousels section) and rerun the build.

## Rules
- PostSocial is the helper, not the hook. The one carousel that led with the product got 123 plays.
- Real screenshots only, cropped to the part that proves the step.
- CTA: "Link in bio" by default; "Comment WORD" only with DM automation live.
- Track every carousel's plays, likes, saves and shares in `reels/stats/` each week.
