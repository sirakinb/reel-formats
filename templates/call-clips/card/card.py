"""Topic card for the first 5 s of a clip: a white rounded box, a bold topic line, a lighter subtext. No kicker tags.
Text comes from card=(topic, subtext) in clips_cfg.py. Run after `pipeline.py cut` (it reads the first layout):
  uv run -q --python 3.12 --with pillow python card/card.py [clip ...]   -> work/<clip>/card.png (1080x1920, transparent)
pipeline.py fin overlays the card for 5 s with a 0.25 s fade when the file exists."""
import json, os, sys
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path.insert(0, ROOT); os.chdir(ROOT)
from clips_cfg import CLIPS

TOP_FACE = 1170                 # face clips: on the chest, under the chin, above the caption pill (y1400)
BOTTOM_SPLIT = 1136             # split and screen clips: just above the caption pill / Zoom tile
BOLD = ImageFont.truetype(f"{ROOT}/fonts/Geist-Bold.ttf", 62)
REG = ImageFont.truetype(f"{ROOT}/fonts/Geist-Regular.ttf", 46)
PADX, PADT, PADB, GAP, RAD = 30, 18, 22, 6, 18


def make(cid, kind):
    if "card" not in CLIPS[cid]: return None
    topic, sub = CLIPS[cid]["card"]
    d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
    tb, sb = d0.textbbox((0, 0), topic, font=BOLD), d0.textbbox((0, 0), sub, font=REG)
    ta, td = BOLD.getmetrics(); sa, sd = REG.getmetrics()
    w = max(tb[2] - tb[0], sb[2] - sb[0]) + 2 * PADX
    h = PADT + ta + td + GAP + sa + sd - 6 + PADB
    x0 = (1080 - w) // 2
    y0 = TOP_FACE if kind == "face" else BOTTOM_SPLIT - h
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0))
    dr = ImageDraw.Draw(im)
    dr.rounded_rectangle((x0, y0, x0 + w, y0 + h), RAD, fill=(255, 255, 255, 255))
    dr.text((540, y0 + PADT), topic, font=BOLD, fill=(0, 0, 0, 255), anchor="ma")
    dr.text((540, y0 + PADT + ta + td + GAP), sub, font=REG, fill=(20, 20, 20, 255), anchor="ma")
    out = f"work/{cid}/card.png"
    im.save(out)
    return out


if __name__ == "__main__":
    for cid in sys.argv[1:] or list(CLIPS):
        st = f"work/{cid}/spans_time.json"
        if not os.path.exists(st): print(cid, "not cut yet"); continue
        print(make(cid, json.load(open(st))["modes"][0][2]))
