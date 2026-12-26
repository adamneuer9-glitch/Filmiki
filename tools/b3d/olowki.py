"""Scena 1: 2026 (ogryzek) żegna się z 2027. Klatki: python olowki.py OUT start end step [proc] """
import sys, os, math, random
sys.path.insert(0, os.path.dirname(__file__)); from lib import *
from lib import S as SDIR
OUT, a, b, st = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); N = 258
s = reset(int(os.environ.get('W', 648)), int(os.environ.get('W', 648)) * 16 // 9, int(os.environ.get('SPP', 10))); world((.012, .018, .04), 1); desk(); bokeh(); backwall()
PRE = {o.name for o in bpy.data.objects}; OLD = Pencil(2.95, (.75, .3, .035), '2026', True, 3); OLD_ALL = [o for o in bpy.data.objects if o.name not in PRE]; NEW = Pencil(4.9, (1, .52, .03), '2027')
book(5.2, 3.4, .75, (.05, .1, .22), (-4.6, 5.2, 0), (0, 0, .15)); book(4.6, 3.2, .6, (.32, .04, .05), (-4.4, 5.3, .75), (0, 0, -.08)); book(4.8, 3.2, .8, (.04, .17, .12), (-4.7, 5.1, 1.35), (0, 0, .2)); book(5, 3.3, .7, (.25, .13, .05), (5.2, 5.6, 0), (0, 0, -.2)); book(4.4, 3.2, .7, (.12, .05, .2), (5.0, 5.4, .7), (0, 0, .1))
area((5.5, -4.5, 9), (0, 0, 2.2), (1, .68, .38), 1500, 1.6); area((-7, 3.5, 7), (0, 0, 2.5), (.35, .52, 1), 900, 2.5); area((-3, -9, 4), (0, 0, 2.5), (1, .72, .5), 170, 4); area((2, 6, 7), (1, 0, 4), (1, .5, .2), 500, 1.2)
cam = camera(52, .24)
rnd = random.Random(9); sm = [mat('sh', c, .6) for c in ((.9, .62, .34), (.75, .3, .035), (.6, .34, .16))]; hot = mat('hot', (1, .4, .08), emit=14); chips = []
for i in range(230):
    k = i % 5
    if k == 0: o = ball('c', rnd.uniform(.012, .028), hot, 8, 5)
    else:
        n = 9; r = rnd.uniform(.05, .15); wd = rnd.uniform(.04, .1); arc = rnd.uniform(2, 5); vs = []
        for j in range(n + 1): t = arc * j / n; q = r * (1 + .25 * j / n); vs += [(q * math.cos(t), -wd, q * math.sin(t)), (q * math.cos(t) * .8, wd, q * math.sin(t) * .8 + .05)]
        o = obj('c', vs, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)], sm[i % 3])
    chips.append((o, rnd.uniform(-.45, .45), rnd.uniform(-.45, .3), rnd.uniform(.3, 4.0), [rnd.uniform(-1, 1) for _ in range(6)]))
OLD_HID = [(o, o.hide_render) for o in OLD_ALL]
def frame(f):
    t = f / 30; br = math.sin(t * 2.4) * .006
    w = smooth(.3, 2.0, t); ox = lerp(-1.75, -.42, w); ph = w * 5 * math.pi; walk = math.sin(math.pi * w)
    feet = tuple((math.sin(ph + q) * .2 * min(1, walk * 2), max(0, math.cos(ph + q)) * .2 * min(1, walk * 2)) for q in (0, math.pi))
    hug = smooth(1.7, 2.6, t) * (1 - smooth(4.0, 4.7, t)); reach = smooth(.9, 2.0, t); hold = smooth(4.1, 4.8, t); go = smooth(5.1, 7.0, t); d = lerp(.1, 3.2, go) if go > 0 else -9
    nx = .95 - .12 * hug; bl = lambda c: math.exp(-((t - c) / .07) ** 2); close = smooth(2.2, 2.7, t) * (1 - smooth(3.7, 4.1, t))
    oh = OLD.LEG + .78; ozs = oh + OLD.ez - .62; nzs = oh + NEW.ez - .78
    # ręce: idzie z wyciągniętą, potem obejmują się, potem trzymają za dłonie
    rx = lerp(ox + .8, nx - .15, reach); oR = (lerp(ox + .72, rx, reach), lerp(-.16, -.62, reach), lerp(ozs - .75, ozs + .05, reach)); oR = tuple(lerp(p, q, hug) for p, q in zip(oR, (nx + .16, -.66, ozs + .16)))
    hp = (.28, -.5, ozs - .5); oR = tuple(lerp(p, q, hold) for p, q in zip(oR, hp)); oL = (ox - .72, -.2, ozs - .75); oL = tuple(lerp(p, q, hug) for p, q in zip(oL, (nx - .2, -.66, ozs - .32)))
    if go > .02: oR = tuple(lerp(p, q, smooth(0, .5, go)) for p, q in zip(oR, (ox + .75, -.3, ozs - .4)))
    nL = (nx - .74, -.2, nzs - .95); nL = tuple(lerp(p, q, hug) for p, q in zip(nL, (ox - .46, -.42, ozs + .1))); nL = tuple(lerp(p, q, hold) for p, q in zip(nL, (hp[0] + .06, hp[1] - .04, hp[2] + .03))); nL = tuple(lerp(p, q, smooth(5.6, 6.4, t) * (1 - smooth(7.1, 7.7, t))) for p, q in zip(nL, (nx - 1.15, -.45, nzs - .25)))
    nR = (nx + .74, -.2, nzs - .95); nR = tuple(lerp(p, q, hug) for p, q in zip(nR, (ox + .2, -.72, ozs - .05)))
    oz = -go * .0; sad = smooth(5.2, 6.0, t) * (1 - smooth(7.5, 7.9, t)); smile = smooth(7.5, 8.0, t)
    for o, h in OLD_HID: o.hide_render = h  # stan wyjściowy co klatkę: klatki nie idą po kolei
    OLD.pose(ox - .1 * go, 0, abs(math.sin(ph)) * .05 * walk, turn=lerp(.42, .2, hug), lean=.1 * hug + math.sin(ph) * .045 * walk + .02 * math.sin(t * 2), sq=1 + br, look=(.55 * (1 - .4 * hold), .55), lid=max(lerp(lerp(.3, .22, hold), 1, close), bl(.55), bl(4.9)), low=.12, brow=(.2 + .2 * hold, -.45 * (1 - hold) ), mouth=(lerp(lerp(-.25, .75, max(close, hold)), .8, go), .15), feet=feet, hands=(('w', *oL, .5 * hug), ('w', *oR, .3 * hug)), dis=d)
    if go >= .93:
        for o in OLD_ALL: o.hide_render = True
    NEW.pose(nx, .02, 0, turn=lerp(-.35, .1, smooth(6.6, 7.4, t)) - .1 * hug, lean=-.12 * hug - .05 * smooth(5.4, 6.2, t) * (1 - smile), sq=1 - br, look=(lerp(lerp(-.6, -.45, sad), .02, smooth(6.9, 7.5, t)), lerp(-.75, .12, smile) if t > 5 else -.7), lid=max(lerp(.12, 1, close), .3 * sad, bl(1.2), bl(5.6), bl(7.25), .16), low=.1 + .15 * smile, brow=(.35 + .45 * smile, lerp(-.12, -.6, max(sad, .5 * hold)) * (1 - smile) - .22 * smile), mouth=(lerp(lerp(.45, .8, close), lerp(-.7, .9, smile), smooth(5.2, 5.8, t)), .16 + .03 * smile), hands=(('w', *nL), ('w', *nR, .62 * hug)), tear=smooth(6.3, 7.9, t) if t > 6.3 else 0)
    for (o, x, y, z, q) in chips:
        z0 = z + .3; st_ = 5.1 + 1.55 * (1 - z0 / 5) + q[5] * .1; u = t - st_; o.hide_render = not 0 < u < 1.9
        if not o.hide_render:
            e = min(1, u / .25); o.location = (ox + x - u * (1.0 + q[0] * .7) - .35 * u * u, y - .5 + q[1] * .7 * u, z0 + u * (.75 + .6 * q[2]) + .15 * math.sin(u * 5 + q[3] * 6)); o.rotation_euler = (q[2] * 9 * u + q[0] * 3, q[3] * 8 * u, q[4] * 9 * u); k = e * (1 - smooth(1.2, 1.9, u)); o.scale = (k, k, k)
    zoom = smooth(6.4, 7.7, t); sw = t * .05
    aim(cam, (lerp(.1 + .35 * math.sin(t * .35 - .5), .95, zoom), lerp(-14.0 + 1.5 * smooth(.5, 3.2, t), -8.2, zoom), lerp(3.5, 4.7, zoom)), (lerp(.12, .93, zoom), 0, lerp(2.95, 4.35, zoom)), focus=lerp(13.5 - 1.5 * smooth(.5, 3.2, t), 7.75, zoom))
if __name__ == '__main__':
    import time
    os.makedirs(OUT, exist_ok=True)
    for f in sorted(range(a, min(b, N)), key=lambda q: (q % 4 != 0, q % 2 != 0, q)) if st == 1 else range(a, min(b, N), st):
        p = f'{OUT}/{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 5000 and '--force' not in sys.argv: continue
        t0 = time.time(); frame(f); render(p); print('F', f, round(time.time() - t0, 1), flush=True)
