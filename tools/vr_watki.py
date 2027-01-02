#!/usr/bin/env python3
"""Vintage Room: watki komentarzy w wygladzie z vr_kom.py, tylko zmyslone imiona i awatary zwierzat/rzeczy (bez prawdziwych osob, bez zdjec produktow: decyzja uzytkownika z 29.12).
Uzycie: python tools/vr_watki.py"""
import os
from PIL import Image, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); src = open(H + "/vr_kom.py", encoding="utf8").read().split('if __name__ == "__main__":')[0]
if os.name == "nt": src = src.replace("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "C:/Windows/Fonts/seguiemj.ttf")
g = {"__file__": H + "/vr_kom.py", "__name__": "vr_kom"}; exec(compile(src, "vr_kom", "exec"), g); VR = g["VR"]
O = g["R"] + "/rolki/vintageroom/watki/"; os.makedirs(O, exist_ok=True)
KOT, P1, P2 = ["kot_cc0"], ["pies"], ["pies2"]
# (kto, tekst, zdjecie, polubienia)
W = {
 "Z01_odcinek": [("Magda", "jeszcze jeden odcinek i idę spać", [], 74), (VR, "która godzina?", KOT, 121), ("Magda", "jasno", [], 263)],
 "Z02_jestes": [("Dawid", "szef napisał „jesteś?”", [], 81), (VR, "i jesteś?", P1, 134), ("Dawid", "fizycznie", [], 291)],
 "Z03_lista": [("Kasia", "zrobiłam listę zakupów, żeby nie wydać za dużo", [], 66), (VR, "udało się?", KOT, 109), ("Kasia", "lista została w domu", [], 287)],
 "Z04_nowyja": [("Kamil", "od dziś nowy ja", [], 58), (VR, "jest 7 rano, szacun", P2, 117), ("Kamil", "jeszcze się nie kładłem", [], 276)],
 "Z05_poniedzialek": [("Zuza", "jutro poniedziałek", [], 92), (VR, "zgłaszamy ten komentarz", KOT, 304)],
 "Z06_weekend": [("Michał", "ile jeszcze do weekendu?", [], 63), (VR, "jest poniedziałek", P1, 128), ("Michał", "czyli już bliżej niż wczoraj", [], 219)],
 "Z07_trener": [("Ola", "trener kazał przyjść w czymś wygodnym", [], 71), (VR, "i w czym poszłaś?", P2, 103), ("Ola", "w łóżku", [], 287)],
 "Z08_spicie": [("Bartek", "śpicie?", [], 55), (VR, "nie, a co?", KOT, 98), ("Bartek", "myślę o tym, co powiedziałem w 2014", [], 211), (VR, "my też to pamiętamy", [], 296)],
 "Z09_tesciowa": [("Magda", "teściowa wpada na 5 minut", [], 88), (VR, "o której wyszła?", P1, 126), ("Magda", "kto powiedział, że wyszła", [], 312)],
 "Z10_karnet": [("Dawid", "kupiłem karnet na siłownię na cały rok", [], 60), (VR, "ile razy byłeś?", P2, 111), ("Dawid", "raz", [], 178), ("Dawid", "po karnet", [], 283)],
 "Z11_pytanie": [("Kasia", "dzień dobry, mam pytanie", [], 47), (VR, "słuchamy!", KOT, 93), ("Kasia", "a nie, już nieważne", [], 164), (VR, "nie zaśniemy przez panią", [], 279)],
 "Z12_mechanik": [("Kamil", "mechanik mówi: drobnostka, półtora", [], 69), (VR, "stówy?", P1, 128), ("Kamil", "tysiąca", [], 268)],
 "Z13_nowa": [("Ola", "on pyta, czy ta kurtka jest nowa", [], 61), (VR, "i co mówisz?", KOT, 118), ("Ola", "że stara", [], 192), (VR, "technicznie prawda", [], 274)],
 "Z14_polar": [("Bartek", "postanowienie na 2027: nie kupuję ubrań", [], 54), (VR, "jest 5 stycznia", P1, 127), ("Bartek", "to był polar", [], 186), (VR, "a, to co innego", [], 241)],
 "Z15_wyplata": [("Zuza", "przyszła wypłata", [], 72), (VR, "gratulacje!", P2, 105), ("Zuza", "już poszła", [], 298)],
 "Z16_paczka": [("Paweł", "narzeczona znalazła paczkę, mówię, że to sąsiada", [], 66), (VR, "uwierzyła?", KOT, 122), ("Paweł", "zaniosła mu", [], 318)],
 "Z17_premia": [("Ania", "szef: zamiast premii będzie pizza", [], 83), (VR, "chociaż dobra?", P1, 119), ("Ania", "zrzutka po 20 zł", [], 293)],
 "Z18_salon": [("Natalia", "od ilu stopni nosi się puchówkę?", [], 58), (VR, "na dworze?", P2, 104), ("Natalia", "w salonie", [], 247)],
 "Z19_dieta": [("Tomek", "macie to w L?", [], 49), (VR, "jest tylko M", KOT, 90), ("Tomek", "dobra, od jutra dieta", [], 172), (VR, "od którego jutra?", [], 258)],
}
CZ = ["8 godz. temu", "7 godz. temu", "3 godz. temu", "1 godz. temu", "10 min temu"]
if __name__ == "__main__":
    for n, w in W.items():
        p = g["panel"]([(k, "#555", "🙂", t, i, "10 min temu" if j == len(w)-1 else CZ[j], l) for j, (k, t, i, l) in enumerate(w)])
        y0 = max(230, (1920 - p.height)//2 - 110); assert y0 + p.height <= 1480, (n, y0 + p.height)
        b = p.resize((1080, 1920)).filter(ImageFilter.GaussianBlur(95)); b.paste(p, (0, y0)); b.save(O + n + ".jpg", quality=94)
    print(len(W))
