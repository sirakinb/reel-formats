# Faceless explainer (kinetic type and UI cards)

![Own Your Agent frames](../examples/faceless-explainer/own-agent.jpg)

**What it is:** a voice-led reel with no face. The script appears word by word at the top, and one key word per line slams in huge in purple. Under each line sits a simplified, animated UI card (lists tick, bars grow, a cursor clicks, a gauge swings). A visual cut every 2–4 s, ending on a profile card CTA. Modeled on @getripping's "New Claude Plugin 2.0".

**Use it when:** explaining a concept, product or guide where there's no footage of Aki, for example "Own your agent".

**Example:** `reels/own-agent/out/own-agent-final.mp4` (other voice takes: `-adzo`, `-aki-voice`, `-real-voice`, `-automation-hour`). The plan and reference breakdown are in `reels/own-agent/plan.md`, and the reference itself is in `reels/own-agent/ref`.

**Template to copy:** `reels/own-agent` (`gen.py` writes `hf/index.html` and `hf/compositions/s1..s6.html` from the word timings).

## Steps
1. **Script as a table:** line, slam word, UI card under it. About 14 lines for about 50 s. Every claim comes from the source guide or docs.
2. **Voice:** Aki's own read (`vo-real`) or the clone. Transcribe to `vo*/words.json`.
3. **Edit `gen.py`:** the scene list, the slam words and the card per line. Every visible change is keyed to a spoken word. Re-run `python3 gen.py` after any script or timing change.
4. **Preview and render** with the HyperFrames CLI in `hf/` (`npx hyperframes check`, then render).
5. **Sound:** whoosh, posted, punch and slam cues come from the same script.
6. **Cover:** `reels/own-agent/cover/cover.html`.

## Notes
- Whisper splits "step-by-step" and "7pm" into pieces. `gen.py` glues them back, so keep that code.
- The original CTA is "comment AGENT". Only use it once DM automation is live and the guide has a public link.
- It still needs a music bed (open item in INDEX).
