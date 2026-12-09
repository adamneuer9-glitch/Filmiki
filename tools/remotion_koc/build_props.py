"""Buduje props (słowa + sceny + sfx) dla 3 rolek o kocu z Action. Sceny przypięte do słów kluczowych."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
REELS = {
 26: dict(head=["KOC ZA 55 ZŁ", "SPRZEDAJĄ ZA 200 ZŁ 😳"], scenes=[
   (None, dict(t="photo", src="img_wozek.png", tag="POLACY OSZALELI 🤯")),
   ("200", dict(t="price", a=200, label="NA VINTED 👀")),
   ("żart", dict(t="emoji", e="😳", txt="TO NIE ŻART")),
   ("popularny", dict(t="photo", src="img_polka.png")),
   ("55", dict(t="price", a=55, label="CENA W SKLEPIE")),
   ("Produkt", dict(t="photo", src="img_wozek.png", tag="WYKUPUJĄ WSZYSTKO")),
   ("ze", dict(t="photo", src="img_pusto.png", sold=True)),
   ("wystawili", dict(t="listing", price="200,00 zł")),
   ("Niektóre", dict(t="price", a=55, b=200, label="TEN SAM KOC")),
   ("sprzedawały", dict(t="listing", price="200,00 zł", stamp=True)),
   ("ponieważ", dict(t="photo", src="img_pusto.png", sold=True)),
   ("czterokrotnie", dict(t="price", a=55, b=200, x4=True, label="CZTERY RAZY DROŻEJ")),
   ("teraz", dict(t="poll")),
 ]),
 27: dict(head=["KTOŚ WYKUPIŁ", "WSZYSTKIE KOCE 😤"], scenes=[
   (None, dict(t="photo", src="img_polka.png")),
   ("wykupuje", dict(t="photo", src="img_wozek.png", tag="WSZYSTKIE?!")),
   ("Dlaczego?", dict(t="emoji", e="🤔", txt="DLACZEGO?")),
   ("Znalazł", dict(t="emoji", e="💸", txt="+ KILKASET ZŁ")),
   ("Chodzi", dict(t="photo", src="img_polka.png")),
   ("55", dict(t="price", a=55, label="CENA W SKLEPIE")),
   ("Nagle", dict(t="photo", src="img_wozek.png", tag="PO KILKA SZTUK")),
   ("wystawiać", dict(t="listing", price="150,00 zł")),
   ("150,", dict(t="price", a=55, b=200, label="VINTED I ALLEGRO")),
   ("Niektórzy", dict(t="versus", l="🛋️ KOC", r="💰 BIZNES")),
   ("pytanie,", dict(t="poll")),
 ]),
 28: dict(head=["ZWYKŁY KOC", "STAŁ SIĘ HITEM 🔥"], scenes=[
   (None, dict(t="photo", src="img_polka.png", tag="HIT SEZONU 🔥")),
   ("jednak,", dict(t="emoji", e="😮", txt="A JEDNAK")),
   ("55", dict(t="price", a=55, label="CENA W SKLEPIE")),
   ("Ludzie", dict(t="photo", src="img_pusto.png", sold=True)),
   ("niektórzy", dict(t="photo", src="img_wozek.png", tag="PO KILKA SZTUK")),
   ("Ale", dict(t="emoji", e="👀", txt="NIE DLA SIEBIE")),
   ("wystawić", dict(t="listing", price="200,00 zł")),
   ("Pojawiły", dict(t="price", a=55, b=200, label="ZNACZNIE DROŻEJ")),
   ("zastanówmy", dict(t="emoji", e="🤔", txt="A TY?")),
   ("Czy", dict(t="poll")),
 ]),
}
FPS = 30
for n, cfg in REELS.items():
    words = json.load(open(f"{D}/public/v{n}_words.json"))
    scenes, sfx, wi = [], [], 0
    for key, sc in cfg["scenes"]:
        if key is None:
            t0 = 0.0
        else:
            while not words[wi][0].startswith(key): wi += 1
            t0 = max(0.0, words[wi][1] - 0.05)
        sc = dict(sc, f=round(t0 * FPS))
        scenes.append(sc)
        if t0 > 0: sfx.append(dict(s="whoosh.wav", f=max(0, sc["f"] - 4), v=0.45))
        if sc["t"] == "price":
            sfx.append(dict(s="pop.wav", f=sc["f"] + 3, v=0.6))
            if sc.get("b"): sfx.append(dict(s="pop.wav", f=sc["f"] + 18, v=0.7))
        if sc.get("stamp"): sfx.append(dict(s="ding.wav", f=sc["f"] + 10, v=0.55))
        if sc["t"] == "emoji": sfx.append(dict(s="pop.wav", f=sc["f"] + 2, v=0.6))
    dur = round((words[-1][2] + 0.8) * FPS)
    json.dump(dict(voice=f"v{n}.wav", words=words, scenes=scenes, sfx=sfx, head=cfg["head"], durationInFrames=dur),
              open(f"{D}/props/r{n}.json", "w"), ensure_ascii=False)
    print(n, dur, [(s["t"], s["f"]) for s in scenes])
