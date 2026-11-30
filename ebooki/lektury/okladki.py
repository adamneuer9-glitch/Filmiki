"""Okładki e-booków (A4 do PDF) i grafiki produktów do sklepu (kwadrat z makietą książki)."""
FONTS = """
@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}
@font-face{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}
@font-face{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}
@font-face{font-family:I;font-weight:900;src:url(file:///usr/share/fonts/opentype/inter/Inter-Black.otf)}
"""
P = {  # bg, ink, accent, chip bg, chip ink
 "sciaga": dict(bg="#FFD60A", ink="#16161c", acc="#e63946", label="MATURA Z POLSKIEGO",
   title="Ściąga<br>maturalna", sub="20 lektur, każda na 1 stronie",
   chips=["streszczenia", "motywy", "konteksty", "cytaty", "tematy rozprawki"], big="20", bigl="LEKTUR"),
 "motywy": dict(bg="#e63946", ink="#ffffff", acc="#FFD60A", label="ROZPRAWKA BEZ STRESU",
   title="Motywy<br>na maturę", sub="Gotowe argumenty z lektur",
   chips=["20 motywów", "tezy", "przykłady", "schemat argumentu"], big="20", bigl="MOTYWÓW"),
 "darmowa": dict(bg="#14213d", ink="#ffffff", acc="#FFD60A", label="DARMOWA ŚCIĄGA",
   title="10 lektur<br>w pigułce", sub="Szybka powtórka przed sprawdzianem",
   chips=["streszczenia", "bohaterowie", "motywy"], big="10", bigl="LEKTUR"),
}

def stickman_svg(col, book="#ffffff", page="#16161c"):
    return f"""<svg viewBox="0 0 200 260" xmlns="http://www.w3.org/2000/svg" fill="none" stroke="{col}" stroke-width="9" stroke-linecap="round">
<circle cx="100" cy="42" r="30"/><line x1="100" y1="72" x2="100" y2="170"/>
<line x1="100" y1="170" x2="62" y2="245"/><line x1="100" y1="170" x2="138" y2="245"/>
<line x1="100" y1="100" x2="48" y2="128"/><line x1="100" y1="100" x2="152" y2="128"/>
<path d="M40 112 L100 124 L160 112 L160 160 L100 172 L40 160 Z" fill="{book}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>
<line x1="100" y1="124" x2="100" y2="172" stroke-width="5"/>
<g stroke="{page}" stroke-width="3.5"><line x1="52" y1="128" x2="90" y2="135"/><line x1="52" y1="140" x2="90" y2="147"/><line x1="110" y1="135" x2="148" y2="128"/><line x1="110" y1="147" x2="148" y2="140"/></g></svg>"""

def cover_inner(k, scale=1.0):
    p = P[k]; s = scale
    chips = "".join(f"<span style='display:inline-block;border:{3*s}px solid {p['ink']};border-radius:{40*s}px;padding:{6*s}px {18*s}px;margin:0 {10*s}px {12*s}px 0;font-weight:600;font-size:{24*s}px'>{c}</span>" for c in p["chips"])
    free = (f"<div style='position:absolute;top:{70*s}px;right:{60*s}px;width:{190*s}px;height:{190*s}px;border-radius:50%;background:{p['acc']};color:#14213d;"
            f"display:flex;align-items:center;justify-content:center;font-weight:900;font-size:{40*s}px;transform:rotate(12deg)'>GRATIS</div>") if k == "darmowa" else ""
    return f"""<div style="position:absolute;inset:0;background:{p['bg']};color:{p['ink']};font-family:I;padding:{90*s}px {80*s}px;overflow:hidden">
<div style="position:absolute;right:{-40*s}px;bottom:{150*s}px;font-weight:900;font-size:{560*s}px;line-height:.8;opacity:.12;letter-spacing:-.05em">{p['big']}</div>
{free}
<div style="display:inline-block;background:{p['ink']};color:{p['bg']};font-weight:800;font-size:{26*s}px;letter-spacing:.08em;padding:{12*s}px {22*s}px;border-radius:{10*s}px">{p['label']}</div>
<div style="font-weight:900;font-size:{132*s}px;line-height:.95;letter-spacing:-.03em;margin:{60*s}px 0 {30*s}px">{p['title']}</div>
<div style="font-weight:600;font-size:{40*s}px;margin-bottom:{50*s}px;max-width:{900*s}px"><span style="background:{p['acc']};color:{'#16161c' if p['acc']=='#FFD60A' else '#fff'};padding:0 {12*s}px">{p['sub']}</span></div>
<div style="max-width:{760*s}px">{chips}</div>
<div style="position:absolute;right:{80*s}px;bottom:{170*s}px;width:{300*s}px">{stickman_svg(p['ink'], book='#ffffff' if k!='sciaga' else '#ffffff')}</div>
<div style="position:absolute;left:{80*s}px;bottom:{80*s}px;font-weight:800;font-size:{34*s}px">📚 Lektury w minutę</div>
<div style="position:absolute;right:{80*s}px;bottom:{84*s}px;font-weight:600;font-size:{26*s}px;opacity:.8">@lekturywminute</div>
</div>"""

def a4_cover_page(k):
    # A4 at 96dpi = 794x1123 px; design units are for 1240 width
    return f"<div class=p style='padding:0'><div style='position:relative;width:794px;height:1123px'>{cover_inner(k, 794/1240)}</div></div>"

def book(k, w):
    h = w * 1.414
    return f"""<div style="width:{w}px;height:{h}px;position:relative;transform:perspective(2200px) rotateY(-20deg) rotateX(4deg);transform-style:preserve-3d;
box-shadow:{w*.08}px {w*.1}px {w*.12}px rgba(0,0,0,.35);border-radius:{w*.01}px {w*.02}px {w*.02}px {w*.01}px;overflow:hidden">
{cover_inner(k, w/1240)}
<div style="position:absolute;left:0;top:0;bottom:0;width:{w*.045}px;background:linear-gradient(90deg,rgba(0,0,0,.35),rgba(255,255,255,.15),rgba(0,0,0,0))"></div></div>"""

def shop(kind):
    S = 1600
    if kind == "pakiet":
        books = f"<div style='position:absolute;left:150px;top:330px'>{book('motywy', 560)}</div><div style='position:absolute;left:640px;top:250px'>{book('sciaga', 640)}</div>"
        bg, head, ink = "#16161c", "PAKIET MATURALNY", "#FFD60A"
        price = "2 e-booki · 39 zł zamiast 48 zł"
    else:
        books = f"<div style='position:absolute;left:{(S-720)//2}px;top:230px'>{book(kind, 720)}</div>"
        bg = {"sciaga": "#16161c", "motywy": "#fff3c4", "darmowa": "#FFD60A"}[kind]
        ink = {"sciaga": "#FFD60A", "motywy": "#16161c", "darmowa": "#14213d"}[kind]
        head = {"sciaga": "ŚCIĄGA MATURALNA", "motywy": "MOTYWY NA MATURĘ", "darmowa": "DARMOWA ŚCIĄGA"}[kind]
        price = {"sciaga": "PDF · 22 strony · telefon i druk", "motywy": "PDF · 20 motywów · gotowe argumenty", "darmowa": "PDF · 10 lektur · za darmo"}[kind]
    return f"""<!doctype html><html><meta charset=utf-8><style>{FONTS} body{{margin:0}}</style>
<div style="width:{S}px;height:{S}px;position:relative;background:{bg};font-family:I;overflow:hidden">
<div style="position:absolute;top:70px;left:0;right:0;text-align:center;color:{ink};font-weight:900;font-size:84px;letter-spacing:-.02em">{head}</div>
{books}
<div style="position:absolute;bottom:70px;left:0;right:0;text-align:center"><span style="background:{ink};color:{bg};font-weight:800;font-size:46px;padding:16px 36px;border-radius:60px">{price}</span></div>
</div></html>"""

if __name__ == "__main__":
    for k in ["sciaga", "motywy", "darmowa", "pakiet"]:
        open(f"sklep_{k}.html", "w").write(shop(k))
