#!/bin/zsh
# Usage: [KEEP_FULL=1] ./render.sh <Composition> [<Composition>...]  Renders each to out/<comp>-phone.mp4 (720p); KEEP_FULL=1 also keeps out/<comp>.mp4 (1080p).
# Bundle once, render muted 300-frame chunks (retrying stalls), render audio, loudnorm to -14 LUFS, mux, then delete that comp's chunks (disk is tight).
cd "${0:A:h}"
TOTAL=$(python3 -c "import json,os;e=json.load(open('src/edit.json'));t=json.load(open('src/tail.json'))['tail'] if os.path.exists('src/tail.json') else 0;print(round((e['duration']+t)*30))")
rm -rf out/bundle; npx remotion bundle src/index.ts --out-dir out/bundle >> out/render.log 2>&1 || { echo "FAILED bundle"; exit 1; }
for C in "$@"; do
  CH=out/chunks-$C; mkdir -p $CH; echo "$C start $(date +%T) frames=$TOTAL"
  for ((a=0; a<TOTAL; a+=300)); do
    b=$((a+299)); ((b>=TOTAL)) && b=$((TOTAL-1)); f=$CH/c_$(printf %05d $a).mp4
    [[ -s $f ]] && continue
    for try in 1 2 3 4; do
      npx remotion render out/bundle $C $f --frames=$a-$b --muted --crf=23 --concurrency=2 --offthreadvideo-cache-size-in-bytes=268435456 --timeout=120000 < /dev/null >> out/render.log 2>&1 && break
      rm -f $f; echo "retry $C $a ($try)"
    done
    [[ -s $f ]] || { echo "FAILED $C chunk $a"; exit 1; }
    echo "$C chunk $a done $(date +%T)"
  done
  npx remotion render out/bundle $C out/audio-$C.wav --codec=wav --concurrency=2 --timeout=120000 < /dev/null >> out/render.log 2>&1 || { echo "FAILED audio $C"; exit 1; }
  ffmpeg -v error -y -i out/audio-$C.wav -af "loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 out/audio-$C-n.wav || exit 1
  ls $CH/c_*.mp4 | sed "s|^$CH/|file '|; s/$/'/" > $CH/list.txt
  ffmpeg -v error -y -f concat -safe 0 -i $CH/list.txt -i out/audio-$C-n.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -shortest -movflags +faststart out/$C.mp4 || { echo "FAILED mux $C"; exit 1; }
  ffmpeg -v error -y -i out/$C.mp4 -vf scale=720:1280 -c:v libx264 -preset fast -crf 26 -c:a aac -b:a 128k -movflags +faststart out/$C-phone.mp4
  rm -rf $CH out/audio-$C.wav out/audio-$C-n.wav
  [[ -n $KEEP_FULL ]] || rm -f out/$C.mp4  # disk is tight: keep only the phone copy unless KEEP_FULL=1
  echo "$C DONE $(date +%T)"
done
echo "ALL DONE $(date +%T)"
