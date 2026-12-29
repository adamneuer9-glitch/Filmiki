cd /tmp/claude-0/s/358662589967/scratchpad/kof/$1 || exit 1
rm -rf fr; python3 sfx.py > sfx.log && node render.js 4 > r.log 2>&1 || { echo "BLAD $1"; tail -3 r.log; exit 1; }
mkdir -p ../out
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 19 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart ../out/$2.mp4 || exit 1
echo "$1 $(tail -1 r.log) $(ffprobe -v error -show_entries format=duration -of csv=p=0 ../out/$2.mp4)"
