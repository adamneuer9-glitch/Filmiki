#!/usr/bin/env python3
"""Lektor Azure (pl-PL-MarekNeural) dla serii z lektury_nowe.py. Pauzy przed „Pytanie” i „Odpowiedź”.
Użycie: lektury_tts.py nazwa [nazwa...] -> rolki/lektury/<nazwa>_voice.mp3"""
import os, re, sys, time, urllib.request
from urllib.error import HTTPError
from xml.sax.saxutils import escape
sys.path.insert(0, os.path.dirname(__file__))
from teksty_lektury import T
D = "/home/user/Filmiki/rolki/lektury"
VOICE, RATE = "pl-PL-MarekNeural", "+8%"


def tts(text, path, hit=False):
    body = escape(text).replace("Odpowiedź:", "<break time='700ms'/>Odpowiedź:").replace("Pytanie ", "<break time='350ms'/>Pytanie ")
    if hit:  # seria „hity”: chwila na zgadnięcie przed werdyktem
        body = re.sub(r" (Prawda|Fałsz|Nie)\.", r"<break time='650ms'/> \1.", body)
    ssml = f"<speak version='1.0' xml:lang='pl-PL'><voice name='{VOICE}'><prosody rate='{RATE}'>{body}</prosody></voice></speak>".encode()
    req = urllib.request.Request("https://eastus.tts.speech.microsoft.com/cognitiveservices/v1", data=ssml, method="POST", headers={
        "Ocp-Apim-Subscription-Key": "proxy-injected", "Content-Type": "application/ssml+xml",
        "X-Microsoft-OutputFormat": "audio-24khz-96kbitrate-mono-mp3", "User-Agent": "filmiki"})
    for k in range(12):
        try:
            with urllib.request.urlopen(req, timeout=90) as r:
                open(path, "wb").write(r.read())
            return
        except HTTPError as e:
            if e.code != 429:
                raise
            time.sleep(5 + 5 * k)
    raise RuntimeError("Azure TTS 429")


for name in sys.argv[1:]:
    p = f"{D}/{name}_voice.mp3"
    for old in (p, f"{D}/{name}_voice_words.json"):
        if os.path.exists(old):
            os.remove(old)
    tts(T[name], p, name.endswith("_hit"))
    print(name, os.path.getsize(p))
