#!/bin/zsh
# Render c1, c2, c3 one at a time (disk is tight): full 1080p + phone copy, renamed by clip.
cd "${0:A:h}"
for c in c1:cursor-grok-build c2:automations-clock c3:best-agent-manor; do
  d=${c%%:*}; n=${c##*:}
  (cd $d && rm -rf out/bundle && : > out/progress.log && KEEP_FULL=1 ./render.sh Main > out/progress.log 2>&1)
  tail -1 $d/out/progress.log
  [[ -f $d/out/Main.mp4 ]] || { echo "FAILED $d"; continue; }
  mv -f $d/out/Main.mp4 $d/out/$n.mp4 && mv -f $d/out/Main-phone.mp4 $d/out/$n-phone.mp4
  rm -rf $d/out/bundle
  echo "$d DONE"
done
echo ALL_RENDERED
