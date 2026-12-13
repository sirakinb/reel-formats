# AI drama series (The Caged Oga, The Nanny Protocol)

![AI drama series frames](../examples/ai-drama-series/frames.jpg)

**What it is:** an original vertical drama told in episodes, made entirely with AI. A fixed cast is drawn from character sheets, every shot starts as a storyboard frame (Nano Banana 3), and each 45 s part is rendered as one image-to-video pass with the dialogue baked in (HappyWan reference-to-video). Each character has a fixed ElevenLabs voice. An episode opens cold on its most dramatic moment with a hook line in capitals, carries burned-in subtitles for every line, and ends on a cliffhanger plus "FOLLOW FOR EPISODE N". The series has its own look (cinematic grade, gold Didot title on covers), not the Pentridge black-and-purple look.

**Use it when:** Aki wants the next episode of a series, or a new series in the same style. It's the second track next to PostSocial: personal-brand films with a premise in the first frame and a consistent cast. fal is approved for this series only; still ask before spending.

**Approved example:** The Caged Oga, Season 1 Episode 4, "The old man". Re-cut on 13 Dec 2026 after Aki's notes and scheduled for 6 pm Eastern on @sirakinb (Instagram, Threads, TikTok). 2:05.
- Files: `Otto/out/video/The-Caged-Oga-Ep4-recut-9x16-720p.mp4` and `-phone.mp4`. The full log is in `Otto/The-Caged-Oga-Ep4-shotlist.md`.
- Episodes 1-3 and a trailer are also done. The Nanny Protocol (trailer and episode 1) was made the same way on Flova.

**Template:** the Episode 4 files in the Otto workspace.
- Planning: `Otto/The-Caged-Oga-Series-map.md` (seasons, episode titles, the hook out of each episode) and `Otto/The-Caged-Oga-Ep4-shotlist.md` (shots, voices, renders, fixes).
- Frames: `Otto/flova/caged-ep4/build_frames.py` writes one prompt and one reference list per shot; `Otto/tools/fal_nb3.py` renders them.
- Video: `Otto/wan/ep4/build_ep4_prompts.py` writes each part's prompt and manifest; `Otto/tools/fal_upload.py` and `Otto/tools/fal_happywan.py` (with `--dry-run`) render them.
- Finish: `Otto/out/video/ep4-recut/build.py` (cold open, subtitles, end card), `Otto/tools/make_cover.sh` and `Otto/tools/build_part.sh` (covers and part labels).

## Steps
1. **Plan the season.** Map every episode before making the next one, so each ends on a hook. Episodes 1-4 were three 45 s parts (about 2:15); from episode 5 on, an episode is two 45 s parts (1:30). The Caged Oga is mapped as 40 episodes in five seasons of 8.
2. **Write the shot list.** Ten to twelve shots per 45 s part, one action per shot, with the hook by 4 s and a close-up as the last shot of each part. List the plate (location), who is in shot, and the exact line.
3. **Cast and plates.** One character sheet per look and one plate per location (with a separate night plate), all Nano Banana 3. Write the outfit into every prompt so the model doesn't fall back on an old sheet.
4. **Voices.** Record every line first with ElevenLabs (eleven_v4), one fixed voice per character, and check each with a transcript. Pad lines under 2.4 s to 2.6 s.
5. **Storyboard.** One 9:16 frame per shot, passing every sheet of the people in shot and the plate. Look at the contact sheet and redo frames with the wrong lighting, person, clothes or stray extras.
6. **Render.** One HappyWan pass per 45 s part at 720p, 9:16, audio on. References are the sheets, the shot's frames and the line audio (fal takes up to 50 images and 10 audio clips). Do a dry run first. A part takes 40-60 minutes on fal and costs about $1-2. On Flova, which stops waiting at 45 minutes, render each part as two halves of about 22 s and join them at a hard cut.
7. **Check every part.** Transcribe it and match every line word for word. Run scene detection; shots start about 0.5 s later than the shot list says. Watch for faces on the wrong character, invented speech or shouts, dissolves and daylight in night shots.
8. **Fix, don't redo.** Mute invented speech and fill it with room tone. If a shot is wrong, re-render only those shots as a short insert and cut it in. Episode 3's shots 8-9 gave a supporting character the lead's face; they were re-rendered as an 8 s insert without the lead's sheet in the references.
9. **Cut the episode** with `build.py`. Cold open on the most dramatic moment, with speech by about 2 s and the hook line in capitals over the chest, not the face. Add a one-line premise ("SERVING LIFE IN PRISON"), then a small boxed "THE CAGED OGA / SEASON 1 · EPISODE 4" at about 7 s. Burn in subtitles for every line, timed to the audio. Cut only on real shot changes, play shots whole, trim shots with no dialogue, and crossfade the sound over 0.3 s at each cut. End on "FOLLOW FOR EPISODE N".
10. **Cover and post.** Make the cover with `make_cover.sh` from a strong frame. Post through Post Social to Instagram, Threads and TikTok with Aki's yes, in the evening. Instagram auto-shares to Aki's Facebook profile.

## Notes
- **Why the cold open:** most views come from the muted Facebook feed (96% for Episode 2). 40% of viewers left between 3 and 10 s, before the first line at 8.5 s; 16% stayed past one minute and 13% to the end. So open on the hook and speech, never on a slow establishing shot or a "previously on" with a title card. If a recap is needed, keep it under 5 s, after the hook.
- **Caption:** the hook line in capitals, a blank line, "The Caged Oga, Season 1 Episode N", a blank line, #thecagedoga and no other hashtags. Earlier episodes used the title, a blank line and #epN.
- **AI label:** turn on TikTok's AI-generated label on every episode.
- **Cast rules:** Aki's character always uses Aki's fixed voice, and Adzo's character always uses Adzo's; only new characters get new voices. Adzo is never cast as the love interest of Aki's character. No kissing on screen: show closeness with a held hand or a look. Wardrobe fits the scene.
- **Real people:** if a real person plays a character, get their consent for face and voice, for that series only, and keep them out of examples and covers.
- **Story:** keep it an original series with your own names, places and dialogue; don't name any other show in prompts, captions or covers.
