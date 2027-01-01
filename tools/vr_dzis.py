#!/usr/bin/env python3
"""Vintage Room: scenka "Tydzien do wyplaty" (ja kontra Portfel). Glos: Azure TTS, dzwieki i obraz generowane lokalnie.
Zdjecia w vintageroom4/src to prawdziwy egzemplarz ze sklepu. Uruchom z katalogu repo: python3 tools/vr_dzis.py"""
import os, subprocess, tempfile, wave, math, urllib.request
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "vintageroom4/src"); OUT = os.path.join(ROOT, "vintageroom4/dzis.mp4")
TMP = tempfile.mkdtemp(); SR, FPS, W, H = 24000, 30, 1080, 1920
FD = "/usr/share/fonts/opentype/inter/"
F = lambda n, s: ImageFont.truetype(FD + n + ".otf", s)
YELLOW, WHITE, GREEN = (255, 221, 51), (255, 255, 255), (24, 66, 48)

# (kto, tekst mowiony, napis, tempo, ton, pauza po)
JA, PF = "pl-PL-ZofiaNeural", "pl-PL-MarekNeural"
LINES = [
    ("ja", "Spokojnie, tylko popatrzę.", "Spokojnie, tylko popatrzę.", "+12%", "+0%", .10),
    ("pf", "Nie! Nie patrzysz! Do wypłaty tydzień!", "NIE PATRZ! Do wypłaty TYDZIEŃ!", "+22%", "+22%", .12),
    ("ja", "Ale to Ralph. Za sto sześćdziesiąt dziewięć.", "Ale to *Ralph.* Za *169.*", "+10%", "+0%", .15),
    ("pf", "A co będziesz jeść?!", "A CO BĘDZIESZ JEŚĆ?!", "+15%", "+28%", .10),
    ("ja", "Makaron.", "Makaron.", "+0%", "-4%", .30),
    ("pf", "Z czym?!", "Z CZYM?!", "+10%", "+35%", .35),
    ("ja", "Z niczym. Ale w Ralphie.", "Z niczym. Ale w *Ralphie.*", "+0%", "-3%", .35),
]

def tts(i, who, text, rate, pitch):
    ssml = (f"<speak version='1.0' xml:lang='pl-PL'><voice name='{JA if who == 'ja' else PF}'>"
            f"<prosody rate='{rate}' pitch='{pitch}'>{text}</prosody></voice></speak>")
    rq = urllib.request.Request("https://eastus.tts.speech.microsoft.com/cognitiveservices/v1", ssml.encode(), {
        "Ocp-Apim-Subscription-Key": "proxy-injected", "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "riff-24khz-16bit-mono-pcm", "User-Agent": "vr"})
    p = f"{TMP}/{i}.wav"; open(p, "wb").write(urllib.request.urlopen(rq, timeout=60).read())
    w = wave.open(p); a = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
    idx = np.where(np.abs(a) > .012)[0]
    a = a[max(0, idx[0] - 500):idx[-1] + 1200]
    keep = np.ones(len(a), bool); loud = np.where(np.abs(a) > .012)[0]  # pauzy w zdaniu maks. 0,24 s
    for x, y in zip(loud[:-1], loud[1:]):
        if y - x > int(SR * .24): keep[x + int(SR * .12):y - int(SR * .12)] = False
    a = a[keep]
    return a / np.abs(a).max() * (.92 if who == "pf" else .82)

def sfx_thud():
    t = np.arange(int(SR * .45)) / SR
    return (np.sin(2 * np.pi * (95 * t - 60 * t * t)) * np.exp(-t * 9) * .55).astype(np.float32)
def sfx_pop():
    t = np.arange(int(SR * .11)) / SR
    return (np.sin(2 * np.pi * (500 * t + 2600 * t * t)) * np.exp(-t * 30) * .35).astype(np.float32)
def sfx_coin():
    t = np.arange(int(SR * .8)) / SR
    return (sum(np.sin(2 * np.pi * f * t) for f in (1975, 2637)) * np.exp(-t * 6) * .11).astype(np.float32)

# --- os czasu
cues, t = [], .15
for i, (who, say, sub, rate, pitch, gap) in enumerate(LINES):
    a = tts(i, who, say, rate, pitch)
    cues.append(dict(who=who, sub=sub, a=a, s=t, e=t + len(a) / SR)); t = cues[-1]["e"] + gap
END = t; DUR = END + 2.6
assert 10 <= DUR <= 20, DUR
mix = np.zeros(int(DUR * SR) + 1, np.float32)
def add(x, at):
    i = int(at * SR); x = x[:len(mix) - i]; mix[i:i + len(x)] += x
for c in cues: add(c["a"], c["s"])
add(sfx_pop(), 0); add(sfx_thud(), cues[1]["s"] - .03); add(sfx_thud(), cues[5]["s"] - .03)
add(sfx_pop(), END); add(sfx_coin(), END + .08)
mix = np.clip(mix, -.98, .98)
with wave.open(f"{TMP}/mix.wav", "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())

# --- grafika
def cover(im, w, h):
    k = max(w / im.width, h / im.height); im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))
sw = Image.open(f"{SRC}/sweter.webp").convert("RGB")
mt = Image.open(f"{SRC}/metka.webp").convert("RGB")
sw = sw.crop((0, int(sw.height * .11), sw.width, int(sw.height * .93)))
base = cover(sw, W, H).filter(ImageFilter.GaussianBlur(34))
base = Image.blend(base, Image.new("RGB", (W, H), (10, 26, 20)), .62)

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255)
    o = im.convert("RGBA"); o.putalpha(m); return o

def text_block(lines, size, width, lh=1.18, stroke=9, color=WHITE):
    """Linie z *wyroznieniem* na zolto; zmniejsza font, az sie zmiesci."""
    while True:
        f = F("Inter-Black", size)
        if max(f.getlength(l.replace("*", "")) for l in lines) <= width: break
        size -= 2
    h = int(size * lh); im = Image.new("RGBA", (width + 40, h * len(lines) + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for n, l in enumerate(lines):
        x = (im.width - f.getlength(l.replace("*", ""))) / 2; y = 12 + n * h + h // 2
        for k, part in enumerate(l.split("*")):
            d.text((x, y), part, font=f, fill=YELLOW if k % 2 else color, anchor="lm", stroke_width=stroke, stroke_fill=(0, 0, 0))
            x += f.getlength(part)
    return im

def wrap(s, size, width):
    f = F("Inter-Black", size); out, cur, hl = [], "", False
    for word in s.split():
        n = (cur + " " + word).strip()
        if cur and f.getlength(n.replace("*", "")) > width: out.append(cur); cur = word
        else: cur = n
    return out + [cur]

def put(canvas, im, cx, cy, scale=1.0, angle=0.0):
    if scale != 1: im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.LANCZOS)
    if angle: im = im.rotate(angle, Image.BICUBIC, expand=True)
    canvas.paste(im, (int(cx - im.width / 2), int(cy - im.height / 2)), im)

HEAD = text_block(["Tydzień do wypłaty,", "a ty widzisz sweter", "*Ralpha za 169 zł*"], 74, 730)

def price_tag():
    f = F("Inter-Black", 62); im = Image.new("RGBA", (260, 110), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((4, 4, 255, 105), 50, fill=YELLOW, outline=(0, 0, 0), width=6)
    d.text((130, 55), "169 zł", font=f, fill=(0, 0, 0), anchor="mm"); return im
TAG = price_tag()

def wallet(mood, mouth, blink=False):
    """Wlasna postac: Portfel. Rysowany w 2x i zmniejszany."""
    S = 2; im = Image.new("RGBA", (440 * S, 400 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    B = lambda *v: tuple(int(x * S) for x in v); INK = (28, 16, 10)
    body = (196, 62, 48) if mood == "panic" else (150, 91, 52)
    # banknot-widmo i mole
    d.rounded_rectangle(B(40, 70, 400, 370), 60 * S, fill=body, outline=INK, width=9 * S)
    d.rounded_rectangle(B(52, 82, 388, 358), 50 * S, outline=(236, 200, 150), width=3 * S)
    d.chord(B(46, 34, 394, 150), 180, 360, fill=(112, 64, 38), outline=INK, width=9 * S)
    d.rounded_rectangle(B(330, 190, 420, 262), 26 * S, fill=(112, 64, 38), outline=INK, width=8 * S)
    d.ellipse(B(350, 211, 380, 241), fill=YELLOW, outline=INK, width=5 * S)
    ey, r = 172, 50 if mood == "panic" else 40
    for ex in (140, 262):
        if blink:
            d.line(B(ex - r, ey, ex + r, ey), fill=INK, width=9 * S); continue
        d.ellipse(B(ex - r, ey - r, ex + r, ey + r), fill=WHITE, outline=INK, width=7 * S)
        pr = 11 if mood == "panic" else 18
        px = ex + (0 if mood == "panic" else 10)
        d.ellipse(B(px - pr, ey - pr, px + pr, ey + pr), fill=INK)
        d.ellipse(B(px - 2, ey - pr + 2, px + 8, ey - pr + 12), fill=WHITE)
    if mood == "panic":
        d.line(B(86, 112, 180, 96), fill=INK, width=12 * S); d.line(B(222, 96, 316, 112), fill=INK, width=12 * S)
    elif mood == "sus":
        d.line(B(94, 112, 188, 136), fill=INK, width=12 * S); d.line(B(216, 136, 308, 112), fill=INK, width=12 * S)
    mh = 12 + mouth * (105 if mood == "panic" else 70); mw = 72 if mood == "panic" else 58
    if mood == "cry" and mouth < .15:
        d.arc(B(140, 268, 262, 340), 200, 340, fill=INK, width=12 * S)
    else:
        d.ellipse(B(201 - mw, 288 - mh * .35, 201 + mw, 288 + mh * .65), fill=(70, 14, 14), outline=INK, width=7 * S)
        if mh > 45: d.ellipse(B(201 - mw * .55, 288 + mh * .25, 201 + mw * .55, 288 + mh * .6), fill=(232, 105, 110))
    if mood == "cry":
        for ex in (122, 280):
            d.rounded_rectangle(B(ex - 18, 205, ex + 18, 350), 18 * S, fill=(110, 195, 255, 235), outline=(30, 90, 170), width=4 * S)
    if mood == "panic":
        for sx, sy in ((22, 110), (418, 118)):
            d.ellipse(B(sx - 15, sy, sx + 15, sy + 34), fill=(130, 205, 255), outline=INK, width=4 * S)
            d.polygon([B(sx - 12, sy + 8), B(sx, sy - 22), B(sx + 12, sy + 8)], fill=(130, 205, 255))
    return im.resize((440, 400), Image.LANCZOS)

def end_card():
    im = Image.new("RGBA", (740, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((5, 5, 734, 294), 50, fill=(246, 238, 220), outline=(226, 186, 96), width=10)
    d.text((370, 108), "vintageroom.pl", font=F("Inter-Black", 90), fill=GREEN, anchor="mm")
    d.text((370, 205), "damski · rozm. S · 1 sztuka", font=F("Inter-ExtraBold", 44), fill=(40, 40, 40), anchor="mm")
    return im
CARD = end_card()
SUBS = [text_block(wrap(c["sub"], 66, 700), 66, 720, color=WHITE if c["who"] == "ja" else (255, 170, 150)) for c in cues]

def env(c, tt):
    i = int((tt - c["s"]) * SR); chunk = c["a"][max(0, i - 300):i + 500]
    return 0 if not len(chunk) else min(1, float(np.sqrt(np.mean(chunk ** 2))) * 6.5)

def ease(x):  # wyskok z lekkim przestrzeleniem
    x = min(1, max(0, x)); return 1 + 2.7 * (x - 1) ** 3 + 1.7 * (x - 1) ** 2

def frame(tt):
    cur = 0
    for i, c in enumerate(cues):
        if tt >= c["s"] - .05: cur = i
    c = cues[cur]; speaking = c["s"] <= tt < c["e"]; since = tt - c["s"]
    panic = c["who"] == "pf"; end = tt >= END
    im = base.copy()
    # karta ze zdjeciem: zblizenie rosnie, przy "Ralph" metka
    show_tag = cur == 2 and since > .15 or cur == 6 and since > 1.0
    src = mt if show_tag else sw
    z = 1.0 + .05 * min(1, max(0, since / 2)) + (.06 if cur == 2 else 0)
    cw, ch = 700, 680
    ph = cover(src, int(cw * z), int(ch * z))
    ph = ph.crop(((ph.width - cw) // 2, (ph.height - ch) // 2, (ph.width - cw) // 2 + cw, (ph.height - ch) // 2 + ch))
    shake = (math.sin(tt * 71) * 9, math.cos(tt * 57) * 7) if panic and speaking else (0, 0)
    cy = 880
    put(im, rounded(ph, 44), 505 + shake[0] * .4, cy + shake[1] * .4)
    put(im, TAG, 722, cy - 320, 1.0 + .06 * math.sin(tt * 7), 8)
    put(im, HEAD, 500, 390)
    # Portfel
    if end:
        mood, mouth = "cry", 0
    else:
        mood = "panic" if panic else ("cry" if cur == 6 else "sus")
        mouth = env(c, tt) if panic and speaking else 0
    blink = mood == "sus" and (tt % 2.3) < .1
    wl = wallet(mood, mouth, blink)
    if end:
        put(im, wl, 250, 1365 - 60, .58, -6)
        put(im, CARD, 485, 1090, ease((tt - END) / .3) or .01)
    else:
        pop = ease(since / .25) if panic else 1
        sc = (1.0 + .28 * pop) if panic else .80
        wx, wy = (360, 1045) if panic else (290, 1165)
        put(im, wl, wx + shake[0], wy + shake[1], sc, shake[0] * .5 if panic else -5)
        if tt < c["e"] + .3:
            put(im, SUBS[cur], 490, 1362, .9 + .1 * ease(since / .18))
    return im

def main():
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
        "-i", f"{TMP}/mix.wav", "-c:v", "libx264", "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
        "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT], stdin=subprocess.PIPE)
    for n in range(int(DUR * FPS)):
        p.stdin.write(frame(n / FPS).tobytes())
    p.stdin.close(); assert p.wait() == 0
    print(OUT, round(DUR, 2), [(round(c["s"], 2), round(c["e"], 2)) for c in cues], "END", round(END, 2))

if __name__ == "__main__": main()
