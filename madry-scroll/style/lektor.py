#!/usr/bin/env python3
"""Darmowy lektor Azure (F0, 0,5 mln znaków/mies.) -> film.mp3 + tl_film.json (czasy słów z faster-whisper).
Użycie: lektor.py film głos plik_z_tekstem.txt [tempo, np. +6%]
Klucz wstrzykuje proxy środowiska. Lista głosów: JAK_DODAWAC_FILMY.md."""
import sys, json, re, subprocess, difflib, html, time
import numpy as np
film, voice, src = sys.argv[1:4]
rate = sys.argv[4] if len(sys.argv) > 4 else '+0%'
text = ' '.join(open(src).read().split())
body = re.sub(r'\[([^|\]]+)\|([^\]]+)\]', r"<sub alias='\2'>\1</sub>", html.escape(text, quote=False))  # [napis|wymowa]
text = re.sub(r'\[([^|\]]+)\|[^\]]+\]', r'\1', text)
if rate != '+0%': body = f"<prosody rate='{rate}'>{body}</prosody>"
if not voice.startswith('pl-'): body = f"<lang xml:lang='pl-PL'>{body}</lang>"
ssml = f"<speak version='1.0' xml:lang='pl-PL' xmlns='http://www.w3.org/2001/10/synthesis'><voice name='{voice}'>{body}</voice></speak>"
for k in range(4):
    c = subprocess.run(['curl', '-s', '-m', '60', '-o', film + '.mp3', '-w', '%{http_code}', '-H', 'Ocp-Apim-Subscription-Key: proxy-injected',
        '-H', 'Content-Type: application/ssml+xml', '-H', 'X-Microsoft-OutputFormat: audio-48khz-192kbitrate-mono-mp3', '-H', 'User-Agent: tts',
        '--data-binary', '@-', 'https://eastus.tts.speech.microsoft.com/cognitiveservices/v1'], input=ssml.encode(), capture_output=True).stdout.decode()
    if c == '200': break
    if c not in ('429', '503', '000'): break
    time.sleep(5 * (k + 1))
if c != '200': sys.exit(f'Azure odpowiedział {c}, nic nie nagrano')
pcm = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', film + '.mp3', '-ar', '16000', '-ac', '1', '-f', 'f32le', '-'], capture_output=True).stdout, np.float32)
from faster_whisper import WhisperModel
segs, _ = WhisperModel('small', device='cpu', compute_type='int8').transcribe(pcm, language='pl', word_timestamps=True, condition_on_previous_text=False)
wh = [(w.word, w.start, w.end) for s in segs for w in s.words]
n = lambda s: re.sub(r'\W', '', s.lower())
tok = text.split(); tm = [None] * len(tok); bad = []
for op, a, b, c1, d in difflib.SequenceMatcher(None, [n(t) for t in tok], [n(w[0]) for w in wh], autojunk=False).get_opcodes():
    if op == 'equal':
        for k in range(b - a): tm[a + k] = wh[c1 + k][1:]
    elif b > a:
        bad.append((' '.join(tok[a:b]), ' '.join(w[0].strip() for w in wh[c1:d])))
        if d > c1:  # liczby itp.: podział odcinka według długości słów
            s0, e0 = wh[c1][1], wh[d - 1][2]; L = [len(t) + 1 for t in tok[a:b]]; q = 0
            for k in range(b - a): tm[a + k] = (s0 + (e0 - s0) * q / sum(L), s0 + (e0 - s0) * (q + L[k]) / sum(L)); q += L[k]
if sum(len(a.split()) for a, _ in bad) > .25 * len(tok): sys.exit(f'{film}: rozpoznawanie się pogubiło, czasy słów byłyby złe: {bad}')
for i in range(len(tm)):
    if tm[i] is None:
        p = tm[i - 1][1] if i else 0.; z = next((t[0] for t in tm[i:] if t), p + .3); tm[i] = (p, max(p + .05, z))
w = [dict(w=t, a=round(float(a), 2), b=round(float(b), 2)) for t, (a, b) in zip(tok, tm)]
json.dump(dict(total=round(len(pcm) / 16000 + .8, 2), words=w), open(f'tl_{film}.json', 'w'), ensure_ascii=False)
print(film, voice, f'{len(text)} znaków', f'{len(pcm)/16000:.1f} s', 'do odsłuchu:', bad)
