# one.sh KATALOG WYNIK NAZWA – build, dźwięk, render, kontrola (staje przy pierwszym błędzie)
cd /tmp/claude-0/s/494582531422/scratchpad/kof/$1 || exit 1
bash build.sh && python3 sfx.py || { echo "BLAD BUILD $1"; exit 1; }
nice -n 5 node render.js 4 > r.log 2>&1 || { tail -3 r.log; echo "BLAD RENDER $1"; exit 1; }
bash ../fin.sh $2 $3 1.4
