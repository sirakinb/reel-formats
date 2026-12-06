#!/bin/zsh
# Usage: tools/sheet.sh <Composition> <seconds...>  (uses out/bundle; run `npx remotion bundle src/index.ts --out-dir out/bundle` first)
cd "${0:A:h}/.."
C=$1; shift; mkdir -p out/stills/$C check; rm -f out/stills/$C/*.png
for sec in "$@"; do
  f=$(python3 -c "print(round($sec*30))")
  npx remotion still out/bundle $C out/stills/$C/$(printf %06.2f $sec).png --frame=$f --scale=0.5 --timeout=60000 < /dev/null >> out/stills.log 2>&1 || echo "fail $C $sec"
done
n=$#; cols=6; rows=$(( (n + cols - 1) / cols ))
ffmpeg -v error -y -pattern_type glob -i "out/stills/$C/*.png" -vf "scale=270:480,tile=${cols}x${rows}:padding=4" -frames:v 1 check/$C.jpg && echo "sheet $C ok"
