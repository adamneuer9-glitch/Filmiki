"""Generuje HTML trzech produktów; PDF robi pdf.js (Playwright)."""
import html, sys
sys.path.insert(0, ".")
from dane_lektury import LEKTURY, MOTYWY
E = html.escape
CSS = """
@font-face{font-family:I;src:url(file:///usr/share/fonts/opentype/inter/Inter-Regular.otf)}
@font-face{font-family:I;font-weight:600;src:url(file:///usr/share/fonts/opentype/inter/Inter-SemiBold.otf)}
@font-face{font-family:I;font-weight:800;src:url(file:///usr/share/fonts/opentype/inter/Inter-ExtraBold.otf)}
@page{size:A4;margin:0}
*{box-sizing:border-box}
body{margin:0;font-family:I;color:#19191e;font-size:12pt;line-height:1.42}
.p{width:210mm;height:297mm;padding:15mm 16mm;page-break-after:always;position:relative;overflow:hidden}
.cover{background:#FFD60A;display:flex;flex-direction:column;justify-content:center}
.cover h1{font-size:46pt;line-height:1.02;margin:0 0 8mm;font-weight:800}
.cover h2{font-size:17pt;font-weight:600;margin:0 0 12mm}
.badge{display:inline-block;background:#19191e;color:#FFD60A;font-weight:800;padding:3mm 6mm;border-radius:3mm;font-size:13pt}
.brand{position:absolute;bottom:15mm;left:16mm;font-weight:800;font-size:13pt}
.head{border-bottom:3px solid #19191e;padding-bottom:3mm;margin-bottom:4mm;display:flex;justify-content:space-between;align-items:flex-end}
.head h1{font-size:30pt;margin:0;font-weight:800;line-height:1}
.head .au{font-weight:600;font-size:11pt}
.ep{background:#FFD60A;padding:1mm 3mm;border-radius:2mm;font-size:9pt;font-weight:600;white-space:nowrap}
h3{font-size:11.5pt;text-transform:uppercase;letter-spacing:.06em;margin:5mm 0 2mm;color:#e63946;font-weight:800}
ol,ul{margin:0;padding-left:5mm} li{margin:0 0 1mm}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:6mm}
.tag{display:inline-block;border:1.5px solid #19191e;border-radius:10mm;padding:.5mm 3mm;margin:0 1.4mm 1.6mm 0;font-size:10.5pt;font-weight:600}
.q{border-left:4px solid #FFD60A;padding:1mm 0 1mm 3mm;margin:0 0 1.5mm;font-style:italic}
.z{background:#19191e;color:#fff;padding:3.5mm 4.5mm;border-radius:3mm;margin-top:5mm;font-weight:600}
.z b{color:#FFD60A}
.foot{position:absolute;bottom:8mm;left:16mm;right:16mm;font-size:8pt;color:#777;display:flex;justify-content:space-between}
.toc li{margin:0 0 1.6mm;font-size:11pt}
.mt{border:2px solid #19191e;border-radius:3mm;padding:3mm 4mm;margin:0 0 4mm;break-inside:avoid}
.mt h4{margin:0 0 1mm;font-size:15pt;font-weight:800}
.mt .t{color:#555;margin:0 0 1.5mm;font-style:italic}
.small{font-size:9pt;color:#555}
"""
def doc(pages): return f"<!doctype html><html lang=pl><meta charset=utf-8><style>{CSS}</style><body>{''.join(pages)}</body></html>"
def foot(name, n): return f"<div class=foot><span>{name} · Lektury w minutę</span><span>{n}</span></div>"

def cover(title, sub, badge):
    return f"<div class='p cover'><div class=badge>{E(badge)}</div><br><h1>{title}</h1><h2>{E(sub)}</h2><div class=brand>📚 Lektury w minutę</div></div>"

def info(lines):
    return "<div class=p><h3>Zanim zaczniesz</h3>" + "".join(f"<p>{l}</p>" for l in lines) + "</div>"

def lektura_page(L, full, name, n):
    h = f"<div class=p><div class=head><div><h1>{E(L['t'])}</h1><div class=au>{E(L['a'])}</div></div><div class=ep>{E(L['e'])}</div></div>"
    h += "<h3>Streszczenie w 5 punktach</h3><ol>" + "".join(f"<li>{E(x)}</li>" for x in L["s"]) + "</ol>"
    h += "<h3>Bohaterowie</h3><ul>" + "".join(f"<li><b>{E(a)}</b> – {E(b)}</li>" for a, b in L["b"]) + "</ul>"
    h += "<h3>Motywy</h3>" + "".join(f"<span class=tag>{E(m)}</span>" for m in L["m"])
    if full:
        left = "<h3>Konteksty</h3><ul>" + "".join(f"<li>{E(k)}</li>" for k in L["k"]) + "</ul>"
        right = "<h3>Pasuje do tematów</h3><ul>" + "".join(f"<li>{E(r)}</li>" for r in L["r"]) + "</ul>"
        h += f"<div class=cols><div>{left}</div><div>{right}</div></div>"
        if L["c"]:
            h += "<h3>Cytaty</h3>" + "".join(f"<div class=q>{E(c)}</div>" for c in L["c"])
    h += f"<div class=z><b>Zapamiętaj:</b> {E(L['z'])}</div>{foot(name, n)}</div>"
    return h

INFO = ["Ta ściąga to <b>powtórka</b>, nie zamiennik lektury. Najlepiej czytaj ją po przeczytaniu książki albo tuż przed sprawdzianem.",
        "Lista lektur obowiązkowych jest co jakiś czas aktualizowana. <b>Sprawdź aktualną listę na stronie CKE</b> (informator i aneks do matury z języka polskiego).",
        "Cytaty z utworów przekładanych (np. Dostojewski, Camus, Orwell) mogą brzmieć nieco inaczej w różnych tłumaczeniach.",
        "To materiał niezależny. Nie jest publikacją CKE ani wydawnictwa szkolnego."]

def ebook_full():
    name = "Ściąga maturalna"
    pages = [cover("Ściąga maturalna:<br>20 lektur<br>na 1 stronie", "Streszczenie, bohaterowie, motywy, konteksty, cytaty i tematy rozprawki", "MATURA Z POLSKIEGO")]
    pages.append(info(INFO) .replace("</div>", "<h3>Spis treści</h3><ol class=toc>" + "".join(f"<li>{E(L['t'])} – {E(L['a'])}</li>" for L in LEKTURY) + "</ol></div>", 1))
    for i, L in enumerate(LEKTURY):
        pages.append(lektura_page(L, True, name, i + 3))
    return doc(pages)

def ebook_free():
    name = "Darmowa ściąga"
    free = [L for L in LEKTURY if L["f"]]
    pages = [cover(f"{len(free)} lektur<br>w pigułce", "Darmowa ściąga przed sprawdzianem i maturą", "ZA DARMO")]
    pages.append(info(INFO[:2] + ["Pełna wersja – <b>Ściąga maturalna: 20 lektur na 1 stronie</b> – ma też konteksty, cytaty i tematy rozprawki do każdej lektury. Link w bio na TikToku <b>@lekturywminute</b>."]))
    for i, L in enumerate(free):
        pages.append(lektura_page(L, False, name, i + 3))
    pages.append("<div class='p cover'><h1>Chcesz więcej?</h1><h2>W pełnej „Ściądze maturalnej” masz 20 lektur, a do każdej konteksty, cytaty i gotowe tematy rozprawki.</h2><div class=badge>Link w bio @lekturywminute</div><div class=brand>📚 Lektury w minutę</div></div>")
    return doc(pages)

def ebook_motywy():
    name = "Motywy na maturę"
    pages = [cover("Motywy<br>na maturę", "20 motywów z gotowymi przykładami z lektur do rozprawki", "ROZPRAWKA BEZ STRESU")]
    pages.append("<div class=p><h3>Jak zbudować argument w 5 krokach</h3><ol>"
        "<li><b>Teza</b> – odpowiedz wprost na pytanie z tematu.</li>"
        "<li><b>Argument</b> – jedno zdanie, które uzasadnia tezę.</li>"
        "<li><b>Przykład z lektury</b> – konkretna postać i sytuacja (nie streszczenie całej książki!).</li>"
        "<li><b>Kontekst</b> – historyczny, filozoficzny, biograficzny albo inna lektura.</li>"
        "<li><b>Wniosek</b> – jak przykład potwierdza tezę.</li></ol>"
        "<h3>Przykład: „Czy władza zawsze niszczy człowieka?”</h3>"
        "<p><b>Teza:</b> Władza zdobyta lub utrzymywana za wszelką cenę niszczy człowieka.</p>"
        "<p><b>Argument:</b> Kto dla władzy łamie zasady moralne, traci spokój i samego siebie.</p>"
        "<p><b>Przykład:</b> Makbet zabija Duncana, a potem kolejne osoby, by utrzymać tron. Lady Makbet popada w obłęd, a Makbet zostaje sam i ginie.</p>"
        "<p><b>Kontekst:</b> Kreon z „Antygony” – upór władcy kończy się tragedią całej jego rodziny.</p>"
        "<p><b>Wniosek:</b> Obie postacie pokazują, że władza oderwana od sumienia obraca się przeciw temu, kto ją sprawuje.</p>"
        "<h3>Spis motywów</h3><ol class=toc style='columns:2'>" + "".join(f"<li>{E(m[0])}</li>" for m in MOTYWY) + "</ol>" + foot(name, 2) + "</div>")
    chunk = 4
    for i in range(0, len(MOTYWY), chunk):
        h = "<div class=p>"
        for t, teza, ex in MOTYWY[i:i + chunk]:
            h += f"<div class=mt><h4>{E(t)}</h4><p class=t>Możliwa teza: {E(teza)}</p><ul>" + "".join(f"<li><b>{E(a)}</b> – {E(b)}</li>" for a, b in ex) + "</ul></div>"
        h += foot(name, i // chunk + 3) + "</div>"
        pages.append(h)
    pages.append(info(INFO[1:]))
    return doc(pages)

for fn, f in [("sciaga_maturalna_20_lektur", ebook_full), ("darmowa_sciaga_lektury", ebook_free), ("motywy_na_mature", ebook_motywy)]:
    open(f"{fn}.html", "w").write(f())
print("ok", sum(L["f"] for L in LEKTURY))
