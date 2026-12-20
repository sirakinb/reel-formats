---
name: reel-formats
description: Make one of Aki's proven short-form formats (RPN talking head, proof-first reaction, save-list, AI skit, green-screen news, talking head, faceless explainer, reference remake, 3D brand explainer, avatar influencer, fighter, Adzo series, playbook, AI video, TikTok launch carousel, quick cleanup of someone else's clip, call clips, AI drama series, news carousel, talk to Claude, sponsored posts) for the PostSocial and @sirakinb tracks. Use when Aki asks for a new reel or carousel, sends a reference to remake, asks for a cover, music or the end card, wants a clip cleaned up, clips cut from a call, a drama episode, a sponsored post or a comment-to-DM CTA, or "do it like the X reel", or asks which format fits a topic. Holds the per-format build steps, templates to copy, visual examples and the shared rules for script, voice, sound, covers and posting.
---

# Reel formats

Every format here has been delivered at least once and approved by Aki. Each one has a guide in `formats/`, a picture of how it looks in `examples/`, and a template to copy rather than rebuild. The newest formats keep their code inside this skill (`templates/`), so they work in any project; the older ones point at project folders under `Otto/reels`.

Paths that start with `formats/`, `shared/`, `examples/`, `templates/` or `tools/` are inside this skill. Other paths are relative to the Otto workspace (`/Users/sirakinb/Otto`); in another project, use the bundled templates and ask Aki for the assets (music library, logos) if they aren't there.

## 1. Pick the format

| Aki wants… | Format | Guide | Tool |
|---|---|---|---|
| **Aki's current talking-head look:** news or a hot take from a call or desk take, official footage on top, Aki below, photo-title open, music, end card | RPN talking head | `formats/rpn-talking-head.md` | Remotion (`templates/rpn-talking-head`) |
| One news item with official documents to show, Aki cut out in front of them | Green-screen news | `formats/green-screen-news.md` | Remotion (`templates/green-screen-news`) |
| Aki on camera, layout switching face / split / full graphic (Nick Saraev style) | Talking head | `formats/talking-head.md` | Remotion |
| A voice-led explainer with no face, kinetic words and UI cards | Faceless explainer | `formats/faceless-explainer.md` | HyperFrames |
| "Make one like this reel" (a reference link) | Reference remake | `formats/reference-remake.md` | HyperFrames (+ Three.js) |
| A cinematic concept film, then a vertical cut | 3D brand explainer | `formats/3d-brand-explainer.md` | HyperFrames style sampling |
| A creator-at-home selfie reel without filming Aki | Avatar influencer | `formats/avatar-influencer.md` | HyperFrames + HeyGen avatar |
| PostSocial vs a chore, as a game | Fighter | `formats/fighter.md` | Remotion |
| An episode with the pixel Adzo mascot | Adzo series | `formats/adzo-series.md` | Remotion |
| An animated PostSocial explainer, no mascot (team, counter, news, listicle) | Playbook | `formats/playbook.md` | Remotion |
| A cinematic AI-generated scene with overlays | AI video | `formats/ai-video.md` | fal/Kling (paused) + Remotion |
| A TikTok carousel: a lab launch, or "post to 8 apps from [agent]" | Launch carousel | `formats/launch-carousel.md` | `reels/carousels/gen.py` (HTML → PNG) |
| Fix someone else's finished clip: louder, cut stumbles, smooth jumps, grade, strip intros | Quick cleanup | `formats/quick-cleanup.md` | ffmpeg (`templates/quick-cleanup`) |
| High-value clips of Aki from a long call recording (Automation Hour, Zoom), guests never in frame | Call clips | `formats/call-clips.md` | Python + ffmpeg (`templates/call-clips`) |
| An episode of an AI drama series (The Caged Oga): consistent cast, previously-on, subtitles | AI drama series | `formats/ai-drama-series.md` | fal (Nano Banana 3 + HappyWan), ElevenLabs |
| A news carousel for the Pentridge Media accounts | News carousel | `formats/news-carousel.md` | `reels/aas-style` |
| A phone tutorial that talks to the viewer's Claude voice mode, prompt in the caption | Talk to Claude | `formats/talk-to-claude.md` | Selfie take + captions |
| Launch-day reel that opens on the tool doing one surprising thing, Aki in the split below (also two-panel comparisons) | Proof-first reaction | `formats/proof-first-reaction.md` | Remotion (`templates/rpn-talking-head`) |
| A numbered list worth saving: 5–7 skills, plugins, prompts or repos, full list in the caption | Save-list | `formats/save-list.md` | Remotion (`templates/rpn-talking-head`) |
| A phone-filmed comedy bit about using AI, POV line on screen (the weekly reach post) | AI skit | `formats/ai-skit.md` | Phone takes + captions |
| A paid collab or brand deal (any format) | Sponsored post | `shared/sponsored-posts.md` | — |
| A new cover, open, music bed or end card on a finished reel | Finish | `shared/music-and-end-card.md`, `shared/covers.md` | `templates/photo-open/finish.sh` |

**Platform split:** TikTok gets carousels (they beat every reel there), Instagram gets reels (often as trial reels), and Aki's personal Facebook profile, which performs best, gets every Instagram reel through Instagram's auto-share. Stats live in the Creator Dashboard.

**When Aki sends a reference link,** run `shared/reference-intake.md` first.

**Before picking, score the idea and check the format map in `shared/viral-playbook.md`** (built from the Dec 2026 study of what goes viral in AI short-form). If two fit, ask Aki one short question. If the topic is news about a tool or AI and Aki has tried it, default to the proof-first reaction; if not, the RPN talking head. If it's a PostSocial feature with a reference reel attached, default to the reference remake.

## 2. Work through the shared steps

Every format follows the same eight steps. The format guide tells you what changes.

1. **Angle and score.** Start from the topic Aki gives, and score it with `shared/viral-playbook.md` §1. Lead with the thing Aki is excited about, not a generic problem (`shared/script-and-captions.md`). Don't mine transcripts or pitch idea lists.
2. **Script.** Write it with the content-system skill (hook, 60–75 s cap, verdict). Check every product claim against the product's own site or docs.
3. **Voice.** Aki films, or use the right ElevenLabs voice (`shared/voice-and-audio.md`). Get word timestamps with faster-whisper.
4. **Build.** Copy the template folder named in the format guide, then key every visual to a spoken word.
5. **Sound.** Talking heads: swooshes on layout changes only. Animated reels: a cue on every motion event. @sirakinb reels: a licensed music bed and the Automation Hour end card (`shared/music-and-end-card.md`). Normalize to -14 LUFS.
6. **Review.** Re-transcribe around every cut (no clipped words), render a contact sheet, and fix text in the top or bottom 240 px, graphics held over ~2.5 s, and frozen clips.
7. **Cover.** Frame 0 is the cover: the photo-title open for @sirakinb (`shared/covers.md`).
8. **Deliver.** Write a caption, make a 720p `-phone` copy, send both to Aki, and log it. Run `shared/posting-checklist.md`, which also covers posting through the Post Social MCP (per-platform limits and covers).

## 3. Rules that apply to every format

- **Look:** Pentridge by default (black, Pentridge purple #7c52ff, Bebas Neue for opens, Departure Mono for RPN captions, Geist and Geist Mono). The exception is a reference remake, where you match the reference's look and swap in PostSocial purple (`shared/brand-and-look.md`).
- **Real assets:** use real logos and real product UI, never redrawn ones. Only show agent logos that postsocial.xyz/docs/connect lists.
- **Banned:** "nobody's talking about" (and variants), "here's exactly how", "here's what you need to know", and the word "ship".
- **People:** no real person's likeness except Aki's, unless Aki asks for one on a cover or open (public-domain or CC photo, credited). Call guests are never in frame. ChaseDruski stays unposted.
- **Never clip a word:** cut from the audio, not Whisper's times, and re-check every cut (`shared/voice-and-audio.md`).
- **No kicker tags:** covers and opens carry only the headline Aki gives.
- **AI label:** turn it on for Adzo, the avatar and any AI video.
- **Hook:** frame 0 is proof (the thing happening, a result, a number), with the premise as on-screen text; speech lands the claim within 3 s (`shared/viral-playbook.md` §3).
- **Speed tier:** a launch-day post may skip the music bed and end card to go out within hours (approved 19 Dec 2026).
- **CTA:** PostSocial reels say "free web app" and "2 social accounts", and show postsocial.xyz. A "comment WORD" CTA needs a comment-to-DM automation on that post, set up only with Aki's yes (`shared/comment-to-dm.md`).
- **Sponsored posts:** on-screen disclosure, platform paid-partnership toggles, the sponsor's approval before publishing, and no sponsor or client names in this repo (`shared/sponsored-posts.md`).
- **Budget:** fal (Nano Banana 3 frames, HappyWan video) is approved for the AI drama series since 11 Dec 2026; other paid generation (Kling, Higgsfield, Seedance) only when Aki brings that budget back. Scraping and research run on Treg.
- **References:** other creators' reels and the market study stay in the Otto workspace (`research/references/`, `research/viral-ai-2026-12/`), never in this public repo.
- **Secrets:** keys live in `/Users/sirakinb/Otto/.env`. Never print them or commit them.
- **Outward actions:** never post, send or share without Aki's yes.

## 4. Where things live

- Index of every finished reel: `reels/INDEX.md`
- Brand logos: `brand/logos`. Platform and PostSocial icons: `reels/postsocial-fighter/public/icons`
- Adzo poses: `brand/adzo/poses` (and `reels/adzo-series/public/adzo`)
- Voice script: `reels/playbook/vo/say.py`. Transcribe: `research/transcribe.py`
- Sound: `reels/playbook/sfx-tech` (cut ticks), `reels/playbook/sfx-security`, `reels/trial-reels/sfx.py`
- Frame strips for a new example: `tools/make_strip.sh <video> <out.jpg> [frames]`
- Transcribe (bundled): `tools/transcribe.py`. Kits: `templates/README.md`.
- Music library: `reels/skills-explainer/templates/animated-science-explainer/series/science-explainer/kit/sound-licensed/music`. End-card image: `templates/photo-open/automation-hour.jpg`.
