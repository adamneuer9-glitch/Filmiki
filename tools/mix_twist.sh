#!/bin/bash
# Usage: mix_twist.sh video.mp4 music.mp3 out.mp4 G0 G1 [music_db]
# Phonk ściszany pod lektorem (sidechain); w ciszy lektora (G0..G1, zwrot akcji) muzyka wchodzi pełną głośnością.
set -e
V="$1"; M="$2"; O="$3"; G0="$4"; G1="$5"
D=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$V")
FO=$(python3 -c "print(max(0, $D - 1.2))")
ffmpeg -y -loglevel error -i "$V" -stream_loop -1 -i "$M" -filter_complex \
"[1:a]volume='if(between(t,${G0},${G1}),0.95,0.22)':eval=frame,afade=t=in:d=0.3,afade=t=out:st=${FO}:d=1.2,atrim=0:${D}[m];\
[0:a]asplit=2[v][sc];\
[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=250[md];\
[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$O"
echo "$O"
