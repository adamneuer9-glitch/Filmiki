from PIL import Image, ImageDraw, ImageFont
W,H=1240,1754
F='/home/user/filmiki/tools/fonts/PatrickHand-Regular.ttf'
f=lambda s: ImageFont.truetype(F,s)
img=Image.new('RGB',(W,H),(250,238,222)); d=ImageDraw.Draw(img)
INK=(48,40,52); RED=(210,80,66)
d.rounded_rectangle([50,50,W-50,H-50],radius=40,outline=INK,width=6)
d.text((W/2,140),"Plan na 7 dni bez odkładania",font=f(86),fill=INK,anchor="mm")
d.text((W/2,212),"jeden mały krok dziennie  •  5–15 minut",font=f(40),fill=(120,112,122),anchor="mm")
days=[("Dzień 1","Zasada 2 minut","Wybierz JEDNO odkładane zadanie. Timer na 2:00 i najmniejszy możliwy ruch (np. otwórz dokument). Po dwóch minutach możesz przestać."),
("Dzień 2","Zamień „zaraz” na plan","Zapisz: KIEDY, GDZIE i CO. Na przykład: „16:10, biurko, otwieram plik”. Ustaw alarm i zrób to bez negocjacji ze sobą."),
("Dzień 3","Odsuń rozpraszacz","Telefon do innego pokoju na 25 minut pracy, potem 5 minut przerwy. Jedna rzecz naraz."),
("Dzień 4","Pokrój zadanie","Rozbij zadanie na 3 małe kroki, każdy do 10 minut. Odhaczaj je na kartce, widać postęp."),
("Dzień 5","Sztuczny termin + świadek","Napisz do kogoś: „dziś o 18:00 wyślę Ci X”. Zewnętrzny termin pomaga się włączyć."),
("Dzień 6","Nagroda od razu","Po bloku pracy małą przyjemność: kawa, 10 minut spaceru, ulubiona piosenka."),
("Dzień 7","Podsumowanie","Co zadziałało? Zostaw 2 triki na stałe i wybierz następne zadanie na kolejny tydzień.")]
cols=[(214,236,224),(249,238,200),(208,228,242),(247,216,220),(228,218,242),(214,236,224),(249,238,200)]
y=270
for i,(a,b,t) in enumerate(days):
    d.rounded_rectangle([90,y,W-90,y+178],radius=28,fill=cols[i],outline=INK,width=5)
    d.text((130,y+38),a,font=f(52),fill=RED,anchor="lm")
    d.text((330,y+38),b,font=f(48),fill=INK,anchor="lm")
    line="";yy=y+88
    for w in t.split():
        test=(line+" "+w).strip()
        if d.textlength(test,font=f(36))>W-300:
            d.text((130,yy),line,font=f(36),fill=INK,anchor="lm"); line=w; yy+=38
        else: line=test
    d.text((130,yy),line,font=f(36),fill=INK,anchor="lm")
    y+=190
d.text((W/2,H-135),"To nie diagnoza ani terapia, tylko praktyczny plan.",font=f(36),fill=(90,82,92),anchor="mm")
d.text((W/2,H-92),"Jeśli odkładanie mocno utrudnia Ci życie, porozmawiaj ze specjalistą.",font=f(32),fill=(120,112,122),anchor="mm")
img.save('produkty/Plan_7_dni_bez_odkladania.pdf',resolution=150)
img.save('produkty/Plan_7_dni_bez_odkladania.png')
