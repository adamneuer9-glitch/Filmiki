python3 - <<'P'
s=open('scenes.js').read().replace('//BODY\n',open('body.js').read())
s=s.replace("function hopF","function hopF")
h=open('head.js').read()
open('main.js','w').write(h+"function lerpA(a,b,k){return a.map((v,i)=>lerp(v,b[i],k))}\n"+open('liver.js').read()+s+open('tail.js').read())
P
npx esbuild main.js --bundle --outfile=main.bundle.js --log-level=warning
