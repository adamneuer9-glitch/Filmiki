python3 - <<'P'
open('main.js','w').write(open('head.js').read()+"function lerpA(a,b,k){return a.map((v,i)=>lerp(v,b[i],k))}\n"+open('scenes.js').read()+open('tail.js').read())
P
npx esbuild main.js --bundle --outfile=main.bundle.js --log-level=warning
