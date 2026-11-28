#!/bin/bash
# Usage: finish_2811b.sh NAZWA  (z rolki/2811/NAZWA_full.mp4 -> strefa bezpieczna TikToka + muzyka bounce_vinted -> NAZWA.mp4)
set -e
cd /home/user/Filmiki/rolki/2811
N="$1"
ffmpeg -y -loglevel error -i ${N}_full.mp4 -vf "scale=880:1564,pad=1080:1920:40:250:color=0x0d0d0e" -c:v libx264 -crf 20 -pix_fmt yuv420p -c:a copy ${N}_safe_voice.mp4
bash /home/user/Filmiki/tools/mix_music.sh ${N}_safe_voice.mp4 /home/user/Filmiki/rolki/muzyka/bounce_vinted.mp3 ${N}.mp4
