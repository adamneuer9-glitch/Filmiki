"""10 lektur spada w bit na stos, ołówek 2027 patrzy coraz bardziej przerażony. 360 klatek: 300 stos + 60 finał."""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
W = int(os.environ.get('W', 720)); reset(W, W * 16 // 9, int(os.environ.get('SPP', 8))); world((.02, .025, .05), 1); desk(); bokeh(80); backwall()
T = ['LALKA', 'WESELE', 'DZIADY CZ. III', 'ZBRODNIA I KARA', 'PAN TADEUSZ', 'ANTYGONA', 'MAKBET', 'PRZEDWIOŚNIE', 'FERDYDURKE', 'TANGO']
CO = [(.5, .02, .05), (.7, .36, .02), (.03, .1, .4), (.03, .03, .035), (.03, .27, .1), (.62, .53, .4), (.28, .02, .3), (.02, .3, .4), (.75, .2, .02), (.45, .02, .18)]
gold = mat('gold', (1, .86, .58), .6, emit=.35); dark = mat('dk', (.05, .02, .01), .5); BH = .82; BS = []
for i, (t, c) in enumerate(zip(T, CO)):
    e = book(4.1 - .12 * (i % 3), 2.7, BH, c, (0, 0, 0)); m = dark if i in (5, 1) else gold; q = text(t, min(.62, 5.6 / len(t) ), m, .008); q.rotation_euler = (math.pi / 2, 0, 0); q.location = (0, -1.36, BH / 2); q.parent = e
    for x in (-1, 1): k = box('band', .05, .02, BH * .8, m, 0, (x * 1.72, -1.352, BH / 2)); k.parent = e
    BS.append((e, .1 * math.sin(i * 2.1), .07 * math.sin(i * 1.9 + .6)))
P = Pencil(4.6, (1, .52, .03), '2027')
KEY = area((5, -8, 9), (0, 0, 3), (1, .72, .45), 1150, 2); RIM = area((-7, 4, 9), (0, 0, 4), (.35, .52, 1), 1200, 2.5); FIL = area((-4, -10, 5), (0, 0, 4), (1, .78, .6), 230, 4)
cam = camera(48, .24)
def frame(f):
    n = min(10, f // 30 + 1); l = f % 30 if f < 300 else 99; t = f / 30; imp = math.exp(-max(0, l - 6) / 3) if l >= 6 and l < 99 else 0
    for i, (e, dx, rz) in enumerate(BS):
        vis = i < n
        for c in [e] + list(e.children): c.hide_render = not vis
        z = i * BH; u = (f - i * 30); ry = 0
        if 0 <= u < 6: k = u / 6; z += 6.5 * (1 - k * k); ry = .35 * (1 - k); 
        elif u >= 6: v = u - 6; z += .1 * abs(math.sin(v * .9)) * math.exp(-v / 3); ry = .03 * math.sin(v) * math.exp(-v / 4)
        sway = .012 * math.sin(t * 2.2) * max(0, n - 4) * i * .12
        z -= .03 * imp * (1 if i < n - 1 else 0); e.location = (-.55 + dx + sway, .3, z); e.rotation_euler = (0, ry, rz + .5 * (1 - min(1, max(0, u) / 6)))
    top = lerp((n - 1), n, min(1, l / 8)) * BH if f < 300 else 10 * BH; pn = min(1, f / 270); fin = smooth(300, 316, f)
    hop = .28 * math.exp(-((l - 9) / 3) ** 2)
    px = 2.15; z = hop
    P.pose(px, -1.6, z, turn=lerp(-.5, -.05, fin), lean=.05 * imp + .02 * math.sin(t * 2), sq=1 - .07 * imp, look=(lerp(-.8, -.05, fin), lerp(max(-.3, min(1, (top - 4.6) / 3)), .1, fin)), lid=max(0, math.exp(-((f - 330) / 2.2) ** 2)), brow=(lerp(.4, 1.9, pn), lerp(-.05, -.5, pn)), mouth=(lerp(.8, -.7, pn), .15), op=(.9 * smooth(150, 240, f) * (1 - fin)), feet=((0, hop), (0, hop)), tear=smooth(240, 330, f) if f > 240 else 0, hands=None if f < 180 else ((-.75, -.5, lerp(1.6, P.ez - .5, smooth(180, 200, f) * (1 - fin))), (.75, -.5, lerp(1.6, P.ez - .5, smooth(180, 200, f) * (1 - fin)))))
    cz = lerp(3.0, 5.2, smooth(60, 290, f)); d = lerp(15, 20.5, smooth(30, 290, f)); sh = .05 * imp
    aim(cam, (.62 + sh * math.sin(f * 3), -d, cz + .5 + sh * math.cos(f * 4)), (.62, 0, cz - .1), focus=d - 1.4, roll=.008 * imp * math.sin(f * 2))
if __name__ == '__main__':
    import time
    OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True); fr = [int(q) for q in sys.argv[2].split(',')] if len(sys.argv) > 2 else [f for f in range(360) if (f < 300 and f % 30 < 12) or f % 2 == 0]
    for f in fr:
        p = f'{OUT}/{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 5000: continue
        t0 = time.time(); frame(f); render(p); print('F', f, round(time.time() - t0, 1), flush=True)
