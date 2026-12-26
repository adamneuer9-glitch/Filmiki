"""Tunel z liter w prawdziwej perspektywie (numpy). python tunel.py OUT.mp4 W   – 240 klatek, 30 fps."""
import numpy as np, subprocess, sys, os
from PIL import Image, ImageDraw, ImageFont
S = os.environ['B3D']; W = int(sys.argv[2]); H = W * 16 // 9; SS = 2
def tex(rows):
    f = ImageFont.truetype(S + '/barlow.ttf', 190); out = []
    for t in rows:
        t += '   '; w = int(f.getlength(t)); im = Image.new('L', (w, 256), 0); ImageDraw.Draw(im).text((0, 128), t, font=f, fill=255, anchor='lm'); out.append(np.asarray(im.resize((1024, 256), Image.LANCZOS), np.float32) / 255)
    return out
SETS = [(tex(['ŻEGNAJ', '2026']), (0, 0, 0), (1, 1, 1)), (tex(['WITAJ', '2027']), (1, 1, 1), (0, 0, 0)), (tex(['MATURA', '2027']), (.03, .0, .01), (.95, .06, .16))]
y, x = np.mgrid[0:H * SS, 0:W * SS].astype(np.float32); x = (x - W * SS / 2) / (W * SS / 2); y = (y - H * SS / 2) / (W * SS / 2)
def fr(f):
    k = 0 if f < 60 else 1 if f < 120 else 2; T, bg, fg = SETS[k]; t = f / 30
    if k < 2 and f % 60 >= 30 and (f % 60 - 30) // 5 % 2 == 0: bg, fg = fg, bg
    pos = 3.2 * t + 1.6 * (1 - np.exp(-(f % 60 if k < 2 else f - 120) / 7)) * 1.5; bx, by = .16 * np.sin(t * 1.1), .10 + .07 * np.cos(t * .9); cx, cy = 0, .08; rz = .25 * np.sin(t * .8)
    xx, yy = x - cx, y - cy
    q = np.exp(-(xx * xx + yy * yy) / .32); xx = xx - bx * 1.5 * q; yy = yy - by * 1.5 * q
    r = np.sqrt(xx * xx + yy * yy) + 1e-4; z = 1.5 / r; th = np.arctan2(xx, -yy) / (2 * np.pi) + rz
    v = z * 1.5 + pos; row = np.floor(v).astype(np.int32); fv = v - row; n = 6; u = (th * n + row * .5 + np.where(row % 2 == 0, 1, -1) * t * .22) % 1
    a = np.where(row % 2 == 0, 1, 0); iu = (u * 1023).astype(np.int32); iv = np.clip((fv * 1.0 * 255), 0, 255).astype(np.int32); m = np.where(a == 1, T[0][iv, iu], T[1][iv, iu])
    fade = np.exp(-np.maximum(0, z - 2) / 5) * np.clip((15 - z) / 6, 0, 1); lum = np.stack([bg[c] + (fg[c] - bg[c]) * m for c in range(3)], -1)
    lum = lum * fade[..., None]; im = lum.reshape(H, SS, W, SS, 3).mean((1, 3)); return (np.clip(im, 0, 1) ** (1 / 1.15) * 255).astype(np.uint8)
if __name__ == '__main__':
    if len(sys.argv) > 3:
        Image.fromarray(np.concatenate([fr(int(q)) for q in sys.argv[3].split(',')], 1)).save(sys.argv[1]); sys.exit()
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', '30', '-i', '-', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', sys.argv[1]], stdin=subprocess.PIPE)
    for f in range(240): p.stdin.write(fr(f).tobytes())
    p.stdin.close(); p.wait()
