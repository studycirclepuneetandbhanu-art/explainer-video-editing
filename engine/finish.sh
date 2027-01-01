#!/bin/bash
# usage: [FMT=45] finish.sh OUT.mp4   (run in the video folder; needs v0..vK.mp4, ov/, final.wav)
set -e
ls v[0-9].mp4 | sed "s/.*/file &/" > l.txt; ffmpeg -v error -y -f concat -i l.txt -c copy v.mp4
ffmpeg -v error -y -f lavfi -i color=black:s=1080x$([ "$FMT" = 45 ] && echo 1350 || echo 1920):r=30 -i v.mp4 -framerate 30 -i ov/%05d.png -i final.wav -filter_complex "[0][1]overlay=0:$(case "$FMT" in 45) echo 142;; IG) echo 420;; *) echo 190;; esac):shortest=1[b];[2]scale=out_color_matrix=bt709:out_range=tv,format=yuva420p[g];[b][g]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]" -map "[v]" -map 3:a -c:v libx264 -preset fast -crf 18 -maxrate 14M -bufsize 20M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$1"
