import sys, json
from faster_whisper import WhisperModel
m = WhisperModel("small", device="cpu", compute_type="int8")
import numpy as np
for p in sys.argv[1:]:
    segs, _ = m.transcribe(np.fromfile(p.replace("_voice.mp3", ".f32"), dtype=np.float32), language="pl", word_timestamps=True)
    words = [(w.word.strip(), round(w.start, 2), round(w.end, 2)) for s in segs for w in s.words]
    json.dump(words, open(p.replace("_voice.mp3", "_words.json"), "w"), ensure_ascii=False)
    print(p, len(words), " ".join(w[0] for w in words))
