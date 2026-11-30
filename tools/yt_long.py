#!/usr/bin/env python3
"""Dłuższy film na YouTube (16:9, 1920x1080) z gotowych rolek z głosem właściciela.
Rolka w środku jak ekran telefonu, z lewej rozdział i tytuł, na dole oś z rozdziałami, na końcu plansza z subskrypcją.
Wycina końcowe „napisz X”, żeby rozdziały płynnie przechodziły jeden w drugi. Tworzy też miniaturę 1280x720 i opis z rozdziałami.
Usage: yt_long.py"""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
from reels_2811v import font, ease

R = "/home/user/Filmiki/rolki"
OUT = f"{R}/yt"
os.makedirs(OUT, exist_ok=True)
W, H, FPS = 1920, 1080, 30
YEL, RED, WHITE, BLK, GREY = (255, 214, 0), (235, 50, 60), (245, 245, 245), (10, 10, 12), (150, 150, 158)

# (plik, koniec, tytuł rozdziału 2 linie)
CH = [(f"{R}/0112s/S3_2800zl_zablokowane.mp4", 19.6, ("Vinted zablokował mi", "2800 zł w portfelu")),
      (f"{R}/0112s/S1_blad_weryfikacji_wyplata.mp4", 19.9, ("Błąd weryfikacji", "przy wypłacie")),
      (f"{R}/2911g/pro/P1_ban.mp4", 12.8, ("Dostałeś bana?", "Nie zakładaj nowego konta")),
      (f"{R}/2911g/pro/P6_ban_co_zrobic.mp4", 15.15, ("Odrzucili odwołanie?", "Co dalej")),
      (f"{R}/0112s/S2_bez_banow_cz2.mp4", 20.9, ("Jak sprzedawać dużo", "bez banów")),
      (f"{R}/2911g/pro/P8_wysylka.mp4", 16.7, ("Spór z kupującym:", "2 zdjęcia, które cię ratują")),
      (f"{R}/2911g/pro/P5_dac7.mp4", 12.0, ("DAC7: co Vinted", "wysyła do skarbówki")),
      (f"{R}/2911g/pro/P4_podatki.mp4", 21.9, ("Kiedy płacisz podatek", "od sprzedaży na Vinted"))]
OUTRO = 6.0
TITLE = ("BAN, BLOKADA KASY I SKARBÓWKA", "NA VINTED: CO ROBIĆ")


def build_audio(path):
    ins, fl, cat = [], [], []
    for k, (f, end, _) in enumerate(CH):
        ins += ["-i", f]
        fl.append(f"[{k}:a]atrim=0:{end},asetpts=PTS-STARTPTS,afade=t=in:d=0.04,afade=t=out:st={end - 0.25:.2f}:d=0.25,aresample=44100[a{k}]")
        cat.append(f"[a{k}]")
    n = len(CH)
    ins += ["-stream_loop", "-1", "-i", f"{R}/muzyka/bounce_vinted.mp3"]
    fl.append(f"[{n}:a]atrim=0:{OUTRO},asetpts=PTS-STARTPTS,volume=-10dB,afade=t=in:d=0.3,afade=t=out:st={OUTRO - 1.5}:d=1.5,aresample=44100[o]")
    fl.append("".join(cat) + f"[o]concat=n={n + 1}:v=0:a=1,alimiter=limit=0.95[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-ac", "2", path], check=True)


class Clip:
    def __init__(self, f, end):
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", f, "-t", f"{end}", "-vf", "fps=30,scale=1080:1920",
                                   "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        b = self.p.stdout.read(1080 * 1920 * 3)
        if len(b) == 1080 * 1920 * 3:
            self.last = Image.frombytes("RGB", (1080, 1920), b)
        return self.last


def phone_frame(img, frame, cx, cy, h=1000):
    w = int(1080 * h / 1920)
    f = frame.resize((w, h), Image.LANCZOS)
    x0, y0 = cx - w // 2, cy - h // 2
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 10, y0 + 18, x0 + w + 10, y0 + h + 18], radius=44, fill=190)
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=38, fill=255)
    img.paste(f, (x0, y0), m)
    ImageDraw.Draw(img).rounded_rectangle([x0 - 4, y0 - 4, x0 + w + 3, y0 + h + 3], radius=42, outline=(40, 40, 46), width=8)


def main():
    aud = f"{OUT}/_audio.wav"
    build_audio(aud)
    starts, t = [], 0.0
    for f, end, _ in CH:
        starts.append(t); t += end
    total = t + OUTRO
    clips = {}

    def draw(tt, r):
        k = max([i for i, s in enumerate(starts) if tt >= s] or [0])
        if tt >= starts[-1] + CH[-1][1]:
            k = None
        img = Image.new("RGB", (W, H), (14, 14, 18))
        if k is not None:
            if k not in clips:
                clips[k] = Clip(CH[k][0], CH[k][1])
                for j in list(clips):
                    if j < k:
                        clips[j].p.kill(); del clips[j]
            fr = clips[k].next()
            if fr is not None:
                bg = fr.resize((W // 10, H // 10)).filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR)
                img = Image.blend(bg, Image.new("RGB", (W, H), (0, 0, 0)), 0.62)
                phone_frame(img, fr, 1240, 530)
            d = ImageDraw.Draw(img)
            lt = tt - starts[k]
            p = ease(lt / 0.35)
            d.rounded_rectangle([110, 300, 110 + int(260 * p), 360], radius=30, fill=YEL)
            if p > 0.8:
                d.text((240, 330), f"ROZDZIAŁ {k + 1}/{len(CH)}", font=font(30), fill=BLK, anchor="mm")
            a, b = CH[k][2]
            d.text((110 + int((1 - p) * -60), 430), a, font=font(58), fill=WHITE, anchor="lm")
            d.text((110 + int((1 - p) * -60), 505), b, font=font(58), fill=YEL, anchor="lm")
            if tt < 5.0:   # tytuł filmu na starcie
                q = ease(tt / 0.4) * (1 - ease((tt - 4.4) / 0.6))
                d.rounded_rectangle([90, 640, 90 + int(720 * q), 800], radius=20, fill=RED)
                if q > 0.8:
                    d.text((120, 690), TITLE[0], font=font(40), fill=WHITE, anchor="lm")
                    d.text((120, 750), TITLE[1], font=font(40), fill=WHITE, anchor="lm")
            d.text((110, 960), "@vint3dziaarzz", font=font(34, True), fill=GREY, anchor="lm")
            if lt < 0.18 and k > 0:   # błysk przejścia
                img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.7 * (1 - lt / 0.18))
                d = ImageDraw.Draw(img)
        else:   # plansza końcowa
            lt = tt - (starts[-1] + CH[-1][1])
            p = ease(lt / 0.4)
            d = ImageDraw.Draw(img)
            d.text((W // 2, 360), "Dzięki za obejrzenie!", font=font(int(84 * (0.8 + 0.2 * p))), fill=WHITE, anchor="mm")
            d.text((W // 2, 480), "Napisz w komentarzu, o czym ma być następny film", font=font(44, True), fill=GREY, anchor="mm")
            k2 = ease((lt - 0.8) / 0.3)
            if k2 > 0:
                d.rounded_rectangle([W // 2 - 260, 600, W // 2 - 260 + int(520 * k2), 720], radius=60, fill=RED)
                if k2 > 0.8:
                    d.text((W // 2, 660), "SUBSKRYBUJ", font=font(60), fill=WHITE, anchor="mm")
            d.text((W // 2, 840), "@vint3dziaarzz", font=font(40, True), fill=YEL, anchor="mm")
        # oś z rozdziałami
        d = ImageDraw.Draw(img)
        x0, x1, y = 110, W - 110, 1040
        for i, s in enumerate(starts):
            a = x0 + (x1 - x0) * s / total; b = x0 + (x1 - x0) * (s + CH[i][1]) / total
            d.rounded_rectangle([a + 3, y, b - 3, y + 10], radius=5, fill=(70, 70, 78))
        d.rounded_rectangle([x0, y, x0 + (x1 - x0) * min(1, tt / total), y + 10], radius=5, fill=YEL)
        return img

    tmp = f"{OUT}/_tmp.mp4"
    anim.W, anim.H = W, H
    anim.render(total, draw, aud, tmp, tail=0.0)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:v", "libx264", "-crf", "20", "-preset", "medium",
                    "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/YT1_bany_blokady_skarbowka.mp4"], check=True)
    os.remove(tmp); os.remove(aud)
    # opis z rozdziałami
    lines = []
    for i, s in enumerate(starts):
        m, sec = divmod(int(round(s)), 60)
        lines.append(f"{m}:{sec:02d} {CH[i][2][0]} {CH[i][2][1]}")
    open(f"{OUT}/YT1_opis.txt", "w").write("\n".join(lines) + "\n")
    print("\n".join(lines), f"\nłącznie {total:.1f} s")


def thumb():
    fr = None
    p = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", "1.0", "-i", CH[0][0], "-frames:v", "1", "-f", "image2pipe", "-vcodec", "png", "-"],
                       capture_output=True, check=True)
    import io
    fr = Image.open(io.BytesIO(p.stdout)).convert("RGB")
    img = Image.blend(fr.resize((128, 72)).resize((1280, 720), Image.BILINEAR), Image.new("RGB", (1280, 720), (0, 0, 0)), 0.5)
    ph = fr.crop((96, 300, 984, 1100)).resize((560, 505))
    img.paste(ph, (690, 150))
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([685, 145, 1255, 660], radius=20, outline=RED, width=8)
    d.text((60, 210), "ZABLOKOWALI", font=font(92), fill=WHITE, anchor="lm", stroke_width=6, stroke_fill=BLK)
    d.text((60, 320), "MI 2800 ZŁ", font=font(110), fill=YEL, anchor="lm", stroke_width=6, stroke_fill=BLK)
    d.rounded_rectangle([60, 420, 600, 520], radius=18, fill=RED)
    d.text((330, 470), "CO ROBIĆ?", font=font(68), fill=WHITE, anchor="mm")
    img.save(f"{OUT}/YT1_miniatura.jpg", quality=92)


if __name__ == "__main__":
    main()
    thumb()
