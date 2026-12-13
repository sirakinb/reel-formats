"""Example config. Copy to clips_cfg.py and fill it in for your call.

spans  = (start phrase, end phrase, search-from seconds): consecutive words as they appear in work/words.json
         (case and punctuation are ignored). Spans play in order; each must sit inside a host stretch
         (work/host_spans.json) so no guest is ever in frame.
layout = (from source second, kind[, params]); kinds: face, screen, tile, split (see pipeline.layout_chain).
         A face rule with {"shift": 0.16} shows the picture 0.16 s later than the audio: use it when Zoom still
         shows a guest for a few frames at a join.
card   = (topic line, subtext) for card/card.py. No kicker tags.
fixes  = caption fixes for this clip, keyed on lowercased tokens from work/<clip>/cut_words.json.
override = {"<n>s" / "<n>e": seconds} to pin a seam you verified by ear when Whisper's labels drift."""

KEEP_CASE = ["I", "AI", "Claude", "Anthropic", "OpenAI", "ChatGPT", "GPT", "Google", "Gemini", "MCP", "Zoom"]
CAPTION_FIXES = {"cloud code": "Claude Code", "claw": "Claude", "chat gbt": "ChatGPT", "open ai": "OpenAI"}
FILLERS = ["you know", "um", "uh", "kind of like", "sort of like"]

FACE_CROP = (740, 0, 608, 1080)       # x, y, w, h: a 9:16 window around the host's face in 1920x1080 speaker view
TILE_CROP = FACE_CROP                 # tile layout default crop
SPLIT_TILE_CROP = (300, 150, 2390, 2)  # split layout: the host's own Zoom tile in a gallery/share recording

# who.py: source seconds where Zoom's speaker view clearly shows each person. Guests stay anonymous here.
WHO_REFS = {"host": [220, 300, 800, 900, 1200, 1900], "guest_a": [1500, 1800, 2100], "guest_b": [600, 3000]}

NB = " "   # no-break space: Whisper splits "4.8" into "4" ".8"; rejoin it so a caption never splits name from version

CLIPS = {
    "example-new-model": dict(
        spans=[("first words of the stretch", "last words of the payoff", 1200)],
        layout=[(0, "face")],
        card=("Topic Line Here", "One Short Supporting Line"),
        fixes={"model 4 8": f"Model{NB}4.8", "mis heard word": "Misheard"}),
    "example-two-pieces": dict(
        spans=[("opening sentence of the setup", "end of the setup", 2200),
               ("start of the payoff sentence", "end of the payoff", 2238)],
        layout=[(0, "face"), (2237.0, "face", {"shift": 0.16}), (2239.0, "face")],
        card=("Second Topic Line", "Another Short Line"),
        fixes={"product 2 5": f"Product{NB}2.5"}),
}
