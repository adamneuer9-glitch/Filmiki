#!/bin/bash
# Usage: mix_music.sh video.mp4 music.mp3 out.mp4 [music_db]
# Ducks music under the voiceover (sidechain), fades out at the end.
set -e
V="$1"; M="$2"; O="$3"; DB="${4:--14}"
D=$(ffprobe -v error -show_entries format=duration -of default=nw=1:nk=1 "$V")
FO=$(python3 -c "print(max(0, $D - 1.2))")
ffmpeg -y -loglevel error -i "$V" -stream_loop -1 -i "$M" -filter_complex \
"[1:a]volume=${DB}dB,afade=t=in:d=0.3,afade=t=out:st=${FO}:d=1.2,atrim=0:${D}[m];\
[0:a]asplit=2[v][sc];\
[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=350[md];\
[v][md]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95[a]" \
-map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -movflags +faststart "$O"
echo "$O"
