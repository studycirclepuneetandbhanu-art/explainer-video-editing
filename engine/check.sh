#!/bin/bash
# usage: check.sh VIDEO.mp4 SHEET.jpg   (size, length, sync, loudness, black/frozen picture, stills sheet)
f=$1; n=$(basename "$f" .mp4); D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$f")
echo "$n | $(ffprobe -v error -select_streams v -show_entries stream=width,height,nb_frames,duration -of csv=p=0 "$f") | audio $(ffprobe -v error -select_streams a -show_entries stream=duration -of csv=p=0 "$f") | $(($(stat -c%s "$f")/1000000))MB"
ffmpeg -hide_banner -nostats -i "$f" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak|LRA):" | tr -s ' \n' ' '; echo
ffmpeg -hide_banner -nostats -i "$f" -vn -af silencedetect=-38dB:d=0.7 -f null - 2>&1 | grep -c silence_start | sed 's/^/silences>0.7s: /'
i=0; for p in $(seq 1 12); do t=$(python3 -c "print($D*($p-.5)/12)"); ffmpeg -v error -y -ss $t -i "$f" -frames:v 1 -vf scale=360:-1 "$2.$(printf %02d $p).png" & done; wait
ffmpeg -v error -y -framerate 1 -i "$2.%02d.png" -vf tile=6x2 -frames:v 1 "$2"; rm -f "$2".??.png
