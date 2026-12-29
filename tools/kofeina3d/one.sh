# one.sh KATALOG WYNIK NAZWA – build, dźwięk, render, kontrola
cd /tmp/claude-0/s/494582531422/scratchpad/kof/$1 && bash build.sh && python3 sfx.py && nice -n 5 node render.js 4 > r.log 2>&1; tail -n 1 r.log; grep ERR r.log; bash ../fin.sh $2 $3 1.4
