#!/usr/bin/env python3
"""Lektury v3 (6.12.2026): przygotowanie i render rolek w Remotion (kompozycja LekturaV3).
- lektor przyspieszony 1.15x, ucięty przed końcowym „Zapisz…” i z wyciętą ciszą na starcie (głos od 1. klatki),
- zdania = cięcia (zmiana koloru, emoji, wstrząs, szum „whoosh”), muzyka cicho pod spodem,
- hook na ekranie od 1. klatki: czerwony tag + 2–3 wielkie linie.
Użycie: lektury_v3.py dzuma [dzuma2 ...]   (wynik: rolki/lektury/v3/LEK_<nazwa>.mp4)"""
import json, os, re, subprocess, sys
sys.path.insert(0, os.path.dirname(__file__))
from lektury_dane import REELS, PRIMARY

ROOT = "/home/user/Filmiki"
SRC = f"{ROOT}/rolki/lektury"
OUT = f"{SRC}/v3"
PUB = f"{ROOT}/remotion/public/lv3"
SPEED = 1.15
os.makedirs(OUT, exist_ok=True)
os.makedirs(PUB, exist_ok=True)

TITLE = {"ow": "OPOWIEŚĆ WIGILIJNA", "makbet": "MAKBET", "ksiaze": "MAŁY KSIĄŻĘ", "kordian": "KORDIAN", "dzuma": "DŻUMA",
         "kamienie": "KAMIENIE NA SZANIEC", "chlopi": "CHŁOPI", "romeo": "ROMEO I JULIA", "ferdy": "FERDYDURKE",
         "ballad": "BALLADYNA", "tango": "TANGO", "quo": "QUO VADIS", "jadro": "JĄDRO CIEMNOŚCI", "przedwiosnie": "PRZEDWIOŚNIE",
         "dziady": "DZIADY", "wesele": "WESELE", "lalka": "LALKA", "zbrodnia": "ZBRODNIA I KARA", "antygona": "ANTYGONA",
         "pantadeusz": "PAN TADEUSZ"}
SHORT = {"ow": "OPOWIEŚCI WIGILIJNEJ", "makbet": "MAKBETA", "ksiaze": "MAŁEGO KSIĘCIA", "kordian": "KORDIANA", "dzuma": "DŻUMY",
         "kamienie": "KAMIENI NA SZANIEC", "chlopi": "CHŁOPÓW", "romeo": "ROMEA I JULII", "ferdy": "FERDYDURKE", "ballad": "BALLADYNY",
         "tango": "TANGA", "quo": "QUO VADIS", "jadro": "JĄDRA CIEMNOŚCI", "przedwiosnie": "PRZEDWIOŚNIA"}
MAIN = {"ow": "👻", "makbet": "🗡️", "ksiaze": "🌹", "kordian": "⚔️", "dzuma": "🐀", "kamienie": "🇵🇱", "chlopi": "🌾", "romeo": "❤️",
        "ferdy": "🎭", "ballad": "🍓", "tango": "💃", "quo": "🦁", "jadro": "🌴", "przedwiosnie": "🏠"}
PAL = {"ow": ["#1e3a8a", "#7f1d1d", "#065f46"], "makbet": ["#7f1d1d", "#312e81", "#78350f"], "ksiaze": ["#1d4ed8", "#a21caf", "#b45309"],
       "kordian": ["#9f1239", "#1e3a8a", "#3f6212"], "dzuma": ["#3f6212", "#7c2d12", "#1e293b"], "kamienie": ["#991b1b", "#334155", "#1e40af"],
       "chlopi": ["#a16207", "#166534", "#7c2d12"], "romeo": ["#be123c", "#6b21a8", "#1e3a8a"], "ferdy": ["#a21caf", "#0f766e", "#b45309"],
       "ballad": ["#be123c", "#15803d", "#4c1d95"], "tango": ["#c2410c", "#1e3a8a", "#831843"], "quo": ["#b45309", "#7f1d1d", "#1e3a8a"],
       "jadro": ["#14532d", "#78350f", "#111827"], "przedwiosnie": ["#0e7490", "#9f1239", "#4d7c0f"]}
# słowo (początek) -> emoji; sprawdzane w kolejności, pierwsze trafienie w zdaniu wygrywa
EMO = [("dżum", "🐀"), ("szczur", "🐀"), ("zaraz", "🦠"), ("lekarz", "🩺"), ("doktor", "🩺"), ("bram", "🚧"), ("ksiądz", "✝️"), ("bóg", "✝️"),
       ("wiar", "🙏"), ("modl", "🙏"), ("koron", "👑"), ("król", "👑"), ("władz", "👑"), ("car", "👑"), ("cesarz", "👑"), ("neron", "👑"),
       ("krew", "🩸"), ("krwi", "🩸"), ("zabij", "🔪"), ("zabił", "🔪"), ("zabój", "🔪"), ("morder", "🔪"), ("zbrodni", "🔪"), ("sztylet", "🗡️"), ("miecz", "⚔️"),
       ("walk", "⚔️"), ("bitw", "⚔️"), ("wojn", "💣"), ("powstani", "💥"), ("strzel", "🔫"), ("rozstrzel", "🔫"), ("gestapo", "🚔"),
       ("więzien", "⛓️"), ("aresztow", "⛓️"), ("śmier", "💀"), ("umier", "💀"), ("ginie", "💀"), ("zgin", "💀"), ("zmar", "💀"), ("grób", "🪦"),
       ("trucizn", "🧪"), ("duch", "👻"), ("wiedźm", "🧙"), ("czarown", "🧙"), ("przepowied", "🔮"), ("las", "🌲"), ("zamek", "🏰"),
       ("miło", "❤️"), ("kocha", "❤️"), ("zakoch", "😍"), ("ślub", "💍"), ("żon", "💍"), ("mąż", "💍"), ("męż", "💍"), ("serc", "💔"),
       ("łz", "😢"), ("płacz", "😢"), ("smut", "😢"), ("strach", "😱"), ("boi", "😱"), ("szal", "🤪"), ("sumieni", "🧠"), ("myśl", "🧠"),
       ("pieniąd", "💰"), ("złot", "💰"), ("bogat", "💰"), ("skąp", "💰"), ("bied", "🥶"), ("świąt", "🎄"), ("wigili", "🎄"), ("noc", "🌙"),
       ("róż", "🌹"), ("lis", "🦊"), ("planet", "🪐"), ("pilot", "✈️"), ("samolot", "✈️"), ("pustyn", "🏜️"), ("wąż", "🐍"), ("gwiazd", "⭐"),
       ("ziemi", "🌍"), ("ziem", "🌾"), ("wieś", "🌾"), ("wsi", "🌾"), ("jesień", "🍂"), ("zim", "❄️"), ("wiosn", "🌱"), ("lat", "☀️"),
       ("maliny", "🍓"), ("malin", "🍓"), ("siostr", "👭"), ("matk", "👩"), ("ojc", "👨"), ("syn", "👦"), ("dzieci", "🧒"), ("szkoł", "🏫"),
       ("uczeń", "🎒"), ("nauczyciel", "👨‍🏫"), ("harcer", "⚜️"), ("przyjaci", "🤝"), ("przyjaź", "🤝"), ("rzym", "🏛️"), ("pożar", "🔥"),
       ("ogień", "🔥"), ("płon", "🔥"), ("aren", "🦁"), ("lew", "🦁"), ("chrześcij", "✝️"), ("afryk", "🌍"), ("rzek", "🚢"), ("statek", "🚢"),
       ("dżungl", "🌴"), ("kość", "🦴"), ("kłam", "🤥"), ("prawd", "✅"), ("gęb", "😶"), ("pup", "🍑"), ("form", "🎭"), ("tańc", "💃"),
       ("tang", "💃"), ("bunt", "✊"), ("rewolucj", "✊"), ("szklan", "🏠"), ("dom", "🏠"), ("polsk", "🇵🇱"), ("ojczyz", "🇵🇱"),
       ("matur", "🎓"), ("sprawdzian", "📝"), ("zapamięt", "📝"), ("motyw", "🧩"), ("pierwsz", "1️⃣"), ("drug", "2️⃣"), ("trzeci", "3️⃣"),
       ("zakończ", "🎬"), ("koniec", "🎬"), ("?", "🤔")]
STOP = {"się", "nie", "jest", "był", "była", "jak", "ale", "żeby", "który", "która", "które", "tylko", "przez", "czyli", "kiedy", "jego", "jej",
        "tego", "tym", "jako", "gdy", "bardzo", "może", "potem", "teraz", "dlaczego", "czy", "więc", "sobie", "jeszcze", "nawet", "wszystko"}


def norm(w):
    return re.sub(r"[^\wąćęłńóśźż]", "", w.lower())


def find(ws, key, n=1):
    k = norm(key)
    c = 0
    for w, a, b in ws:
        if norm(w).startswith(k):
            c += 1
            if c == n:
                return a
    return None


def emoji_for(text, used, base):
    toks = [norm(w) for w in text.split()]
    for k, e in EMO:
        hit = (k in text) if k == "?" else any(w.startswith(k) for w in toks)
        if hit and e not in used[-1:]:
            return e
    return base


def key_word(words):
    """Słowo-klucz zdania = najdłuższe sensowne słowo (podświetlone na żółto)."""
    cands = [norm(w) for w, a, b in words if len(norm(w)) >= 5 and norm(w) not in STOP]
    if not cands:
        return ""
    best = max(cands, key=len)
    return best[:6]


def prep(name):
    base = name.rstrip("23")
    if base.endswith("koniec"):
        base = base[:-6]
    voice = f"{SRC}/{name}_voice.mp3"
    ws = json.load(open(f"{SRC}/{name}_voice_words.json"))
    start = max(0.0, ws[0][1] - 0.03)
    zs = [a for w, a, b in ws if norm(w).startswith("zapisz")]
    end = (zs[-1] - 0.1) if zs and zs[-1] > ws[-1][1] - 6 else ws[-1][2] + 0.15
    ws = [w for w in ws if w[1] < end - 0.05]
    T = lambda x: round((x - start) / SPEED, 3)

    # zdania
    sents, cur = [], []
    for w in ws:
        cur.append(w)
        if re.search(r"[.?!:]$", w[0]) or (len(cur) >= 14 and w[0].endswith(",")):
            sents.append(cur)
            cur = []
    if cur:
        sents.append(cur)
    # zbyt krótkie zdania (<1.2 s) doklejamy do następnego
    merged = []
    for sw in sents:
        if merged and (merged[-1][-1][2] - merged[-1][0][1]) < 1.2:
            merged[-1] = merged[-1] + sw
        else:
            merged.append(sw)
    sents = merged

    # chipy „1 · WŁADZA” z danych scen
    chips = {}
    if name in REELS:
        for kw, n, sc in REELS[name][1]:
            if kw and "num" in sc:
                a = find(ws, kw, n)
                if a is not None:
                    chips[a] = f"{sc['num'][0]} · {sc['num'][1]}"
    used = []
    out = []
    for sw in sents:
        text = " ".join(w for w, a, b in sw)
        e = emoji_for(text, used, MAIN.get(base, "📚"))
        used.append(e)
        chip = None
        for a, c in chips.items():
            if sw[0][1] - 0.05 <= a <= sw[-1][2]:
                chip = c
        out.append(dict(t=T(sw[0][1]) if out else 0.0, end=T(sw[-1][2]), emoji=e, key=key_word(sw), chip=chip,
                        words=[[w, T(a), T(b)] for w, a, b in sw]))
    dur = T(end) + 1.1  # +1 s na planszę końcową

    # hook
    if name in REELS:
        hook = [l.upper() for l in next(sc["h"] for kw, n, sc in REELS[name][1] if "h" in sc)]
    else:
        words = [w.upper().strip(",.") for w, a, b in sents[0]]
        hook, line = [], []
        for w in words:
            line.append(w)
            if len(" ".join(line)) >= 11:
                hook.append(" ".join(line)); line = []
        if line:
            hook.append(" ".join(line))
        hook = hook[:3]
    exam = "SPRAWDZIAN" if base in PRIMARY else "MATURĘ"
    part = "1/3" if name == base else ("2/3" if name.endswith("2") else "3/3")
    tag = {"1/3": f"NIE CZYTAŁEŚ {SHORT.get(base, TITLE.get(base, base.upper()))}? 20 SEKUND",
           "2/3": f"TO BĘDZIE NA {exam} 📝", "3/3": "ZAKOŃCZENIE WYJAŚNIONE 🤯"}[part]
    if len(tag) > 34:
        tag = {"1/3": "NIE CZYTAŁEŚ? MASZ 20 SEKUND"}.get(part, tag)
    end_text = {"1/3": "CZĘŚĆ 2 ➜ NA PROFILU 👀", "2/3": "ZAKOŃCZENIE ➜ CZĘŚĆ 3 👀", "3/3": f"ZAPISZ NA {exam} 💾"}[part]
    hook_end = max(1.4, min(2.2, out[0]["end"] * 0.55)) if out else 1.6

    # audio: lektor (przyspieszony) + whoosh przy cięciach + muzyka -22 dB
    wav = f"{PUB}/{name}.mp3"
    cuts = [s["t"] for s in out[1:]]
    wh = f"{PUB}/_whoosh.wav"
    if not os.path.exists(wh):
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anoisesrc=d=0.35:c=pink:a=0.5",
                        "-af", "highpass=f=400,lowpass=f=5000,afade=t=in:d=0.12,afade=t=out:st=0.14:d=0.21,volume=0.5", wh], check=True)
    music = f"{ROOT}/rolki/muzyka/lofi_vs_2.mp3"
    inputs = ["-ss", f"{start}", "-to", f"{end}", "-i", voice, "-stream_loop", "-1", "-i", music]
    fl = [f"[0:a]atempo={SPEED},apad=pad_dur=1.2,atrim=0:{dur:.3f}[v]", f"[1:a]atrim=0:{dur:.3f},volume=0.09[m]"]
    mix = ["[v]", "[m]"]
    for i, c in enumerate(cuts):
        inputs += ["-i", wh]
        fl.append(f"[{i + 2}:a]adelay={int(max(0, c - 0.12) * 1000)}|{int(max(0, c - 0.12) * 1000)}[w{i}]")
        mix.append(f"[w{i}]")
    fl.append("".join(mix) + f"amix=inputs={len(mix)}:normalize=0:dropout_transition=0,alimiter=limit=0.95[o]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inputs, "-filter_complex", ";".join(fl), "-map", "[o]", "-ar", "44100", "-b:a", "192k", wav], check=True)

    props = dict(audio=f"lv3/{name}.mp3", total=round(dur, 2), title=TITLE.get(base, base.upper()), part=part, tag=tag,
                 hook=hook, hookEnd=round(hook_end, 2), sentences=out, palette=PAL.get(base, ["#1d4ed8", "#be123c", "#047857"]),
                 endText=end_text, mainEmoji=MAIN.get(base, "📚"))
    pj = f"{PUB}/{name}.json"
    json.dump(props, open(pj, "w"), ensure_ascii=False)
    return pj


def render(name, conc=4):
    pj = prep(name)
    out = f"{OUT}/LEK_{name}.mp4"
    subprocess.run(["npx", "remotion", "render", "src/index.ts", "LekturaV3", out, f"--props={pj}", f"--concurrency={conc}",
                    "--log=error", "--crf=20"], cwd=f"{ROOT}/remotion", check=True)
    return out


if __name__ == "__main__":
    for n in sys.argv[1:]:
        if n.startswith("prep:"):
            print(prep(n[5:]))
        else:
            print(render(n))
