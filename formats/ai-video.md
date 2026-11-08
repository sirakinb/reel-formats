# AI video with overlays (paused for budget)

![Chase](../examples/ai-video/chase.jpg)
![Hoops](../examples/ai-video/hoops.jpg)
![Recast](../examples/ai-video/recast.jpg)
![FAT AK](../examples/ai-video/fatak.jpg)

**What it is:** cinematic AI-generated shots of Aki (Kling via fal) with Remotion overlays on top: a black title bar with one purple phrase, platform icons popping with POSTED ticks, an agent roster and a postsocial.xyz tag.
- **Chase:** five 3 s shots: run, leap, panic, stop and type, win.
- **Hoops:** a clone-team basketball game; the jerseys carry agent logos.
- **Recast:** Aki recast into a trending "cash fan" clip with motion control. The source clip is never shown.
- **FAT AK:** a character swapped into a radio-booth rap clip with Kling video edit (personal track).

**Use it when:** only if Aki brings back the fal budget. Finished ones can still be posted.

**Examples:** `reels/playbook/out/Chase.mp4`, `Hoops.mp4`, `Recast.mp4` and `reels/fatak/out/FAT-AK.mp4`.

**Templates:** `reels/playbook/src/Chase.tsx`, `Hoops.tsx` and `Recast.tsx` (the overlays). Generation scripts are in `reels/fatak/run_*.py`. Photo covers come from `PhotoCover` in `reels/playbook/src/Covers.tsx`.

## Steps (when the budget is back)
1. Write a shot list (3 s per shot) and the title bar line.
2. Generate the shots with fal (Kling 4, motion control or video edit) from Aki's reference angles.
3. Drop the clips into `public/<name>/` and build the overlays (TitleBar, icon pops, POSTED counter, End card).
4. Render, loudnorm, and make a photo cover from a raw frame.

## Rules
- Turn on the AI-content label.
- **Never** recast a real person's likeness except Aki's. `ChaseDruski.mp4` uses a comedian's likeness and must not be posted.
- Don't show the source trend clip itself.
