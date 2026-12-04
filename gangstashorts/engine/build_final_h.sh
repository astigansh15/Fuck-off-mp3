#!/bin/bash
# usage: build_final_h.sh <dir> <prefix> <duration>   (horizontal 1920x1080; cover = <prefix>_thumbnail_horizontal.jpg if present)
set -e
d=$1; P=$2; T=$3; CF=0.3
cd /home/user/gangstashorts/$d
ls slides/h*.mp4 | sort | sed "s/^/file '/;s/$/'/" > concat.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i concat.txt -c copy silent_tmp.mp4
ffmpeg -y -loglevel error -i silent_tmp.mp4 -vf "$(cat /home/user/gangstashorts/engine/style_grade.txt)" -c:v libx264 -preset fast -crf 17 -pix_fmt yuv420p graded_tmp.mp4 && mv graded_tmp.mp4 silent_tmp.mp4
THUMB=${P}_thumbnail_horizontal.jpg
if [ -f "$THUMB" ]; then
  ffmpeg -y -loglevel error -loop 1 -framerate 30 -t $CF -i "$THUMB" -vf "scale=1920:1080,format=yuv420p" -c:v libx264 -preset slow -crf 18 -r 30 cover_tmp.mp4
  printf "file 'cover_tmp.mp4'\nfile 'silent_tmp.mp4'\n" > concat2.txt
  ffmpeg -y -loglevel error -f concat -safe 0 -i concat2.txt -c copy video_tmp.mp4
  TT=$(python3 -c "print($T + $CF)"); DL="adelay=300|300,apad"
else
  cp silent_tmp.mp4 video_tmp.mp4; TT=$T; DL=apad; CF=0
fi
if [ "${WM:-1}" = "1" ]; then
  # animated logo (top-left inside the gold frame) + colour-cycling 'gangstashorts' beside it (upper left); not on the cover frame
  K=/home/user/gangstashorts/channel-kit/wm_h
  ffmpeg -y -loglevel error -i video_tmp.mp4 -stream_loop -1 -i $K/wm_logo.mov -stream_loop -1 -i $K/wm_text.mov \
    -filter_complex "[0:v][1:v]overlay=46:44:enable='gte(t,$CF)':shortest=1[a];[a][2:v]overlay=168:73:enable='gte(t,$CF)':shortest=1,format=yuv420p" \
    -c:v libx264 -preset slow -crf 18 -r 30 video_wm.mp4 && mv video_wm.mp4 video_tmp.mp4
fi
ffmpeg -y -loglevel error -i video_tmp.mp4 -i ${AUDIO:-narration_music_sfx.wav} -map 0:v -map 1:a -c:v libx264 -preset slow -crf 21 -maxrate 6000k -bufsize 12000k -pix_fmt yuv420p -c:a aac -b:a 256k -af "$DL" -t $TT -movflags +faststart ${P}_FINAL.mp4
if [ -f "$THUMB" ]; then
  python3 -c "from PIL import Image; Image.open('$THUMB').save('/tmp/_coverh.jpg', quality=85)"
  ffmpeg -y -loglevel error -i ${P}_FINAL.mp4 -i /tmp/_coverh.jpg -map 0 -map 1 -c copy -disposition:v:1 attached_pic -movflags +faststart /tmp/_fch.mp4 && mv /tmp/_fch.mp4 ${P}_FINAL.mp4
fi
rm -f silent_tmp.mp4 cover_tmp.mp4 video_tmp.mp4 concat2.txt
echo done ${P}_FINAL.mp4
