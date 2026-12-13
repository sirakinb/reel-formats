"""Call clips: cut vertical clips of the host from a long Zoom recording (speaker view). Guests are never in frame.

  export CALL_SRC=/path/to/zoom-recording.mp4     # the call, 1920x1080 speaker view
  python pipeline.py prep                 work/full.wav, work/words.json (faster-whisper small), work/thumbs.rgb
  python who.py                           who Zoom shows every 0.5 s -> work/who.json, work/host_spans.json
  python pipeline.py plan  <clip>         resolve phrase spans -> word indexes, print the text
  python pipeline.py env   <clip>         RMS envelope around every span edge (seam check)
  python pipeline.py cut   <clip>         splice on silence, trim dead air -> work/<clip>/cut.mov, re-transcribe
  python pipeline.py guard <clip>         check every keep range against non-host runs, dump frames near any overlap
  python card/card.py      [clip]         optional topic card -> work/<clip>/card.png (fin overlays it for 5 s)
  python pipeline.py fin   <clip>         captions + card + voice chain -> out/<clip>.mp4 and out/phone/<clip>-phone.mp4
  python pipeline.py frame0 <clip> <cover.jpg>   put the cover on frame 0 -> out/<clip>-cover0.mp4

Run every command with Python 3.12 through uv (older Pythons reject nested f-strings in copied snippets):
  uv run -q --python 3.12 --with numpy --with librosa --with fonttools --with faster-whisper python pipeline.py ...

Layouts per piece: face (host speaker view, 9:16 crop), screen (cropped share), tile (host's own Zoom tile),
split (screen on top, host tile below). Splices land in real silence with 12 ms fades, span ends sit at the true
acoustic end (never clip a word), pauses over 0.36 s are trimmed, 0.12 s lead, voice -16 LUFS / TP -6, no music,
output is video + audio only (a leftover Zoom data or chapter track made TikTok reject the upload)."""
import json, os, re, subprocess, sys
import numpy as np
import clips_cfg as CFG
from clips_cfg import CLIPS, CAPTION_FIXES, KEEP_CASE, FILLERS, FACE_CROP, TILE_CROP

SRC = os.path.abspath(os.environ["CALL_SRC"]) if os.environ.get("CALL_SRC") else None
os.chdir(os.path.dirname(os.path.abspath(__file__)))          # work/, out/ and fonts/ live next to this file
W = []                                                        # source words, loaded in main (prep makes them)
FADE, LEAD, SR = 0.012, 0.12, 16000
SPLIT_TILE = getattr(CFG, "SPLIT_TILE_CROP", TILE_CROP)       # host tile crop used by the split layout
CLEAN = ["-dn", "-map_chapters", "-1", "-map_metadata", "-1"]  # no data, chapter or metadata tracks in any output
_AUDIO = None
_AOFF = None


def need_src():
    if not SRC: raise SystemExit("set CALL_SRC to the call recording, e.g. export CALL_SRC=~/Movies/call.mp4")


def aoff():
    """Audio stream start time. Word times are relative to it; add it to get source video time."""
    global _AOFF
    if _AOFF is None:
        need_src()
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries", "stream=start_time",
                            "-of", "csv=p=0", SRC], capture_output=True, text=True).stdout.strip()
        _AOFF = float(r or 0)
    return _AOFF


def audio():
    global _AUDIO
    if _AUDIO is None:
        import librosa
        _AUDIO, _ = librosa.load("work/full.wav", sr=SR, mono=True)
    return _AUDIO


def transcribe(media, out):
    """faster-whisper small with word times -> [{w, s, e}]. Returns the segment text."""
    from faster_whisper import WhisperModel
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", media, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         check=True, capture_output=True).stdout
    segs, _ = WhisperModel("small", device="cpu", compute_type="int8").transcribe(np.frombuffer(raw, np.float32),
                                                                                  word_timestamps=True)
    words, lines = [], []
    for s in segs:
        lines.append(f"[{s.start:7.2f}-{s.end:7.2f}] {s.text.strip()}")
        words += [{"w": w.word.strip(), "s": round(w.start, 2), "e": round(w.end, 2)} for w in s.words]
    json.dump(words, open(out, "w"), indent=0)
    return "\n".join(lines)


def norm(w): return re.sub(r"[^\w']", "", w).lower()


def find(phrase, after, end=False):
    toks = [norm(t) for t in phrase.split()]
    for i in range(len(W) - len(toks) + 1):
        if W[i]["s"] < after: continue
        if [norm(W[i + k]["w"]) for k in range(len(toks))] == toks:
            return i + len(toks) - 1 if end else i
    raise SystemExit(f"phrase not found after {after}: {phrase!r}")


def resolve(clip):
    spans = []
    for sp in clip["spans"]:
        a = find(sp[0], sp[2]); b = find(sp[1], W[a]["s"], end=True)
        spans.append((a, b))
    return spans


def db(seg): return 20 * np.log10(float(np.sqrt(np.mean(seg ** 2))) + 1e-9)
def win(t0, t1): y = audio(); return y[max(0, int(t0 * SR)):int(t1 * SR)]


def quiet_runs(lo, hi, thr, min_len):
    """Runs of 10 ms frames below thr dB, as (start, end) seconds, at least min_len long."""
    y = win(lo, hi); fl = int(0.01 * SR); runs = []; r0 = None
    for k in range(0, len(y) - fl + 1, fl):
        t = lo + k / SR
        if db(y[k:k + fl]) < thr:
            if r0 is None: r0 = t
        else:
            if r0 is not None and t - r0 >= min_len: runs.append((r0, t))
            r0 = None
    if r0 is not None and lo + len(y) / SR - r0 >= min_len: runs.append((r0, lo + len(y) / SR))
    return runs


def gap_start(a, thr):
    """Cut point in the real silence just before word a (Whisper labels drift, so search a window)."""
    s = W[a]["s"]
    runs = [r for r in quiet_runs(s - 0.6, s + 0.25, thr, 0.03) if r[0] <= s + 0.2]
    if not runs: return s - 0.03
    r = min(runs, key=lambda r: abs(r[1] - s))      # gap whose end is nearest the label start
    return max(r[0], r[1] - 0.04)


def gap_end(b, thr, last=False):
    """Cut point in the first real silence after word b, keeping its unvoiced tail."""
    e = W[b]["e"]; nxt = W[b + 1]["e"] if b + 1 < len(W) else e + 1
    runs = [r for r in quiet_runs(W[b]["s"] + 0.08, max(nxt, e + 0.4), thr, 0.06) if r[0] >= e - 0.12]
    if not runs: return e + 0.1
    r = runs[0]
    return min(r[1], r[0] + (0.12 if last else 0.05))


def span_times(clip, spans):
    speech = np.concatenate([win(W[a]["s"], W[b]["e"]) for a, b in spans])
    floor = db(speech) - 9
    ov = clip.get("override", {})                  # '<n>s' / '<n>e': numeric seam times you verified by ear
    times = []
    for n, (a, b) in enumerate(spans):
        ss = gap_start(a, floor - 6)
        to = gap_end(b, floor - 6, last=(n == len(spans) - 1))
        ss = ov.get(f"{n}s", ss); to = ov.get(f"{n}e", to)
        times.append([round(ss, 3), round(to, 3)])
    return times, floor


TILE_Y = 1140                         # split layout: host tile 1080x540, ends at the 240 px safe line


def layout_chain(rule):
    """(ffmpeg chain making a 1080x1920 frame, caption pill top, video time shift) for a layout rule."""
    kind = rule[1]; p = rule[2] if len(rule) > 2 else {}
    if kind == "face":                      # host speaker view: 9:16 crop around the face
        x, y, w, h = p.get("crop", FACE_CROP)
        return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos", 1400, p.get("shift", 0.0)
    if kind == "screen":                    # cropped screen share (never includes the Zoom thumbnails)
        x, y, w, h = p["crop"]; oh = round(h * 1080 / w / 2) * 2
        top = max(240, round((1920 - oh - 140) / 2))
        return (f"crop={w}:{h}:{x}:{y},scale=1080:{oh}:flags=lanczos,pad=1080:1920:0:{top}:black",
                top + oh + 40, p.get("shift", 0.0))
    if kind == "tile":                      # host's own Zoom tile, name label cropped off, under a title
        x, y, w, h = p.get("crop", TILE_CROP); oh = round(h * 1080 / w / 2) * 2
        return (f"crop={w}:{h}:{x}:{y},scale=1080:{oh}:flags=lanczos,unsharp=5:5:0.4,pad=1080:1920:0:640:black",
                640 + oh - 300, p.get("shift", 0.0))
    raise ValueError(kind)


def rule_for(rules, a): return [r for r in rules if r[0] <= a + 0.3][-1]


def cmd_prep():
    need_src(); os.makedirs("work", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-vn", "-ac", "1", "-ar", str(SR), "work/full.wav"],
                   check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-an", "-vf", "fps=2,scale=64:36", "-f", "rawvideo",
                    "-pix_fmt", "rgb24", "work/thumbs.rgb"], check=True)
    open("work/transcript.txt", "w").write(transcribe("work/full.wav", "work/words.json"))
    print(f"prep: {len(json.load(open('work/words.json')))} words -> work/words.json, work/transcript.txt, work/thumbs.rgb")


def cmd_plan(cid):
    clip = CLIPS[cid]; spans = resolve(clip); tot = 0
    for n, (a, b) in enumerate(spans):
        d = W[b]["e"] - W[a]["s"]; tot += d
        print(f"[{n}] {a}-{b} {W[a]['s']:.2f}-{W[b]['e']:.2f} ({d:.1f}s): " + " ".join(W[i]["w"] for i in range(a, b + 1)))
    print(f"~{tot:.0f}s before dead-air trim")


def cmd_env(cid):
    clip = CLIPS[cid]; spans = resolve(clip); times, floor = span_times(clip, spans)
    print(f"floor {floor:.1f} dB")
    for n, ((a, b), (ss, to)) in enumerate(zip(spans, times)):
        for label, t, wi in (("start", ss, a), ("end", to, b)):
            ctx = " ".join(W[i]["w"] for i in range(max(0, wi - 2), min(len(W), wi + 3)))
            env = " ".join(f"{t + k * 0.04:.2f}:{db(win(t + k * 0.04, t + k * 0.04 + 0.04)):.0f}" for k in range(-8, 9))
            print(f"[{n}] {label} @ {t:.3f}  ({ctx})\n    {env}")


def cmd_cut(cid):
    need_src()
    clip = CLIPS[cid]; spans = resolve(clip); times, floor = span_times(clip, spans)
    keep = []
    for ss, to in times:                    # split each span on true silences over 0.36 s, keeping 0.10 / 0.08 s of air
        y = win(ss, to); fl = int(0.02 * SR)
        quiet = [db(y[k:k + fl]) < floor - 6 for k in range(0, len(y) - fl, fl)]
        cur = ss; k = 0
        while k < len(quiet):
            if quiet[k]:
                j = k
                while j < len(quiet) and quiet[j]: j += 1
                q0, q1 = ss + k * 0.02, ss + j * 0.02
                if q1 - q0 > 0.36 and k > 0 and j < len(quiet):
                    keep.append([cur, q0 + 0.10]); cur = q1 - 0.08
                k = j
            else:
                k += 1
        keep.append([cur, to])
    keep[0][0] -= LEAD
    d = f"work/{cid}"; os.makedirs(d, exist_ok=True)
    fc = []; ins = ""; modes = []; acc = 0.0; off = aoff()
    rules = sorted(clip["layout"], key=lambda r: r[0])
    for n, (a, b) in enumerate(keep):
        dur = b - a
        af = f"afade=t=in:st=0:d={FADE},afade=t=out:st={dur - FADE:.4f}:d={FADE}"
        if n == 0: af = f"volume=enable='lt(t,{LEAD})':volume=0," + af
        A, B = a + off, b + off             # word times are relative to the audio stream start
        rule = rule_for(rules, a)
        if rule[1] == "split":              # screen on top (may be re-timed), host's own tile below, lip-synced
            p = rule[2]; x, y, w, h = p["crop"]; vshift = p.get("shift", 0.0)
            sw, sh = (1080, round(h * 1080 / w)) if h * 1080 / w <= 900 else (round(w * 900 / h), 900)
            sw, sh = sw // 2 * 2, sh // 2 * 2; sy = 200 + (920 - sh) // 2; top = TILE_Y + 24
            boxes = p.get("blur", [])       # source-pixel boxes to blur (names, ids on the shared screen)
            split = f",split={len(boxes) + 1}[c{n}]" + "".join(f"[r{n}_{k}]" for k in range(len(boxes))) if boxes else f"[c{n}]"
            fc.append(f"[0:v]trim=start={A + vshift:.4f}:end={B + vshift:.4f},setpts=PTS-STARTPTS,crop={w}:{h}:{x}:{y}" + split)
            cur = f"c{n}"
            for k, (bx, by, bw, bh) in enumerate(boxes):
                fc.append(f"[r{n}_{k}]crop={bw}:{bh}:{bx - x}:{by - y},gblur=sigma=12[b{n}_{k}]")
                fc.append(f"[{cur}][b{n}_{k}]overlay={bx - x}:{by - y}[o{n}_{k}]"); cur = f"o{n}_{k}"
            fc.append(f"[{cur}]scale={sw}:{sh}:flags=lanczos,pad=1080:1920:{(1080 - sw) // 2}:{sy}:black[s{n}]")
            tx, ty, tw, th = p.get("tile", SPLIT_TILE)
            fc.append(f"[0:v]trim=start={A:.4f}:end={B:.4f},setpts=PTS-STARTPTS,crop={tw}:{th}:{tx}:{ty},"
                      f"scale=1080:540:flags=lanczos,unsharp=5:5:0.5[t{n}]")
            fc.append(f"[s{n}][t{n}]overlay=0:{TILE_Y},fps=30,setsar=1[v{n}]")
        else:
            lay, top, vshift = layout_chain(rule)
            fc.append(f"[0:v]trim=start={A + vshift:.4f}:end={B + vshift:.4f},setpts=PTS-STARTPTS,{lay},fps=30,setsar=1[v{n}]")
        fc.append(f"[0:a]atrim=start={A:.4f}:end={B:.4f},asetpts=PTS-STARTPTS,{af}[a{n}]")
        ins += f"[v{n}][a{n}]"
        modes.append([round(acc, 3), round(acc + dur, 3), rule[1], top]); acc += dur
    json.dump({"spans": times, "keep": keep, "modes": modes}, open(f"{d}/spans_time.json", "w"), indent=1)
    fc.append(f"{ins}concat=n={len(keep)}:v=1:a=1[v][a]")
    open(f"{d}/cut.fc", "w").write(";\n".join(fc))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", SRC, "-filter_complex_script", f"{d}/cut.fc",
                    "-map", "[v]", "-map", "[a]", "-r", "30", "-c:v", "libx264", "-crf", "12", "-preset", "fast",
                    "-c:a", "pcm_s16le", "-ar", "48000", *CLEAN, f"{d}/cut.mov"], check=True)
    txt = transcribe(f"{d}/cut.mov", f"{d}/cut_words.json")
    print(f"{cid}: {len(keep)} pieces, {sum(b - a for a, b in keep):.1f}s\n{txt}")


def cmd_guard(cid):
    """Every face piece must sit inside a stretch where Zoom shows the host. who.json has 0.5 s resolution,
    so anything within 0.5 s of a non-host run is flagged and frames are dumped every 0.1 s to look at."""
    need_src(); clip = CLIPS[cid]; d = f"work/{cid}"; off = aoff(); bad = 0
    keep = json.load(open(f"{d}/spans_time.json"))["keep"]
    runs = [r for r in json.load(open("work/who.json")) if r[0] != "host"]
    rules = sorted(clip["layout"], key=lambda r: r[0])
    for a, b in keep:
        rule = rule_for(rules, a)
        if rule[1] != "face": continue      # screen / tile / split crops never include the speaker view
        sh = rule[2].get("shift", 0.0) if len(rule) > 2 else 0.0
        v0, v1 = a + off + sh, b + off + sh
        for who, s, e in runs:
            if s < v1 + 0.5 and e > v0 - 0.5:
                bad += 1
                print(f"  keep {a:.2f}-{b:.2f} (video {v0:.2f}-{v1:.2f}) is near {who} {s:.1f}-{e:.1f}")
                t0, t1 = sorted((max(v0, s) - 0.3, min(v1, e) + 0.3))
                os.makedirs(f"{d}/guard", exist_ok=True)
                for k in range(min(30, int((t1 - t0) / 0.1) + 1)):
                    t = t0 + k * 0.1
                    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{t:.2f}", "-i", SRC, "-frames:v", "1",
                                    "-vf", "scale=480:-2", f"{d}/guard/g{t:.2f}.jpg"], check=True)
    print(f"{cid}: {len(keep)} keep ranges, " + (f"{bad} near a non-host run: look at {d}/guard, then trim the span "
          "or add a layout rule with a small 'shift'" if bad else "all clear"))


def caption_words(cid, clip):
    Wc = json.load(open(f"work/{cid}/cut_words.json"))
    toks = []
    for i, w in enumerate(Wc):
        if i in clip.get("drop", ()): continue
        raw = w["w"]; core = re.sub(r"[^\w'$%.]", "", raw).strip(".")
        if not core: continue
        toks.append(dict(t=core.lower(), o=core, s=w["s"], e=w["e"], brk=bool(re.search(r"[.,?!]$", raw))))
    toks[0]["s"] = max(toks[0]["s"], LEAD)
    # multi-word fixes (proper nouns, mishears, split numbers), longest first. Keys are lowercased cut tokens;
    # values split on " " only, so a no-break space ( ) keeps "Opus 4.8" in one caption token.
    fixes = sorted(list(CAPTION_FIXES.items()) + list(clip.get("fixes", {}).items()), key=lambda kv: -len(kv[0].split()))
    for src, dst in fixes:
        pat = src.lower().split(); i = 0
        while i <= len(toks) - len(pat):
            if [t["t"] for t in toks[i:i + len(pat)]] == pat:
                s0, e0, br = toks[i]["s"], toks[i + len(pat) - 1]["e"], toks[i + len(pat) - 1]["brk"]
                parts = dst.split(" ") if dst else [""]
                step = (e0 - s0) / len(parts)
                new = []
                for k, w_ in enumerate(parts):
                    b_ = bool(re.search(r"[.,?!]$", w_)) or (k == len(parts) - 1 and br)
                    w2 = re.sub(r"[,.]$", "", w_) if k < len(parts) - 1 else w_.rstrip(",.")
                    new.append(dict(toks[i], t=w2, o=w2, s=s0 + k * step, e=s0 + (k + 1) * step, brk=b_))
                toks[i:i + len(pat)] = new
                i += len(parts) - 1
            i += 1
    toks = [t for t in toks if t["t"]]                      # a fix mapped to "" deletes the words
    for f in sorted(FILLERS, key=lambda x: -len(x.split())):
        pat = f.split(); i = 0
        while i <= len(toks) - len(pat):
            if [t["t"] for t in toks[i:i + len(pat)]] == pat:
                if i > 0: toks[i - 1]["brk"] = toks[i - 1]["brk"] or toks[i + len(pat) - 1]["brk"]
                del toks[i:i + len(pat)]
            else:
                i += 1
    i = 1
    while i < len(toks):                                   # collapse stutters "I I", "the the"
        if toks[i]["t"] == toks[i - 1]["t"] and toks[i]["t"] not in ("that",):
            toks[i - 1]["e"] = toks[i]["e"]; del toks[i]
        else:
            i += 1
    kc = {k.lower(): k for k in KEEP_CASE}
    emph = {e.lower() for e in clip.get("emph", ())}
    for t in toks:
        if t["t"] in kc: t["t"] = kc[t["t"]]
        elif re.fullmatch(r"i('m|'ll|'ve|'d)?", t["t"]): t["t"] = "I" + t["t"][1:]
        if t["t"] != t["t"].lower() or t["o"].lower() != t["t"]: t["o"] = t["t"]   # proper nouns and fixes win
        t["emph"] = t["t"].lower() in emph
    return toks


def ts(t):
    return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"


# Caption look: Geist Bold 60 px in a rounded black pill (80% black, radius 14, padding 10x26), the spoken word
# in #c084fc, chunks of up to 3 words / 17 characters, pill top set per layout (face: y1400).
EM, LS, PADX, PADY, RAD = 60, -1, 26, 10, 14
LINE = EM * 1.3                       # CSS line-height normal for Geist (hhea 1005+295)
FS = EM * (1088 + 262) / 1000         # libass sizes by win ascent+descent
PILL_H = LINE + 2 * PADY
_GLYPH = {}


def text_w(txt):
    if not _GLYPH:
        from fontTools.ttLib import TTFont
        f = TTFont("fonts/Geist-Bold.ttf"); _GLYPH["cm"], _GLYPH["hm"] = f.getBestCmap(), f["hmtx"]
    cm, hm = _GLYPH["cm"], _GLYPH["hm"]
    return sum(hm[cm.get(ord(ch), cm[ord("?")])][0] for ch in txt) * EM / 1000 + LS * len(txt)


def pill(x0, y0, w, h, r=RAD):
    k = r * 0.4477
    return (f"m {x0 + r} {y0} l {x0 + w - r} {y0} b {x0 + w - k} {y0} {x0 + w} {y0 + k} {x0 + w} {y0 + r} "
            f"l {x0 + w} {y0 + h - r} b {x0 + w} {y0 + h - k} {x0 + w - k} {y0 + h} {x0 + w - r} {y0 + h} "
            f"l {x0 + r} {y0 + h} b {x0 + k} {y0 + h} {x0} {y0 + h - k} {x0} {y0 + h - r} "
            f"l {x0} {y0 + r} b {x0} {y0 + k} {x0 + k} {y0} {x0 + r} {y0}")


def disp(w): return re.sub(r"[,.]$", "", w["o"])


def cmd_fin(cid):
    clip = CLIPS[cid]; d = f"work/{cid}"
    toks = caption_words(cid, clip)
    END = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                                f"{d}/cut.mov"], capture_output=True, text=True).stdout)
    modes = json.load(open(f"{d}/spans_time.json"))["modes"]
    chunks, cur = [], []
    for k, w in enumerate(toks):
        cur.append(w)
        chars = sum(len(disp(x)) + 1 for x in cur)
        if w["brk"] or len(cur) >= 3 or chars > 17 or k == len(toks) - 1:
            chunks.append(cur); cur = []
    ev = []
    for n, c in enumerate(chunks):
        st = max(LEAD, c[0]["s"] - 0.05); nxt = chunks[n + 1][0]["s"] - 0.05 if n + 1 < len(chunks) else END
        en = min(nxt if nxt - c[-1]["e"] < 1.0 else c[-1]["e"] + 0.2, END)
        words = [disp(w) for w in c]
        tw = text_w(" ".join(words)); pw = round(tw + 2 * PADX); x0 = round(540 - pw / 2)
        top = next((m[3] for m in modes if m[0] <= c[0]["s"] < m[1]), modes[-1][3])
        ev.append(f"Dialogue: 0,{ts(st)},{ts(en)},Pill,,0,0,0,,{{\\an7\\pos(0,0)\\p1}}{pill(x0, top, pw, round(PILL_H))}{{\\p0}}")
        cuts = sorted({st, en, *[w["s"] for w in c if st < w["s"] < en], *[w["e"] + 0.05 for w in c if st < w["e"] + 0.05 < en]})
        for a, b in zip(cuts, cuts[1:]):
            if b - a < 0.01: continue
            m = (a + b) / 2
            on = next((i for i, w in enumerate(c) if w["s"] <= m < w["e"] + 0.05), None)
            body = " ".join((r"{\c&HFC84C0&}" + t + r"{\c&HFAFAFA&}") if i == on else t for i, t in enumerate(words))
            ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},Cap,,0,0,0,,{{\\an5\\pos(540,{top + PILL_H / 2:.0f})}}{body}")
    if clip.get("title"):                   # tile clips carry the hook as a fixed title above the tile
        t = clip["title"].replace("[", r"{\c&HFF527C&}").replace("]", r"{\c&HFAFAFA&}")
        ev.insert(0, f"Dialogue: 2,{ts(0)},{ts(END)},Title,,0,0,0,,{{\\an2\\q0\\pos(540,600)}}{t}")
    ass = ("[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\nScaledBorderAndShadow: yes\n\n"
           "[V4+ Styles]\nFormat: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, "
           "Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding\n"
           f"Style: Cap,Geist Bold,{FS:.1f},&H00FAFAFA,&H00FAFAFA,&H00000000,&H00000000,0,0,0,0,100,100,{LS},0,1,0,0,5,0,0,0,1\n"
           "Style: Title,Geist ExtraBold,95,&H00FAFAFA,&H00FAFAFA,&H00000000,&H00000000,0,0,0,0,100,100,-3,0,1,0,0,2,70,70,0,1\n"
           "Style: Pill,Geist Bold,20,&H33000000,&H33000000,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,7,0,0,0,1\n\n"
           "[Events]\nFormat: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text\n" + "\n".join(ev) + "\n")
    open(f"{d}/captions.ass", "w").write(ass)
    open(f"{d}/captions.txt", "w").write(" / ".join(" ".join(disp(w) for w in c) for c in chunks))
    cpng, SHOW = f"{d}/card.png", 5.0      # topic card from card/card.py, held 5 s with a 0.25 s fade
    if os.path.exists(cpng):
        fc = (f"[0:v]subtitles={d}/captions.ass:fontsdir=fonts[vs];"
              f"[1:v]format=rgba,fade=out:st={SHOW - 0.25}:d=0.25:alpha=1[cd];"
              f"[vs][cd]overlay=0:0:eof_action=pass:enable='lt(t,{SHOW})'[v];")
        cin = ["-loop", "1", "-t", str(SHOW), "-framerate", "30", "-i", cpng]
    else:
        fc = f"[0:v]subtitles={d}/captions.ass:fontsdir=fonts[v];"
        cin = []
    fc += "[0:a]highpass=f=80,volume=1.2,loudnorm=I=-16:LRA=11:TP=-6,aresample=48000[aout]"
    os.makedirs("out/phone", exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"{d}/cut.mov", *cin, "-filter_complex", fc, "-map", "[v]",
                    "-map", "[aout]", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", *CLEAN, "-movflags", "+faststart", f"out/{cid}.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"out/{cid}.mp4", "-vf", "scale=720:-2", "-c:v", "libx264",
                    "-crf", "23", "-preset", "fast", "-c:a", "aac", "-b:a", "128k", *CLEAN, f"out/phone/{cid}-phone.mp4"],
                   check=True)
    print(f"{cid}: {len(chunks)} captions, {END:.1f}s -> out/{cid}.mp4")


def cmd_frame0(cid, cover):
    """Put the cover on frame 0 (TikTok, Threads and X show frame 0), video + audio only."""
    out = f"out/{cid}-cover0.mp4"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", f"out/{cid}.mp4", "-i", os.path.abspath(cover),
                    "-filter_complex", "[1:v]scale=1080:1920[c];[0:v][c]overlay=0:0:enable='eq(n,0)',format=yuv420p[v]",
                    "-map", "[v]", "-map", "0:a:0", "-c:v", "libx264", "-crf", "16", "-preset", "slow", "-c:a", "copy",
                    *CLEAN, "-movflags", "+faststart", out], check=True)
    print(f"{cid}: cover on frame 0 -> {out}")


if __name__ == "__main__":
    cmds = {"prep": cmd_prep, "plan": cmd_plan, "env": cmd_env, "cut": cmd_cut, "guard": cmd_guard, "fin": cmd_fin,
            "frame0": cmd_frame0}
    if len(sys.argv) < 2 or sys.argv[1] not in cmds: raise SystemExit(__doc__)
    if sys.argv[1] != "prep": W[:] = json.load(open("work/words.json"))
    cmds[sys.argv[1]](*sys.argv[2:])
