#!/usr/bin/env python3
"""Darmowy lektor (edge-tts, ten sam głos Marek co Azure) dla lektury_nowe.py, z dokładnymi czasami słów (bez whispera).
Uruchamiać:  PYTHONUTF8=1 C:/Users/Komputer/Claude-montaz/tts_env/Scripts/python.exe tools/lektury_edge.py nazwa...
-> rolki/lektury/<nazwa>_voice.mp3 + _voice_words.json. Pauzy: zdania 0,40 s, przed „Pytanie” 0,75, przed „Odpowiedź” 1,1."""
import array, asyncio, json, os, subprocess, sys, unicodedata
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import edge_tts
from lektury_nowe import TEXTS
D, SR = f"{ROOT}/rolki/lektury", 24000


def n(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
    return "".join(c for c in s if c.isalnum())


async def one(name, sem):
    async with sem:
        for k in range(5):
            mp3, wb = b"", []
            try:
                async for x in edge_tts.Communicate(TEXTS[name], "pl-PL-MarekNeural", rate="+8%", boundary="WordBoundary").stream():
                    if x["type"] == "audio":
                        mp3 += x["data"]
                    else:
                        wb.append((n(x["text"]), x["offset"] / 1e7, (x["offset"] + x["duration"]) / 1e7))
                break
            except Exception as e:
                print(name, "ponawiam:", e, flush=True)
                await asyncio.sleep(4 + 4 * k)
        else:
            raise SystemExit("lektor: " + name)
    # dopasowanie słów z tekstu do czasów (po literach)
    chars = [(c, a + (b - a) * i / len(w), a + (b - a) * (i + 1) / len(w)) for w, a, b in wb for i, c in enumerate(w)]
    toks = TEXTS[name].split()
    assert "".join(c[0] for c in chars) == "".join(n(t) for t in toks), name + ": tekst i czasy się nie zgadzają"
    ws, p = [], 0
    for t in toks:
        m = len(n(t))
        if m:
            ws.append([t, chars[p][1], chars[p + m - 1][2]])
            p += m
    pcm = array.array("h", subprocess.run(["ffmpeg", "-loglevel", "error", "-i", "-", "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"], input=mp3, stdout=subprocess.PIPE, check=True).stdout)
    out, res, cur = array.array("h"), [], max(0.0, ws[0][1] - 0.05)
    for i, (t, a, b) in enumerate(ws):
        res.append([t, round(a - cur + len(out) / SR, 2), round(b - cur + len(out) / SR, 2)])
        nxt = ws[i + 1][1] if i + 1 < len(ws) else b + 0.4
        if i + 1 < len(ws) and t[-1] in ".?!:":
            w = ws[i + 1][0]
            gap = 1.1 if w.startswith("Odpowiedź") else 0.75 if w == "Pytanie" else 0.40
            half = min(0.2, (nxt - b) / 2)
            if gap < nxt - b or gap > 0.5:  # skracamy/wydłużamy samą ciszę w środku przerwy
                out.extend(pcm[int(cur * SR):int((b + half) * SR)])
                out.extend([0] * max(0, int((gap - 2 * half) * SR)))
                cur = nxt - min(half, gap / 2)
    out.extend(pcm[int(cur * SR):int((ws[-1][2] + 0.4) * SR)])
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-b:a", "128k", f"{D}/{name}_voice.mp3"], input=out.tobytes(), check=True)
    json.dump(res, open(f"{D}/{name}_voice_words.json", "w", encoding="utf8"), ensure_ascii=False)
    print(name, round(len(out) / SR, 1), "s", flush=True)


async def main():
    sem = asyncio.Semaphore(5)
    await asyncio.gather(*(one(x, sem) for x in sys.argv[1:]))

asyncio.run(main())
