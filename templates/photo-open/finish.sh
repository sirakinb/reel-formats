#!/bin/zsh
# Finish any rendered reel without re-rendering it: a photo-title open over the top half, an end card that fades in
# after the last word and holds 3 s, and a licensed music bed under the voice. Then loudness to -14 LUFS and a 720p copy.
# Usage: ./finish.sh IN.mp4 OUT.mp4 OPEN.png OPEN_UNTIL CARD.png CARD_AT MUSIC.mp3
#   OPEN.png    from open.mjs (1080x960); OPEN_UNTIL = seconds it stays (pick the next scene change); "-" skips it
#   CARD.png    from endcard.mjs (1080x1920); CARD_AT = when the last word's sound has died (check the waveform); "-" skips it
#   MUSIC.mp3   a licensed bed; "-" skips it. Bed sits at -31 LUFS (~14-17 dB under the voice), loops if short.
# zsh note: always write ${VAR}, never $VAR:x or $VAR[x] (zsh reads those as modifiers / subscripts).
set -e
IN=$1; OUT=$2; OPEN=$3; OPEN_UNTIL=$4; CARD=$5; CARD_AT=$6; MUSIC=$7
D0=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "${IN}")
TMP=${OUT:r}.tmp; mkdir -p ${TMP}
cp "${IN}" ${TMP}/a.mp4
if [[ ${OPEN} != - ]]; then
  ffmpeg -v error -y -i ${TMP}/a.mp4 -loop 1 -t $((OPEN_UNTIL + 0.3)) -i "${OPEN}" -filter_complex \
    "[1]format=rgba,scale=w='trunc(1080*(1+0.04*t/${OPEN_UNTIL})/2)*2':h=-2:eval=frame,crop=1080:960:(iw-1080)/2:0,fade=t=out:st=$((OPEN_UNTIL - 0.12)):d=0.14:alpha=1[o];[0][o]overlay=0:0:eof_action=pass" \
    -c:v libx264 -crf 17 -preset slow -pix_fmt yuv420p -c:a copy ${TMP}/b.mp4 && mv ${TMP}/b.mp4 ${TMP}/a.mp4
fi
D=${D0}
if [[ ${CARD} != - ]]; then
  D=$((CARD_AT + 0.35 + 3.0)); PAD=$((D - D0)); (( PAD < 0 )) && PAD=0
  ffmpeg -v error -y -i ${TMP}/a.mp4 -loop 1 -t ${D} -i "${CARD}" -filter_complex \
    "[0:v]tpad=stop_mode=clone:stop_duration=${PAD}[v];[1:v]format=rgba,fade=t=in:st=${CARD_AT}:d=0.35:alpha=1[e];[v][e]overlay=0:0:shortest=1,format=yuv420p[vo];[0:a]apad=whole_dur=${D}[a]" \
    -map "[vo]" -map "[a]" -c:v libx264 -crf 17 -preset slow -c:a pcm_s16le -t ${D} ${TMP}/b.mov && \
  ffmpeg -v error -y -i ${TMP}/b.mov -c:v copy -c:a aac -b:a 256k ${TMP}/a.mp4
fi
if [[ ${MUSIC} != - ]]; then
  ffmpeg -v error -y -stream_loop -1 -i "${MUSIC}" -af "atrim=0:${D},asetpts=N/SR/TB,loudnorm=I=-31:TP=-9:LRA=5,afade=t=in:d=0.6,afade=t=out:st=$((D - 2.2)):d=2.2" -ar 48000 -ac 2 ${TMP}/bed.wav
  ffmpeg -v error -y -i ${TMP}/a.mp4 -i ${TMP}/bed.wav -filter_complex "[0:a]aresample=48000,aformat=channel_layouts=stereo[v];[v][1:a]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]" \
    -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart "${OUT}"
else
  ffmpeg -v error -y -i ${TMP}/a.mp4 -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "${OUT}"
fi
ffmpeg -v error -y -i "${OUT}" -vf scale=720:1280 -c:v libx264 -preset fast -crf 26 -c:a aac -b:a 128k -movflags +faststart "${OUT:r}-phone.mp4"
ffmpeg -v error -y -i "${OUT}" -frames:v 1 -q:v 2 "${OUT:r}-cover.jpg"
rm -rf ${TMP}
printf "done %s  " "${OUT}"; ffmpeg -nostats -i "${OUT}" -af ebur128 -f null - 2>&1 | grep "I:" | tail -1
