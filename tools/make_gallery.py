"""Rebuild gallery/NN-<format>.jpg: one sheet per format with frame strips, a "built with" line per example, and covers.
    python3 tools/make_gallery.py   (run from the repo root; needs Pillow)"""
import os
from PIL import Image, ImageDraw, ImageFont

F = "/Library/Fonts/Arial Unicode.ttf"
big, mid, sm, tiny = (ImageFont.truetype(F, s) for s in (44, 26, 24, 21))
FMT = [
    ("talking-head", "Talking head", "Aki on camera, the layout switches every beat, real logos and UI", [
        ("gif26", "GPT Image 2.6", "iPhone footage · faster-whisper · Remotion · screenshots + launch clips · cut ticks"),
        ("cloudflare", "Cloudflare security skill", "iPhone footage · faster-whisper · Remotion · synthesized security sound pack"),
        ("upsy", "Upsy", "iPhone footage · faster-whisper · Remotion · Upsy screen captures")]),
    ("faceless-explainer", "Faceless explainer", "Voice-led, kinetic purple words over animated UI cards", [
        ("own-agent", "Own Your Agent", "Aki's recorded voice · faster-whisper · HyperFrames (Python writes the scenes)")]),
    ("reference-remake", "Reference remake", "A PostSocial version of a reel that works, matching its look and sound", [
        ("trial-reels", "Claude can now post trial reels", "Apify · demucs · ElevenLabs Aki clone · HyperFrames · synthesized sound pack"),
        ("chatgpt-instagram", "ChatGPT can now run your Instagram", "Same as trial reels + Three.js 3D opening inside HyperFrames")]),
    ("3d-brand-explainer", "3D brand explainer", "A cinematic 2:1 film (top), then a 9:16 cut", [
        ("skills-vertical", "Why AI wants the rules in your head", "HyperFrames 3D Brand Explainer template · ElevenLabs Aki clone · HyperFrames 9:16 cut")]),
    ("avatar-influencer", "Avatar influencer", "Human Adzo as a selfie-style creator", [
        ("adzo-influencer", "Human Adzo influencer", "ElevenLabs Adzo voice · HeyGen avatar (via HyperFrames) · HyperFrames pop-ups")]),
    ("fighter", "Fighter", "The PostSocial icon fights a chore; icons get KO'd and stamped POSTED", [
        ("fighter1", "Fighter reel 1: Claude vs 8 apps", "Gemini TTS (Puck) · faster-whisper · Remotion · ffmpeg sound effects"),
        ("fighter2", "Fighter 2", "ElevenLabs Liam · faster-whisper · Remotion")]),
    ("adzo-series", "Adzo series", "Pixel Adzo episodes", [
        ("ep1-round2", "Ep1 Round 2", "ElevenLabs Adzo voice · Remotion · poses made with fal nano-banana"),
        ("ep2-ask-adzo", "Ep2 Ask Adzo", "ElevenLabs Adzo voice · Remotion"),
        ("ep3-day-in-life", "Ep3 Day in the Life", "ElevenLabs Adzo voice · Remotion")]),
    ("playbook", "Playbook", "Animated PostSocial explainers, no mascot", [
        ("team", "Team", "ElevenLabs Liam · Remotion · real postsocial.xyz screenshots"),
        ("counter", "Counter", "ElevenLabs Liam · Remotion"),
        ("news", "News reaction", "ElevenLabs Liam · Remotion · real headline + docs screenshots"),
        ("listicle", "Listicle", "ElevenLabs Liam · Remotion · real product demo clips")]),
    ("ai-video", "AI video (paused)", "AI-generated shots of Aki with overlays", [
        ("chase", "Chase", "fal Kling 4 shots · Remotion overlays"),
        ("hoops", "Hoops", "fal Kling 4 shot · Remotion overlays"),
        ("recast", "Recast", "fal Kling motion control · Remotion overlays")]),
    ("launch-carousel", "Launch carousel (TikTok)", "Lab launch or contrarian hook, how-to middle, PostSocial at the end", [
        ("winner-duet", "Anthropic just launched Claude Duet: 1,331 plays, 36 saves", "Our winning post (Otto research/references/tiktok-winners)"),
        ("winner-terrible", "Claude is terrible at social media: 1,161 plays, 56 saves, 15 shares", "Our winning post"),
        ("winner-stop", "Stop posting by hand: 1,058 plays", "Our winning post"),
        ("template-claude-duet", "Template output, Anthropic theme", "reels/carousels/gen.py · HTML slides · headless Chrome"),
        ("template-chatgpt", "Template output, OpenAI theme", "reels/carousels/gen.py · HTML slides · headless Chrome")]),
    ("rpn-talking-head", "RPN talking head", "Official footage on top, Aki below, photo-title open, music bed, end card", [
        ("frames", "The best AI agent I've used", "Zoom take · audio-snapped cuts · depth cutout · Grok Bot film b-roll · Remotion · origins.mp3 bed"),
        ("grok-build", "Cursor is now Grok Build", "Zoom take · public-domain Elon photo open · Remotion · close.mp3 bed")]),
    ("green-screen-news", "Green-screen news", "Aki cut out in front of the real source pages", [
        ("frames", "23-hour trading starts today", "iPhone take · Apple Vision cutout · NYSE/Nasdaq captures · Remotion · finish.sh (Buffett open, aftermath.mp3, end card)")]),
]
W, PAD = 1296, 30
os.makedirs("gallery", exist_ok=True)
for i, (d, title, sub, items) in enumerate(FMT, 1):
    strips = [(Image.open(f"examples/{d}/{n}.jpg").convert("RGB"), lab, how) for n, lab, how in items]
    cims = [Image.open(f"examples/{d}/{c}").convert("RGB") for c in sorted(os.listdir(f"examples/{d}")) if c.startswith("cover-")]
    extra = [Image.open(f"examples/{d}/draft-2x1.jpg").convert("RGB")] if d == "3d-brand-explainer" else []
    H = PAD + 100 + PAD + sum(int(e.height * W / e.width) + 20 for e in extra)
    H += sum(70 + int(s.height * W / s.width) + 24 for s, _, _ in strips) + (36 + 300 + PAD if cims else 0)
    img = Image.new("RGB", (W, H), "black"); dr = ImageDraw.Draw(img); y = PAD
    dr.text((PAD, y), f"{i}. {title}", font=big, fill="#fafafa"); y += 60
    dr.text((PAD, y), sub, font=mid, fill="#c084fc"); y += 40 + PAD
    for e in extra:
        e = e.resize((W, int(e.height * W / e.width))); img.paste(e, (0, y)); y += e.height + 20
    for s, lab, how in strips:
        dr.text((PAD, y), lab, font=sm, fill="#fafafa"); y += 34
        dr.text((PAD, y), "Built with: " + how, font=tiny, fill="#c084fc"); y += 36
        s = s.resize((W, int(s.height * W / s.width))); img.paste(s, (0, y)); y += s.height + 24
    if cims:
        dr.text((PAD, y), "COVERS", font=sm, fill="#999999"); y += 36; x = PAD
        for c in cims:
            c = c.resize((int(c.width * 300 / c.height), 300)); img.paste(c, (x, y)); x += c.width + 16
    img.save(f"gallery/{i:02d}-{d}.jpg", quality=85)
print("gallery rebuilt")
