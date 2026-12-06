#!/bin/zsh
# Depth look for a Zoom take: Apple Vision cutout of Aki over a blurred copy of the same frame. Usage: ./depth.sh c1
# Build the cutout tool once: swiftc -O tools/segment.swift -o tools/segment (macOS). The -s size below is the mask size segment prints for a 1280x720 take; change it if yours differs.
cd "${0:A:h}"
./tools/segment $1/raw/take.mp4 | ffmpeg -nostdin -v error -y -i $1/raw/take.mp4 -f rawvideo -pix_fmt gray -s 2016x1512 -r 30 -i - \
  -filter_complex "[1:v]scale=1280:720,gblur=sigma=1.6[m];[0:v]split[a][b];[b]gblur=sigma=18,eq=brightness=-0.06:saturation=1.08[bg];[a][m]alphamerge[fg];[bg][fg]overlay,eq=contrast=1.06:saturation=1.05,format=yuv420p[v]" \
  -map "[v]" -map 0:a -c:v libx264 -preset medium -crf 16 -c:a aac -b:a 192k -movflags +faststart $1/raw/depth.mp4 && echo "DEPTH_OK $1"
