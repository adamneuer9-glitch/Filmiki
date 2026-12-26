#!/usr/bin/env python3
"""Stos ciuchów Vintage Room: rzeczy z jednego stosu są ściągane jedna po drugiej w rytm muzyki.
Układ wzorowany na hicie @domno.store (12,6 mln), ale rzeczy, tło i ruch są nasze.
Użycie: python3 tools/vr_stos.py KATALOG_Z_WYCIETYMI_PNG MUZYKA.mp3 START_S WYJSCIE.mp4 "linia 1|linia 2" id id id ..."""
import sys, subprocess, multiprocessing as mp, tempfile, os, numpy as np, cv2, wave
from PIL import Image, ImageDraw, ImageFont
W, H, FPS, BEAT = 1080, 1920, 30, int(os.environ.get('BEAT', 15))  # klatek na rzecz (15 = jedno uderzenie przy 120 BPM)
src, mus, ms, out, txt = sys.argv[1:6]; ids = sys.argv[6:]
rng = np.random.default_rng(4)

def beton():
    a = np.zeros((H, W), np.float32)
    for n, k in ((5, 5), (13, 3.5), (45, 3.5), (150, 4), (300, 5), (540, 6)):
        a += cv2.resize(rng.normal(0, 1, (n * 16 // 9 + 1, n)).astype(np.float32), (W, H), interpolation=cv2.INTER_CUBIC) * k
    a += rng.normal(0, 5, (H, W))
    kr = np.zeros((H, W), np.float32)
    for _ in range(5200):
        cv2.circle(kr, (int(rng.integers(W)), int(rng.integers(H))), int(rng.integers(1, 3)), float(rng.choice([-38, -24, 26, 34])), -1)
    a += cv2.GaussianBlur(kr, (0, 0), .9)
    yy, xx = np.mgrid[0:H, 0:W]
    sw = 1.08 - .34 * np.hypot((xx - 430) / W, (yy - 760) / H)
    return np.clip((np.array([112, 120, 126], np.float32) + a[..., None]) * sw[..., None], 0, 255)

def rzecz(i, j):
    im = Image.open(f'{src}/{i}.png'); w, h = im.size
    s = min(900 / w, 1090 / h); im = im.resize((int(w * s), int(h * s)), Image.LANCZOS)
    im = im.rotate(float(rng.uniform(-2.2, 2.2)), Image.BICUBIC, expand=True)
    L = np.zeros((H, W, 4), np.float32); a = np.asarray(im, np.float32); h, w = a.shape[:2]
    x = int(540 - w / 2 + rng.uniform(-14, 14)); y = int(1045 - h / 2 + rng.uniform(-12, 12))
    L[y:y + h, x:x + w] = a[..., [2, 1, 0, 3]]
    L[..., 3] = np.clip((L[..., 3] - 20) * 1.09, 0, 255); L[..., :3] *= L[..., 3:] / 255
    return L

def klad(bg, L):
    a = L[..., 3:] / 255
    c = cv2.resize(cv2.GaussianBlur(cv2.resize(cv2.warpAffine(L[..., 3], np.float32([[1, 0, 12], [0, 1, 16]]), (W, H)), None, fx=.25, fy=.25), (0, 0), 3.75), (W, H))[..., None] / 255 * .5
    return bg * (1 - c) * (1 - a) + L[..., :3]

ANG = 58; P = 1350   # ruch liczony w połowie rozdzielczości, i tak jest rozmyty
R = cv2.getRotationMatrix2D((W / 2, H / 2), ANG, .5); R[:, 2] += (P / 2 - W / 2, P / 2 - H / 2); Ri = cv2.invertAffineTransform(R)
def ciagnij(L, t):
    """t 0..1: materiał złapany za prawy dolny róg jedzie w dół i w prawo, reszta idzie za nim z opóźnieniem."""
    M = cv2.warpAffine(L, R, (P, P)); cols = np.where(M[..., 3].max(0) > 40)[0]; x0, x1 = cols[0], cols[-1]
    s = np.arange(P, dtype=np.float32); od = np.clip((x1 - s) / (x1 - x0), 0, 1.2)
    D = 1500 * np.clip(t - .30 * od, 0, None) ** 1.75
    inv = np.interp(s, s + D, s).astype(np.float32)
    row = np.where(M[:, x1 - 30:x1, 3].max(1) > 40)[0]; yc = float(row.mean())
    lead = x1 + D[int(x1)]; bl = np.clip(1 - (lead - s) / 480, 0, 1); sq = 1 + min(1, t * 2.6) * 3.2 * bl ** 1.5
    yy = np.arange(P, dtype=np.float32)[:, None]; fala = 6 * min(1, t * 3) * np.sin(s / 31 + t * 9)
    my = yc + (yy - yc) * sq[None] + fala[None]
    N = cv2.remap(M, np.broadcast_to(inv[None], (P, P)).astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR)
    fold = 1 + .16 * min(1, t * 3) * np.sin((yy - yc) * sq[None] / 24) * bl[None] ** .7
    N[..., :3] *= fold[..., None]
    return cv2.warpAffine(N, Ri, (W, H))

def napis(lines):
    im = Image.new('RGBA', (W, H)); d = ImageDraw.Draw(im); f = ImageFont.truetype('/usr/share/fonts/opentype/inter/Inter-SemiBold.otf', 60); y = 268
    for l in lines:
        d.text((485, y), l, font=f, fill='white', anchor='ma', stroke_width=5, stroke_fill=(20, 20, 20)); y += 74
    return np.asarray(im, np.float32)[..., [2, 1, 0, 3]]

PULL = 9
def klatka(i):
    stos, L, cut, T, ta = G
    j = sum(i >= c for c in cut); fr = stos[j]
    if j < len(cut) and cut[j] - i <= PULL:
        t = (PULL - (cut[j] - i) + 1) / PULL
        fr = klad(stos[j + 1], np.mean([ciagnij(L[j], max(0, t - .1 * k / 6)) for k in range(6)], 0))
    q = fr * (1 - ta) + T[..., :3] * ta
    dx, dy = 3 * np.sin(i / 23), 3 * np.cos(i / 31)
    q = cv2.warpAffine(q.astype(np.float32), np.float32([[1.012, 0, dx - 6], [0, 1.012, dy - 11]]), (W, H), borderMode=cv2.BORDER_REFLECT)
    return np.clip(q, 0, 255).astype(np.uint8).tobytes()

def main():
    bg = beton(); L = [rzecz(i, j) for j, i in enumerate(ids)]
    stos = [None] * (len(L) + 1); stos[-1] = bg
    for j in range(len(L) - 1, -1, -1): stos[j] = klad(stos[j + 1], L[j])
    T = napis(txt.split('|')); ta = T[..., 3:] / 255
    f = 0; cut = []; seq = []
    for j in range(len(L) - 1):
        n = max(30, BEAT) if j == 0 else BEAT; f += n; cut.append(f)
    tot = f + 60; tmp = tempfile.mkdtemp()
    sr = 44100; n = int(sr * tot / FPS); sz = np.zeros(n)
    for c in cut:
        k = int(.26 * sr); w = np.convolve(rng.normal(0, 1, k), np.ones(5) / 5, 'same') * np.sin(np.linspace(0, np.pi, k)) ** 2
        a = max(0, int((c / FPS - .2) * sr)); sz[a:a + k] += w[:len(sz[a:a + k])] * .5
    with wave.open(tmp + '/s.wav', 'wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(sz, -1, 1) * 9000).astype('<i2').tobytes())
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-ss', ms, '-i', mus, '-i', tmp + '/s.wav',
        '-filter_complex', f'[1:a]atrim=0:{tot/FPS},afade=t=out:st={tot/FPS-.5}:d=0.5[m];[m][2:a]amix=inputs=2:normalize=0,loudnorm=I=-15:TP=-1.5[a]', '-map', '0:v', '-map', '[a]',
        '-c:v', 'libx264', '-crf', '18', '-preset', 'fast', '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '192k', '-ar', '44100', '-t', str(tot / FPS), '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    global G; G = (stos, L, cut, T, ta)
    cv2.setNumThreads(1)
    with mp.get_context('fork').Pool(4) as pool:
        for b in pool.imap(klatka, range(tot), chunksize=4): ff.stdin.write(b)
    ff.stdin.close(); ff.wait(); print(out, tot / FPS, 's')
main()
