#!/usr/bin/env python3
"""Lektury "opowieść" (7.12.2026) — format historii jak kanały animowane (np. @olekzcs).

Każda historia = lista beatów (zdanie lektora, scena). Lektor: Azure MarekNeural (proxy wstrzykuje klucz).
Czasy słów: proporcjonalnie do długości słów w beacie (beat ma dokładny czas z pliku TTS).
*słowo* = żółte w napisach, !słowo! = czerwone. Scena z "bg": "red" = czerwone tło (zwrot akcji).

Użycie: python3 tools/lektury_story.py lalka zbrodnia kamienie
Wynik:  rolki/lektury/story/STORY_<nazwa>.mp4
"""
import json, os, re, subprocess, sys, time, urllib.request
from urllib.error import HTTPError

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PUB = f"{ROOT}/remotion/public/ls"
OUT = f"{ROOT}/rolki/lektury/story"
TMP = f"{PUB}/_tmp"
VOICE = "pl-PL-MarekNeural"
RATE = "+20%"
GAP = 0.12
MUSIC = f"{ROOT}/rolki/muzyka/lofi_vs_2.mp3"

# ---- postacie ----
WOK = {"name": "WOKULSKI", "shirt": "#2b2f3a", "hair": "#2a1d16", "acc": "suit"}
IZA = {"name": "IZABELA", "female": True, "hair": "#d4a95a", "shirt": "#b34d7a"}
GEIST = {"name": "GEIST", "hair": "#bbbbbb", "shirt": "#4a4a4a", "acc": "glasses"}
ROD = {"name": "RASKOLNIKOW", "shirt": "#3d3a33", "hair": "#1f1a17", "acc": "hood"}
POR = {"name": "PORFIRY", "shirt": "#2d3b55", "hair": "#6b5a4a", "acc": "glasses"}
SON = {"name": "SONIA", "female": True, "hair": "#a87a4f", "shirt": "#5b7fa6"}
LICH = {"name": "LICHWIARKA", "female": True, "hair": "#9a9a9a", "shirt": "#4b3b4f", "skin": "#e8c3a6"}
RUDY = {"name": "RUDY", "hair": "#b5541c", "shirt": "#4b5d3a"}
ALEK = {"name": "ALEK", "hair": "#2a1d16", "shirt": "#3c4f6b"}
ZOSKA = {"name": "ZOŚKA", "hair": "#c9a25c", "shirt": "#5a4a3a"}


def C(base, **kw):
    d = dict(base); d.update(kw); return d


STORIES = {
    "lalka": {"series": "LALKA · CZĘŚĆ 1", "beats": [
        ("Jeśli jesteś najbogatszym kupcem w Warszawie, masz *wszystko*.",
         {"kind": "card", "c": C(WOK, emo="happy"), "title": "Stanisław Wokulski", "sub": "kupiec · Warszawa 1878",
          "rows": [["Majątek", "miliony rubli"], ["Sklep", "Krakowskie Przedm."], ["Szczęście", "100%", "g"]]}),
        ("Dopóki nie zobaczysz !jej! w teatrze.", {"kind": "char", "c": C(IZA, emo="smug"), "label": "TEATR · LOŻA"}),
        ("Kiedyś był zwykłym *kelnerem*.", {"kind": "char", "c": C(WOK, emo="sad", shirt="#e8e8e8", acc=""), "label": "20 LAT WCZEŚNIEJ", "labelColor": "#fff"}),
        ("Goście śmiali się z niego, że po nocach czyta książki.",
         {"kind": "chat", "from": "Goście u Hopfera", "icon": "🍺", "status": "restauracja", "msgs": ["Kelner! Piwo!", "Znowu ten mól książkowy 😂"]}),
        ("Teraz ma miliony. Zarobił je tylko po to, żeby być !godnym! jednej kobiety.",
         {"kind": "big", "icon": "💰", "count": [0, 3000000, " rub."], "sub": "zarobione na wojnie"}),
        ("Izabela Łęcka. Arystokratka. Dla niej jest tylko *kupcem*.",
         {"kind": "card", "c": C(IZA, emo="smug"), "title": "Izabela Łęcka", "sub": "arystokratka",
          "rows": [["Pochodzenie", "arystokracja"], ["Pieniądze", "brak", "r"], ["Wokulski to…", "„kupiec”", "r"]]}),
        ("Więc Wokulski po cichu kupuje weksle jej ojca. Jej srebrny serwis. Nawet kamienicę.",
         {"kind": "card", "icon": "🛒", "title": "Zakupy po cichu", "sub": "żeby jej pomóc",
          "rows": [["Weksle ojca", "✔", "g"], ["Srebrny serwis", "✔", "g"], ["Kamienica", "✔", "g"]]}),
        ("Izabela nie zauważa niczego.", {"kind": "char", "c": C(IZA, emo="side"), "label": "IZABELA"}),
        ("W Paryżu profesor Geist pokazuje mu metal *lżejszy od powietrza*.",
         {"kind": "big", "icon": "🧪", "text": "METAL LŻEJSZY OD POWIETRZA", "size": 76, "label": "PARYŻ"}),
        ("Mógłby zmienić świat. Ale wybiera !Izabelę!.", {"kind": "duo", "a": C(GEIST, emo="neutral"), "b": C(IZA, emo="smug"), "vs": True, "label": "WYBÓR"}),
        ("Pociąg do Krakowa. Siedzi tuż obok niej.", {"kind": "big", "icon": "🚂", "text": "POCIĄG DO KRAKOWA", "size": 76}),
        ("Izabela flirtuje z kuzynem po angielsku. Myśli, że Wokulski nie rozumie.",
         {"kind": "chat", "from": "Izabela i Starski", "icon": "💬", "status": "po angielsku", "msgs": ["He is just a shopkeeper 🙄", {"t": "Don't worry, he doesn't understand.", "me": True}]}),
        ("On rozumie !każde! słowo.", {"kind": "char", "c": C(WOK, emo="shock"), "bg": "red"}),
        ("W nocy wysiada z pociągu i kładzie się na torach.", {"kind": "big", "icon": "🛤️", "text": "NOC", "color": "r", "bg": "red", "shake": True}),
        ("Ratuje go dróżnik, któremu kiedyś pomógł.", {"kind": "char", "c": {"name": "DRÓŻNIK", "acc": "cap", "emo": "shock", "shirt": "#3f5a3a", "hair": "#4a3626"}}),
        ("Zapamiętaj: Wokulski to *romantyk* w świecie pozytywistów.", {"kind": "lesson", "label": "Na maturę", "text": "ROMANTYK|w świecie pozytywistów"}),
        ("Na końcu znika. W ruinach Zasławka ktoś wysadza mury.", {"kind": "big", "icon": "💥", "text": "ZASŁAWEK", "shake": True}),
        ("Zginął czy uciekł? Prus nigdy nie odpowiedział.", {"kind": "big", "icon": "❓", "text": "ZGINĄŁ CZY UCIEKŁ?", "size": 80}),
        ("Część druga: Rzecki i jego pamiętnik. Napisz w komentarzu, jak myślisz.", {"kind": "end", "title": "LALKA", "text": "CZĘŚĆ 2?", "sub": "Rzecki i jego pamiętnik"}),
    ]},
    "zbrodnia": {"series": "ZBRODNIA I KARA · CZ. 1", "beats": [
        ("Jeśli popełnisz zbrodnię *doskonałą*, jesteś bezpieczny.",
         {"kind": "card", "c": C(ROD, emo="smug"), "title": "Rodion Raskolnikow", "sub": "były student · Petersburg",
          "rows": [["Pieniądze", "0 rubli", "r"], ["Mieszkanie", "klitka pod dachem"], ["Teoria", "„nadczłowiek”"]]}),
        ("Dopóki nie odezwie się !sumienie!.", {"kind": "char", "c": C(ROD, emo="shock"), "bg": "red"}),
        ("Petersburg. Upał. Raskolnikow nie ma za co żyć.", {"kind": "stamp", "top": "PETERSBURG", "big": "1865"}),
        ("Wymyśla teorię: wybitni ludzie mogą łamać prawo. Jak *Napoleon*.", {"kind": "big", "icon": "👑", "text": "NADCZŁOWIEK", "sub": "wolno mu więcej?"}),
        ("Żeby to sprawdzić, zabija starą lichwiarkę.", {"kind": "char", "c": C(LICH, emo="shock"), "bg": "red"}),
        ("Nikt go nie widział. Policja nie ma dowodów.",
         {"kind": "card", "icon": "🔎", "title": "Śledztwo", "sub": "policja Petersburga",
          "rows": [["Świadkowie", "0", "g"], ["Dowody", "0", "g"], ["Podejrzany", "brak", "g"]]}),
        ("Ale on nie może spać. Mdleje na komisariacie.", {"kind": "char", "c": C(ROD, emo="sad"), "label": "DZIEŃ 3"}),
        ("Śledczy Porfiry niczego mu nie udowadnia. Po prostu rozmawia.", {"kind": "duo", "a": C(POR, emo="smug"), "b": C(ROD, emo="side"), "label": "PRZESŁUCHANIE"}),
        ("A każda rozmowa to *pułapka*.",
         {"kind": "chat", "from": "Porfiry", "icon": "🕵️", "status": "śledczy", "msgs": ["Pisał pan artykuł o nadludziach, prawda?", "Ciekawe… bardzo ciekawe."]}),
        ("Jedyna osoba, której ufa, to Sonia.", {"kind": "char", "c": C(SON, emo="happy")}),
        ("Biedna dziewczyna, która czyta mu o *Łazarzu*.", {"kind": "big", "icon": "📖", "text": "ŁAZARZ", "sub": "historia o zmartwychwstaniu"}),
        ("I wtedy Raskolnikow robi coś, czego nikt się nie spodziewa.", {"kind": "big", "icon": "⚠️", "shake": True}),
        ("Sam idzie na policję i się !przyznaje!.",
         {"kind": "card", "c": C(ROD, emo="sad"), "title": "Raskolnikow", "sub": "komisariat", "rows": [["Dowody", "0"], ["Świadkowie", "0"]], "stamp": "PRZYZNAŁ SIĘ", "red": True, "bg": "red"}),
        ("Dostaje osiem lat katorgi na Syberii. Sonia jedzie za nim.", {"kind": "stamp", "top": "SYBERIA", "big": "8 LAT"}),
        ("Zapamiętaj: najgorszą karą nie jest więzienie, tylko *sumienie*.", {"kind": "lesson", "label": "Na maturę", "text": "Najgorsza kara|to sumienie"}),
        ("Część druga: dlaczego to Sonia go uratowała? Napisz w komentarzu.", {"kind": "end", "title": "ZBRODNIA", "text": "CZĘŚĆ 2?", "sub": "Sonia i odkupienie"}),
    ]},
    "kamienie": {"series": "KAMIENIE NA SZANIEC · CZ. 1", "beats": [
        ("Jeśli w czasie wojny namalujesz na murze *kotwicę*, możesz zginąć.", {"kind": "big", "icon": "⚓", "label": "WARSZAWA · 1942", "labelColor": "#fff"}),
        ("Oni robili to !codziennie!.", {"kind": "duo", "a": C(RUDY, emo="smug"), "b": C(ALEK, emo="happy")}),
        ("Rudy, Alek i Zośka. Dwudziestolatkowie z harcerstwa.",
         {"kind": "card", "icon": "⚜️", "title": "Szare Szeregi", "sub": "harcerze z Warszawy",
          "rows": [["Rudy", "Jan Bytnar"], ["Alek", "Aleksy Dawidowski"], ["Zośka", "Tadeusz Zawadzki"]]}),
        ("Mały sabotaż. Zrywają niemieckie flagi. Gazują kina dla Niemców.", {"kind": "big", "icon": "🚩", "text": "MAŁY SABOTAŻ"}),
        ("Alek w biały dzień zdejmuje niemiecką tablicę z pomnika *Kopernika*.", {"kind": "big", "icon": "📜", "text": "POMNIK KOPERNIKA", "size": 78, "sub": "w biały dzień"}),
        ("Aż do marca czterdziestego trzeciego.", {"kind": "stamp", "top": "MARZEC", "big": "1943"}),
        ("Gestapo !aresztuje! Rudego.",
         {"kind": "card", "c": C(RUDY, emo="shock"), "title": "Jan „Rudy” Bytnar", "sub": "Gestapo · aleja Szucha", "rows": [["Status", "aresztowany", "r"]], "stamp": "ARESZT", "red": True, "bg": "red"}),
        ("Bity przez kilka dni, nie wydaje nikogo.", {"kind": "char", "c": C(RUDY, emo="sad"), "bg": "red"}),
        ("Przyjaciele planują akcję, która przejdzie do historii.", {"kind": "big", "icon": "🗺️", "text": "AKCJA POD ARSENAŁEM", "size": 76}),
        ("Odbijają go z więziennej karetki.", {"kind": "big", "icon": "🚐", "text": "ODBITY!", "color": "g", "shake": True}),
        ("Ale radość trwa *krótko*.", {"kind": "big", "icon": "⏳"}),
        ("Rudy umiera od ran po torturach. Alek, postrzelony w akcji, też nie przeżyje.", {"kind": "duo", "a": C(RUDY, emo="sad"), "b": C(ALEK, emo="sad"), "label": "30 MARCA 1943", "labelColor": RED if False else "#FF4757", "bg": "red"}),
        ("Zośka przysięga walczyć dalej. Ginie kilka miesięcy później.", {"kind": "char", "c": C(ZOSKA, emo="angry")}),
        ("Zapamiętaj: to nie fikcja. To *prawdziwi* ludzie.", {"kind": "lesson", "label": "Na sprawdzian", "text": "To nie fikcja|prawdziwi ludzie"}),
        ("Tytuł to cytat ze Słowackiego: kamienie rzucane przez Boga na szaniec.", {"kind": "big", "icon": "🧱", "text": "KAMIENIE NA SZANIEC", "size": 72, "sub": "Juliusz Słowacki"}),
        ("Część druga: kim był Zośka? Napisz w komentarzu, czy robić.", {"kind": "end", "title": "KAMIENIE", "text": "CZĘŚĆ 2?", "sub": "Zośka i Batalion"}),
    ]},
}


def tts(text, path):
    if os.path.exists(path):
        return
    ssml = (f"<speak version='1.0' xml:lang='pl-PL'><voice name='{VOICE}'><prosody rate='{RATE}'>{text}</prosody></voice></speak>").encode()
    req = urllib.request.Request("https://eastus.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml, method="POST", headers={
        "Ocp-Apim-Subscription-Key": "proxy-injected", "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3", "User-Agent": "filmiki"})
    for k in range(12):
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                open(path, "wb").write(r.read())
            time.sleep(1.0)
            return
        except HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(5 + 5 * k)
    raise RuntimeError("Azure TTS 429")


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


def lead_silence(p):
    """Cisza na początku i końcu pliku TTS (żeby słowa trafiały w czas)."""
    out = subprocess.run(["ffmpeg", "-i", p, "-af", "silencedetect=n=-40dB:d=0.05", "-f", "null", "-"], capture_output=True, text=True).stderr
    st = re.findall(r"silence_start: ([\d.]+)", out)
    en = re.findall(r"silence_end: ([\d.]+)", out)
    d = dur(p)
    a = float(en[0]) if st and float(st[0]) < 0.02 and en else 0.0
    b = d
    if st and (not en or len(st) > len(en)):
        b = float(st[-1])
    return a, b


def parse(text):
    out = []
    for raw in text.split():
        col = 0
        w = raw
        if "*" in w:
            col = 1; w = w.replace("*", "")
        if "!" in w and re.search(r"!\w", raw):
            col = 2; w = re.sub(r"!(\w)", r"\1", w); w = re.sub(r"(\w)!", r"\1", w)
        out.append((w, col))
    return out


def build(name):
    st = STORIES[name]
    os.makedirs(TMP, exist_ok=True); os.makedirs(OUT, exist_ok=True)
    t = 0.0
    parts, chunks, scenes = [], [], []
    for i, (txt, sc) in enumerate(st["beats"]):
        ws = parse(txt)
        plain = " ".join(w for w, _ in ws)
        p = f"{TMP}/{name}_{i:02d}.mp3"
        tts(plain, p)
        d = dur(p)
        a, b = lead_silence(p)
        t0 = t
        # czasy słów proporcjonalnie do liter (+ pauza po interpunkcji)
        weights = [len(re.sub(r"\W", "", w)) + 1.5 + (3 if re.search(r"[.,:?!…]$", w) else 0) for w, _ in ws]
        tot = sum(weights)
        cur = t0 + a
        span = b - a
        wt = []
        for (w, col), wg in zip(ws, weights):
            dd = span * wg / tot
            wt.append([w, round(cur, 3), round(cur + dd, 3), col])
            cur += dd
        # podział na kawałki napisów: max 6 słów, cięcie po interpunkcji
        ch = []
        for x in wt:
            ch.append(x)
            if len(ch) >= 5 or sum(len(y[0]) + 1 for y in ch) >= 26 or (re.search(r"[.,:?!]$", x[0]) and len(ch) >= 2):
                chunks.append({"t": ch[0][1], "end": ch[-1][2], "words": ch}); ch = []
        if ch:
            if chunks and len(ch) <= 1 and chunks[-1]["words"][-1][2] > t0:
                chunks[-1]["words"] += ch; chunks[-1]["end"] = ch[-1][2]
            else:
                chunks.append({"t": ch[0][1], "end": ch[-1][2], "words": ch})
        s = dict(sc); s["t"] = round(t0, 3)
        scenes.append(s)
        parts.append((p, t0))
        t = t0 + d + GAP
    if chunks:
        chunks[0]["t"] = 0.0
        chunks[0]["words"][0][1] = 0.0
    total = round(t + 0.9, 2)
    # audio: lektor + muzyka + cichy "whoosh" przy każdej scenie
    audio = f"{PUB}/{name}.mp3"
    inputs, filt = [], []
    for k, (p, at) in enumerate(parts):
        inputs += ["-i", p]
        filt.append(f"[{k}:a]adelay={int(at*1000)}|{int(at*1000)}[v{k}]")
    n = len(parts)
    inputs += ["-stream_loop", "-1", "-i", MUSIC]
    filt.append(f"[{n}:a]volume=0.07,atrim=0:{total}[m]")
    wh = f"{ROOT}/remotion/public/lv3/_whoosh.wav"
    mix = [f"[v{k}]" for k in range(n)] + ["[m]"]
    if os.path.exists(wh):
        for k, (p, at) in enumerate(parts[1:], 1):
            inputs += ["-i", wh]
            idx = n + k
            filt.append(f"[{idx}:a]volume=0.35,adelay={int(max(0, at-0.12)*1000)}|{int(max(0, at-0.12)*1000)}[w{k}]")
            mix.append(f"[w{k}]")
    filt.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0,alimiter=limit=0.95,atrim=0:{total}[out]")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *inputs, "-filter_complex", ";".join(filt), "-map", "[out]", "-ac", "2", "-ar", "44100", "-b:a", "160k", audio], check=True)
    props = {"audio": f"ls/{name}.mp3", "total": total, "series": st["series"], "chunks": chunks, "scenes": scenes}
    pj = f"{PUB}/{name}.json"
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    return pj, total


def render(name, pj):
    out = f"{OUT}/STORY_{name}.mp4"
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "LekturaStory", out, f"--props={pj}", "--concurrency=4", "--log=error", "--crf=23"],
                   cwd=f"{ROOT}/remotion", check=True)
    return out


if __name__ == "__main__":
    for a in sys.argv[1:]:
        only_prep = a.startswith("prep:")
        nm = a.split(":")[-1]
        pj, total = build(nm)
        print("props", nm, total, flush=True)
        if not only_prep:
            print("OK", render(nm, pj), flush=True)
