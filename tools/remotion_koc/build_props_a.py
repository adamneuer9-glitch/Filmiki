# Rolka A v4 – props dla kompozycji ReelA (głos v26b.wav)
import json
FPS = 30
W = json.load(open('public/v26b_words.json'))
def at(word, after=0.0):
    for w, s, e in W:
        if s >= after and w.lower().strip(',.?!').startswith(word.lower()):
            return s
    raise SystemExit('brak slowa ' + word)
F = lambda t: int(round(t * FPS))
end_t = W[-1][2]
dur = F(end_t + 0.9)
t200a = at('200')
sc = [
    dict(t='hook', f=0),
    dict(t='proof', f=F(at('żeby') - 0.05), src='real_l200.jpg', w=860, h=725, hl=[2, 63, 66, 25], zo='15% 80%', zs=1.12,
         label='200 ZŁ NA VINTED 😳', from_='right'),
    dict(t='photo', f=F(at('chodzi') - 0.05), src='real_koc.jpg', h=700, zs=1.15, zo='50% 50%', fast=True,
         sticker='W ACTION: 54,95 ZŁ', sx=60, sy=540, credit='fot. o2.pl'),
    dict(t='news', f=F(at('Produkt') - 0.05), cards=[
        dict(site='o2.pl', date='24.08.2026', title='„Sarenkowy” koc z Action podbija internet. Ceny zwalają z nóg', mark='Ceny zwalają z nóg'),
        dict(site='boop.pl', date='23.07.2026', title='W Action 54,95 zł. Na OLX już ponad 300 złotych', mark='ponad 300 złotych'),
        dict(site='moj.powiat.pl', title='Viralowe koce wróciły do Action. Klienci kupują po kilka sztuk', mark='po kilka sztuk'),
        dict(site='biznesinfo.pl', date='24.08.2026', title='Polacy rzucili się na ten koc z Action. (…) W sieci odsprzedają za krocie', mark='odsprzedają za krocie'),
    ], step=10),
    dict(t='proof', f=F(at('wystawili') - 0.05), src='real_l130.jpg', w=860, h=770, hl=[1, 74, 74, 24], zo='10% 90%', zs=1.1,
         label='VINTED: 130 ZŁ', from_='left'),
    dict(t='proof', f=F(at('Niektóre') - 0.05), src='real_l190.jpg', w=780, h=813, hl=[1, 72, 86, 26], zo='10% 90%', zs=1.1,
         label='190 ZŁ · 43 ❤️', from_='right'),
    dict(t='photo', f=F(at('200', 13) - 0.1), src='real_vinted200.jpg', w=900, h=900, zs=1.18, zo='70% 30%', hl=[[50, 24, 38, 14, 6]],
         tag='NOWY Z METKĄ: 200 ZŁ', credit='screen: Vinted / o2.pl'),
    dict(t='photo', f=F(at('ponieważ') - 0.05), src='real_action.jpg', h=666, zs=1.2, zo='50% 40%', fast=True,
         sticker='PÓŁKI PUSTE', sx=60, sy=480),
    dict(t='photo', f=F(at('po', 17.3) - 0.05), src='real_koc.jpg', h=700, zs=1.35, zo='40% 60%', fast=True, credit='fot. o2.pl'),
    dict(t='compare', f=F(at('musieli') - 0.05)),
    dict(t='end', f=F(at('To', 20.5) - 0.05)),
]
for s in sc:
    if 'from_' in s: s['from'] = s.pop('from_')
# NB: Photo hl format: [x,y,w,h,delay]
sfx = []
for i, s in enumerate(sc[1:]):
    sfx.append(dict(s='whoosh.wav', f=max(0, s['f'] - 4), v=0.5))
for t in [F(t200a), F(at('55')), F(at('200', 13)), F(at('czterokrotnie'))]:
    sfx.append(dict(s='pop.wav', f=t, v=0.6))
sfx.append(dict(s='ding.wav', f=sc[-1]['f'] + 20, v=0.5))
sfx.append(dict(s='pop.wav', f=0, v=0.7)); sfx.append(dict(s='pop.wav', f=8, v=0.6)); sfx.append(dict(s='pop.wav', f=16, v=0.8))
hook_end = sc[1]['f']
props = dict(voice='v26b.wav', words=W, scenes=sc, sfx=sfx, durationInFrames=dur, hookEnd=hook_end, capStart=hook_end)
json.dump(props, open('props/r26b.json', 'w'), ensure_ascii=False)
print('dur', dur / FPS, [(s['t'], s['f'], round(s['f']/FPS,2)) for s in sc])
