#!/bin/bash
# usage: render_part.sh <dir> <spec.py> <preview_name>
cd /home/user/gangstashorts/engine
D=$1; SPEC=$2; NAME=$3
if [ "${RULECHECK:-on}" != "off" ]; then python3 rule_check.py ../$D $SPEC || { echo "rule_check found problems in $D: fix them (or RULECHECK=off to skip)"; exit 1; }; fi
rm -f ../$D/still_*.png
SKIT_DIR=$D SKIT_SPEC=$SPEC FEAT_SCALE=1.0 ARTIST_MOVES=1 SCENES=scenes_wuskit LEGS=0.62 python3 render_cowvoice.py ../$D/plan.json > ../$D/render.log 2>&1
P=$(python3 -c "import json;print(json.load(open('../$D/plan.json'))['prefix'])")
mv ../$D/${P}_COWVOICE.mp4 ../$D/${P}_FINAL.mp4 && ffmpeg -v error -y -i ../$D/${P}_FINAL.mp4 -vf scale=720:1280 -c:v libx264 -crf 26 -preset veryfast -c:a aac -b:a 160k ../previews_out/$NAME && ffprobe -v error -show_entries format=duration -of csv=p=0 ../$D/${P}_FINAL.mp4 && echo DONE $NAME || tail -20 ../$D/render.log
