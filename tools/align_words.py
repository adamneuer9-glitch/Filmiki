#!/usr/bin/env python3
"""Napisy słowo po słowie: tekst z teksty_lektury.T + czasy z faster-whisper (dopasowanie difflib).
Użycie: align_words.py nazwa [nazwa...]  -> rolki/lektury/<nazwa>_voice_words.json"""
import sys, os, json, difflib, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from anim import _pcm16k
from teksty_lektury import T
D = "/home/user/Filmiki/rolki/lektury"

def n(s):
    s = unicodedata.normalize("NFKD", s.lower().replace("ł", "l"))
    return "".join(c for c in s if c.isalnum())

from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
for name in sys.argv[1:]:
    segs, _ = m.transcribe(_pcm16k(f"{D}/{name}_voice.mp3"), language="pl", word_timestamps=True)
    wh = [(w.word.strip(), w.start, w.end) for s in segs for w in s.words]
    toks = T[name].split()
    sm = difflib.SequenceMatcher(None, [n(t) for t in toks], [n(w[0]) for w in wh], autojunk=False)
    tm = [None] * len(toks)
    for op, a1, a2, b1, b2 in sm.get_opcodes():
        if op == "equal":
            for k in range(a2 - a1):
                tm[a1 + k] = (wh[b1 + k][1], wh[b1 + k][2])
        elif op == "replace" and b2 > b1:
            s0, e0 = wh[b1][1], wh[b2 - 1][2]
            for k in range(a2 - a1):
                tm[a1 + k] = (s0 + (e0 - s0) * k / (a2 - a1), s0 + (e0 - s0) * (k + 1) / (a2 - a1))
    # dziury: interpolacja między sąsiadami
    for i in range(len(tm)):
        if tm[i] is None:
            p = next((tm[j][1] for j in range(i - 1, -1, -1) if tm[j]), 0.0)
            q = next((tm[j][0] for j in range(i + 1, len(tm)) if tm[j]), p + 0.3)
            tm[i] = (p, max(p + 0.05, q))
    out = [[t, round(a, 2), round(b, 2)] for t, (a, b) in zip(toks, tm)]
    json.dump(out, open(f"{D}/{name}_voice_words.json", "w"), ensure_ascii=False)
    ok = sum(1 for op in sm.get_opcodes() if op[0] == "equal")
    print(name, len(toks), "słów, ratio", round(sm.ratio(), 2), "koniec", out[-1])
