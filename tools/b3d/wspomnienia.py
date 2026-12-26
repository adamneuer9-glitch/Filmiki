"""8 krótkich ujęć „Klasa 2026” po 40 klatek (render co 2). python wspomnienia.py OUT start end [ujęcie]"""
import sys, os, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from lib import *
W = int(os.environ.get('W', 720)); reset(W, W * 16 // 9, int(os.environ.get('SPP', 8))); world((.02, .025, .05), 1); desk(); bokeh(); backwall()
Y = Pencil(4.4, (1, .52, .03), None); PRE = set(bpy.data.objects); 
def made(fn): a = set(bpy.data.objects); r = fn(); return r, [o for o in bpy.data.objects if o not in a]
Yo = [o for o in PRE if o.name.split('.')[0] in ('root','body','fer','er','eh','eye','gl','lid','low','br','la','mo','open','tear','trail','arm','leg','hand','f','shoe')]
(B, Bo) = made(lambda: Pencil(4.0, (.03, .22, .75), None)); (C, Co) = made(lambda: Pencil(4.7, (.7, .03, .05), None)); (D, Do) = made(lambda: Pencil(3.6, (.03, .42, .14), None))
cols = [(.32, .04, .05), (.05, .1, .22), (.04, .17, .12), (.45, .2, .03), (.16, .05, .24), (.05, .2, .28)]
def pile(x, y, n, hs=.55, w=3.0): return made(lambda: [book(w - .1 * (i % 3), 2.1, hs, cols[i % 6], (x + .12 * math.sin(i * 2.3), y, i * hs), (0, 0, .13 * math.sin(i * 1.7 + 1))) for i in range(n)])[1]
P1 = pile(0, -.95, 5) ; P2 = pile(1.7, .2, 6, .6)
pap = mat('pap', (.86, .85, .8), .8); red = mat('red', (.75, .02, .03), .6); ink2 = mat('i2', (.03, .03, .06), .6)
def sheet():
    e = link(bpy.data.objects.new('sheet', None)); b = box('pp', 2.5, .03, 3.3, pap, .01); b.parent = e
    for s_, z, q, m in (('KARTKÓWKA', 1.1, .56, red), ('imię: ..................', .55, .26, ink2), ('1. ............................', .1, .24, ink2), ('2. ............................', -.4, .24, ink2), ('3. ............................', -.9, .24, ink2)): t = text(s_, q, m, .003); t.rotation_euler = (math.pi / 2, 0, 0); t.location = (0, -.03, z); t.parent = e
    return e
SH, So = made(sheet)
scr = mat('scr', (.55, .75, 1), emit=5); 
def phone():
    e = link(bpy.data.objects.new('ph', None)); a = box('ph1', 1.05, .1, 1.9, mat('phb', (.02, .05, .14), .35, coat=1), .05); a.parent = e; b = box('ph2', .95, .02, 1.78, scr, 0, (0, .06, 0)); b.parent = e
    for q in (0, .24): k = ball('len', .085, mat('le', (.005, .005, .01), .1, coat=1)); k.location = (-.32, -.05, .7 - q); k.scale = (1, .35, 1); k.parent = e
    return e
PH, Po = made(phone); PL = area((0, -1.3, 3.0), (0, .3, 4.2), (.5, .72, 1), 60, .8)
bub = bpy.data.materials.new('bub'); bub.use_nodes = True; bb = bub.node_tree.nodes['Principled BSDF']; bb.inputs['Transmission Weight'].default_value = .9; bb.inputs['Roughness'].default_value = .03; bb.inputs['Base Color'].default_value = (.7, .9, 1, 1); bb.inputs['Coat Weight'].default_value = 1; bb.inputs['IOR'].default_value = 1.08; BU = ball('bub', 1, bub)
KEY = area((5.5, -5.5, 9), (0, 0, 2.6), (1, .7, .42), 1500, 1.8); RIM = area((-7, 3.5, 7), (0, 0, 2.5), (.35, .52, 1), 900, 2.5); FIL = area((-3, -9, 4), (0, 0, 2.5), (1, .75, .55), 190, 4)
cam = camera(52, .24); cam.data.shift_x = .0
ALL = {'Y': Yo, 'B': Bo, 'C': Co, 'D': Do, 'P1': P1, 'P2': P2, 'S': So, 'T': Po, 'U': [BU]}
def show(*k):
    for n, l in ALL.items():
        for o in l: o.hide_render = n not in k
def light(k=1500, r=900, fi=190, ph=0): KEY.data.energy = k; RIM.data.energy = r; FIL.data.energy = fi; PL.data.energy = ph
H = Pencil.LEG + .78
def shot(n, f):
    t = f / 30; e = 1 - math.exp(-f / 5); sh = -.75; light(); wob = math.sin(t * 5); bl = lambda c: math.exp(-((t - c) / .06) ** 2)
    def cm(d=11, z=3.6, tz=3.0, x=.75, tx=.8, roll=0, foc=None): aim(cam, (x + .25 * t, -d + .7 * t, z), (tx, 0, tz), focus=foc or d - .7 * t - .45, roll=roll)
    if n == 0:   # „W tym roku się uczę”: dumny za stosem książek
        show('Y', 'P1'); hop = abs(math.sin(t * 7)) * .16 * math.exp(-t * 2.2)
        Y.pose(0, .45, hop, turn=.05, lean=.04 * wob, sq=1 - .05 * math.exp(-t * 6), look=(.1, .15), lid=max(.08, bl(.8)), brow=(1, .0), mouth=(1, .19), hands=(('w', -.62, -.75, 2.95 + hop * .5), ('w', .68, -.8, 2.95 + hop * .5))); cm(10.5, 4.6, 3.35)
    if n == 1:   # 3 dni później: śpi oparty o stos
        show('Y', 'P2', 'U'); br = math.sin(t * 3.4); light(620, 1300, 90)
        Y.pose(-.15, 0, 0, turn=.12, lean=.2 + .012 * br, sq=1 + .012 * br, lid=1, brow=(.1, -.15), mouth=(.2, .1), op=.32 + .08 * br, hands=(('w', -1.0, -.4, 1.9), ('w', .95, -.45, 2.3)))
        q = .3 + .17 * (br * .5 + .5); BU.scale = (q, q, q); p = Y.root.matrix_world @ Vector((.2, -.5, Y.ez - .3)); BU.location = (p.x + q * .8, p.y - q * .7, p.z - .05); cm(10.8, 3.5, 3.05)
    if n == 2:   # „Dzisiaj jest kartkówka?!”
        show('Y', 'S'); sl = 1 - math.exp(-f / 2.2); shake = .05 * math.sin(f * 2.4) * math.exp(-t * 1.2)
        Y.pose(-.2 + shake, .3, .1 * math.exp(-t * 5), turn=.1, lean=shake, sq=1 + .1 * math.exp(-t * 4), look=(.25, -.45), lid=0, brow=(2.0, -.35), mouth=(0, .1), op=.95, hands=((-.85, -.45, Y.ez - .55), (.85, -.45, Y.ez - .55)))
        SH.location = (.75, -1.9, lerp(-1.5, 1.75, sl)); SH.scale = (.82,) * 3; SH.rotation_euler = (-.12, lerp(1.2, .1, sl), -.16); cm(11.5, 3.9, 3.4)
    if n == 3:   # streszczenie o 23:58, światło telefonu
        show('Y', 'T'); light(25, 330, 5, 95)
        Y.pose(0, 0, 0, turn=.02, pitch=.1, look=(.18 * math.sin(t * 9), -.75), lid=.3 + .5 * bl(.7), low=.15, brow=(.1, -.2), mouth=(-.25, .12), hands=(('w', -.5, -1.2, 2.4), ('w', .5, -1.2, 2.4)))
        PH.location = (0, -1.25, 2.55); PH.rotation_euler = (-.38, 0, 0); PH.scale = (.85,) * 3; PL.location = (0, -1.15, 3.3); PL.rotation_euler = (Vector((0, -.3, 4.4)) - Vector((0, -1.15, 3.3))).to_track_quat('-Z', 'Y').to_euler(); cm(9.2, 4.2, 3.6, x=.85, tx=.9)
    if n == 4:   # spóźnienie nr 47: bieg
        show('Y'); ph = t * 22; x = lerp(-1.1, .9, t / 1.33)
        for o in P2:
            pass
        Y.pose(x, 0, abs(math.sin(ph)) * .28, turn=.75, lean=.26, look=(.5, .1), lid=0, brow=(1.5, -.4), mouth=(-.6, .15), op=.45, feet=((math.sin(ph) * .75, max(0, math.cos(ph)) * .6 + abs(math.sin(ph)) * .2), (-math.sin(ph) * .75, max(0, -math.cos(ph)) * .6 + abs(math.sin(ph)) * .2)), hands=((-.8 + .2 * math.sin(ph), -.9 * math.sin(ph), 1.9), (.8, .9 * math.sin(ph), 1.9)), tear=0)
        aim(cam, (x * .75 + .7, -11.5, 2.4), (x * .75 + .7, 0, 2.9), focus=10.4, roll=.06)
    if n == 5:   # „kto chętny do tablicy?”: wszyscy patrzą w podłogę
        show('Y', 'B', 'C'); s = e
        for P, x, k, tn in ((B, -1.05, -.7, -.3), (Y, .3, .3, .05), (C, 1.6, .8, .35)): P.pose(x, .3 * (x != .3), 0, turn=lerp(0, tn, s), lean=.02 * math.sin(t * 3 + x), sq=lerp(1.03, .94, s), look=(lerp(0, k, s), lerp(.3, -.9, s)), lid=lerp(0, .32, s), brow=(1.0, -.4), mouth=(-.15, .09))
        cm(13.2, 3.6, 3.0)
    if n == 6:   # śmiech, kiedy nie wolno
        show('Y', 'D'); j = .055 * math.sin(f * 1.9); j2 = .055 * math.sin(f * 2.1 + 1)
        Y.pose(1.0, 0, abs(j), turn=-.3, lean=-.1 + j, sq=1 + j * .5, look=(-.6, -.2), lid=.98, brow=(1.1, -.25), mouth=(1.1, .17), op=.8, tear=min(.98, .15 + t * .5), hands=((-.3, -.62, Y.ez - .45), (.3, -.6, 1.4)))
        D.pose(-.45, 0, abs(j2), turn=.3, lean=.1 + j2, sq=1 + j2 * .5, look=(.6, .3), lid=.98, brow=(1.1, -.25), mouth=(1.1, .17), op=.95, tear=min(.98, .3 + t * .45), hands=((-.3, -.6, 1.0), (.75, -.4, D.ez - .4))); cm(9.8, 3.7, 3.3, roll=.03 * math.sin(t * 6))
    if n == 7:   # ta jedna ekipa
        show('Y', 'B', 'C', 'D'); 
        for i, (P, x, y) in enumerate(((D, -1.6, -.35), (B, -.45, .3), (Y, .7, -.3), (C, 1.95, .3))):
            h = abs(math.sin(t * 9.42 / 2 * 1 + (i % 2) * 1.57)) * .3; P.pose(x, y, h, turn=-.1 * (x - .3), lean=.07 * math.sin(t * 9.42 + i), sq=1 + .05 * math.sin(t * 9.42 + i), look=(-.12 * (x - .3), .1), lid=.05 + .9 * (i == 1), low=.2, brow=(1.4, -.1), mouth=(1.1, .19), op=.75 * (i in (0, 3)), feet=((0, h), (0, h)), hands=((-.8, -.35, P.ez + .55), (.8, -.35, P.ez + .55)))
        cm(15.5, 3.8, 3.2, x=.3, tx=.35)
if __name__ == '__main__':
    import time
    OUT, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(OUT, exist_ok=True); fr = [int(q) for q in sys.argv[4].split(',')] if len(sys.argv) > 4 else range(a, b, 2)
    for f in fr:
        p = f'{OUT}/{f:04d}.jpg'
        if os.path.exists(p) and os.path.getsize(p) > 5000: continue
        t0 = time.time(); shot(f // 40, f % 40); render(p); print('F', f, round(time.time() - t0, 1), flush=True)
