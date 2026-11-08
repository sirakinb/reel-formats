---
name: reel-formats
description: Make one of Aki's proven short-form formats (talking head, faceless explainer, reference remake, 3D brand explainer, avatar influencer, fighter, Adzo series, playbook, AI video, TikTok launch carousel) for the PostSocial and @sirakinb tracks. Use when Aki asks for a new reel or carousel, sends a reference to remake, asks for a cover, or "do it like the X reel", or asks which format fits a topic. Holds the per-format build steps, templates to copy, visual examples and the shared rules for script, voice, sound, covers and posting.
---

# Reel formats

Every format here has been delivered at least once and approved by Aki. Each one has a guide in `formats/`, a picture of how it looks in `examples/`, and a template folder in `/Users/sirakinb/Otto/reels` that you copy rather than rebuild.

All paths below are relative to `/Users/sirakinb/Otto` unless they start with `formats/`, `shared/`, `examples/` or `tools/` (those are inside this skill).

## 1. Pick the format

| Aki wants… | Format | Guide | Tool |
|---|---|---|---|
| Aki on camera reacting to news or a tool, fast cuts | Talking head | `formats/talking-head.md` | Remotion |
| A voice-led explainer with no face, kinetic words and UI cards | Faceless explainer | `formats/faceless-explainer.md` | HyperFrames |
| "Make one like this reel" (a reference link) | Reference remake | `formats/reference-remake.md` | HyperFrames (+ Three.js) |
| A cinematic concept film, then a vertical cut | 3D brand explainer | `formats/3d-brand-explainer.md` | HyperFrames style sampling |
| A creator-at-home selfie reel without filming Aki | Avatar influencer | `formats/avatar-influencer.md` | HyperFrames + HeyGen avatar |
| PostSocial vs a chore, as a game | Fighter | `formats/fighter.md` | Remotion |
| An episode with the pixel Adzo mascot | Adzo series | `formats/adzo-series.md` | Remotion |
| An animated PostSocial explainer, no mascot (team, counter, news, listicle) | Playbook | `formats/playbook.md` | Remotion |
| A cinematic AI-generated scene with overlays | AI video | `formats/ai-video.md` | fal/Kling (paused) + Remotion |
| A TikTok carousel: a lab launch, or "post to 8 apps from [agent]" | Launch carousel | `formats/launch-carousel.md` | `reels/carousels/gen.py` (HTML → PNG) |

**Platform split:** TikTok gets carousels (they beat every reel there), Instagram gets reels tested as trial reels, Facebook waits for a page.

**When Aki sends a reference link,** run `shared/reference-intake.md` first.

If two fit, ask Aki one short question. If the topic is a news item about a tool, default to the talking head. If it's a PostSocial feature with a reference reel attached, default to the reference remake.

## 2. Work through the shared steps

Every format follows the same eight steps. The format guide tells you what changes.

1. **Angle.** Start from the topic Aki gives. Lead with the thing Aki is excited about, not a generic problem (`shared/script-and-captions.md`). Don't mine transcripts or pitch idea lists.
2. **Script.** Write it with the content-system skill (hook, 60–75 s cap, verdict). Check every product claim against the product's own site or docs.
3. **Voice.** Aki films, or use the right ElevenLabs voice (`shared/voice-and-audio.md`). Get word timestamps with faster-whisper.
4. **Build.** Copy the template folder named in the format guide, then key every visual to a spoken word.
5. **Sound.** Add a cue on every motion event, then normalize to -14 LUFS.
6. **Review.** Render a contact sheet, look at it, and fix text that touches the top 240 px or the bottom 240 px.
7. **Cover.** Make a 1080x1920 cover (`shared/covers.md`).
8. **Deliver.** Write a caption, make a 720p `-phone` copy, send both to Aki, and add the reel to `reels/INDEX.md`. Run the checklist in `shared/posting-checklist.md`.

## 3. Rules that apply to every format

- **Look:** Pentridge by default (black, #a855f7, Geist and Geist Mono). The exception is a reference remake, where you match the reference's look and swap in PostSocial purple (`shared/brand-and-look.md`).
- **Real assets:** use real logos and real product UI, never redrawn ones. Only show agent logos that postsocial.xyz/docs/connect lists.
- **Banned:** "nobody's talking about" (and variants), "here's exactly how", "here's what you need to know", and the word "ship".
- **People:** never use a real person's likeness except Aki's. ChaseDruski stays unposted.
- **AI label:** turn it on for Adzo, the avatar and any AI video.
- **CTA:** say "free web app" and "2 social accounts", and show postsocial.xyz. A "comment WORD" CTA only works once DM automation is live, so flag that every time.
- **Budget:** no fal, Kling, Higgsfield or Seedance shots unless Aki brings that budget back. Research runs on Apify.
- **Secrets:** keys live in `/Users/sirakinb/Otto/.env`. Never print them or commit them.
- **Outward actions:** never post, send or share without Aki's yes.

## 4. Where things live

- Index of every finished reel: `reels/INDEX.md`
- Brand logos: `brand/logos`. Platform and PostSocial icons: `reels/postsocial-fighter/public/icons`
- Adzo poses: `brand/adzo/poses` (and `reels/adzo-series/public/adzo`)
- Voice script: `reels/playbook/vo/say.py`. Transcribe: `research/transcribe.py`
- Sound: `reels/playbook/sfx-tech` (cut ticks), `reels/playbook/sfx-security`, `reels/trial-reels/sfx.py`
- Frame strips for a new example: `tools/make_strip.sh <video> <out.jpg> [frames]`
