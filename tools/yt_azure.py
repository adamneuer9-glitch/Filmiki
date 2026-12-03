#!/usr/bin/env python3
"""Film YouTube 16:9 z lektorem Azure (pl-PL-Grant:MAI-Voice-2.1) i prawdziwymi ekranami Vinted właściciela.
Każde zdanie = osobne nagranie TTS (dokładne czasy), z lewej rozdział + punkty pojawiające się z lektorem, z prawej ekran telefonu.
Usage: yt_azure.py   (SRC = katalog z nagraniami ekranu)"""
import io, json, os, subprocess, sys
import urllib.request
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(__file__))
import anim
from reels_2811v import font, ease

R = "/home/user/Filmiki/rolki"
OUT = f"{R}/yt"
TMP = f"{OUT}/_az"
os.makedirs(TMP, exist_ok=True)
SRC = os.environ.get("SRC", "/tmp/claude-0/-home-user-Filmiki/ee26e793-17ca-545e-964e-6f6ce45050cc/scratchpad")
VOICE = "pl-PL-Grant:MAI-Voice-2.1"
W, H, FPS = 1920, 1080, 30
YEL, RED, WHITE, BLK, GREY, GREEN = (255, 214, 0), (235, 50, 60), (245, 245, 245), (10, 10, 12), (150, 150, 158), (60, 210, 120)

# Rozdziały: (tytuł 2 linie, kolor, tło [(plik, od, do)], [(zdanie, punkt na ekranie lub None)])
CH = [
    (("Zablokowali Ci", "Vinted?"), RED, [("sr/blokada.mp4", 0.0, 6.0)], [
        ("Vinted zablokował Ci konto albo pieniądze w portfelu?", None),
        ("Spokojnie. W tym filmie pokażę Ci krok po kroku, co robić, żeby odzyskać konto i kasę.", None),
        ("Wszystko na prawdziwych ekranach, bo sam przez to przechodziłem.", None)]),
    (("3 rodzaje", "blokad"), YEL, [("sr/blokada.mp4", 0.0, 3.0), ("sr/blokada.mp4", 7.0, 13.0), ("sr/home2_profil.mp4", 0.0, 5.0)], [
        ("Na Vinted są trzy rodzaje blokad i każda działa trochę inaczej.", None),
        ("Pierwsza to blokada całego konta. Wyskakuje wtedy komunikat: Twoje konto jest zablokowane.", "Blokada konta"),
        ("Druga to zablokowana wypłata. Kasa jest w portfelu, ale przy wypłacie dostajesz błąd.", "Zablokowana wypłata"),
        ("Trzecia to wstrzymana sprzedaż. Możesz kupować, ale nie możesz nic wystawić ani sprzedać.", "Wstrzymana sprzedaż")]),
    (("Dlaczego Vinted", "blokuje konta?"), YEL, [("sr/kupione.mp4", 0.0, 9.0), ("sr/jpg.mp4", 3.5, 9.0)], [
        ("Najczęściej chodzi o to, że system uzna, że prowadzisz sklep, a nie sprzedajesz prywatne rzeczy.", "Działalność „jak sklep”"),
        ("Dlatego nie wrzucaj naraz dużo nowych rzeczy z metkami.", "Masowo nowe z metką"),
        ("Rób własne zdjęcia, a nie bierz ich z internetu.", "Zdjęcia z internetu"),
        ("I nigdy nie bierz pieniędzy poza Vinted, żadnych przelewów ani BLIK-ów na telefon.", "Płatności poza Vinted"),
        ("Podróbki to oczywiście ban od razu.", "Podróbki")]),
    (("Dostałeś bana?", "Krok po kroku"), RED, [("sr/blokada.mp4", 0.0, 6.0), ("sr/blokada.mp4", 16.5, 22.0)], [
        ("Krok pierwszy: nie zakładaj od razu nowego konta. To najczęstszy błąd i zwykle tylko pogarsza sprawę.", "1. Bez nowego konta"),
        ("Krok drugi: przeczytaj wiadomość od Vinted. Tam jest uzasadnienie blokady.", "2. Przeczytaj uzasadnienie"),
        ("Krok trzeci: napisz odwołanie. Spokojnie, konkretnie i z dowodami, na przykład potwierdzeniami zakupów i zdjęciami.", "3. Odwołanie z dowodami"),
        ("Jeśli odpisują automatami, napisz jeszcze raz i poproś o uzasadnienie na piśmie.", "4. Uzasadnienie na piśmie")]),
    (("Odrzucili", "odwołanie?"), (170, 110, 255), [("sr/blokada.mp4", 7.0, 13.0), ("sr/portfel_home3.mp4", 0.0, 4.0)], [
        ("Jeśli odrzucą odwołanie, to jeszcze nie koniec.", None),
        ("Możesz zgłosić sprawę do Europejskiego Centrum Konsumenckiego. Pomaga za darmo, a Vinted jest firmą z Litwy.", "Europejskie Centrum Konsumenckie"),
        ("Najpierw musisz wysłać do Vinted reklamację na piśmie.", "Najpierw reklamacja na piśmie"),
        ("Możesz też złożyć skargę do Prezesa UKE, który w Polsce pilnuje platform internetowych. Konta Ci sam nie przywróci, ale sprawdzi, czy Vinted przestrzega przepisów.", "Skarga do Prezesa UKE")]),
    (("Zablokowana", "kasa w portfelu"), RED, [("sr/blokada.mp4", 16.5, 22.0), ("sr/blokada.mp4", 7.0, 13.0), ("screeny/s3_fb_kyc_prog_platnosci.png", 0, 6)], [
        ("Mnie Vinted zablokował prawie 2800 złotych w portfelu. Przy wypłacie wyskakiwał błąd, a support odpisywał automatami.", "Moje 2800 zł"),
        ("Odblokowanie trwało trzy tygodnie i ruszyło dopiero, jak napisałem do odpowiedniej instytucji.", "Odblokowane po 3 tygodniach"),
        ("Czasem chodzi po prostu o weryfikację tożsamości. Po przekroczeniu progu płatności Vinted prosi o potwierdzenie danych.", "Weryfikacja tożsamości"),
        ("Pamiętaj też, że UOKiK już raz ukarał Vinted za niejasne zasady blokowania pieniędzy.", "UOKiK: kara dla Vinted (2022)")]),
    (("Jak się", "zabezpieczyć?"), GREEN, [("sr/kupione.mp4", 0.0, 9.0), ("sr/portfel_home3.mp4", 0.0, 4.0)], [
        ("Na koniec kilka rzeczy, które warto robić zawsze.", None),
        ("Rób zdjęcie rzeczy przed zapakowaniem i zdjęcie paczki z etykietą. To twój dowód w każdym sporze.", "Zdjęcia przed wysyłką"),
        ("Rozmawiaj tylko w czacie Vinted i płać tylko przez Vinted.", "Tylko czat i płatność Vinted"),
        ("I trzymaj potwierdzenia zakupów. Przydadzą się przy odwołaniu i przy skarbówce, bo Vinted raportuje sprzedających w ramach DAC7.", "Trzymaj potwierdzenia zakupów")]),
    (("Masz", "pytanie?"), YEL, [("sr/portfel_home3.mp4", 0.0, 4.0)], [
        ("To nie jest porada prawna, tylko moje doświadczenie i ogólne informacje.", None),
        ("Jeśli masz blokadę i nie wiesz, co dalej, napisz w komentarzu BAN, a podpowiem Ci, od czego zacząć.", "Napisz w komentarzu: BAN"),
        ("I zostaw subskrypcję, bo w kolejnych filmach pokażę dokładnie, co pisałem w odwołaniach.", "Subskrybuj")]),
]
GAP = 0.28


def tts(text, path):
    if os.path.exists(path):
        return
    ssml = f"<speak version='1.0' xml:lang='pl-PL'><voice name='{VOICE}'>{text}</voice></speak>".encode()
    req = urllib.request.Request("https://eastus.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml, method="POST", headers={
        "Ocp-Apim-Subscription-Key": "proxy-injected", "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3", "User-Agent": "filmiki"})
    import time
    from urllib.error import HTTPError
    for k in range(12):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                open(path, "wb").write(r.read())
            time.sleep(1.5)
            return
        except HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(5 + 5 * k)
    raise RuntimeError("Azure TTS: limit 429")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def build_audio():
    lines, t, items = [], 0.6, []
    for ci, (_, _, _, sents) in enumerate(CH):
        for si, (txt, pt) in enumerate(sents):
            p = f"{TMP}/c{ci}_{si}.mp3"
            tts(txt, p)
            d = dur(p)
            items.append((ci, si, t, t + d, pt))
            lines.append((p, t))
            t += d + GAP
        t += 0.5            # oddech między rozdziałami
    total = t + 0.8
    ins, fl, mix = [], [], []
    for k, (p, at) in enumerate(lines):
        ins += ["-i", p]
        fl.append(f"[{k}:a]aresample=44100,adelay={int(at * 1000)}|{int(at * 1000)}[v{k}]"); mix.append(f"[v{k}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,apad,atrim=0:{total:.2f},loudnorm=I=-15:TP=-1.5[vo]")
    n = len(lines)
    ins += ["-stream_loop", "-1", "-i", f"{R}/muzyka/lofi_vs_1.mp3"]
    fl.append(f"[{n}:a]aresample=44100,volume=-25dB,atrim=0:{total:.2f},afade=t=out:st={total - 2:.2f}:d=2[m]")
    fl.append("[vo]asplit=2[a][sc];[m][sc]sidechaincompress=threshold=0.03:ratio=6:attack=20:release=400[md];[a][md]amix=inputs=2:normalize=0,alimiter=limit=0.95[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", ";".join(fl), "-map", "[out]", "-ac", "2", f"{TMP}/audio.wav"], check=True)
    return items, total


def chapter_bg(ci, length):
    """Zlepia tło rozdziału (pętla) do pliku 1080x1920."""
    out = f"{TMP}/bg{ci}.mp4"
    parts = []
    for k, (f, a, b) in enumerate(CH[ci][2]):
        p = f"{TMP}/bg{ci}_{k}.mp4"
        src = f"{SRC}/{f}"
        if f.endswith(".png"):
            im = Image.open(src).convert("RGB")
            im = im.resize((1080, int(im.height * 1080 / im.width)))
            canvas = Image.new("RGB", (1080, 1920), (24, 26, 30)); canvas.paste(im.crop((0, 0, 1080, min(1920, im.height))), (0, 0))
            canvas.save(f"{TMP}/still.png")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", f"{TMP}/still.png", "-t", f"{b - a}", "-r", "30",
                            "-pix_fmt", "yuv420p", "-c:v", "libx264", "-crf", "20", p], check=True)
        else:
            vf = "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2:color=0x181a1e,fps=30"
            if "blokada" in f:   # stare napisy wtopione w nagranie
                vf += ",split[a][b];[b]crop=888:370:96:1150,boxblur=25:3[bl];[a][bl]overlay=96:1150"
            vf += ",format=yuv420p"
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", f"{a}", "-t", f"{b - a}", "-i", src, "-an",
                            "-filter_complex" if "blokada" in f else "-vf", vf,
                            "-c:v", "libx264", "-crf", "20", p], check=True)
        parts.append(p)
    open(f"{TMP}/l.txt", "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", f"{TMP}/l.txt", "-c", "copy", f"{TMP}/c.mp4"], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-stream_loop", "-1", "-i", f"{TMP}/c.mp4", "-t", f"{length + 1:.2f}", "-c", "copy", out], check=True)
    return out


class Reader:
    def __init__(self, path):
        self.p = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", path, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.last = None

    def next(self):
        b = self.p.stdout.read(1080 * 1920 * 3)
        if len(b) == 1080 * 1920 * 3:
            self.last = Image.frombytes("RGB", (1080, 1920), b)
        return self.last


def phone(img, fr, cx, cy, h=980):
    w = int(1080 * h / 1920)
    f = fr.resize((w, h), Image.LANCZOS)
    x0, y0 = cx - w // 2, cy - h // 2
    sh = Image.new("L", (W, H), 0)
    ImageDraw.Draw(sh).rounded_rectangle([x0 + 10, y0 + 18, x0 + w + 10, y0 + h + 18], radius=44, fill=190)
    img.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, w - 1, h - 1], radius=38, fill=255)
    img.paste(f, (x0, y0), m)
    ImageDraw.Draw(img).rounded_rectangle([x0 - 4, y0 - 4, x0 + w + 3, y0 + h + 3], radius=42, outline=(40, 40, 46), width=8)


def main():
    items, total = build_audio()
    ch_start = {ci: min(i[2] for i in items if i[0] == ci) - (0.6 if ci == 0 else 0.3) for ci in range(len(CH))}
    ch_end = {ci: (ch_start[ci + 1] if ci + 1 < len(CH) else total) for ci in range(len(CH))}
    bgs = {ci: chapter_bg(ci, ch_end[ci] - ch_start[ci]) for ci in range(len(CH))}
    readers = {}

    def draw(t, r):
        ci = max(c for c in range(len(CH)) if t >= ch_start[c] - 1e-6) if t >= 0 else 0
        if ci not in readers:
            for c in list(readers):
                readers[c].p.kill(); del readers[c]
            readers[ci] = Reader(bgs[ci])
        fr = readers[ci].next()
        title, col, _, sents = CH[ci]
        img = Image.blend(fr.resize((W // 12, H // 12)).filter(ImageFilter.GaussianBlur(2)).resize((W, H), Image.BILINEAR),
                          Image.new("RGB", (W, H), (0, 0, 0)), 0.66)
        phone(img, fr, 1450, 530)
        d = ImageDraw.Draw(img)
        lt = t - ch_start[ci]
        p = ease(lt / 0.35)
        d.rounded_rectangle([110, 130, 110 + int(300 * p), 190], radius=30, fill=col)
        if p > 0.8:
            d.text((260, 160), f"ROZDZIAŁ {ci + 1}/{len(CH)}", font=font(30), fill=BLK if sum(col) > 400 else WHITE, anchor="mm")
        d.text((110 - int((1 - p) * 60), 260), title[0], font=font(72), fill=WHITE, anchor="lm")
        d.text((110 - int((1 - p) * 60), 350), title[1], font=font(72), fill=col, anchor="lm")
        y = 470
        for (c2, si, a, b, pt) in items:
            if c2 != ci or not pt or t < a:
                continue
            k = ease((t - a) / 0.3)
            active = a <= t < b + GAP
            f = font(46 if len(pt) < 26 else 38)
            w = f.getlength(pt) + 110
            d.rounded_rectangle([110 - int((1 - k) * 80), y, 110 + w - int((1 - k) * 80), y + 82], radius=22,
                                fill=(20, 20, 24), outline=col if active else (70, 70, 78), width=5)
            d.ellipse([132, y + 21, 172, y + 61], fill=col)
            d.text((200 - int((1 - k) * 80), y + 41), pt, font=f, fill=WHITE, anchor="lm")
            y += 100
        # napis aktualnego zdania (dolny pasek)
        cur = [i for i in items if i[2] <= t < i[3] + GAP]
        if cur:
            txt = CH[cur[0][0]][3][cur[0][1]][0]
            f = font(34, True); words, lines, line = txt.split(), [], ""
            for w_ in words:
                c = (line + " " + w_).strip()
                if f.getlength(c) <= 1050: line = c
                else: lines.append(line); line = w_
            lines.append(line)
            yy = 1000 - 46 * len(lines)
            for i, l in enumerate(lines[-2:]):
                d.text((110, yy + 46 * i + 23), l, font=f, fill=(225, 225, 230), anchor="lm", stroke_width=3, stroke_fill=BLK)
        if lt < 0.18 and ci > 0:
            img = Image.blend(img, Image.new("RGB", (W, H), (255, 255, 255)), 0.6 * (1 - lt / 0.18))
        d = ImageDraw.Draw(img)
        d.text((1840, 1040), "@vint3dziaarzz", font=font(28, True), fill=GREY, anchor="rm")
        d.rounded_rectangle([110, 1050, 110 + int(1700 * min(1, t / total)), 1058], radius=4, fill=col)
        return img

    anim.W, anim.H = W, H
    tmp = f"{TMP}/v.mp4"
    anim.render(total, draw, f"{TMP}/audio.wav", tmp, tail=0.0)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", tmp, "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{OUT}/YT2_ban_blokada_co_robic.mp4"], check=True)
    chap = []
    for ci in range(len(CH)):
        m, s = divmod(int(ch_start[ci]), 60)
        chap.append(f"{m}:{s:02d} {CH[ci][0][0]} {CH[ci][0][1]}")
    open(f"{OUT}/YT2_rozdzialy.txt", "w").write("\n".join(chap) + "\n")
    print("\n".join(chap), f"\nłącznie {total:.1f} s")


if __name__ == "__main__":
    main()
