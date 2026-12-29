"""new.py KATALOG scenariusz.json  – zakłada film z szablonu vd"""
import sys,json,os,shutil,re
d,j=sys.argv[1:3];C=json.load(open(j));os.makedirs(d+'/tts',exist_ok=True)
for f in 'wh.py main.html lib.js tail.js head.js build.sh base.js body.js kit.js sfx.py align.py tts.py'.split(): shutil.copy('vd/'+f,d)
for f in('shot.js','render.js'): open(f'{d}/{f}','w').write(open('vd/'+f).read().replace('8931/vd/',f'8931/{d}/'))
if not os.path.lexists(d+'/node_modules'): os.symlink('../node_modules',d+'/node_modules')
s=open(d+'/tts.py').read();a=s.index('L=[\n');b=s.index('ID=[l[0]')
s=s[:a]+'L=[\n'+''.join(repr((i,'x',l[0],l[1] if len(l)>1 else None))+',\n' for i,l in enumerate(C['L']))+']\n'+s[b:];open(d+'/tts.py','w').write(s)
q=open(d+'/align.py').read();q=re.sub(r"SP=\{.*?\}\s*\n",lambda m:'SP='+repr(C.get('SP',{}))+'\n',q,count=1,flags=re.S);open(d+'/align.py','w').write(q)
c=C['ch'];open(d+'/ch.js','w').write('export const CH={c:%s,e:%s,l:%s,k:%s};'%tuple(c))
for f in('kit.js','body.js'):
    t=open(f'{d}/{f}').read().replace('0xffc23a',c[0]).replace('0xffc02e',c[0]).replace('0xff8a00',c[1]);open(f'{d}/{f}','w').write(t)
