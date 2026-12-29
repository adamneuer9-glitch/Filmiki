# fin.sh KATALOG_WYNIKU NAZWA CZAS_OKLADKI  (uruchamiać w katalogu filmu)
O=/tmp/claude-0/s/494582531422/scratchpad/kof/out/$1; mkdir -p $O; F=$O/$2.mp4
python3 ../ib/jump.py & 
ffmpeg -v error -y -framerate 30 -i fr/%05d.jpg -i mix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11 -ar 48000 -vf "scale=out_color_matrix=bt709:out_range=tv,format=yuv420p" -c:v libx264 -preset veryfast -crf 19 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 192k -shortest -movflags +faststart $F
wait; ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height -of csv $F; ffmpeg -v error -i $F -f null - && echo dekoduje; ffmpeg -hide_banner -i $F -af ebur128 -vn -f null - 2>&1 | grep "I:" | tail -n 1
ffmpeg -v error -y -i $F -vf "fps=1/2.2,scale=200:-1,tile=10x3" -frames:v 1 sheet.jpg; ffmpeg -v error -y -ss $3 -i $F -frames:v 1 -q:v 2 $O/okladka.jpg
