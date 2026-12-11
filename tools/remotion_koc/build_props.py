"""Buduje props (słowa + sceny + sfx) dla 3 rolek o kocu z Action. Sceny przypięte do słów kluczowych."""
import json, os
D = os.path.dirname(os.path.abspath(__file__))
SRC = "screen: Vinted / o2.pl"
ACTION = dict(t="photo", src="real_action.jpg", h=666, credit="fot. o2.pl")
KOC = dict(t="photo", src="real_koc.jpg", credit="fot. o2.pl")
VIN = dict(t="photo", src="real_vinted.jpg", h=714, credit=SRC)
# całe zrzuty (bez mocnego zoomu) + świecąca ramka na cenie: [x%, y%, w%, h%, opóźnienie]
VIN_ALL = dict(VIN, zs=1.05, hl=[[1, 82, 41, 17, 10], [54, 80, 42, 19, 24]])
VIN_190 = dict(VIN, zs=1.05, hl=[[54, 80, 42, 19, 8]])
VIN_SERCA = dict(VIN, zs=1.05, hl=[[24, 38, 39, 26, 8]])
V200 = dict(t="photo", src="real_vinted200.jpg", w=800, h=800, zs=1.05, credit=SRC, hl=[[50, 24, 38, 14, 10]])
NEWS = dict(t="news", cards=[
  dict(site="o2.pl", date="24.08.2026", title='"Sarenkowy" koc z Action podbija internet. Ceny zwalają z nóg', mark="Ceny zwalają z nóg"),
  dict(site="boop.pl", date="23.07.2026", title="W Action 54,95 zł. Na OLX już ponad 300 złotych", mark="ponad 300 złotych"),
  dict(site="moj.powiat.pl", title="Viralowe koce wróciły do Action. Klienci kupują po kilka sztuk", mark="po kilka sztuk"),
  dict(site="biznesinfo.pl", date="24.08.2026", title="Polacy rzucili się na ten koc z Action. (…) W sieci odsprzedają za krocie", mark="odsprzedają za krocie"),
])
REELS = {
 26: dict(head=["KOC ZA 55 ZŁ", "SPRZEDAJĄ ZA 200 ZŁ 😳"], scenes=[
   (None, dict(ACTION, tag="POLACY OSZALELI 🤯")),
   ("200", dict(V200, tag="NA VINTED 👀")),
   ("żart", dict(t="emoji", e="😳", txt="TO NIE ŻART")),
   ("popularny", dict(KOC, tag="TEN KOC")),
   ("55", dict(t="price", a=55, label="CENA W ACTION")),
   ("Produkt", dict(NEWS)),
   ("ze", dict(ACTION, sticker="WYPRZEDANE", sx=300, sy=420)),
   ("wystawili", dict(VIN_ALL, tag="PRAWDZIWE OGŁOSZENIA 👀")),
   ("Niektóre", dict(t="price", a=55, b=200, label="TEN SAM KOC")),
   ("sprzedawały", dict(VIN_190, tag="202,40 ZŁ 😳")),
   ("czterokrotnie", dict(t="price", a=55, b=200, x4="≈x4", label="PRAWIE 4 RAZY DROŻEJ")),
   ("teraz", dict(t="poll")),
 ]),
 27: dict(head=["KTOŚ WYKUPIŁ", "WSZYSTKIE KOCE 😤"], scenes=[
   (None, dict(ACTION)),
   ("wykupuje", dict(KOC, tag="WSZYSTKIE?!")),
   ("Dlaczego?", dict(t="emoji", e="🤔", txt="DLACZEGO?")),
   ("Znalazł", dict(t="emoji", e="💸", txt="+ KILKASET ZŁ")),
   ("Chodzi", dict(KOC)),
   ("55", dict(t="price", a=55, label="CENA W ACTION")),
   ("Nagle", dict(NEWS)),
   ("wystawiać", dict(VIN_ALL, tag="PRAWDZIWE OGŁOSZENIA 👀")),
   ("150,", dict(VIN_190, tag="202,40 ZŁ 😳")),
   ("Niektórzy", dict(t="versus", l="🛋️ KOC", r="💰 BIZNES")),
   ("pytanie,", dict(t="poll")),
 ]),
 28: dict(head=["ZWYKŁY KOC", "STAŁ SIĘ HITEM 🔥"], scenes=[
   (None, dict(KOC, tag="HIT SEZONU 🔥")),
   ("jednak,", dict(NEWS, step=10)),
   ("55", dict(t="price", a=55, label="CENA W ACTION")),
   ("Ludzie", dict(ACTION, sticker="WYPRZEDANE", sx=300, sy=420)),
   ("niektórzy", dict(VIN_SERCA, tag="43 ❤️ POD JEDNYM")),
   ("Ale", dict(t="emoji", e="👀", txt="NIE DLA SIEBIE")),
   ("wystawić", dict(V200)),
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
