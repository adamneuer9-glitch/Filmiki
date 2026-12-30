# mk.sh film  -> dist/film.js   (filmy zaczynające się od "D={" dostają też kit2.js)
K=kit.js; grep -q '^D={' films/$1.js && K="kit.js kit2.js"
{ cat engine.js $K; [ "$K" = kit.js ] && cat films/$1.js || sed 's/^D={/D={/' films/$1.js; cat <<X
;(async()=>{TL=await(await fetch('tl_$1.json')).json();mkS();window.total=TL.total;await init();window.frame=t=>{x.setTransform(1,0,0,1,0,0);x.globalAlpha=1;draw(t);return 1};window.ready=1})().catch(e=>{console.error(e.stack||e);window.err=String(e.stack||e)});
X
} > src_$1.js
npx esbuild src_$1.js --bundle --outfile=dist/$1.js --log-level=error && echo "<!DOCTYPE html><meta charset=utf-8><body style='margin:0'><script src=dist/$1.js></script>" > $1.html
