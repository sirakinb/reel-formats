"""Full-bleed 9:16 cover from one smiling speaker-view frame of the host.

The frame is cropped to 4:5 around the face and scaled so the face sits smaller and higher, over a blurred copy of
itself. A soft dark fade covers the bottom, and a Bebas Neue uppercase headline sits BELOW the face (never over the
mouth), with the accent phrase in Pentridge purple #7c52ff. No kicker tags. Everything stays inside y240-1680.

Find the frame first: pull a frame every few seconds inside work/host_spans.json, look at a contact sheet, pick a
warm, smiling one with the eyes open.

  CALL_SRC=/path/to/call.mp4 python3 cover/make_full_cover.py <source second> <crop x> "LINE ONE|LINE [TWO]" <name>
  -> cover/<name>.png and out/covers/<name>.jpg
<crop x> is the left edge of an 864 px wide window in the 1920x1080 frame (start from FACE_CROP x minus 128).
Needs ffmpeg and Google Chrome (set CHROME to its binary if it isn't in /Applications)."""
import os, shutil, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
CHROME = os.environ.get("CHROME", "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome")
if len(sys.argv) < 5 or not os.environ.get("CALL_SRC"): raise SystemExit(__doc__)
SRC = os.path.abspath(os.environ["CALL_SRC"])
sec, cx, lines, name = sys.argv[1], int(sys.argv[2]), sys.argv[3].split("|"), sys.argv[4]
shutil.copy(f"{ROOT}/fonts/BebasNeue-Regular.ttf", f"{HERE}/BebasNeue-Regular.ttf")   # Chrome loads it next to the HTML
face = f"full-{name}.png"
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", sec, "-i", SRC, "-frames:v", "1",
                "-vf", f"crop=864:1080:{cx}:0,scale=1152:1440:flags=lanczos,unsharp=5:5:0.5,eq=contrast=1.04:saturation=1.08",
                f"{HERE}/{face}"], check=True)
head = "".join("<div>" + l.replace("[", "<span class=v>").replace("]", "</span>") + "</div>" for l in lines)
css = """@font-face{font-family:Bebas;src:url(BebasNeue-Regular.ttf)}*{margin:0;padding:0}
body{width:1080px;height:1920px;position:relative;overflow:hidden;background:#000}
img{position:absolute;left:-36px;top:120px;width:1152px;height:1440px}
.bg{position:absolute;inset:-80px;background:url(FACE) center 20%/cover;filter:blur(40px) brightness(.45)}
.sh{position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.35) 0%,rgba(0,0,0,0) 12%,rgba(0,0,0,0) 56%,rgba(0,0,0,.7) 70%,rgba(0,0,0,.92) 80%,#000 100%)}
.t{position:absolute;left:36px;right:36px;top:1335px;text-align:center;font-family:Bebas;color:#fff;text-shadow:0 4px 20px rgba(0,0,0,.6)}
.t div{font-size:178px;line-height:.9;letter-spacing:2px}.v{color:#7c52ff}""".replace("FACE", face)
html = ('<!doctype html><meta charset="utf-8"><style>' + css + '</style><div class="bg"></div>'
        f'<img src="{face}"><div class="sh"></div><div class="t">{head}</div>')
open(f"{HERE}/{name}.html", "w").write(html)
png = f"{HERE}/{name}.png"
subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files",
                "--force-device-scale-factor=1", "--window-size=1080,1920", "--virtual-time-budget=3000",
                f"--screenshot={png}", f"file://{HERE}/{name}.html"], capture_output=True, check=True)
os.makedirs(f"{ROOT}/out/covers", exist_ok=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", png, "-q:v", "2", f"{ROOT}/out/covers/{name}.jpg"], check=True)
print(f"cover {name} -> out/covers/{name}.jpg")
