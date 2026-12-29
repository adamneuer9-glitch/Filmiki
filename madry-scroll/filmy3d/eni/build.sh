python3 - <<'P'
s=open('kit.js').read().replace('//BODY\n',open('body.js').read()+'\n')+open('../dsl.js').read()+open('../dsl2.js').read()+open('scenes.js').read()
open('main.js','w').write(open('head.js').read()+"function lerpA(a,b,k){return a.map((v,i)=>lerp(v,b[i],k))}\n"+open('base.js').read()+s+open('tail.js').read())
P
npx esbuild main.js --bundle --outfile=main.bundle.js --log-level=warning
