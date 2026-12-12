#!/usr/bin/env python3
"""Rolki-czaty w stylu wiadomosci prywatnych: gradient, fioletowe dymki sklepu, statyczny kadr, bez dzwieku."""
import os, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFont

W, H = 1080, 1920
X0, X1, Y0, Y1 = 110, 860, 250, 1450
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
FS, LH, PX, PY, R = 40, 52, 30, 22, 40
font = ImageFont.truetype(F % "Regular", FS)
small = ImageFont.truetype(F % "Regular", 28)
MAXW = 540

T, M, D = "them", "me", "div"
SPECS = [
    dict(name="VR18_polowka", dur=12, items=[
        (T, "hej, sprzedaliście wczoraj polówkę ralph lauren w rozmiarze L?"),
        (M, "tak, poszła wczoraj. a co?"),
        (T, "bo wisi u mnie w szafie"),
        (M, "to chyba dobrze?"),
        (D, ""),
        (T, "no kurwa nie. ja noszę S")]),
    dict(name="VR19_balkon", dur=12, items=[
        (T, "hej, ta kurtka north face jest ciepła?"),
        (M, "bardzo. na narty czy na miasto?"),
        (T, "na balkon"),
        (M, "na balkon?"),
        (D, ""),
        (T, "no kurwa. jej mąż wrócił dzień wcześniej")]),
    dict(name="VR20_mleko", dur=12, items=[
        (T, "hej, macie jakąś kurtkę z 2009?"),
        (M, "może się znaleźć. czemu akurat 2009?"),
        (T, "szukam prezentu dla taty"),
        (M, "spoko. jaki nosi rozmiar?"),
        (D, ""),
        (T, "nie wiem kurwa. w 2009 wyszedł po mleko")]),
    dict(name="VR21_zwrot", dur=12, items=[
        (T, "hej, zwrot jest do 14 dni?"),
        (M, "tak, 14 dni"),
        (T, "a chłopaka też przyjmiecie?"),
        (M, "kupiłaś go u nas?"),
        (D, ""),
        (T, "nie kurwa. ale też był z drugiej ręki i miał ukryte wady")]),
    dict(name="VR22_pogrzeb", dur=12, items=[
        (T, "hej, macie coś czarnego na pogrzeb?"),
        (M, "mamy. przykro mi. kto umarł?"),
        (T, "jeszcze nikt"),
        (M, "jak to jeszcze?"),
        (D, ""),
        (T, "no kurwa. żona właśnie liczy ile u was wydałem")]),
    dict(name="VR23_studia", dur=12, items=[
        (T, "boję się powiedzieć starym że rzuciłem studia"),
        (M, "to kup kurtkę north face"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo będziesz spał na dworze")]),
    dict(name="VR24_wigilia", dur=12, items=[
        (T, "hej, macie sweter na wigilię u teściów?"),
        (M, "elegancki czy na luzie?"),
        (T, "taki żeby nie było widać krwi"),
        (M, "co kurwa"),
        (D, ""),
        (T, "teść znowu zapyta kiedy wnuki")]),
    dict(name="VR25_kieszen", dur=12, items=[
        (T, "hej, po kim jest ta kurtka co kupiłem?"),
        (M, "nie wiemy. a co?"),
        (T, "w kieszeni był numer telefonu"),
        (M, "i zadzwoniłeś?"),
        (D, ""),
        (T, "no kurwa. odebrała moja żona")]),
    dict(name="VR26_maz", dur=12, items=[
        (T, "hej, skupujecie vintage?"),
        (M, "zależy. co masz?"),
        (T, "męża. rocznik 83"),
        (M, "w jakim stanie?"),
        (D, ""),
        (T, "ślady użytkowania. nie działa od 2019")]),
    dict(name="VR27_paczkomat", dur=12, items=[
        (T, "hej, ta kurtka zmieści się do paczkomatu?"),
        (M, "zmieści. czemu pytasz?"),
        (T, "a ja?"),
        (M, "co kurwa"),
        (D, ""),
        (T, "żona wymieniła zamki")]),
    dict(name="VR28_wiezienie", dur=13, items=[
        (T, "hej, ile kosztuje wysyłka?"),
        (M, "14,99 paczkomatem"),
        (T, "a do więzienia?"),
        (M, "co"),
        (D, ""),
        (T, "chłopak siedzi za kradzież kurtki north face. mówiłam kurwa żeby kupił u was")]),
    dict(name="VR29_bogaty", dur=12, items=[
        (T, "hej, macie coś żeby wyglądać na bogatego?"),
        (M, "polówka ralph lauren"),
        (T, "a żeby być bogatym?"),
        (D, ""),
        (M, "gdybyśmy kurwa wiedzieli, nie sprzedawalibyśmy używanych swetrów")]),
    dict(name="VR30_stary", dur=12, items=[
        (T, "dziewczyna mówi że ubieram się jak mój stary"),
        (M, "i chcesz coś młodszego?"),
        (T, "nie. coś lepszego niż on"),
        (M, "czemu?"),
        (D, ""),
        (T, "bo kurwa odeszła do niego")]),
    dict(name="VR31_matura", dur=11, items=[
        (T, "boję się że nie zdam matury"),
        (M, "to kup polar"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "na magazynie jest zimno")]),
    dict(name="VR32_prawko", dur=11, items=[
        (T, "nie zdałem prawka szósty raz"),
        (M, "to kup kurtkę przeciwdeszczową"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "autobus też ci ucieknie")]),
    dict(name="VR33_szef", dur=11, items=[
        (T, "szef wezwał mnie jutro na rozmowę"),
        (M, "to kup polówkę ralph lauren"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "w urzędzie pracy też wypada wyglądać")]),
    dict(name="VR34_masa", dur=11, items=[
        (T, "jestem na masie"),
        (M, "to kup większy sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo to nie jest masa")]),
    dict(name="VR35_crush", dur=11, items=[
        (T, "zaprosiłem crusha na randkę"),
        (M, "to kup gruby sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "będzie ci cieplej jak nie przyjdzie")]),
    dict(name="VR36_mama", dur=11, items=[
        (T, "mam 30 lat i dalej mieszkam z mamą"),
        (M, "to kup jej sweter"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "bo to ona ma z tobą przejebane")]),
    dict(name="VR37_lysy", dur=11, items=[
        (T, "chyba zaczynam łysieć"),
        (M, "to kup kurtkę z kapturem"),
        (T, "po co kurwa"),
        (D, ""),
        (M, "wiesz po co")]),
    dict(name="VR38_nic", dur=11, items=[
        (T, "starzy mówią że nic ze mnie nie będzie"),
        (M, "to kup polówkę ralph lauren"),
        (T, "i coś ze mnie będzie?"),
        (D, ""),
        (M, "dalej nic. ale w polówce")]),
    dict(name="VR39_rzucila", dur=11, items=[
        (T, "rzuciła mnie dziewczyna"),
        (M, "to kup sweter ralph lauren"),
        (T, "i wróci?"),
        (D, ""),
        (M, "nie. ale jej nowy też u nas kupuje")]),
    dict(name="VR40_oszczednosci", dur=11, items=[
        (T, "mam 25 lat i zero oszczędności"),
        (M, "to kup polówkę ralph lauren"),
        (T, "za co??"),
        (D, ""),
        (M, "no właśnie")]),
    dict(name="VR41_osiemnastka", dur=11, items=[
        (T, "nikt nie przyszedł na moją osiemnastkę"),
        (M, "to kup dwa swetry"),
        (T, "czemu dwa"),
        (D, ""),
        (M, "jeden powieś na krześle. będzie was więcej")]),
    dict(name="VR42_poprawka", dur=11, items=[
        (T, "mam poprawkę z matmy"),
        (M, "to kup kurtkę z dużymi kieszeniami"),
        (T, "na ściągi?"),
        (D, ""),
        (M, "na CV")]),
    dict(name="VR43_przystojny", dur=11, items=[
        (T, "mama mówi że jestem przystojny"),
        (M, "to nic nie kupuj"),
        (T, "czemu?"),
        (D, ""),
        (M, "szkoda kasy. tylko ona tak uważa")]),
    dict(name="VR44_nowe_zycie", dur=11, items=[
        (T, "chcę zacząć nowe życie"),
        (M, "to kup kurtkę z drugiej ręki"),
        (T, "czemu z drugiej?"),
        (D, ""),
        (M, "poprzedni właściciel jakoś sobie radził")]),
    dict(name="VR45_klasowe", dur=11, items=[
        (T, "idę na spotkanie klasowe po 10 latach"),
        (M, "to kup polówkę ralph lauren"),
        (T, "żeby wyglądać na kogoś?"),
        (D, ""),
        (M, "żeby nie pytali gdzie pracujesz")]),
    dict(name="VR46_ojciec", dur=11, items=[
        (T, "jutro poznaję jej ojca"),
        (M, "to kup polar"),
        (T, "polar??"),
        (D, ""),
        (M, "lekki. dobrze się w nim ucieka")]),
]

def wrap(d, text):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= MAXW or not cur: cur = t
        else: lines.append(cur); cur = w
    lines.append(cur); return lines

def background():
    stops = [(0.0, (20, 20, 48)), (0.45, (56, 22, 66)), (0.75, (74, 24, 48)), (1.0, (86, 40, 34))]
    col = Image.new("RGB", (1, H))
    for y in range(H):
        t = y / (H - 1)
        for (a, ca), (b, cb) in zip(stops, stops[1:]):
            if a <= t <= b:
                k = (t - a) / (b - a)
                col.putpixel((0, y), tuple(round(ca[i] + (cb[i] - ca[i]) * k) for i in range(3))); break
    return col.resize((W, H)).convert("RGBA")

def avatar(img, x, y, s=64):
    S = s * 4
    a = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(a)
    d.ellipse((0, 0, S - 1, S - 1), fill=(236, 236, 240, 255))
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse((0, 0, S - 1, S - 1), fill=255)
    b = Image.new("RGBA", (S, S), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
    g = (150, 150, 158, 255)
    bd.ellipse((S * .33, S * .20, S * .67, S * .54), fill=g)
    bd.ellipse((S * .16, S * .62, S * .84, S * 1.4), fill=g)
    a.paste(b, (0, 0), Image.composite(b.split()[3], Image.new("L", (S, S), 0), m))
    img.alpha_composite(a.resize((s, s), Image.LANCZOS), (x, y))

def frame(spec):
    img = background()
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    y = 400; items = spec["items"]; BX = X0 + 84
    for i, (who, text) in enumerate(items):
        if who == D:
            y += 14; lab = "Nowe wiadomości"; tw = d.textlength(lab, font=small); cx = (X0 + X1) // 2
            d.text((cx - tw / 2, y), lab, font=small, fill=(200, 196, 210, 255))
            d.line((X0 + 10, y + 18, cx - tw / 2 - 24, y + 18), fill=(170, 165, 185, 255), width=2)
            d.line((cx + tw / 2 + 24, y + 18, X1 - 10, y + 18), fill=(170, 165, 185, 255), width=2)
            y += 36 + 40; continue
        lines = wrap(d, text); bw = round(max(d.textlength(l, font=font) for l in lines)) + 2 * PX
        bh = len(lines) * LH + 2 * PY
        x = BX if who == T else X1 - bw
        assert x + bw <= X1 and x >= X0, (spec["name"], text)
        d.rounded_rectangle((x, y, x + bw, y + bh), radius=R, fill=(255, 255, 255, 26) if who == T else (106, 52, 228, 255))
        for k, l in enumerate(lines):
            d.text((x + PX, y + PY + k * LH + 2), l, font=font, fill=(255, 255, 255, 255))
        nxt = items[i + 1][0] if i + 1 < len(items) else None
        if who == T and nxt != T: avatar(ov, X0, y + bh - 64)
        y += bh + (8 if nxt == who else 26)
    assert y <= Y1 - 80, (spec["name"], y)
    t = "vintageroom.pl"
    d.text((X1 - d.textlength(t, font=small), Y1 - 40), t, font=small, fill=(255, 255, 255, 110))
    img.alpha_composite(ov); return img.convert("RGB")

def build(spec, prev):
    tmp = tempfile.mkdtemp(); fp = os.path.join(tmp, "f.png"); im = frame(spec); im.save(fp)
    if prev: im.save(os.path.join(prev, spec["name"] + ".jpg"), quality=90)
    out = os.path.join(ROOT, "rolki/vintageroom", spec["name"] + ".mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", fp, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                    "-t", str(spec["dur"]), "-vf", "fps=30,format=yuv420p", "-c:v", "libx264", "-crf", "17",
                    "-c:a", "aac", "-movflags", "+faststart", out], check=True)
    print(out)

if __name__ == "__main__":
    sel = sys.argv[1] if len(sys.argv) > 1 else ""
    prev = os.environ.get("VR_PREV")
    for s in SPECS:
        if sel in s["name"]: build(s, prev)
