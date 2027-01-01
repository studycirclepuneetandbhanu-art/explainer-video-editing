set -e
printf "file v0.mp4\nfile v1.mp4\nfile v2.mp4\n" > l.txt
ffmpeg -v error -y -f concat -i l.txt -c copy v.mp4
ffmpeg -v error -y -f lavfi -i color=black:s=1080x1920:r=30 -i v.mp4 -framerate 30 -i ov/%05d.png -i final.wav -filter_complex "[0][1]overlay=0:190:shortest=1[b];[b][2]overlay=0:0:format=auto:shortest=1,format=yuv420p[v]" -map "[v]" -map 3:a -c:v libx264 -preset medium -crf 17 -maxrate 16M -bufsize 24M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart ../output/missing_frequency_reel.mp4
