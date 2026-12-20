# Viral playbook: score, pick, hook

Distilled from a December 2026 study of AI-niche short-form across TikTok, Instagram, X, Threads and YouTube Shorts. The full study, with links to every example and the raw data, lives in the Otto workspace at `research/viral-ai-2026-12/REPORT.md`. It isn't in this repo, because it links other creators' posts. Use this guide after Aki gives a topic and before writing the script.

## 1. Score the idea (make at 7+, fast version at 5–6, skip under 5)

| Signal | Points |
|---|---|
| News under 48 hours old, or a topic already moving in today's trend scan | +3 |
| The first 2 seconds can show proof: the thing happening, a result, a number on screen | +3 |
| A share trigger: people forward it to look smart, to warn someone, or because it's funny | +2 |
| A hard number (price, time saved, money made, benchmark) | +2 |
| Aki has a real take or has used it | +2 |
| A save trigger: a list, prompt, repo or framework worth keeping | +1 |
| Fits a format we can make in under 2 hours | +1 |
| Needs more than 75 s to land | −2 |
| Abstract, no concrete takeaway | −3 |
| Would need Aki to pose as a hand-coder or trading beginner, or claim a product Aki hasn't tried | don't make |

Write the score and the reason in the project's `plan.md` or README.

## 2. Pick the format

| Input | Format |
|---|---|
| Launch, same day, Aki has tried it and can show one surprising use | Proof-first reaction (`formats/proof-first-reaction.md`) |
| Launch Aki hasn't tried yet, with official footage | RPN talking head |
| Launch with documents, charts or a new button to point at | Green-screen news |
| Tools, plugins, skills, prompts or repos worth keeping | Save-list (`formats/save-list.md`) |
| A framework or opinion Aki holds | Talking head, or talk to Claude |
| A funny truth about using AI | AI skit (`formats/ai-skit.md`) |
| Two tools head to head | Comparison: same prompt into both, side by side, a winner (build as a proof-first reaction with two panels) |
| Something Aki built that looks impressive | Proof-first reaction with the result first, then "how" |

Mix across a week: about half news (proof-first or RPN), a quarter saves (lists and frameworks), and one skit or reach post. Fear posts ("your privacy is cooked") get the highest share rate, but use them at most once a week and only with real evidence.

## 3. Hook rules (every format)

1. **Frame 0 is proof, not a face.** Open on the thing happening, the result or the number. The photo-title open is still the Instagram cover, but cut to motion within the first second.
2. **Text at frame 0 states the whole premise** in under 8 words, inside the 3:4 crop. Readers should get the joke or the promise before a word is spoken.
3. **Speech lands the claim within 3 seconds.** No name, no greeting, no "so".
4. **Something new every 3–6 seconds:** a cut, a card, a screen or a new example. Not cuts for their own sake: one-take skits and talk-to-Claude bits can run uncut if the dialogue keeps landing.
5. **Verdict words that work right now:** "just killed", "is cooked", "can now", "can't be real", "free for a year". Use them only when true.
6. Banned phrases from the content-system skill still apply ("nobody's talking about", "here's exactly how", "here's what you need to know", "ship").
7. **Check these rules on the finished export,** using the retention gate in `shared/posting-checklist.md`. Rules that pass in the script can fail in the edit.
8. **Sends beat comments for reach.** A reach reel needs a reason to send it to one person ("Send this to the friend who…"). Comment keywords bring leads, not reach.

## 4. Hook templates

| Pattern | Template |
|---|---|
| Capability + live proof | "[Model] can now [verb] [everyday thing]." Frame 0: it happening |
| Verdict | "[Tool] just killed [job or app]." Then the one reason |
| Free + time-bound | "[Company] is giving you [thing] free for [period]." Signup screens as proof |
| Count + contrarian | "Everybody is telling you to use [X]. Most people use the same [5]." |
| Money math | "[Tool] + [tool] = $[number] a [period]", the steps on screen (only with real numbers) |
| POV line | "How [people who do X] sound to me:" |
| Low point → flip | "[Time], my last [thing] got [small number]", then the result |
| Fear stack | "[Thing] is cooked." Then three or four examples, each worse |

## 5. Length and captions

- **Length follows the job.**
  - Reach posts (skits, proof clips): 10–35 s.
  - News and lists: 45–70 s.
  - Over 75 s only with a fear or story hook and something new every 5–6 s.
- **Write the caption for the job.**
  - Reach posts: our standard caption, short lines with a blank line between parts, then five hashtags.
  - Save posts: the full list, prompts or steps in the caption, so people save the post.
- **Comment-keyword CTAs (Instagram only).** Approved for list posts by Aki on 19 Dec 2026, one keyword per post. The comment-to-DM automation must be live before the post asks for comments (`shared/comment-to-dm.md`). Not on TikTok or YouTube.
- **YouTube Shorts get their own title:** a verdict or a promise ("Stop paying for X", "Claude can run Y on autopilot"), not the caption's first line.

## 6. Speed tier (approved 19 Dec 2026)

A launch-day post may skip the full @sirakinb finish (music bed, end card) to go out within hours, if the proof clip, captions, cover and caption are right. Run the rest of `shared/posting-checklist.md` as normal. Make the full RPN version later only if the fast one earns it.

## 7. After posting

- **The weekly scorecard** compares each post with the market median for its format and flags the biggest misses: `research/scorecard/` in the Otto workspace.
- **The daily trend scan** lists what's spiking, with no idea pitches: `research/trend-scan/`.
