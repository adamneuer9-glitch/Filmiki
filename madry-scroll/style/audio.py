import json,sys,subprocess,numpy as np,wave
f=sys.argv[1];SR=48000;tl=json.load(open(f'tl_{f}.json'));W=tl['words'];n=int(tl['total']*SR);rng=np.random.default_rng(3)
v=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f+'.mp3','-ar','48000','-ac','1','-f','f32le','-'],capture_output=True).stdout,np.float32)[:n]
v=np.pad(v,(0,n-len(v)));v=v*(.14/np.sqrt(np.mean(v[np.abs(v)>.01]**2)));fx=np.zeros(n);bed=np.zeros(n);t=np.arange(n)/SR
N=lambda s:''.join(c for c in s.lower() if c.isalnum())
def at(w,k=0): return [q['a'] for q in W if N(q['w'])==N(w)][k]
S=[W[0]['a']]+[b['a'] for a,b in zip(W,W[1:]) if a['w'][-1] in '.?!:']
def add(T,a,g):
    k=max(0,int(T*SR));m=min(len(a),n-k)
    if m>0: fx[k:k+m]+=a[:m]*g
R=lambda d:np.arange(int(d*SR))/SR
def lp(a,fc): X=np.fft.rfft(a);q=np.fft.rfftfreq(len(a),1/SR);return np.fft.irfft(X/(1+(q/fc)**4),len(a))
def nz(d,lo,hi,env): a=rng.normal(size=int(d*SR));y=lp(a,hi)-lp(a,lo);return y/np.abs(y).max()*env(R(d)/d)
wh=lambda d=.6,hi=1300:nz(d,180,hi,lambda p:np.sin(np.pi*p)**2)
def tone(F,d,k=6,sq=0): q=R(d);y=np.sin(2*np.pi*F*q);y=np.sign(y)*.5 if sq else y;return y*np.exp(-q*k)*np.minimum(1,q/.004)
def pop(F=600): q=R(.12);return np.sin(2*np.pi*(F*q+F*2*q*q))*np.exp(-q*34)*np.minimum(1,q/.003)
def kick(): q=R(.3);return np.sin(2*np.pi*(52*q+9*(1-np.exp(-q*28))))*np.exp(-q*13)
if f=='mapa':
    for F,a in ((110,1),(164.8,.7),(220,.45),(261.6,.35),(329.6,.2)): bed+=a*np.sin(2*np.pi*F*t+np.sin(t*.4+F))*(.75+.25*np.sin(t*.23+F))
    bed*=.0085
    for w,k in (('Złap',0),('Skąd',0),('odwzorowanie',0),('Ceną',0),('Rosja',0),('Teraz',0),('Więc',0)): add(at(w,k)-.35,wh(.9),.10)
    add(at('czternaście'),kick(),.4);add(at('1569'),kick(),.35);add(at('przesuń')-.1,wh(1.8,900),.09);add(at('zapytaj')+.1,wh(1.9,900),.1)
    for w in ('dalej','większe'): add(at(w),pop(420),.12)
if f=='blik':
    for T in (.1,1.2,3.3,5.0,18.0,22.0,23.2,at('Zapytaj'),at('tylko',1)-.1): add(T,pop(700),.2);add(T+.07,pop(980),.12)
    add(at('Stop'),kick(),.7);add(at('Stop'),tone(196,.7,4),.12)
    for i in range(10): add(at('pisze',1)+.1+i*.16,pop(560+i*45),.12)
    for w,k in (('pośpiech',0),('wymówka',0),('kod',0),('pieniądze',0),('najpierw',0),('potem',1)): add(at(w,k),kick(),.35)
    add(at('wypłaci'),nz(1.2,400,3500,lambda p:(np.sin(p*140)>0)*.6*(1-p)),.09)
    for a,b in ((at('Zadzwoń'),at('odbiera')),(at('Kod',1)+.4,at('Zapamiętaj'))):
        T=a+.5
        while T<b-.7: add(T,(tone(425,.8,.6)*np.minimum(1,(.8-R(.8))/.03)),.035);T+=2
if f=='pudelka':
    for s in S:
        for k in range(5): add(s+.05+k*.13,nz(.12,1800,6500,lambda p:np.sin(np.pi*p)),.035)
    add(at('błąd'),kick(),.3);add(at('sto')-.1,nz(.8,1500,6000,lambda p:(np.sin(p*150)>0)*1.),.04);add(at('otwiera',2),nz(1.3,1500,6000,lambda p:(np.sin(p*170)>0)*1.),.04)
if f=='regula':
    hits=[q['a'] for q in W if len(N(q['w']))>3 or q['w'][-1] in '.!?,'];[add(h,kick(),.42) for h in hits]
    for q in W:
        if q['w'].rstrip('.')=='Pasuje': add(q['a'],tone(880,.35,9),.07);add(q['a']+.08,tone(1174,.4,9),.07)
    add(at('Nie',1),tone(98,.7,4),.35)
    for T in np.arange(0,tl['total']-1,.5): add(T,nz(.04,5000,12000,lambda p:(1-p)**3),.03)
if f=='gra':
    sc=[220,262,330,392,440,392,330,262,175,220,262,349,392,349,262,220]
    for i,T in enumerate(np.arange(0,tl['total']-.3,.16)):
        F=sc[(i//1)%16]*(1 if (i//32)%2==0 else .891);add(T,lp(tone(F,.15,14,1),3500),.028)
        if i%4==0: add(T,lp(tone(F/4,.3,7,1),900),.05)
    for w,k,c in (('trzy',0,3),('pięć',0,5),('jednym',0,1),('pieniądze',0,4)):
        for i in range(c): add(at(w,k)+i*.09,lp(tone(988,.08,9,1),5000),.07);add(at(w,k)+.06+i*.09,lp(tone(1319,.25,9,1),5000),.07)
    for i,F in enumerate((523,659,784,1047)): add(at('Wygrał')+i*.11,lp(tone(F,.3,6,1),5000),.09);add(at('wygrał',1)+i*.11,lp(tone(F,.3,6,1),5000),.09)
    for w,k in (('Oszukasz',0),('Oszukacie',0),('Oszukali',0)): add(at(w,k),lp(tone(110,.3,7,1),1500),.16)
if f=='pompa':
    for F,a in ((55,1),(82.4,.6),(110,.4),(130.8,.25)): bed+=a*np.sin(2*np.pi*F*t+.6*np.sin(t*.3+F))
    bed*=.016;bed+=lp(rng.normal(size=n),420)*.012
    for q in W:
        for k in range(min(4,len(q['w'])//2)): add(q['a']+k*.07,nz(.03,1500,6000,lambda p:(1-p)**4),.05)
    for i in range(24): add(at('zaznacza')+i*.17,nz(.07,900,4000,lambda p:np.sin(np.pi*p)),.045)
    add(at('pompa'),kick(),.4);add(at('zdejmują')+.1,tone(520,1.2,4),.09);add(at('zdejmują')+.1,tone(1337,.9,6),.05)
    for w in ('Lekarze','Chodzi','daleko','Ósmego','Epidemia'): add(at(w)-.3,wh(.7,800),.08)
if f=='akta':
    for F,a in ((55,1),(65.4,.5),(110,.3)): bed+=a*np.sin(2*np.pi*F*t+.7*np.sin(t*.25+F))
    bed*=.017
    for q in W:
        for k in range(min(4,len(q['w'])//2)): add(q['a']+k*.07,nz(.03,1500,6000,lambda p:(1-p)**4),.03)
    for w in ('archiwach','serca','skrytykowania','tłuszcz','szesnastym','zapłacił'): add(at(w),kick(),.6)
    for w in ('Więc','Branża','Potem','Dwa','Uwaga','Ale'): add(at(w)-.2,nz(.35,900,5000,lambda p:np.sin(np.pi*p)**2),.07)
if f=='nastroj':
    for s in S: add(s-.08,pop(420),.16)
    for i,w in enumerate(('przyciski','kolory','kolejność')): add(at(w),pop(500+i*120),.18)
    for w in ('wyszło','jednego','ułożył','testy'): add(at(w),kick(),.45)
    for i in range(20): add(at('wybiera')+i*.06,pop(500+(i*97)%500),.05)
if f=='zeby':
    for F,a in ((98,1),(147,.5),(196,.3)): bed+=a*np.sin(2*np.pi*F*t)*(.7+.3*np.sin(t*.6+F))
    bed*=.010
    for s in S: add(s,tone(1046,.25,14),.05);add(s+.09,tone(1568,.3,12),.035)
    for w in ('hamulec','nikt','ludziach'): add(at(w),kick(),.45)
    for w in ('wyrosnąć','rosnąć'): add(at(w),wh(.9,2500),.07)
if f=='szczep':
    for w in ('Dosłownie','wycinają','błędów','trzydziestu','szukać','działa','procent','uważaj','znaczy','testują'): add(at(w)-.05,kick(),.6);add(at(w)-.05,nz(.12,800,6000,lambda p:(1-p)**2),.09)
    for s in S: add(s-.15,wh(.3,3000),.06)
if f=='tiktok':
    for F,a in ((49,1),(98,.5),(147,.25)): bed+=a*np.sign(np.sin(2*np.pi*F*t))*(.5+.5*(np.sin(2*np.pi*2*t)>0))
    bed=lp(bed,420)*.02
    for s in S: add(s-.08,nz(.16,1500,9000,lambda p:(np.sin(p*90)>0)*(1-p)),.08)
    for w in ('źle','filmów','nawyk','minut','siedmiu','wyrok','zrobić'): add(at(w),kick(),.6)
    for i in range(26): add(S[4]+i*.04,pop(500+i*20),.05)
if f=='nadtlenek':
    for s in S:
        for k in range(4): add(s+k*.12,nz(.1,2200,7000,lambda p:np.sin(np.pi*p)),.05)
    for w in ('rakotwórczy','rozpada','małe','aptece'): add(at(w),kick(),.4)
    add(at('gorącym')-.1,nz(.35,1500,6000,lambda p:np.sin(np.pi*p)),.09);add(at('gorącym')+.25,nz(.35,1500,6000,lambda p:np.sin(np.pi*p)),.09)
if f=='tradzik':
    for s in S: add(s-.12,nz(.22,1200,8000,lambda p:np.sin(np.pi*p)**2),.09);add(s+.06,pop(520),.14)
    add(at('trafia')-.05,kick(),1.);add(at('trafia')-.05,nz(.6,100,2500,lambda p:(1-p)**3),.22)
    for w in ('spokojne','drażnią','enzym','połowę','pogorszyła','pokazano','leki','dermatolog'): add(at(w),pop(700),.2)
if f=='wlosy':
    ch=[(130.8,164.8,196,246.9),(110,130.8,164.8,196)]
    for i,T in enumerate(np.arange(0,tl['total']-.5,.5)):
        c=ch[(i//8)%2]
        add(T,tone(c[0]/2 if i%2==0 else c[2]/2,.4,6),.07)
        if i%2: add(T,sum(tone(F,.25,12) for F in c),.016)
        add(T+.25,nz(.04,5000,12000,lambda p:(1-p)**3),.025)
    for i in range(5): add(at('obudzić')-.1+i*.08,pop(420+i*90),.2)
    for w in ('nikt','haczyki','firma','mężczyzn','tygodni','uciekaj'): add(at(w),kick(),.55)
if f=='filtr':
    for F,a in ((174.6,1),(220,.6),(261.6,.45),(329.6,.3)): bed+=a*np.sin(2*np.pi*F*t+.5*np.sin(t*.5+F))*(.7+.3*np.sin(t*.35+F))
    bed*=.008
    for s in S: add(s-.25,wh(.6,1800),.07)
    for w in ('osiem','piętnastka','dwa'): add(at(w),tone(784,.5,7),.09);add(at(w)+.1,tone(1046,.6,6),.08)
    add(at('pływaniu')-.1,nz(1.1,300,2500,lambda p:np.sin(np.pi*p)**2),.12)
if f=='szansa':
    for i,w in enumerate(('Trzy','Dwa','Jeden')): add(at(w),kick(),.7);add(at(w),tone(330,.4,7),.1)
    add(at('Nie'),tone(98,.7,4),.3);add(at('dwóch')-.05,kick(),.8)
    for i in range(50): add(at('myli',1)-.1+i*.025,pop(500+(i*53)%600),.05)
    for i in range(11): add(at('jedenaście')-.1+i*.06,pop(520+i*50),.09)
    for s in S: add(s-.06,pop(400),.09)
if f=='wieczne':
    for F,a in ((65.4,1),(98,.6),(155.6,.35)): bed+=a*np.sin(2*np.pi*F*t+.7*np.sin(t*.25+F))
    bed*=.013
    for s in S: add(s-.1,nz(.5,300,1800,lambda p:np.sin(np.pi*p)*(1-p)),.10)
    for i in range(12): add(.3+i*.9,tone(600+rng.integers(0,500),.18,22),.06)
    for w in ('PFAS','powiększają','koniec','osiemdziesiąt','sprawdził'): add(at(w),kick(),.6)
if f=='antybio':
    for q in W:
        for k in range(min(4,len(q['w'])//2)): add(q['a']+k*.06,tone(1200+300*(k%2),.03,60,1),.035)
    bed+=lp(np.sign(np.sin(2*np.pi*55*t)),240)*.012
    for w in ('zabijała','wyleczyła'):
        for i in range(8): add(at(w)+.3+i*.06,tone(900-90*i,.06,25,1),.06)
    for w in ('myszy','odpada','haczyk'): add(at(w),tone(110,.5,6,1),.13)
if f=='iliada':
    ding=lambda T,g=.09:(add(T,tone(659,.4,8),g),add(T+.09,tone(988,.5,7),g))
    for s in S: add(s-.08,nz(.03,1500,7000,lambda p:(1-p)**3),.16)
    ding(at('kliknięcia'))
    for i in range(14): add(S[4]+i*.17,tone(440+20*i,.12,14,1),.05)
    for i in range(9): add(S[14]+i*.13,tone(523,.1,16,1),.05)
    add(at('Iliada'),kick(),.6);add(at('zapłacić'),kick(),.6);ding(at('anuluj')+.6,.11)
if f=='paracet':
    for s in S: add(s-.05,tone(698,.35,7),.07);add(s+.14,tone(523,.5,6),.06)
    for w in ('sam','sumują','wątrobę','limitu'): add(at(w),kick(),.5)
    for i in range(4): add(at('sto')-.1+i*.3,tone(880 if i%2 else 660,.26,2,1),.05)
if f=='czerniak':
    for F,a in ((130.8,1),(196,.6),(261.6,.4),(392,.2)): bed+=a*np.sin(2*np.pi*F*t+.4*np.sin(t*.4+F))*(.6+.4*np.sin(t*.3+F))
    bed*=.009
    for s in S:
        for i,F in enumerate((1046,1318,1568)): add(s-.05+i*.07,tone(F,.6,7),.035)
    for w in ('czerniaka','niższe','krwawi'): add(at(w),kick(),.5)
if f=='przeplot':
    for s in S: add(s-.08,nz(.12,1500,7000,lambda p:np.sin(np.pi*p)**2),.12)
    for z in (3,4,15):
        for i in range(9): add(S[z]+i*.09,nz(.05,2000,8000,lambda p:(1-p)**2),.10)
    add(at('Trzydzieści'),tone(196,.6,5),.14);add(at('jeden'),tone(784,.5,6),.1);add(at('jeden')+.1,tone(1174,.6,6),.1)
if f=='szal':
    for i,T in enumerate(np.arange(0,tl['total']-.5,.25)):
        F=(523,659,784,659,587,698,880,698)[i%8]
        add(T,tone(F,.18,16),.022)
        if i%2==0: add(T,tone(F/4,.2,10),.045)
    for s in S: add(s-.05,pop(560),.13)
    for w in ('nieprawda','słodzik','zachowania'): add(at(w),kick(),.55)
if f=='klarna':
    for i,s in enumerate(S): add(s-.05,tone(880 if i%2 else 1174,.18,16),.09);add(s+.03,tone(1318 if i%2 else 880,.2,14),.07)
    for i in range(16): add(S[3]+i*.12,pop(700+(i*71)%400),.05)
    for w in ('Niższa','Zapamiętaj'): add(at(w),kick(),.6)
if f=='bramki':
    for z in range(4): add(z*.13,lp(tone((392,523,659,784)[z],.5,5,1),4000),.06)
    for a in np.arange(at('Trzy',1)-2.4,at('Zmieniaj')-.1,.5): add(a,nz(.05,2500,8000,lambda p:(1-p)**3),.10)
    for w,k0 in (('Trzy',1),('Dwa',0),('Jeden',0)): add(at(w,k0),kick(),.7);add(at(w,k0),tone(220,.4,7),.09)
    for T in (at('Zmieniaj'),at('rację')):
        for i,F in enumerate((523,659,784,1046)): add(T+i*.09,lp(tone(F,.6,5,1),4500),.07)
    for i in range(30): add(S[15]+1.2+i*.05,pop(400+(i*37)%500),.05)
    for i in range(24): add(S[17]+1+i*.13,nz(.08,1000,5000,lambda p:np.sin(np.pi*p)),.05)
if f=='diesel':
    hum=.6+.4*np.sin(2*np.pi*11*t);bed+=lp(np.sign(np.sin(2*np.pi*48*t)),260)*hum*.014
    for s in S: add(s-.08,nz(.25,2500,8000,lambda p:np.sin(np.pi*p)*(.6+.4*np.sin(p*90))),.04)
    for w in ('czysty','czterdzieści','wybuchła','kłamać'): add(at(w),kick(),.65)
    add(at('teście')-.1,tone(988,.3,10),.08);add(at('ograniczał')-.2,nz(1.2,80,700,lambda p:np.sin(np.pi*p)),.14)
X16=dict(opus=('pluck',(262,330,392,494),.5,'paper'),astra=('pad',(110,165,220,277),0,'air'),grok=('type',(147,),0,'paper'),deepseek=('pad',(98,147,196,247),0,'bub'),ktora=('pulse',(131,196),.4,'clack'),eim=('drone',(55,58.3),0,'glitch'),prompt=('pluck',(330,392,523,440),.3,'click'),zmysla=('pluck',(294,370,440,370),.6,'pen'),wstrzyk=('drone',(65.4,98),0,'boom'),kula=('beat',(55,),.5,'boom'),rad=('pad',(92.5,138.6,185,220),0,'air'),krew=('pulse',(110,165),.5,'boom'),placebo=('pluck',(392,494,587,494),.7,'bub'),dieta=('beat',(110,),.42,'click'),urodziny=('pluck',(523,659,784,659),.25,'pop'),tokeny=('type',(196,),0,'print'))
X16.update(prawnik=('type',(147,),0,'boom'),glos=('pulse',(196,165),.45,'air'),narada=('pulse',(110,131),.4,'glitch'),bialka=('pad',(131,196,247,330),0,'bub'),lizus=('pluck',(330,415,494,659),.4,'pop'),lot=('pluck',(262,392,330,523),.5,'air'),wyciek=('pulse',(98,117),.3,'click'),nawyki=('pluck',(294,370,440,587),.45,'bub'),sen=('pad',(110,131,165,220),0,'air'),grejpfrut=('beat',(131,175),.42,'pop'),wrzody=('drone',(98,147),0,'bub'),dym=('drone',(73,110),0,'paper'),zarowka=('pluck',(196,233,294,349),.5,'click'),olow=('beat',(98,131),.4,'boom'),recepta=('pad',(123,147,185),0,'pen'),czterdziesci=('drone',(65,98),0,'type' if 0 else 'paper'),pilka=('beat',(147,196),.36,'pop'),szachy=('pluck',(220,262,330,440),.55,'click'),goryl=('beat',(110,82),.5,'boom'),pianka=('pluck',(349,440,523,698),.5,'pop'),powtorki=('pluck',(262,330,440,392),.6,'pen'),kodak=('type',(110,),0,'print'),kaseta=('pulse',(131,175),.28,'glitch'),karty=('pad',(147,175,220,294),0,'paper'))
if f in X16:
    kind,Fs,step,tr=X16[f];end=tl['total']
    if kind in('pad','drone'):
        for i,F in enumerate(Fs): bed+=np.sin(2*np.pi*F*t+.5*np.sin(t*.4+i))*(.6+.4*np.sin(t*.27+i*2))/(1+i*.4)
        if kind=='drone': bed+=lp(rng.normal(size=n),140)*1.5
        bed*=.011
    if kind=='pluck':
        for i,T in enumerate(np.arange(0,end-.6,step)): add(T,tone(Fs[i%4]/2,.5,7),.035);i%4==0 and add(T,tone(Fs[0]/4,.7,4),.06)
    if kind in('pulse','beat'):
        for i,T in enumerate(np.arange(0,end-.6,step)):
            add(T,kick() if kind=='beat' and i%2==0 else lp(tone(Fs[i//8%len(Fs)],.3,9,1),900),.16 if kind=='beat' else .05);add(T+step/2,nz(.04,5000,11000,lambda p:(1-p)**3),.03)
    if kind=='type':
        for q in W:
            for j in range(min(4,len(q['w'])//2)): add(q['a']+j*.055,nz(.03,1800,7000,lambda p:(1-p)**4),.05)
    for i,s in enumerate(S[1:]):
        T=s-.12
        if tr=='paper': add(T,nz(.22,1500,8000,lambda p:np.sin(np.pi*p)*(.6+.4*np.sin(p*70))),.12)
        if tr=='air': add(T-.15,wh(.6,2200),.10);add(s,tone((880,1174,988,1318)[i%4],.9,4),.035)
        if tr=='bub': [add(T+j*.06,pop(380+j*140),.11) for j in range(3)]
        if tr=='clack': [add(T+j*.035,nz(.03,1200,6000,lambda p:(1-p)**3),.13) for j in range(8)]
        if tr=='glitch': add(T,tone((180,240,140)[i%3],.13,3,1)*np.sign(np.sin(R(.13)*900)),.10);add(T,nz(.1,2000,9000,lambda p:1-p),.08)
        if tr=='click': add(T+.06,pop(300),.25);add(T+.1,nz(.03,1500,6000,lambda p:(1-p)**3),.16)
        if tr=='pen': add(T,nz(.3,2500,7000,lambda p:np.sin(np.pi*p)*(.5+.5*np.sin(p*60))),.07)
        if tr=='boom': add(T+.1,kick(),.5);add(T-.1,wh(.35,1800),.10)
        if tr=='pop': add(T+.05,pop(500+60*(i%5)),.22)
        if tr=='print': add(T,nz(.35,900,5000,lambda p:(np.sin(p*120)>0)*.8),.07)
e=np.convolve(np.abs(v),np.ones(4800)/4800,'same');m=v+(fx+bed)*(1-.35*np.clip(e/.06,0,1));k=int(.6*SR);m[-k:]*=np.linspace(1,0,k);m=np.tanh(m*1.05)
with wave.open(f'{f}.wav','wb') as q:q.setnchannels(1);q.setsampwidth(2);q.setframerate(SR);q.writeframes((np.clip(m,-1,1)*32767).astype('<i2').tobytes())
print(f,'fx/głos',round(float(np.sqrt((fx**2).mean()+(bed**2).mean())/np.sqrt((v**2).mean())),2))
