# Reel formats

The playbook for every short-form video format Aki has approved for PostSocial and @sirakinb. Each format below shows what it looks like (frames from a real finished reel, plus its cover), when to use it, and the guide with the exact steps.

**Quick look:** one sheet per format, with frames from every reel and its covers, is in [`gallery/`](gallery).

Claude uses this as a skill (`SKILL.md`). For a person, start here: find the look you want, then open its guide.

| I want to make… | Format | Guide |
|---|---|---|
| **Me on camera, RPN style:** official footage on top, me below, photo-title open, music, end card | RPN talking head | [formats/rpn-talking-head.md](formats/rpn-talking-head.md) |
| One news story with the official documents behind me | Green-screen news | [formats/green-screen-news.md](formats/green-screen-news.md) |
| Me on camera, face / split / full-graphic switching | Talking head | [formats/talking-head.md](formats/talking-head.md) |
| A voice-led explainer with no face | Faceless explainer | [formats/faceless-explainer.md](formats/faceless-explainer.md) |
| A PostSocial version of a reel I like | Reference remake | [formats/reference-remake.md](formats/reference-remake.md) |
| A short cinematic film, plus a vertical cut | 3D brand explainer | [formats/3d-brand-explainer.md](formats/3d-brand-explainer.md) |
| A creator-at-home reel without filming me | Avatar influencer | [formats/avatar-influencer.md](formats/avatar-influencer.md) |
| PostSocial beating a chore, as a game | Fighter | [formats/fighter.md](formats/fighter.md) |
| An episode with pixel Adzo | Adzo series | [formats/adzo-series.md](formats/adzo-series.md) |
| An animated PostSocial explainer, no mascot | Playbook | [formats/playbook.md](formats/playbook.md) |
| A cinematic AI-generated scene | AI video | [formats/ai-video.md](formats/ai-video.md) |
| A TikTok carousel about a lab launch or posting from an agent | Launch carousel | [formats/launch-carousel.md](formats/launch-carousel.md) |
| A cleanup of someone else's clip (louder, stumbles cut, colour) | Quick cleanup | [formats/quick-cleanup.md](formats/quick-cleanup.md) |
| Clips of me from a long call recording, guests never in frame | Call clips | [formats/call-clips.md](formats/call-clips.md) |
| An episode of an AI drama series | AI drama series | [formats/ai-drama-series.md](formats/ai-drama-series.md) |
| A news carousel for the Pentridge Media accounts | News carousel | [formats/news-carousel.md](formats/news-carousel.md) |
| A phone tutorial that talks to your Claude, prompt in the caption | Talk to Claude | [formats/talk-to-claude.md](formats/talk-to-claude.md) |
| A paid collab or brand deal | Sponsored post | [shared/sponsored-posts.md](shared/sponsored-posts.md) |
| A "comment WORD" CTA, with or without an email first | Comment-to-DM | [shared/comment-to-dm.md](shared/comment-to-dm.md) |
| A new cover, open, music or end card on a finished reel | Finish | [shared/music-and-end-card.md](shared/music-and-end-card.md) |

**Starting from a reference?** Follow [reference intake](shared/reference-intake.md). Past references live outside this public repo, in the Otto workspace at `research/references/INDEX.md`.

Rules that apply to every format: [brand and look](shared/brand-and-look.md) · [script and captions](shared/script-and-captions.md) · [voice and audio](shared/voice-and-audio.md) · [covers](shared/covers.md) · [music and end card](shared/music-and-end-card.md) · [posting checklist](shared/posting-checklist.md)

## Use it in another project

The newest formats carry their code in [`templates/`](templates), so you don't need the Otto workspace:

```bash
# for Claude Code in one project
git clone https://github.com/sirakinb/reel-formats.git .claude/skills/reel-formats
# or for every project on this machine
git clone https://github.com/sirakinb/reel-formats.git ~/.claude/skills/reel-formats
```

Then ask Claude for a format by name ("make an RPN talking head from this take"), or copy a template folder yourself. Requirements and what's not included (footage, the music library) are in [templates/README.md](templates/README.md). Source videos (`*.mp4`) and other creators' reference files stay out of the repo.

## How each example was made

| Example | Format | Built with |
|---|---|---|
| Cursor is now Grok Build · Automations still run on a clock · The best AI agent I've used | RPN talking head | Zoom recording of Automation Hour · faster-whisper · audio-snapped cuts · Apple Vision depth cutout · official launch-film b-roll · **Remotion** (`templates/rpn-talking-head`) · Bebas photo-title open (public-domain photo) · HeyGen-library music bed · Automation Hour end card |
| 23-hour trading starts today | Green-screen news | Aki filmed on iPhone · faster-whisper · Apple Vision cutout · NYSE and Nasdaq page captures · **Remotion** (`templates/green-screen-news`) · `finish.sh` for the Buffett open (public-domain photo), music bed and end card |
| GPT Image 2.6 | Talking head | Aki filmed on iPhone · faster-whisper transcript · **Remotion** · headless-Chrome screenshots and OpenAI launch clips · synthesized cut ticks · ffmpeg |
| Cloudflare security skill | Talking head | Aki filmed · faster-whisper · **Remotion** · synthesized security sound pack · ffmpeg |
| Upsy | Talking head | Aki filmed · faster-whisper · **Remotion** · Upsy screen captures · ffmpeg |
| Own Your Agent | Faceless explainer | Aki's own voice recording (alt takes: ElevenLabs Aki clone, Adzo, Liam) · faster-whisper · **HyperFrames** (a Python script writes the HTML scenes) |
| Claude can now post trial reels | Reference remake | **Apify** (download the reference) · demucs (split its audio) · **ElevenLabs** Aki clone · faster-whisper · **HyperFrames** · Python-synthesized sound pack |
| ChatGPT can now run your Instagram | Reference remake | Same as trial reels, plus a **Three.js** 3D plug-and-socket opening inside HyperFrames |
| Why AI wants the rules in your head | 3D brand explainer | **HyperFrames** 3D Brand Explainer style-sampling template · **ElevenLabs** Aki clone · HyperFrames again for the 9:16 cut |
| Human Adzo influencer | Avatar influencer | **ElevenLabs** Adzo voice · **HeyGen** talking avatar (generated through HyperFrames media-use, uses credits) · **HyperFrames** pop-ups and captions · faster-whisper |
| Fighter reel 1 | Fighter | Gemini TTS voice "Puck" · faster-whisper · **Remotion** · ffmpeg-synthesized sound effects |
| Fighter 2 | Fighter | **ElevenLabs** Liam · faster-whisper · **Remotion** |
| Adzo Ep1–3 | Adzo series | **ElevenLabs** Adzo voice · faster-whisper · **Remotion** · Adzo poses made with **fal** (nano-banana) |
| Team, Counter, News, Listicle | Playbook | **ElevenLabs** Liam · faster-whisper · **Remotion** · real postsocial.xyz screenshots and demo clips |
| Launch carousels (Claude Duet, post from ChatGPT) | Launch carousel | Python writes HTML slides · **headless Chrome** renders 1080x1350 PNGs · real PostSocial screenshots |
| Chase, Hoops, Recast | AI video | **fal** Kling 4 shots (Recast used motion control) · **Remotion** overlays and end card |

Every final render then gets ffmpeg loudness normalization to -14 LUFS and a cover (Remotion still or HTML).

---

## RPN talking head
A 50/50 split: official footage cutting every 1–3 s on top, Aki with a depth look below, Departure Mono captions on the seam, a Bebas photo-title open, a quiet music bed and the Automation Hour end card. Aki's current look for news and hot takes.

<img src="examples/rpn-talking-head/frames.jpg" width="100%">
<img src="examples/rpn-talking-head/grok-build.jpg" width="100%">

<img src="examples/rpn-talking-head/cover-grok-build.jpg" width="160"> <img src="examples/rpn-talking-head/cover-best-agent.jpg" width="160"> <img src="examples/rpn-talking-head/cover-clock.jpg" width="160">

**Guide:** [formats/rpn-talking-head.md](formats/rpn-talking-head.md) · **Template:** [`templates/rpn-talking-head`](templates/rpn-talking-head) (Remotion)

---

## Green-screen news
Aki cut out in front of the real source pages, which push in on the highlighted line, with simple built graphics between them and white caption boxes with a purple active word. Finished with a photo-title open, a music bed and the end card.

<img src="examples/green-screen-news/frames.jpg" width="100%">

<img src="examples/green-screen-news/cover-23h-trading.jpg" width="160">

**Guide:** [formats/green-screen-news.md](formats/green-screen-news.md) · **Template:** [`templates/green-screen-news`](templates/green-screen-news) (Remotion)

---

## Talking head
Aki on camera. The layout switches every beat between face, split and full-screen graphic, with real logos and UI, word captions and swooshes on layout changes. Best for tool reviews and demos.

<img src="examples/talking-head/gif26.jpg" width="100%">
<img src="examples/talking-head/cloudflare.jpg" width="100%">

<img src="examples/talking-head/cover-gif26.jpg" width="160"> <img src="examples/talking-head/cover-cloudflare.jpg" width="160"> <img src="examples/talking-head/cover-upsy.jpg" width="160">

**Guide:** [formats/talking-head.md](formats/talking-head.md) · **Template:** `reels/gpt-image-26/th` (Remotion)

---

## Faceless explainer
Voice-led, no face. Kinetic headline words slam in purple over animated UI cards, with a cut every 2–4 s.

<img src="examples/faceless-explainer/own-agent.jpg" width="100%">

<img src="examples/faceless-explainer/cover-own-agent.jpg" width="160">

**Guide:** [formats/faceless-explainer.md](formats/faceless-explainer.md) · **Template:** `reels/own-agent` (HyperFrames)

---

## Reference remake
A PostSocial version of a reel that already works, matching its palette, motion density and sound. Not forced into black.

<img src="examples/reference-remake/trial-reels.jpg" width="100%">
<img src="examples/reference-remake/chatgpt-instagram.jpg" width="100%">

**Guide:** [formats/reference-remake.md](formats/reference-remake.md) · **Templates:** `reels/trial-reels/gen2.py`, `reels/gpt-connector/gen.py` (HyperFrames + Three.js)

---

## 3D brand explainer
A cinematic 2:1 concept film from a style-sampling template, then cut to 9:16 with a headline above and captions below.

<img src="examples/3d-brand-explainer/draft-2x1.jpg" width="100%">
<img src="examples/3d-brand-explainer/skills-vertical.jpg" width="100%">

<img src="examples/3d-brand-explainer/cover-skills.jpg" width="160">

**Guide:** [formats/3d-brand-explainer.md](formats/3d-brand-explainer.md) · **Template:** `reels/skills-explainer` (HyperFrames)

---

## Avatar influencer
Human Adzo as a selfie-style creator: a hook, three reasons and a CTA, with captions and pop-up cards.

<img src="examples/avatar-influencer/adzo-influencer.jpg" width="100%">

<img src="examples/avatar-influencer/cover-adzo-influencer.jpg" width="160">

**Guide:** [formats/avatar-influencer.md](formats/avatar-influencer.md) · **Template:** `reels/postsocial-influencer` (HyperFrames + HeyGen)

---

## Fighter
The PostSocial icon fights a chore. Platform icons get KO'd and stamped POSTED. Aki's favorite.

<img src="examples/fighter/fighter1.jpg" width="100%">
<img src="examples/fighter/fighter2.jpg" width="100%">

<img src="examples/fighter/cover-fighter1.jpg" width="160"> <img src="examples/fighter/cover-fighter2.jpg" width="160">

**Guide:** [formats/fighter.md](formats/fighter.md) · **Template:** `reels/postsocial-fighter` (Remotion)

---

## Adzo series
Pixel Adzo episodes: Round N (ring announcer), Ask Adzo (Q&A) and Day in the life (clock chapters).

<img src="examples/adzo-series/ep1-round2.jpg" width="100%">
<img src="examples/adzo-series/ep2-ask-adzo.jpg" width="100%">
<img src="examples/adzo-series/ep3-day-in-life.jpg" width="100%">

<img src="examples/adzo-series/cover-ep1.jpg" width="160"> <img src="examples/adzo-series/cover-ep2.jpg" width="160"> <img src="examples/adzo-series/cover-ep3.jpg" width="160">

**Guide:** [formats/adzo-series.md](formats/adzo-series.md) · **Template:** `reels/adzo-series` (Remotion)

---

## Playbook
Animated PostSocial formats with no mascot: Team, Counter, News reaction and Listicle. Real screenshots plus animated parts.

<img src="examples/playbook/team.jpg" width="100%">
<img src="examples/playbook/counter.jpg" width="100%">
<img src="examples/playbook/news.jpg" width="100%">
<img src="examples/playbook/listicle.jpg" width="100%">

<img src="examples/playbook/cover-team.jpg" width="160"> <img src="examples/playbook/cover-counter.jpg" width="160"> <img src="examples/playbook/cover-news.jpg" width="160"> <img src="examples/playbook/cover-listicle.jpg" width="160">

**Guide:** [formats/playbook.md](formats/playbook.md) · **Template:** `reels/playbook` (Remotion)

---

## AI video (paused for budget)
AI-generated shots of Aki with Remotion overlays: title bar, POSTED icon pops and an agent roster.

<img src="examples/ai-video/chase.jpg" width="100%">
<img src="examples/ai-video/hoops.jpg" width="100%">
<img src="examples/ai-video/recast.jpg" width="100%">

<img src="examples/ai-video/cover-chase.jpg" width="160"> <img src="examples/ai-video/cover-hoops.jpg" width="160"> <img src="examples/ai-video/cover-recast.jpg" width="160">

**Guide:** [formats/ai-video.md](formats/ai-video.md) · **Templates:** `reels/playbook/src/Chase.tsx`, `Hoops.tsx`, `Recast.tsx`

---

## Launch carousel (TikTok)
Slide 1 hooks with a lab launch or a contrarian line, the middle teaches, PostSocial helps at the end. The slides wear the launching lab's look. These three passed 1,000 plays:

<img src="examples/launch-carousel/winner-duet.jpg" width="100%">
<img src="examples/launch-carousel/winner-terrible.jpg" width="100%">
<img src="examples/launch-carousel/winner-stop.jpg" width="100%">

What the template makes (Anthropic and OpenAI themes):

<img src="examples/launch-carousel/template-claude-duet.jpg" width="49%"> <img src="examples/launch-carousel/template-chatgpt.jpg" width="49%">

**Guide:** [formats/launch-carousel.md](formats/launch-carousel.md) · **Template:** `reels/carousels/gen.py`

---

## Install
This repo is the skill. Claude Code loads it from `~/.claude/skills/reel-formats`:
```bash
git clone https://github.com/sirakinb/reel-formats ~/.claude/skills/reel-formats
```
The templates it points to live in `/Users/sirakinb/Otto/reels`. They aren't copied here.

## Add a new format or example
1. Deliver the reel and add it to `reels/INDEX.md`.
2. Make a frame strip: `tools/make_strip.sh <video> examples/<format>/<name>.jpg 6`.
3. Add a guide in `formats/`, a row in the tables above and in `SKILL.md`, and a gallery section here.
