"""Blender (bpy) – postacie-ołówki i scenografia do rolek LekturyWminute. Własne modele, bez cudzych plików."""
import bpy, math, random, os
from mathutils import Vector, Matrix
S = os.environ.get('B3D', '/tmp/b3d')
R = 0.5
def smooth(a, b, x):
    x = max(0, min(1, (x - a) / (b - a))) if b != a else float(x >= a); return x * x * (3 - 2 * x)
def lerp(a, b, t): return a + (b - a) * t

def reset(w=720, h=1280, spp=24):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; s.cycles.device = 'CPU'; s.cycles.samples = spp; s.cycles.use_denoising = True
    s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = 0.04
    s.cycles.max_bounces = 5; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.transparent_max_bounces = 24
    s.cycles.sample_clamp_indirect = 4; s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False
    s.render.resolution_x = w; s.render.resolution_y = h; s.render.use_persistent_data = True
    s.view_settings.view_transform = 'AgX'
    try: s.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 96
    s.world = bpy.data.worlds.new('w'); s.world.use_nodes = True
    return s
def world(c, k=1.0):
    n = bpy.context.scene.world.node_tree.nodes['Background']; n.inputs[0].default_value = (*c, 1); n.inputs[1].default_value = k
def link(o): bpy.context.scene.collection.objects.link(o); return o

def mat(name, col, rough=0.5, metal=0.0, coat=0.0, emit=0.0, sss=0.0, dis=None, bump=0.0, bscale=20):
    """Zwykły materiał; dis = węzeł wartości rozpadu (0..1) wspólny dla postaci."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.12
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if sss: b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (0.1, 0.04, 0.02)
    if bump:
        n = nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bscale; n.inputs['Detail'].default_value = 5
        q = nt.nodes.new('ShaderNodeBump'); q.inputs['Strength'].default_value = bump; nt.links.new(n.outputs[0], q.inputs['Height']); nt.links.new(q.outputs[0], b.inputs['Normal'])
    if dis is not None: add_dissolve(m, dis)
    return m
def add_dissolve(m, reg):
    nt = m.node_tree; N = nt.nodes; L = nt.links; out = N['Material Output']; src = out.inputs[0].links[0].from_socket
    g = N.new('ShaderNodeNewGeometry'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = 5; no.inputs['Detail'].default_value = 6
    L.new(g.outputs['Position'], no.inputs['Vector'])
    sx = N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Position'], sx.inputs[0])
    v = N.new('ShaderNodeValue'); v.outputs[0].default_value = -9; reg.append(v)
    # pole = szum*1.6 + (4 - z)*0.35 ; znika gdy pole < próg
    a = N.new('ShaderNodeMath'); a.operation = 'MULTIPLY_ADD'; L.new(sx.outputs[2], a.inputs[0]); a.inputs[1].default_value = -0.35; a.inputs[2].default_value = 1.4
    c = N.new('ShaderNodeMath'); c.operation = 'MULTIPLY_ADD'; L.new(no.outputs[0], c.inputs[0]); c.inputs[1].default_value = 1.6; L.new(a.outputs[0], c.inputs[2])
    d = N.new('ShaderNodeMath'); d.operation = 'SUBTRACT'; L.new(c.outputs[0], d.inputs[0]); L.new(v.outputs[0], d.inputs[1])
    gt = N.new('ShaderNodeMath'); gt.operation = 'GREATER_THAN'; gt.inputs[1].default_value = 0; L.new(d.outputs[0], gt.inputs[0])
    ed = N.new('ShaderNodeMath'); ed.operation = 'LESS_THAN'; ed.inputs[1].default_value = 0.07; L.new(d.outputs[0], ed.inputs[0])
    em = N.new('ShaderNodeEmission'); em.inputs[0].default_value = (1, .32, .05, 1); em.inputs[1].default_value = 7
    m1 = N.new('ShaderNodeMixShader'); L.new(ed.outputs[0], m1.inputs[0]); L.new(src, m1.inputs[1]); L.new(em.outputs[0], m1.inputs[2])
    tr = N.new('ShaderNodeBsdfTransparent'); m2 = N.new('ShaderNodeMixShader'); L.new(gt.outputs[0], m2.inputs[0]); L.new(tr.outputs[0], m2.inputs[1]); L.new(m1.outputs[0], m2.inputs[2])
    L.new(m2.outputs[0], out.inputs[0])

def obj(name, verts, faces, m, sm=True):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.materials.append(m)
    if sm: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    me.update(); return link(bpy.data.objects.new(name, me))
def ball(name, r, m, seg=40, ring=24, half=False, sc=(1, 1, 1)):
    vs, fs = [], []; top = math.pi / 2 if half else math.pi
    for i in range(ring + 1):
        a = top * i / ring
        for j in range(seg):
            b = 2 * math.pi * j / seg; vs.append((r * sc[0] * math.sin(a) * math.cos(b), r * sc[1] * math.sin(a) * math.sin(b), r * sc[2] * math.cos(a)))
    for i in range(ring):
        for j in range(seg): fs.append((i * seg + j, (i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg))
    return obj(name, vs, fs, m)
def box(name, sx, sy, sz, m, bev=0.03, loc=(0, 0, 0), rot=(0, 0, 0)):
    x, y, z = sx / 2, sy / 2, sz / 2
    o = obj(name, [(a * x, b * y, c * z) for a in (-1, 1) for b in (-1, 1) for c in (-1, 1)], [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, False)
    if bev: q = o.modifiers.new('b', 'BEVEL'); q.width = bev; q.segments = 3
    o.location = loc; o.rotation_euler = rot; return o
def tube(name, r, m, n=16):
    cu = bpy.data.curves.new(name, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r; cu.bevel_resolution = 5; cu.use_fill_caps = True
    sp = cu.splines.new('POLY'); sp.points.add(n - 1); cu.materials.append(m); o = link(bpy.data.objects.new(name, cu)); return o
def tube_set(o, pts):
    sp = o.data.splines[0]; n = len(sp.points)
    # Catmull-Rom przez punkty kontrolne
    P = [Vector(p) for p in pts]; P = [P[0] * 2 - P[1]] + P + [P[-1] * 2 - P[-2]]; k = len(P) - 3
    for i in range(n):
        u = i / (n - 1) * k; a = min(int(u), k - 1); t = u - a; p0, p1, p2, p3 = P[a:a + 4]
        q = 0.5 * ((2 * p1) + (p2 - p0) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t + (3 * p1 - p0 - 3 * p2 + p3) * t ** 3)
        sp.points[i].co = (*q, 1)
FONT = None
def text(s, size, m, ext=0.004, al='CENTER'):
    global FONT
    if FONT is None or FONT.name not in bpy.data.fonts: FONT = bpy.data.fonts.load(S + '/barlow.ttf')
    c = bpy.data.curves.new('txt', 'FONT'); c.body = s; c.size = size; c.font = FONT; c.extrude = ext; c.align_x = al; c.align_y = 'CENTER'; c.materials.append(m)
    return link(bpy.data.objects.new('txt', c))

def hexr(th):
    a = (th + math.pi / 2 + math.pi / 6) % (math.pi / 3) - math.pi / 6
    return lerp(R * math.cos(math.pi / 6) / math.cos(a), R * 0.93, 0.22)

class Pencil:
    """Postać-ołówek. L = długość lakierowanej części ze stożkiem, old = ogryzek."""
    LEG = 0.8
    def __init__(s, L, paint, year, old=False, seed=1):
        s.L, s.old, s.dis = L, old, []; s.root = link(bpy.data.objects.new('root', None)); rnd = random.Random(seed)
        ch, tip = (0.62, 0.17) if old else (1.05, 0.0); s.cz = L - ch
        bites = [(rnd.uniform(0, 6.28), rnd.uniform(0.15, L - ch - .1), rnd.uniform(.1, .17)) for _ in range(26)] if old else []
        bites = [b for b in bites if abs((b[0] - 4.71 + 3.14) % 6.28 - 3.14) > 0.75]
        vs, fs, att, tipa = [], [], [], []; seg, ring = 144, 150
        for i in range(ring + 1):
            z = L * i / ring
            for j in range(seg):
                t = 2 * math.pi * j / seg; h = hexr(t); c = tip + (L - z) * (R * 1.02 - tip) / ch
                if old: c += 0.02 * math.sin(3 * t + 1) + 0.012 * math.sin(7 * t)
                r = min(h, c)
                for (bt, bz, br) in bites:
                    dt = ((t - bt + 3.1416) % 6.2832 - 3.1416) * R; d = math.hypot(dt, z - bz) / br
                    if d < 1: r -= 0.055 * (1 - d * d) ** 2
                vs.append((r * math.cos(t), r * math.sin(t), z)); att.append(h - c); tipa.append(z)
        for i in range(ring):
            for j in range(seg): fs.append((i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j))
        vs.append((0, 0, L + (0.05 if old else 0))); att.append(1); tipa.append(L)
        for j in range(seg): fs.append((ring * seg + j, ring * seg + (j + 1) % seg, len(vs) - 1))
        m = bpy.data.materials.new('body'); m.use_nodes = True; nt = m.node_tree; N, K = nt.nodes, nt.links; b = N['Principled BSDF']
        s.body = obj('body', vs, fs, m); a = s.body.data.attributes.new('cut', 'FLOAT', 'POINT'); a.data.foreach_set('value', att)
        at = N.new('ShaderNodeAttribute'); at.attribute_name = 'cut'; tc = N.new('ShaderNodeTexCoord'); sx = N.new('ShaderNodeSeparateXYZ'); K.new(tc.outputs['Object'], sx.inputs[0])
        def gt(sock, v, lt=False): q = N.new('ShaderNodeMath'); q.operation = 'LESS_THAN' if lt else 'GREATER_THAN'; K.new(sock, q.inputs[0]); q.inputs[1].default_value = v; return q.outputs[0]
        def mix(f, A, B):
            q = N.new('ShaderNodeMix'); q.data_type = 'RGBA'; K.new(f, q.inputs[0])
            for k, V in ((6, A), (7, B)):
                if isinstance(V, tuple): q.inputs[k].default_value = (*V, 1)
                else: K.new(V, q.inputs[k])
            return q.outputs[2]
        mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (14, 14, 1.6); K.new(tc.outputs['Object'], mp.inputs[0]); wn = N.new('ShaderNodeTexNoise'); wn.inputs['Detail'].default_value = 6; K.new(mp.outputs[0], wn.inputs[0])
        wood = mix(wn.outputs[0], (.42, .22, .09), (.92, .66, .38))
        pn = N.new('ShaderNodeTexNoise'); pn.inputs['Scale'].default_value = 9; pn.inputs['Detail'].default_value = 9; pn.inputs['Roughness'].default_value = .65; K.new(tc.outputs['Object'], pn.inputs[0])
        col = mix(gt(pn.outputs[0], .64), paint, wood) if old else paint
        w = gt(at.outputs['Fac'], 0); c2 = mix(w, col, wood); c3 = mix(gt(sx.outputs[2], L - (0.1 if old else 0.26)), c2, (.025, .025, .03)); K.new(c3, b.inputs['Base Color'])
        b.inputs['Roughness'].default_value = .5 if old else .32
        inv = gt(at.outputs['Fac'], 0, True); cw = N.new('ShaderNodeMath'); cw.operation = 'MULTIPLY'; K.new(inv, cw.inputs[0]); cw.inputs[1].default_value = .25 if old else .9; K.new(cw.outputs[0], b.inputs['Coat Weight']); b.inputs['Coat Roughness'].default_value = .3 if old else .08
        bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = .25 if old else .06; bp.inputs['Distance'].default_value = .05; K.new(wn.outputs[0], bp.inputs['Height']); K.new(bp.outputs[0], b.inputs['Normal'])
        D = s.dis if old else None
        if old: add_dissolve(m, s.dis)
        met = mat('fer', (.62, .6, .56) if not old else (.42, .36, .28), .28 if not old else .5, 1, dis=D); er = mat('er', (.9, .3, .34) if not old else (.45, .2, .2), .75, sss=.15, dis=D)
        blk = mat('limb', (.05, .032, .025), .45, coat=.3, dis=D); s.sk = mat('lid', tuple(q * .8 for q in paint), .6, dis=D)
        prof = [(-.02, .5), (-.05, .53), (-.12, .53), (-.16, .49), (-.2, .53), (-.27, .53), (-.31, .49), (-.35, .53), (-.42, .53), (-.46, .5)]
        s.fer = s.lathe('fer', prof, met); s.er = s.lathe('er', [(-.44, .47), (-.6, .475), (-.7, .46), (-.76, .4), (-.78, .3), (-.785, .001)], er)
        parts = [s.body, s.fer, s.er]
        # twarz na przedniej ściance
        ez = s.cz - .42; s.ez = ez; fy = -.455; s.eyes = []; s.lids = []; s.low = []
        ew = bpy.data.materials.new('eye'); ew.use_nodes = True; E = ew.node_tree; en, ek = E.nodes, E.links; eb = en['Principled BSDF']; tc = en.new('ShaderNodeTexCoord'); nm = en.new('ShaderNodeVectorMath'); nm.operation = 'NORMALIZE'; ek.new(tc.outputs['Object'], nm.inputs[0])
        dt = en.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; ek.new(nm.outputs[0], dt.inputs[0]); dt.inputs[1].default_value = (0, -1, 0)
        cr = en.new('ShaderNodeValToRGB'); ek.new(dt.outputs['Value'], cr.inputs[0]); el = cr.color_ramp.elements
        el[0].position = .76; el[0].color = (.9, .87, .82, 1); el[1].position = .775; el[1].color = (.07, .03, .012, 1)
        for p, c in ((.86, (.34, .15, .05, 1)), (.905, (.2, .08, .03, 1)), (.915, (.004, .004, .004, 1))): e = el.new(p); e.color = c
        ek.new(cr.outputs[0], eb.inputs['Base Color']); eb.inputs['Roughness'].default_value = .08; eb.inputs['Coat Weight'].default_value = 1
        if old: add_dissolve(ew, s.dis)
        gl = mat('glint', (1, 1, 1), emit=6, dis=D)
        for sx_ in (-1, 1):
            h = link(bpy.data.objects.new('eh', None)); h.location = (sx_ * .205, fy + .02, ez); h.scale = (1.06, .4, 1.24); h.parent = s.root
            e = ball('eye', .172, ew); e.parent = h; g = ball('gl', .026, gl, 12, 8); g.parent = h; g.location = (.055, -.165, .065)
            l = ball('lid', .186, s.sk, half=True); l.parent = h; q = ball('low', .184, s.sk, half=True); q.parent = h; s.eyes.append(e); s.lids.append(l); s.low.append(q); h['g'] = 1; e['side'] = sx_
        ink = mat('ink', (.03, .012, .008), .5, dis=D); s.brow = [tube('br', .03, ink), tube('br', .03, ink)]; s.mouth = tube('mo', .024, ink, 24)
        s.lash = [tube('la', .017, ink), tube('la', .017, ink)]
        s.open = ball('open', .1, mat('mouth', (.12, .01, .012), .5, dis=D)); s.fy = fy
        for o in s.brow + s.lash + [s.mouth, s.open]: o.parent = s.root
        s.tear = ball('tear', .05, mat('tear', (.75, .9, 1), .02, coat=1, emit=.5), sc=(1, .6, 1.35)); s.tear.parent = s.root; s.trail = tube('trail', .013, mat('tr', (.8, .92, 1), .03, coat=1, emit=.25)); s.trail.parent = s.root
        if year:
            t = text(year, .5 if not old else .4, mat('yr', (.05, .02, .008), .6, dis=D), .006); t.rotation_euler = (math.pi / 2, -math.pi / 2, 0); t.location = (0, -.447, (ez - .55) * .47 if old else ez - 1.35); t.parent = s.root; parts.append(t)
        s.arm = [tube('arm', .052, blk, 22) for _ in 'ab']; s.leg = [tube('leg', .06, blk, 14) for _ in 'ab']; s.hand = []; s.shoe = []
        for _ in 'ab':
            h = link(bpy.data.objects.new('hand', None)); 
            for (p, r, sc) in (((0, 0, 0), .1, (1, .75, 1)), ((.07, 0, .06), .042, (1.7, 1, 1)), ((.09, 0, .005), .042, (1.8, 1, 1)), ((.07, 0, -.05), .04, (1.7, 1, 1)), ((-.01, -.03, .1), .04, (1, 1, 1.5))): f = ball('f', r, blk, 20, 12, sc=sc); f.location = p; f.parent = h
            s.hand.append(h); q = ball('shoe', .17, blk, 28, 16, sc=(.85, 1.35, .62)); s.shoe.append(q)
        for o in parts: o.parent = s.root
        s.all = [s.root]
    def lathe(s, n, prof, m):
        seg = 72; vs = [(r * math.cos(2 * math.pi * j / seg), r * math.sin(2 * math.pi * j / seg), z) for z, r in prof for j in range(seg)]
        return obj(n, vs, [((i + 1) * seg + j, (i + 1) * seg + (j + 1) % seg, i * seg + (j + 1) % seg, i * seg + j) for i in range(len(prof) - 1) for j in range(seg)], m)
    def pose(s, x=0, y=0, z=0, turn=0, lean=0, pitch=0, sq=1, look=(0, 0), lid=.12, low=0, brow=(0, 0), mouth=(.5, .16), op=0, feet=((0, 0), (0, 0)), hands=None, tear=0, dis=-9, base=None):
        """hands: ((x,y,z) lokalnie dla każdej ręki) albo ('w', x,y,z) w świecie. lid 0 otwarte – 1 zamknięte."""
        H = s.LEG + .78; rt = Matrix.Translation((x, y, z + H - .35 * (1 - sq))) @ Matrix.Rotation(turn, 4, 'Z') @ Matrix.Rotation(lean, 4, 'Y') @ Matrix.Rotation(pitch, 4, 'X') @ Matrix.Diagonal((1 + (1 - sq) * .5, 1 + (1 - sq) * .5, sq, 1))
        s.root.matrix_world = rt; W = lambda p: rt @ Vector(p); ez, fy = s.ez, s.fy
        for e, l, q in zip(s.eyes, s.lids, s.low):
            e.rotation_euler = (-look[1] * .5, 0, look[0] * .55); l.rotation_euler = (lerp(-1.0, .62, lid), 0, 0); q.rotation_euler = (math.pi + lerp(1.0, -.62, low + max(0, lid - .7) * 1.4), 0, 0)
        for i, sd in enumerate((-1, 1)):
            r, tl = brow; tube_set(s.brow[i], [(sd * (.205 + dx), fy - .03 - .02 * (1 - abs(dx) * 5), ez + .27 + r * .1 + dz + dx * tl) for dx, dz in ((-.12, 0), (0, .035), (.12, 0))])
        for i, sd in enumerate((-1, 1)):
            s.lash[i].hide_render = lid < .8; tube_set(s.lash[i], [(sd * .205 + u * .185, fy + .02 - .078 * math.sqrt(max(0, 1 - u * u)), ez - .02 - .07 * (1 - u * u)) for u in (-1, -.6, -.2, .2, .6, 1)])
        cv, wd = mouth; mz = ez - .36; o = max(op, 0)
        tube_set(s.mouth, [(u * wd, fy - .012, mz + cv * .13 * (u * u - .5)) for u in (-1, -.6, -.2, .2, .6, 1)]); s.mouth.hide_render = o > .15
        s.open.hide_render = o <= .15; s.open.location = (0, fy + .02, mz - .02); s.open.scale = (lerp(.7, 1.1, o), .5, lerp(.5, 1.7, o))
        s.tear.hide_render = s.trail.hide_render = not 0 < tear < 1; tz = ez - .16 - tear * .75; s.tear.location = (.27, fy - .02, tz); tube_set(s.trail, [(.27, fy + .002, lerp(ez - .13, tz, k)) for k in (0, .5, 1)])
        for i, sd in enumerate((-1, 1)):
            sh = W((sd * .47, -.08, ez - .78 if not s.old else ez - .62)); hd = (hands or (None, None))[i]
            push = 0
            if hd is not None and len(hd) == 5 and hd[0] == 'w': push = hd[4]; hd = hd[:4]
            if hd is None: hd = (sd * .72, -.16, ez - 1.75 if not s.old else ez - 1.35)
            p = Vector(hd[1:]) if hd[0] == 'w' else W(hd); d = p - sh; mid = sh + d * .5; slack = max(.0, 1.25 - d.length) * .55
            mid += Vector((rt.to_3x3() @ Vector((sd * .75, -.35, -.55))).normalized()) * slack * (1 - min(1, push * 2)) + Vector((sd * .12, -1, -.25)) * push; tube_set(s.arm[i], [sh, mid, p]); q = (p - mid).normalized()
            s.hand[i].matrix_world = Matrix.Translation(p) @ Vector((1, 0, 0)).rotation_difference(q).to_matrix().to_4x4()
            fdx, fdz = feet[i]; hip = W((sd * .2, 0, -.74)); bd = Matrix.Rotation(turn, 4, 'Z'); ft = Vector((x, y, z)) + bd @ Vector((sd * .23, 0, 0)) + Vector((fdx, 0, .1 + fdz)); kn = (hip + ft) / 2 + bd @ Vector((sd * .03, -.1 - fdz * .5, .04)); tube_set(s.leg[i], [hip, kn, ft])
            s.shoe[i].matrix_world = Matrix.Translation(ft + bd @ Vector((0, -.08, 0))) @ bd @ Matrix.Rotation(fdz * .8, 4, 'X')
        for v in s.dis: v.outputs[0].default_value = dis

def area(loc, tgt, col, e, size=1.0):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = e; l.color = col; l.size = size; o = link(bpy.data.objects.new('a', l)); o.location = loc; o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def camera(lens=50, f=2.0):
    c = bpy.data.cameras.new('c'); c.lens = lens; c.sensor_fit = 'VERTICAL'; c.sensor_height = 36; c.dof.use_dof = True; c.dof.aperture_fstop = f; o = link(bpy.data.objects.new('c', c)); bpy.context.scene.camera = o; return o
def aim(cam, loc, tgt, focus=None, roll=0):
    cam.location = loc; d = Vector(tgt) - Vector(loc); cam.rotation_euler = (d.to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ Matrix.Rotation(roll, 4, 'Z')).to_euler(); cam.data.dof.focus_distance = focus or d.length
def desk(c1=(.10, .042, .018), c2=(.33, .16, .07)):
    m = bpy.data.materials.new('desk'); m.use_nodes = True; N, K = m.node_tree.nodes, m.node_tree.links; b = N['Principled BSDF']; tc = N.new('ShaderNodeTexCoord'); mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (.35, 4.5, 1); K.new(tc.outputs['Object'], mp.inputs[0])
    n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.5; n.inputs['Detail'].default_value = 9; n.inputs['Distortion'].default_value = .8; K.new(mp.outputs[0], n.inputs[0]); r = N.new('ShaderNodeValToRGB'); K.new(n.outputs[0], r.inputs[0]); r.color_ramp.elements[0].position = .32; r.color_ramp.elements[0].color = (*c1, 1); r.color_ramp.elements[1].position = .7; r.color_ramp.elements[1].color = (*c2, 1); K.new(r.outputs[0], b.inputs['Base Color'])
    b.inputs['Roughness'].default_value = .42; q = N.new('ShaderNodeBump'); q.inputs['Strength'].default_value = .25; q.inputs['Distance'].default_value = .04; K.new(n.outputs[0], q.inputs['Height']); K.new(q.outputs[0], b.inputs['Normal'])
    return obj('desk', [(-40, -14, 0), (40, -14, 0), (40, 16, 0), (-40, 16, 0)], [(0, 1, 2, 3)], m, False)
def book(w, d, h, col, loc, rot=(0, 0, 0)):
    """Leżąca książka: okładka + kartki; w = szerokość grzbietu widoczna od przodu."""
    e = link(bpy.data.objects.new('book', None)); c = mat('cov', col, .5, coat=.25, bump=.05, bscale=60); p = mat('pg', (.82, .74, .6), .85)
    for o in (box('t', w, d, .06, c, .02, (0, 0, h - .03)), box('b', w, d, .06, c, .02, (0, 0, .03)), box('s', w, .07, h, c, .025, (0, -d / 2 + .035, h / 2)), box('p', w - .16, d - .16, h - .1, p, 0, (0, .03, h / 2))): o.parent = e
    e.location = loc; e.rotation_euler = rot; return e
def bokeh(n=60, seed=4, y=13, cols=((1, .42, .08), (1, .6, .2), (1, .2, .07), (.2, .4, 1)), k=5):
    r = random.Random(seed); ms = [mat('bk', c, emit=k) for c in cols]
    for i in range(n): o = ball('bk', r.uniform(.07, .13), r.choice(ms), 12, 8); o.location = (r.uniform(-9, 9), y + r.uniform(-2, 3), r.uniform(1.2, 13))
def render(path): bpy.context.scene.render.filepath = path; bpy.ops.render.render(write_still=True)

def backwall(col=(.05, .06, .11), y=17):
    m = mat('wall', col, .9); obj('wall', [(-30, y, -2), (30, y, -2), (30, y, 24), (-30, y, 24)], [(0, 1, 2, 3)], m, False)
    area((-6, y - 4, 11), (-5, y, 6), (.3, .45, 1), 520, 2); area((7, y - 4, 4), (6, y, 5), (1, .45, .15), 750, 2)
