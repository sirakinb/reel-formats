# Proof-first reaction

**What it is:** a launch-day reel that opens on the new tool doing one surprising thing, not on Aki. Frame 0 is the proof (a screen or phone recording of the capability already running), with one line of text that states the claim. Within a second Aki appears in the RPN split below, says what they did, shows one or two more uses that get stranger, and ends on a verdict. 15–45 s.

**Use it when:**
- A model or tool launches and Aki has tried it.
- Aki can show one use that makes people say "wait, what": it reads handwriting through the camera, guesses a PIN from finger taps, builds a 3D scene from a window view.
- The same layout with two labelled panels makes a comparison: the same prompt into two tools, then a winner.

**Why it works:** in the Dec 2026 study, launch posts that explained the news had the lowest reach per follower of any topic. Launch posts that showed one uncanny use in the first second reached 4–17M views on accounts with under 60K followers. See `research/viral-ai-2026-12/REPORT.md` in the Otto workspace.

**Approved example:** none yet. Add frames to `examples/proof-first-reaction/` after the first one Aki approves.

**Template:** `templates/rpn-talking-head/`. The top panel is Aki's own recording instead of official footage, and the photo-title open is skipped on the video. Instagram still gets the photo-title image as an uploaded cover.

## Steps
1. **Score it** with `shared/viral-playbook.md` §1. Fast-track at 7+: this format is the speed tier (no music bed, no end card) when the news is under 48 hours old.
2. **Find the one use.** Pick the most surprising true thing the tool did for Aki. Test it twice, so the claim on screen holds up. Check the feature on the product's own site or docs.
3. **Record the proof:** a screen recording (QuickTime or the phone's recorder) of the capability running. Keep 3–8 s where the result appears. Blur names, emails, addresses and other people's faces.
4. **Aki films** one phone selfie take, 15–40 s, unmirrored. The first line names the action, not the person: "I gave [model] a photo of my handwriting." End on a verdict ("I'd use this for X, not for Y").
5. **Cut** with the RPN `edit.py` flow (transcribe → ranges → `src/edit.json`). Check every cut by ear.
6. **Beats** in `src/Main.tsx`:
   - 0.0 s: the proof clip, full width, with the claim text (under 8 words, inside the 3:4 crop).
   - ~1 s: the split starts. Proof on top, Aki below, with Departure Mono captions on the seam.
   - Then one or two more uses, each a new top-panel clip. Something new every 3 s.
   - Last beat: the verdict.
7. **Render** with `./render.sh Main`. Speed tier: skip `finish.sh`'s music and end card. Normalize to -14 LUFS.
8. **Cover:**
   - TikTok: frame 0 (the proof plus the claim).
   - Instagram: upload the photo-title cover from `templates/photo-open/open.mjs` as `cover_media_id`.
   - YouTube: write a verdict title.
9. **Caption:** the claim, what Aki did, one line of verdict, then five hashtags. Run `shared/posting-checklist.md`.

## Notes
- Only show what Aki actually did. No "I tested it for a week" unless it's true.
- No other people's faces or private data in the proof. A creepy demo on a stranger is out.
- A comparison names the winner. A tie reads as no take.
