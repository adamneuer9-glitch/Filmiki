// Klocki 3D: materiały, organiczne bryły z SDF, postać Kofeinek, cząsteczki, człowiek ze szkła. Wszystko własne modele.
import * as T from 'three';
export {T};
export const clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export const lerp = (a, b, t) => a + (b - a) * t;
export const sm = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); };
export const back = x => { x = clamp(x); const c = 1.9; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2; };
export const pop = (t, a, d = .38) => t < a ? 0.0001 : Math.max(.0001, back((t - a) / d));
export const V = (x = 0, y = 0, z = 0) => new T.Vector3(x, y, z);
export const rnd = s => { let a = s * 7919 + 13; return () => { a = (a * 1664525 + 1013904223) % 4294967296; return a / 4294967296; }; };

export function mat(c, o = {}) {
  return new T.MeshPhysicalMaterial({color: c, roughness: .45, clearcoat: .35, clearcoatRoughness: .3, ...o});
}
export function mesh(g, m, p, s, cast = true) {
  const o = new T.Mesh(g, m); if (p) o.position.set(...p); if (s) Array.isArray(s) ? o.scale.set(...s) : o.scale.setScalar(s);
  o.castShadow = cast; o.receiveShadow = true; return o;
}
export const SPH = new T.SphereGeometry(1, 40, 28), SPHL = new T.SphereGeometry(1, 16, 12);
export function rbox(w, h, d, r = .08, seg = 4) { // zaokrąglone pudełko
  const s = new T.Shape(), x = w / 2 - r, y = h / 2 - r;
  s.absarc(x, y, r, 0, Math.PI / 2); s.absarc(-x, y, r, Math.PI / 2, Math.PI); s.absarc(-x, -y, r, Math.PI, 1.5 * Math.PI); s.absarc(x, -y, r, 1.5 * Math.PI, 2 * Math.PI);
  const b = Math.min(r * .6, d * .3), g = new T.ExtrudeGeometry(s, {depth: d - 2 * b, bevelSize: b, bevelThickness: b, bevelSegments: seg, curveSegments: 8}); g.translate(0, 0, -(d - 2 * b) / 2); return g;
}
export function tube(pts, r, m, seg = 60, rs = 12) { return mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts.map(p => V(...p))), seg, r, rs), m); }
export function glowTex() {
  const c = document.createElement('canvas'); c.width = c.height = 128; const x = c.getContext('2d'), g = x.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, 'rgba(255,255,255,1)'); g.addColorStop(.25, 'rgba(255,255,255,.45)'); g.addColorStop(.6, 'rgba(255,255,255,.09)'); g.addColorStop(1, 'rgba(255,255,255,0)'); x.fillStyle = g; x.fillRect(0, 0, 128, 128);
  return new T.CanvasTexture(c);
}
const GT = glowTex();
export function glow(c, s, o = 1) { const p = new T.Sprite(new T.SpriteMaterial({map: GT, color: c, transparent: true, opacity: o, blending: T.AdditiveBlending, depthWrite: false})); p.scale.setScalar(s); return p; }
export function bg(c1, c2, c3) {
  const c = document.createElement('canvas'); c.width = 270; c.height = 480; const x = c.getContext('2d'), g = x.createRadialGradient(135, 205, 10, 135, 220, 330);
  g.addColorStop(0, c1); g.addColorStop(.5, c2); g.addColorStop(1, c3); x.fillStyle = g; x.fillRect(0, 0, 270, 480); const t = new T.CanvasTexture(c); t.colorSpace = T.SRGBColorSpace; return t;
}
export function lights(s, {key = 0xfff0dd, k = 2.6, rim = 0x7fb4ff, r = 2.2, amb = .55, pos = [3.5, 6, 6], size = 5, shadow = true} = {}) {
  const a = new T.DirectionalLight(key, k); a.position.set(...pos); a.castShadow = shadow; a.shadow.mapSize.set(1024, 1024); const c = a.shadow.camera; c.left = c.bottom = -size; c.right = c.top = size; c.far = 30; a.shadow.bias = -.0006; a.shadow.normalBias = .03; a.shadow.radius = 5;
  const b = new T.DirectionalLight(rim, r); b.position.set(-4, 3, -5); s.add(a, a.target, b, new T.HemisphereLight(0xffffff, 0x443355, amb)); return a;
}

// ---------- SDF -> siatka (surface nets)
const el = (p, c, r) => { const x = (p[0] - c[0]) / r[0], y = (p[1] - c[1]) / r[1], z = (p[2] - c[2]) / r[2], k = Math.hypot(x, y, z); return (k - 1) * Math.min(...r) * (k > 1 ? 1 : 1); };
const cap = (p, a, b, r1, r2 = r1) => { const d = [b[0] - a[0], b[1] - a[1], b[2] - a[2]], q = [p[0] - a[0], p[1] - a[1], p[2] - a[2]], h = clamp((q[0] * d[0] + q[1] * d[1] + q[2] * d[2]) / (d[0] ** 2 + d[1] ** 2 + d[2] ** 2)); return Math.hypot(q[0] - d[0] * h, q[1] - d[1] * h, q[2] - d[2] * h) - lerp(r1, r2, h); };
const smin = (a, b, k) => { const h = Math.max(k - Math.abs(a - b), 0) / k; return Math.min(a, b) - h * h * k * .25; };
export const sdf = {el, cap, smin};
export function field(f, lo, hi, st) {
  const n = [0, 1, 2].map(i => Math.ceil((hi[i] - lo[i]) / st) + 1), [nx, ny, nz] = n, v = new Float32Array(nx * ny * nz), id = (i, j, k) => i + nx * (j + ny * k);
  for (let k = 0; k < nz; k++) for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) v[id(i, j, k)] = f([lo[0] + i * st, lo[1] + j * st, lo[2] + k * st]);
  const ix = new Int32Array(nx * ny * nz).fill(-1), P = [], I = [], E = [[0, 1], [2, 3], [4, 5], [6, 7], [0, 2], [1, 3], [4, 6], [5, 7], [0, 4], [1, 5], [2, 6], [3, 7]];
  for (let k = 0; k < nz - 1; k++) for (let j = 0; j < ny - 1; j++) for (let i = 0; i < nx - 1; i++) {
    const c = []; let s = 0; for (let q = 0; q < 8; q++) { c[q] = v[id(i + (q & 1), j + (q >> 1 & 1), k + (q >> 2))]; if (c[q] < 0) s++; }
    if (!s || s === 8) continue; let x = 0, y = 0, z = 0, m = 0;
    for (const [a, b] of E) if (c[a] < 0 !== c[b] < 0) { const t = c[a] / (c[a] - c[b]); x += lerp(a & 1, b & 1, t); y += lerp(a >> 1 & 1, b >> 1 & 1, t); z += lerp(a >> 2, b >> 2, t); m++; }
    ix[id(i, j, k)] = P.length / 3; P.push(lo[0] + (i + x / m) * st, lo[1] + (j + y / m) * st, lo[2] + (k + z / m) * st);
  }
  for (let k = 1; k < nz - 1; k++) for (let j = 1; j < ny - 1; j++) for (let i = 1; i < nx - 1; i++) {
    const a = v[id(i, j, k)] < 0; const Q = (b, q) => { if (a === b) return; const [p0, p1, p2, p3] = q; a ? I.push(p0, p1, p2, p0, p2, p3) : I.push(p0, p2, p1, p0, p3, p2); };
    Q(v[id(i + 1, j, k)] < 0, [ix[id(i, j - 1, k - 1)], ix[id(i, j, k - 1)], ix[id(i, j, k)], ix[id(i, j - 1, k)]]);
    Q(v[id(i, j + 1, k)] < 0, [ix[id(i - 1, j, k - 1)], ix[id(i - 1, j, k)], ix[id(i, j, k)], ix[id(i, j, k - 1)]]);
    Q(v[id(i, j, k + 1)] < 0, [ix[id(i - 1, j - 1, k)], ix[id(i, j - 1, k)], ix[id(i, j, k)], ix[id(i - 1, j, k)]]);
  }
  const N = new Float32Array(P.length), e = st * .5;
  for (let i = 0; i < P.length; i += 3) { const p = [P[i], P[i + 1], P[i + 2]], g = [0, 1, 2].map(a => { const u = [...p], w = [...p]; u[a] += e; w[a] -= e; return f(u) - f(w); }), l = Math.hypot(...g) || 1; N[i] = g[0] / l; N[i + 1] = g[1] / l; N[i + 2] = g[2] / l; }
  const G = new T.BufferGeometry(); G.setAttribute('position', new T.Float32BufferAttribute(P, 3)); G.setAttribute('normal', new T.BufferAttribute(N, 3)); G.setIndex(I); return G;
}

// ---------- cząsteczki: kofeina (pomarańczowa) i adenozyna (niebieska) – ten sam kształt „klucza”, adenozyna ma ogonek
function ringShape(R, n, rot, cx) { const s = new T.Shape(); for (let i = 0; i <= n; i++) { const a = rot + i / n * 2 * Math.PI; i ? s.lineTo(cx + R * Math.cos(a), R * Math.sin(a)) : s.moveTo(cx + R * Math.cos(a), R * Math.sin(a)); } return s; }
const exo = {depth: .2, bevelSize: .07, bevelThickness: .07, bevelSegments: 4};
const G6 = new T.ExtrudeGeometry(ringShape(.4, 6, Math.PI / 6, -.2), exo), G5 = new T.ExtrudeGeometry(ringShape(.33, 5, 0, .33), exo); G6.translate(0, 0, -.1); G5.translate(0, 0, -.1);
export function molecule(kind, face = true, low = false) {
  const g = new T.Group(), caf = kind === 'caf', c = caf ? 0xff8a1c : 0x3f7dff, m = mat(c, {emissive: c, emissiveIntensity: caf ? .32 : .28, clearcoat: .8, roughness: .3}), S = low ? SPHL : SPH;
  g.add(mesh(G6, m), mesh(G5, m)); const b = mat(caf ? 0xffd9a0 : 0xbcd4ff, {roughness: .3});
  const balls = caf ? [[-.2, .55], [-.68, -.28], [.45, .48]] : [[-.62, .3]]; for (const [x, y] of balls) g.add(mesh(S, b, [x, y, 0], .13));
  if (!caf) { const t = mesh(new T.TorusGeometry(.17, .075, 10, 20), b, [.62, .5, 0]); g.add(t, mesh(S, b, [.86, .72, 0], .1)); }
  if (face) {
    const w = mat(0xffffff, {roughness: .2}), k = mat(0x15101c, {roughness: .2}), L = g.userData.lids = [];
    for (const s of [-1, 1]) { const x = -.12 + s * .17; g.add(mesh(S, w, [x, .08, .18], [.125, .15, .07], false), mesh(S, k, [x + (caf ? .02 : 0), caf ? .08 : .03, .235], [.06, .08, .03], false)); if (!caf) g.add(mesh(new T.SphereGeometry(1, 20, 12, 0, 2 * Math.PI, 0, Math.PI / 2), m, [x, .085, .185], [.14, .165, .1], false)); }
    const q = mesh(new T.TorusGeometry(.09, .022, 8, 16, Math.PI), k, [-.12, caf ? -.13 : -.22, .2], null, false); q.rotation.z = caf ? Math.PI : 0; g.add(q);
  }
  return g;
}

// ---------- Kofeinek
const BA = .84, BB = 1.08, BC = .66; // półosie ziarna
const surfZ = (x, y) => BC * Math.sqrt(Math.max(.02, 1 - (x / BA) ** 2 - (y / BB) ** 2));
import {CH} from './ch.js';
export class Bean {
  sz(x, y) { return this.cube ? this.C : this.C * Math.sqrt(Math.max(.02, 1 - (x / this.A) ** 2 - (y / this.B) ** 2)); }
  constructor(kind = 'bean') {
    const pi = kind === 'pill', cu = this.cube = kind !== 'bean'; this.A = cu ? .86 : .84; this.B = cu ? .92 : 1.08; this.C = cu ? .62 : .66; if (pi) { this.A = this.B = .98; this.C = .42; }
    const g = this.g = new T.Group(), b = this.body = new T.Group(); g.add(b);
    const brown = this.brown = mat(0x74340f, {roughness: .32, clearcoat: .9, clearcoatRoughness: .2, sheen: .4, sheenColor: new T.Color(0xffb070)}), dark = mat(cu ? 0x27365e : 0x3a1a0a, {roughness: .5});
    const G = new T.SphereGeometry(1, 200, 140), p = G.attributes.position, col = [];
    for (let i = 0; i < p.count; i++) {
      let x = p.getX(i), y = p.getY(i), z = p.getZ(i); const w = Math.sin(y * 3.1) * .13, d = Math.abs(x - w), top = sm(.47, .66, y), bk = sm(.05, -.2, z), k = Math.max(top, bk) * Math.exp(-((d / .085) ** 2));
      const q = 1 - .2 * k; p.setXYZ(i, x * this.A * q, y * this.B * q, z * this.C * q); const c = 1 - .72 * k; col.push(c, c, c);
    }
    G.setAttribute('color', new T.Float32BufferAttribute(col, 3)); G.computeVertexNormals(); brown.vertexColors = true; if (pi) { const pr = [[0, -.42], [.7, -.42], [.86, -.36], [.96, -.22], [.98, 0], [.96, .22], [.86, .36], [.7, .42], [0, .42]].map(q => new T.Vector2(...q)); b.add(mesh(new T.LatheGeometry(pr, 72).rotateX(Math.PI / 2), mat(CH.c, {roughness: .3, clearcoat: 1, emissive: CH.e, emissiveIntensity: .12, side: T.DoubleSide}))); } else if (cu) { const n = document.createElement('canvas'); n.width = n.height = 256; const q = n.getContext('2d'), im = q.createImageData(256, 256), r = rnd(3); for (let i = 0; i < 65536; i++) { const v = 90 + r() * 165; im.data.set([v, v, v, 255], i * 4); } q.putImageData(im, 0, 0); const t = new T.CanvasTexture(n); t.wrapS = t.wrapT = T.RepeatWrapping; t.repeat.set(.42, .42);
      b.add(mesh(rbox(1.72, 1.84, 1.24, .26, 6), mat(0xf3f7ff, {roughness: .55, clearcoat: .25, bumpMap: t, bumpScale: 1.6, emissive: 0x9fb4e0, emissiveIntensity: .1}))); } else b.add(mesh(G, brown));
    // oczy
    const white = mat(0xffffff, {roughness: .12, clearcoat: 1}), blk = mat(0x120b10, {roughness: .1, clearcoat: 1}), iris = mat(0x2fa36b, {roughness: .2, clearcoat: 1}); this.eyes = [];
    for (const s of [-1, 1]) {
      const e = new T.Group(); e.position.set(s * .275, .3, this.sz(.275, .3) - .06); e.rotation.y = cu ? 0 : s * .2; const ball = mesh(SPH, white, null, [.25, .3, .17], false), pu = new T.Group();
      pu.add(mesh(SPH, iris, [0, 0, 0], [.135, .155, .03], false), mesh(SPH, blk, [0, 0, .014], [.092, .108, .03], false), mesh(SPH, new T.MeshBasicMaterial({color: 0xffffff}), [.04, .06, .035], [.034, .038, .012], false));
      const lid = mesh(new T.SphereGeometry(1, 36, 18, 0, 2 * Math.PI, 0, Math.PI / 2), this.lidM ??= mat(pi ? CH.l : cu ? 0xcfdcf5 : 0x642c0d, {roughness: .4, side: T.DoubleSide}), null, [.268, .32, .2], false), low = mesh(lid.geometry, this.lidM, null, [.262, .31, .19], false);
      e.add(ball, pu, lid, low); b.add(e); const br = mesh(new T.CapsuleGeometry(.042, .25, 6, 12), dark, [s * .29, .72, this.sz(.29, .7) + .05], null, false); b.add(br); this.eyes.push({e, pu, lid, low, br, s});
    }
    // policzki
    for (const s of [-1, 1]) { const c = mesh(SPH, new T.MeshBasicMaterial({color: pi ? CH.k : cu ? 0xff7fae : 0xff7a4a, transparent: true, opacity: .45}), [s * .5, .0, this.sz(.5, .0) - .012], [.12, .08, .03], false); c.rotation.y = cu ? 0 : s * .65; b.add(c); }
    // usta – siatka na powierzchni ziarna
    const mk = (c, o = {}) => { const G = new T.PlaneGeometry(1, 1, 28, 8), m = new T.Mesh(G, new T.MeshStandardMaterial({color: c, roughness: .5, side: T.DoubleSide, ...o})); b.add(m); return m; };
    this.mo = mk(0x3a0a12); this.to = mk(0xe8596a); this.te = mk(0xffffff, {roughness: .2}); this.li = mk(0x2a0f08);
    // ręce, nogi
    const limb = this.limb = mat(cu ? 0x18a3a8 : 0x5a2c12, {roughness: .4}), glove = mat(0xffffff, {roughness: .5}), shoe = mat(cu ? 0xff3f8e : 0xff5a2a, {roughness: .3, clearcoat: 1}), sole = mat(0xffffff);
    this.arms = [-1, 1].map(s => { const m = mesh(new T.BufferGeometry(), limb), h = new T.Group(); h.add(mesh(SPH, glove, null, [.15, .16, .12])); const fi = []; for (let i = 0; i < 3; i++) { const f = mesh(new T.CapsuleGeometry(.05, .1, 6, 10), glove, [(i - 1) * .088, .17, 0]); f.rotation.z = -(i - 1) * .22; h.add(f); fi.push(f); } const th = mesh(new T.CapsuleGeometry(.05, .08, 6, 10), glove, [-s * .15, .03, .03]); th.rotation.z = s * .9; h.add(th, mesh(new T.TorusGeometry(.1, .04, 10, 20).rotateX(Math.PI / 2), glove, [0, -.13, 0])); g.add(m, h); return {s, m, h, fi}; });
    this.legs = [-1, 1].map(s => { const m = mesh(new T.BufferGeometry(), limb), h = new T.Group(); h.add(mesh(SPH, shoe, [0, .1, .09], [.17, .13, .27]), mesh(SPH, sole, [0, .03, .09], [.185, .06, .29]), mesh(new T.TorusGeometry(.085, .035, 10, 18).rotateX(Math.PI / 2), sole, [0, .21, -.02])); g.add(m, h); return {s, m, h}; });
  }
  patch(m, top, bot, w, y0, off) { const p = m.geometry.attributes.position; let i = 0; for (let v = 0; v <= 8; v++) for (let u = 0; u <= 28; u++, i++) { const k = u / 14 - 1, x = k * w, y = y0 + lerp(top(k), bot(k), v / 8); p.setXYZ(i, x, y, this.sz(x, y) + off); } p.needsUpdate = true; m.geometry.computeVertexNormals(); m.geometry.computeBoundingSphere(); }
  /** o: open 0-1, wide, smile -1..1, look[x,y], lid 0-1, low, brow[y,ang], hands [[x,y,z],[..]] w układzie postaci, point (0/1), lean, turn, sq, y (stopy od podłoża), hr rotacje dłoni */
  pose({open = 0, wide = 0, smile = .7, look = [0, 0], lid = .1, low = 0, brow = [0, 0], hands = null, lean = 0, turn = 0, pitch = 0, sq = 1, hip = .62, feet = [[0, 0, 0], [0, 0, 0]], hr = [0, 0], point = [0, 0], bob = 0} = {}) {
    const b = this.body; b.position.set(0, hip + this.B * sq * .93 + bob, 0); b.rotation.set(pitch, turn, -lean); b.scale.set(1 / Math.sqrt(sq), sq, 1 / Math.sqrt(sq)); b.updateMatrix();
    for (const q of this.eyes) { q.pu.position.set(look[0] * .1, look[1] * .12, .155 - .03 * (look[0] ** 2 + look[1] ** 2)); q.pu.rotation.set(-look[1] * .4, look[0] * .5, 0); q.lid.rotation.x = lerp(-1.25, .92, lid); q.low.rotation.x = Math.PI + lerp(1.3, -.35, low + Math.max(0, lid - .8)); q.br.position.y = .72 + brow[0] * .13; q.br.rotation.z = Math.PI / 2 + q.s * (-.12 + brow[1]); }
    const w = lerp(.2, .3, clamp(.5 + wide * .5)) * (1 - .12 * open), sag = smile * .13, h = open * .34, y0 = -.2, C = k => (1 - k * k);
    const top = k => -sag * C(k) * (1 - open * .85) + .018 * C(k), bot = k => top(k) - (h * Math.sqrt(C(k)) + .001);
    this.patch(this.mo, top, bot, w, y0, .012); const on = open > .07; this.mo.visible = this.to.visible = on; this.te.visible = open > .16; this.li.visible = true;
    if (on) this.patch(this.to, k => lerp(bot(k), top(k), .42 * C(k * .8)), bot, w * .8, y0, .02); if (open > .16) this.patch(this.te, top, k => top(k) - Math.min(.075, h * .3) * Math.sqrt(C(k)), w * .86, y0, .022);
    this.patch(this.li, k => top(k) + .022 * Math.sqrt(C(k) + .15), k => top(k) - (on ? .006 : .02) * Math.sqrt(C(k) + .15), w * 1.06, y0, .026);
    for (const a of this.arms) {
      const i = a.s < 0 ? 0 : 1, sh = V(a.s * this.A * .9, -.12, .05).applyMatrix4(b.matrix), H = hands?.[i] ? V(...hands[i]) : V(a.s * 1.18, hip + .55, .22), mid = sh.clone().add(H).multiplyScalar(.5), d = H.distanceTo(sh); mid.add(V(a.s * Math.max(0, 1.05 - d) * .45, -Math.max(.05, .75 - d * .5) * .5, .05));
      a.m.geometry.dispose(); a.m.geometry = new T.TubeGeometry(new T.CatmullRomCurve3([sh, mid, H]), 18, .068, 10); a.h.position.copy(H); const dir = H.clone().sub(mid).normalize(); a.h.quaternion.setFromUnitVectors(V(0, 1, 0), dir); a.h.rotateY(hr[i]); a.h.translateY(.12); a.fi[0].scale.y = a.fi[2].scale.y = point[i] ? .45 : 1; a.fi[1].scale.y = point[i] ? 1.6 : 1;
    }
    for (const l of this.legs) { const i = l.s < 0 ? 0 : 1, A = V(l.s * .32, -this.B * .82, 0).applyMatrix4(b.matrix), F = V(l.s * .34 + feet[i][0], feet[i][1], feet[i][2]), K = A.clone().add(V(F.x, F.y + .2, F.z - .02)).multiplyScalar(.5).add(V(l.s * .05, 0, .06)); l.m.geometry.dispose(); l.m.geometry = new T.TubeGeometry(new T.CatmullRomCurve3([A, K, V(F.x, F.y + .2, F.z - .02)]), 12, .08, 10); l.h.position.copy(F); l.h.rotation.y = l.s * .25; l.h.rotation.x = -feet[i][1] * .5; }
  }
}

// ---------- kubek
export function cup(c = 0xffffff, fill = .86) {
  const g = new T.Group(), p = [[0, 0], [.55, 0], [.62, .05], [.78, .5], [.86, 1.1], [.9, 1.3], [.88, 1.34], [.83, 1.3], [.78, 1.05], [.7, .5], [.52, .1], [0, .08]].map(q => new T.Vector2(...q)), m = mat(c, {roughness: .22, clearcoat: 1, side: T.DoubleSide});
  g.add(mesh(new T.LatheGeometry(new T.SplineCurve(p).getPoints(60), 64), m)); const h = mesh(new T.TorusGeometry(.32, .085, 14, 36, Math.PI * 1.15), m, [.8, .68, 0]); h.rotation.z = -Math.PI * .56; g.add(h);
  const cof = mesh(new T.CircleGeometry(1, 48).rotateX(-Math.PI / 2), mat(0x4a240e, {roughness: .12, clearcoat: 1}), [0, .1 + fill * 1.2, 0], .8 * (.72 + .28 * fill), false); g.add(cof); g.userData.cof = cof; return g;
}

// ---------- człowiek ze szkła
const shellF = `varying vec3 vN; varying vec3 vP; uniform vec3 c; uniform float k; void main(){ float f=1.-abs(dot(normalize(vN),normalize(vP))); float r=pow(f,2.2); gl_FragColor=vec4(c*(.10+r*1.35),(.10+r*.95)*k);
#include <colorspace_fragment>
}`;
export function shellMat(c = 0x8fd0ff, k = 1) { return new T.ShaderMaterial({transparent: true, depthWrite: false, blending: T.AdditiveBlending, uniforms: {c: {value: new T.Color(c)}, k: {value: k}}, vertexShader: 'varying vec3 vN; varying vec3 vP; void main(){ vec4 p=modelViewMatrix*vec4(position,1.); vN=normalMatrix*normal; vP=-p.xyz; gl_Position=projectionMatrix*p; }', fragmentShader: shellF}); }
let BODYG, BRAING;
export function brainGeo() {
  if (BRAING) return BRAING;
  const f = p => { const [x, y, z] = p; let d = el(p, [0, 0, 0], [.74, .66, .95]); d = Math.min(d, el(p, [0, -.42, -.62], [.42, .26, .34])); d = smin(d, cap(p, [0, -.4, -.25], [0, -1.0, -.4], .16, .12), .12);
    const sx = Math.abs(x), n = Math.sin(7.5 * sx + 2.2 * Math.sin(3.6 * y + 2) + 1.4 * Math.sin(3.4 * z)) + .8 * Math.sin(7 * z + 2.2 * Math.sin(4 * sx + 3 * y)); const gr = .05 * Math.exp(-((n / .42) ** 2)) * (y > -.42 ? 1 : .35); const fis = .15 * Math.exp(-((x / .06) ** 2)) * sm(-.1, .25, y); return d + gr + fis; };
  return BRAING = field(f, [-.95, -1.25, -1.15], [.95, .85, 1.15], .027);
}
export const ESO = [[0, 2.62, .36], [0, 2.52, .14], [0, 2.2, .02], [.0, 1.6, -.05], [.04, 1.15, .0], [.2, .95, .1]];
export const GUT = (() => { const p = [[-.02, .5, .12], [-.2, .46, .12]]; for (let r = 0; r < 6; r++) { const y = .32 - r * .115, s = r % 2 ? 1 : -1; for (let i = 0; i <= 4; i++) p.push([s * (-.3 + i * .15) * (1 - Math.abs(r - 2.2) * .06), y + (i % 2 ? .03 : -.02), .16 + .05 * Math.sin(r * 2 + i * 1.4)]); } return p; })();
export const VES = [ // drzewko naczyń od serca
  [[.06, 1.5, .1], [.03, 1.8, .06], [.1, 2.2, 0], [.13, 2.55, 0], [.1, 2.9, .05], [0, 3.1, .1]], [[.02, 1.5, .1], [-.05, 1.85, .05], [-.11, 2.2, 0], [-.14, 2.55, 0], [-.1, 2.95, .05]],
  [[.05, 1.6, .1], [.0, 1.75, 0], [.02, 1.2, -.12], [0, .5, -.14], [0, .15, -.1]], [[0, .15, -.1], [.2, -.1, 0], [.34, -.6, .02], [.36, -1.75, .05], [.36, -3.1, 0]], [[0, .15, -.1], [-.2, -.1, 0], [-.34, -.6, .02], [-.36, -1.75, .05], [-.36, -3.1, 0]],
  [[.05, 1.7, .08], [.45, 1.95, .02], [.88, 1.88, 0], [1.14, .75, 0], [1.3, -.3, .12]], [[.0, 1.7, .08], [-.45, 1.95, .02], [-.88, 1.88, 0], [-1.14, .75, 0], [-1.3, -.3, .12]]].map(a => new T.CatmullRomCurve3(a.map(p => V(...p))));
export function human() {
  const g = new T.Group(), o = {};
  BODYG ??= field(p => {
    const q = [Math.abs(p[0]), p[1], p[2]]; let d = smin(el(p, [0, 3.02, -.02], [.43, .55, .5]), el(p, [0, 2.72, .1], [.3, .3, .3]), .12); d = smin(d, el(p, [0, 2.9, .5], [.06, .12, .07]), .08); d = smin(d, cap(p, [0, 2.6, -.05], [0, 2.1, -.06], .19), .14);
    let b = smin(el(p, [0, 1.5, 0], [.76, .82, .42]), cap(p, [-.66, 1.9, 0], [.66, 1.9, 0], .19), .25); b = smin(b, el(p, [0, .65, 0], [.58, .72, .36]), .25); b = smin(b, el(p, [0, .02, 0], [.63, .42, .39]), .22); d = smin(d, b, .22);
    let a = cap(q, [.9, 1.86, 0], [1.14, .75, 0], .175, .125); a = smin(a, cap(q, [1.14, .75, 0], [1.3, -.25, .12], .13, .085), .06); a = smin(a, el(q, [1.33, -.48, .14], [.09, .22, .08]), .08); d = smin(d, a, .12);
    let l = cap(q, [.33, -.15, 0], [.36, -1.75, .03], .28, .18); l = smin(l, cap(q, [.36, -1.75, .03], [.36, -3.2, -.03], .18, .1), .08); l = smin(l, cap(q, [.36, -3.32, 0], [.42, -3.38, .36], .1, .09), .1); return smin(d, l, .1);
  }, [-1.65, -3.65, -.75], [1.65, 3.75, .85], .06);
  o.shell = new T.Mesh(BODYG, shellMat(0x7cc4ff, .8)); o.shell.renderOrder = 5; g.add(o.shell);
  const S = (f, lo, hi, st, m) => { const q = mesh(field(f, lo, hi, st), m); g.add(q); return q; };
  o.mst = mat(0xf08a86, {emissive: 0xf0504a, emissiveIntensity: .12, transparent: true, opacity: .72, side: T.DoubleSide}); const st = [[.04, 1.08, .02, .08], [.3, 1.0, .06, .23], [.36, .76, .08, .22], [.2, .56, .1, .15], [-.02, .52, .12, .08]];
  o.stomach = S(p => { let d = 9; for (let i = 0; i < 4; i++) d = smin(d, cap(p, st[i], st[i + 1], st[i][3], st[i + 1][3]), .1); return d; }, [-.2, .3, -.3], [.7, 1.35, .45], .035, o.mst); o.stomach.renderOrder = 2;
  o.eso = tube(ESO, .06, mat(0xf0a09a, {transparent: true, opacity: .45, emissive: 0xf0504a, emissiveIntensity: .1}), 60, 12); o.eso.renderOrder = 2; g.add(o.eso);
  o.mgut = mat(0xf5a58c, {emissive: 0xff6a40, emissiveIntensity: .1, transparent: true, opacity: .78}); o.gut = tube(GUT, .062, o.mgut, 260, 12); o.gut.renderOrder = 2; g.add(o.gut);
  o.mliv = mat(0x8a2f2a, {emissive: 0xff3a20, emissiveIntensity: .05}); o.liver = S(p => { let d = el(p, [-.27, .98, .04], [.34, .24, .26]); d = smin(d, el(p, [.02, 1.06, .1], [.26, .12, .16]), .14); return d; }, [-.75, .6, -.35], [.4, 1.35, .45], .035, o.mliv);
  o.heart = new T.Group(); o.mhe = mat(0xe02838, {emissive: 0xff1020, emissiveIntensity: .25, roughness: .3}); const hg = field(p => { let d = smin(el(p, [.06, -.02, 0], [.17, .23, .16]), el(p, [-.08, .06, .0], [.14, .15, .14]), .1); d = smin(d, el(p, [.1, -.14, .03], [.1, .13, .1]), .1); d = smin(d, cap(p, [-.02, .15, 0], [.0, .34, -.02], .055), .05); return smin(d, cap(p, [.08, .15, .03], [.14, .3, 0], .045), .04); }, [-.35, -.4, -.3], [.4, .5, .3], .025); o.heart.add(mesh(hg, o.mhe)); o.heart.position.set(.1, 1.48, .16); o.heart.scale.setScalar(1.05); g.add(o.heart);
  o.mlu = mat(0xff9fb0, {transparent: true, opacity: .2, depthWrite: false}); for (const s of [-1, 1]) { const q = mesh(SPH, o.mlu, [s * .4, 1.5, -.05], [.25, .5, .24], false); q.renderOrder = 1; g.add(q); }
  o.mki = mat(0xa8433a, {emissive: 0xffa020, emissiveIntensity: .05}); o.kid = [-1, 1].map(s => { const q = S(p => smin(el(p, [0, .08, 0], [.1, .11, .08]), el(p, [0, -.08, 0], [.1, .11, .08]), .03) + .05 * Math.exp(-(((p[0] + s * .11) / .06) ** 2) - (p[1] / .07) ** 2), [-.2, -.3, -.15], [.2, .3, .15], .022, o.mki); q.position.set(s * .36, .5, -.2); return q; });
  o.mbr = mat(0xf2a3b4, {emissive: 0xff8a1c, emissiveIntensity: .05, roughness: .5}); o.brain = mesh(brainGeo(), o.mbr, [0, 3.18, -.04], .4); g.add(o.brain);
  o.mve = mat(0xd02038, {emissive: 0xff1830, emissiveIntensity: .35, transparent: true, opacity: .75}); o.ves = VES.map((c, i) => { const q = mesh(new T.TubeGeometry(c, 60, i < 3 ? .035 : .026, 8), o.mve); g.add(q); return q; });
  g.userData = o; return g;
}
/** iskierki kofeiny płynące po krzywej */
export class Flow {
  constructor(curve, n, size = .045, c = 0xff9a2c, seed = 1, jit = .02) { this.c = curve; this.g = new T.Group(); const r = rnd(seed); this.p = [...Array(n)].map((_, i) => { const o = new T.Group(); o.add(mesh(SPHL, new T.MeshBasicMaterial({color: c}), null, size, false), glow(c, size * 7, .55)); this.g.add(o); return {o, u: i / n + r() * .5 / n, j: [r() - .5, r() - .5, r() - .5].map(q => q * 2 * jit), r: r()}; }); }
  /** head: czoło strumienia 0..1, wrap: ciągły ruch */
  set(t, speed, head = 1, tail = 0) { for (const p of this.p) { const u = ((p.u + t * speed) % 1 + 1) % 1, on = u <= head && u >= tail; p.o.visible = on; if (on) { this.c.getPointAt(clamp(u), p.o.position); p.o.position.x += p.j[0]; p.o.position.y += p.j[1]; p.o.position.z += p.j[2]; p.o.scale.setScalar(.75 + .5 * p.r); } } }
}
export const rbcGeo = (() => { const p = []; for (let i = 0; i <= 30; i++) { const r = i / 30, h = .16 * Math.sqrt(Math.max(0, 1 - r * r)) * (.45 + 2.0 * r * r - 1.1 * r ** 4); p.push(new T.Vector2(r * .5, -h * 1.25)); } for (let i = 30; i >= 0; i--) p.push(new T.Vector2(p[i].x, -p[i].y)); return new T.LatheGeometry(p, 32); })();

// ---------- cukier: żetony-cząsteczki, jabłko, miś-żelek, klucz insuliny
const poly = (R, n, rot) => { const g = new T.ExtrudeGeometry(ringShape(R, n, rot, 0), exo); g.translate(0, 0, -.1); return g; };
const TG = poly(.46, 6, Math.PI / 6), TF = poly(.44, 5, Math.PI / 2);
export function face(g, x, y, z, k = 1, mood = 1, cool = false) {
  const w = mat(0xffffff, {roughness: .2}), b = mat(0x15101c, {roughness: .2});
  for (const s of [-1, 1]) { g.add(mesh(SPHL, w, [x + s * .15 * k, y + .05 * k, z], [.115 * k, .14 * k, .06 * k], false), mesh(SPHL, b, [x + s * .15 * k, y + .05 * k, z + .05 * k], [.055 * k, .075 * k, .03 * k], false)); if (cool) g.add(mesh(rbox(.27 * k, .19 * k, .06, .05 * k), b, [x + s * .15 * k, y + .06 * k, z + .09 * k], null, false)); }
  if (cool) g.add(mesh(rbox(.2 * k, .04 * k, .05, .01), b, [x, y + .1 * k, z + .09 * k], null, false));
  const q = mesh(new T.TorusGeometry(.085 * k, .021 * k, 8, 16, Math.PI), b, [x, y - (mood > 0 ? .11 : .2) * k, z + .02 * k], null, false); q.rotation.z = mood > 0 ? Math.PI : 0; g.add(q);
}
export const COL = {glu: 0xffa21c, fru: 0xff4f9a, sl: 0x14cfc0, ins: 0x9b5cff};
export function token(k, f = true) {
  const g = new T.Group(), m = mat(COL[k], {emissive: COL[k], emissiveIntensity: .3, clearcoat: .8, roughness: .3}); g.add(mesh(k === 'fru' ? TF : TG, m));
  if (k === 'sl') for (const a of [0, 2.094, 4.189]) g.add(mesh(SPHL, mat(0x8dff5a, {emissive: 0x4fd020, emissiveIntensity: .3}), [.55 * Math.cos(a + .52), .55 * Math.sin(a + .52), 0], .13));
  if (f) face(g, 0, 0, .19, 1, 1, k === 'sl'); return g;
}
export function key() { const g = new T.Group(), m = mat(COL.ins, {emissive: COL.ins, emissiveIntensity: .3, clearcoat: 1, roughness: .25}); g.add(mesh(SPH, m, [0, .42, 0], [.36, .36, .16]), mesh(rbox(.16, .72, .16, .05), m, [0, -.2, 0]), mesh(rbox(.24, .1, .15, .03), m, [.13, -.42, 0]), mesh(rbox(.2, .1, .15, .03), m, [.12, -.24, 0])); face(g, 0, .42, .15, .85); return g; }
export function apple() {
  const g = new T.Group(), p = [[0, -.4], [.16, -.5], [.42, -.4], [.57, -.02], [.52, .3], [.32, .46], [.13, .42], [0, .3]].map(q => new T.Vector2(...q)), G = new T.LatheGeometry(new T.SplineCurve(p).getPoints(50), 56), P = G.attributes.position, c = [];
  for (let i = 0; i < P.count; i++) { const y = P.getY(i), a = Math.atan2(P.getZ(i), P.getX(i)), k = clamp(.5 + .5 * Math.sin(a * 2 + y * 3)) * .5 + sm(.25, .45, y) * .5, q = new T.Color(0xe01c30).lerp(new T.Color(0xffb52e), k * .75); c.push(q.r, q.g, q.b); }
  G.setAttribute('color', new T.Float32BufferAttribute(c, 3)); g.add(mesh(G, mat(0xffffff, {vertexColors: true, roughness: .25, clearcoat: 1, side: T.DoubleSide}))); g.add(tube([[0, .28, 0], [.02, .5, 0], [.09, .68, 0]], .035, mat(0x6b3d1c), 16, 8)); const l = mesh(SPH, mat(0x4fbf3a, {roughness: .35}), [.27, .62, 0], [.21, .035, .11]); l.rotation.z = .35; g.add(l); return g;
}
let BEARG;
export function gummy(c = 0xff2f55) {
  BEARG ??= field(p => { const q = [Math.abs(p[0]), p[1], p[2]]; let d = smin(el(p, [0, 0, 0], [.31, .38, .25]), el(p, [0, .5, .03], [.26, .24, .23]), .08); d = smin(d, el(q, [.18, .71, .0], [.09, .09, .07]), .04); d = smin(d, el(p, [0, .45, .25], [.11, .08, .08]), .04); d = smin(d, cap(q, [.27, .16, .08], [.2, .06, .27], .09, .08), .05); return smin(d, cap(q, [.2, -.3, .08], [.21, -.34, .3], .13, .11), .05); }, [-.5, -.55, -.35], [.5, .9, .5], .03);
  const g = new T.Group(); g.add(mesh(BEARG, mat(c, {emissive: c, emissiveIntensity: .28, transparent: true, opacity: .93, roughness: .16, clearcoat: 1}))); for (const s of [-1, 1]) g.add(mesh(SPHL, mat(0x2a0a18), [s * .09, .56, .245], .026, false)); return g;
}
