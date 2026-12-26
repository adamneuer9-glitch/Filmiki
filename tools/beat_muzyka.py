"""Własna muzyka do rolek „w rytm” (25.12.2026). Instrumenty: FluidR3 GM (licencja MIT), bębny i 808 liczone tutaj.
Tempo dobrane tak, że bit = całkowita liczba klatek przy 30 fps, więc cięcia w Remotion trafiają równo.
Wymaga: apt install fluidsynth fluid-soundfont-gm; pip install mido scipy numpy.  Użycie: python3 beat_muzyka.py [nazwa...]"""
import os, subprocess, sys, tempfile
import mido, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt, fftconvolve

SR = 44100
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../remotion/public/beat")
rng = np.random.default_rng(7)


def filt(x, f, kind, o=2):
    return sosfilt(butter(o, f, kind, fs=SR, output="sos"), x, axis=0)


def midi_stem(notes, prog, beat, total, gain=0.7):
    """notes: (bit, długość w bitach, wysokość, głośność)"""
    m = mido.MidiFile(ticks_per_beat=480); tr = mido.MidiTrack(); m.tracks.append(tr)
    tr.append(mido.MetaMessage("set_tempo", tempo=int(round(beat * 1e6))))
    tr.append(mido.Message("program_change", program=prog))
    ev = []
    for b, d, n, v in notes:
        ev += [(int(b * 480), 1, n, v), (int((b + d) * 480) - 2, 0, n, 0)]
    last = 0
    for tk, on, n, v in sorted(ev):
        tr.append(mido.Message("note_on" if on else "note_off", note=n, velocity=v, time=tk - last)); last = tk
    with tempfile.TemporaryDirectory() as d:
        m.save(d + "/a.mid")
        subprocess.run(["fluidsynth", "-ni", "-q", "-g", str(gain), "-r", str(SR), "-F", d + "/a.wav",
                        "/usr/share/sounds/sf2/FluidR3_GM.sf2", d + "/a.mid"], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        x = wavfile.read(d + "/a.wav")[1].astype(float) / 32768
    n = int(total * SR); y = np.zeros((n, 2)); k = min(n, len(x)); y[:k] = x[:k]
    return y


def kick():
    t = np.arange(int(.38 * SR)) / SR
    return np.sin(2 * np.pi * (48 * t + 130 * .035 * (1 - np.exp(-t / .035)))) * np.exp(-t / .13)


def clap():
    t = np.arange(int(.28 * SR)) / SR
    e = sum(np.where(t >= d, np.exp(-(t - d) / .009), 0) for d in (0, .011, .022)) * .5 + np.where(t > .03, np.exp(-(t - .03) / .07), 0)
    return filt(filt(rng.normal(size=len(t)) * e, 900, "high"), 6500, "low") * .5


def hat(l=.03):
    t = np.arange(int(.12 * SR)) / SR
    return filt(filt(rng.normal(size=len(t)) * np.exp(-t / l), 6500, "high"), 11000, "low") * .3


def b808(n, d):
    t = np.arange(int(d * SR)) / SR; f = 440 * 2 ** ((n - 69) / 12)
    return np.tanh(1.6 * np.sin(2 * np.pi * f * t + 2 * np.exp(-t / .03))) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .03) * np.exp(-t / .7)


def cow(n, d=.22):
    t = np.arange(int(d * SR)) / SR; f = 440 * 2 ** ((n - 69) / 12)
    return filt((np.sign(np.sin(2 * np.pi * f * t)) + .6 * np.sign(np.sin(2 * np.pi * f * 1.48 * t))) * np.exp(-t / .07), 2600, "low") * .35


def riser(d):
    t = np.arange(int(d * SR)) / SR
    x = rng.normal(size=len(t)); a = filt(x, 1200, "high"); return filt(a, 7000, "low") * (t / d) ** 2.5 * .35


def put(buf, x, s, g=1.0):
    i = int(round(s * SR)); k = min(len(x), len(buf) - i)
    if k > 0: buf[i:i + k] += (x[:k] * g)[:, None] if x.ndim == 1 else x[:k] * g


def reverb(x, wet, l=1.6):
    n = int(l * SR); t = np.arange(n) / SR
    ir = filt(rng.normal(size=(n, 2)) * np.exp(-t / (l / 5))[:, None], 5000, "low"); ir /= np.sqrt((ir ** 2).sum(0))
    return x + wet * fftconvolve(x, ir, axes=0)[:len(x)]


def duck(total, beat, start, end, depth=.55):
    t = np.arange(int(total * SR)) / SR; ph = np.mod(t - start * beat, beat)
    return np.where((t >= start * beat) & (t < end * beat), 1 - depth * np.exp(-ph / .11), 1)[:, None]


def finish(name, mel, dr, total, beat, d0, d1):
    x = filt(mel, 90, "high") * duck(total, beat, d0, d1) + dr
    x = np.tanh(x / np.percentile(np.abs(x), 99.7) * .85)
    f = int(.35 * SR); x[-f:] *= np.linspace(1, 0, f)[:, None]
    os.makedirs(OUT, exist_ok=True); w = f"{OUT}/{name}.wav"; wavfile.write(w, SR, (x * .9 * 32767).astype(np.int16))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", w, "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "44100", "-b:a", "192k", f"{OUT}/{name}.mp3"], check=True); os.remove(w)
    print(name, round(total, 2), "s")


def chords(pr, bars, start=0, vel=62, up=0, dur=3.9):
    return [(start + 4 * b, dur, n + up, vel) for b in range(bars) for n in pr[b % len(pr)]]


AM = [[57, 60, 64], [53, 57, 60], [48, 55, 64], [55, 59, 62]]
ROOT = [33, 29, 36, 31]


def olowki(N=39, name="olowki"):  # 90 BPM: 12 bitów spokojnego pianina, potem bit
    beat = 20 / 30; T = N * beat
    arp = [(4 * b + i * .5, 1.4, AM[b % 4][k] + 12, 58 + 10 * (i % 4 == 0)) for b in range(10) for i, k in enumerate([0, 1, 2, 1, 2, 1, 2, 1]) if 4 * b + i * .5 < N - 1]
    top = [(12 + 4 * b + o, d, n, 84) for b in range(6) for o, d, n in [[(0, 1.5, 76), (1.5, .5, 74), (2, 2, 72)], [(0, 1.5, 72), (1.5, .5, 74), (2, 2, 69)], [(0, 1.5, 79), (1.5, .5, 76), (2, 2, 76)], [(0, 1, 74), (1, 1, 76), (2, 2, 71)]][(b + 3) % 4] if 12 + 4 * b + o < N - 2]
    mel = midi_stem(arp + top, 0, beat, T, .8) + .55 * midi_stem(chords(AM, 9, 0, 60), 48, beat, T, .7)
    mel = reverb(mel, .35, 2.2); dr = np.zeros_like(mel)
    put(dr, riser(4 * beat), 8 * beat)
    for b in range(12, N - 3):
        if (b % 4) in (0, 2): put(dr, kick(), b * beat, .9)
        if b % 4 == 2: put(dr, kick(), (b + .75) * beat, .6)
        if b % 2: put(dr, clap(), b * beat, .75)
        for h in (0, .5): put(dr, hat(), (b + h) * beat, .5 if h else .3)
        if b % 4 == 0: put(dr, b808(ROOT[(b // 4) % 4], 2.4 * beat), b * beat, .5)
    finish(name, mel, dr, T, beat, 12, N - 3)


def thud():
    n = int(.3 * SR); t = np.arange(n) / SR; x = np.sin(2 * np.pi * (70 * t + 3.2 * (1 - np.exp(-t * 30)))) * np.exp(-t * 13) + .35 * filt(np.random.default_rng(5).normal(size=(n, 2)), 900, "low")[:, 0] * np.exp(-t * 38)
    return np.stack([x, x], 1)


def tunel(name="tunel", ksiazki=False):  # 120 BPM: mroczny bit z dzwonkiem
    beat, N = .5, 40; T = N * beat
    riff = [69, None, 72, 69, None, 76, 74, 72]; mel = np.zeros((int(T * SR), 2)); dr = np.zeros_like(mel)
    for b in range(0, N - 2):
        for h in (0, .5):
            n = riff[int((b + h) * 2) % 8]
            if n and b >= 4: put(mel, cow(n - (0 if (b // 8) % 2 else 2)), (b + h) * beat, .8 if b >= 8 else .4)
    mel = reverb(mel + .8 * midi_stem(chords([[45, 52, 57], [43, 50, 55]], 10, 0, 70, 0, 4), 89, beat, T, .8), .3)
    put(dr, riser(4 * beat), 4 * beat)
    for b in range(8, N - 2):
        put(dr, kick(), b * beat, .95)
        if b % 2: put(dr, clap(), b * beat, .7)
        for q in (.25, .5, .75): put(dr, hat(.02), (b + q) * beat, .35 + .15 * (q == .5))
        put(dr, b808(33 if (b // 4) % 2 == 0 else 31, .9 * beat), (b + (.5 if b % 4 == 3 else 0)) * beat, .55)
    if ksiazki:
        for b in range(16, 36, 2): put(dr, thud(), b * beat, 1.1)
    finish(name, mel, dr, T, beat, 8, N - 2)


def slowa():  # 100 BPM: ciepłe klawisze, spokojny bit
    beat, N = .6, 40; T = N * beat
    pr = [[53, 57, 60, 64], [52, 55, 59, 62], [50, 53, 57, 60], [48, 52, 55, 59]]
    keys = [(4 * b + o, d, n, 66) for b in range(9) for o, d in ((0, 1.4), (1.5, 2.2)) for n in pr[b % 4]] + [(36, 4, n, 60) for n in pr[3]]
    top = [(8 + 8 * b + o, d, n, 70) for b in range(4) for o, d, n in ((0, 1, 72), (1, 1, 76), (2, 2, 79), (4.5, .5, 77), (5, 1, 76), (6, 2, 72))]
    mel = reverb(midi_stem(keys, 4, beat, T, .9) + .5 * midi_stem(top, 11, beat, T, .6) + .4 * midi_stem(chords([c[:3] for c in pr], 9), 89, beat, T, .7), .3, 2)
    dr = np.zeros_like(mel)
    for b in range(4, N - 4):
        if b % 4 == 0: put(dr, kick(), b * beat, .8); put(dr, kick(), (b + 2.5) * beat, .6); put(dr, b808([29, 28, 26, 36][(b // 4) % 4], 2 * beat), b * beat, .45)
        if b % 4 == 2: put(dr, clap(), b * beat, .55)
        for h in (0, .5): put(dr, hat(.022), (b + h + (.06 if h else 0)) * beat, .32)
    finish("slowa", mel, dr, T, beat, 4, N - 4)


def mozg():  # 128,6 BPM: śmieszny funk
    beat, N = 14 / 30, 32; T = N * beat
    bass = [(b + o, .4, n, 100) for b in range(4, N - 1, 4) for o, n in ((0, 40), (.75, 40), (1.5, 52), (2, 43), (2.5, 45), (3, 40), (3.5, 38))]
    br = [(b + o, d, n, 96) for b in range(8, N - 1, 4) for o, d in ((0, .3), (.75, .3), (2.5, .8)) for n in ((64, 67, 71) if o < 2 else (62, 66, 69))]
    piz = [(b + o, .3, n, 88) for b in range(0, N - 1, 4) for o, n in ((0, 64), (1, 67), (2, 71), (3, 67), (3.5, 69))]
    mel = reverb(midi_stem(bass, 36, beat, T, .9) + .9 * midi_stem(br, 61, beat, T, .7) + .7 * midi_stem(piz, 45, beat, T, .9), .15, 1)
    dr = np.zeros_like(mel)
    for b in range(4, N - 1):
        put(dr, kick(), b * beat, .9)
        if b % 2: put(dr, clap(), b * beat, .7)
        put(dr, hat(.05), (b + .5) * beat, .5)
    finish("mozg", mel, dr, T, beat, 4, N - 1)


def ladowanie():  # 120 BPM: tykanie i napięcie, potem wejście bitu
    beat, N = .5, 30; T = N * beat
    mar = [(b + h, .4, [57, 64, 69, 72][int((b + h) * 2) % 4] + (0 if b % 8 < 4 else -2), 80) for b in range(0, 18) for h in (0, .5)]
    hit = [(20 + b + o, .45, n, 98) for b in range(0, 8, 4) for o in (0, 1.5, 3) for n in (57, 60, 64)]
    mel = reverb(midi_stem(mar, 12, beat, T, .9) + .8 * midi_stem(hit, 55, beat, T, .6) + .5 * midi_stem(chords([[45, 52, 57]], 5, 0, 70), 44, beat, T, .8), .25)
    dr = np.zeros_like(mel); put(dr, riser(5 * beat), 13 * beat)
    for b in range(4, 18): put(dr, kick(), b * beat, .45 + .02 * b)
    for b in range(20, N - 1):
        put(dr, kick(), b * beat, .95); put(dr, b808(33, .8 * beat), b * beat, .5)
        if b % 2: put(dr, clap(), b * beat, .7)
        put(dr, hat(), (b + .5) * beat, .5)
    finish("ladowanie", mel, dr, T, beat, 20, N - 1)


ALL = dict(olowki3d=lambda: olowki(31, "olowki3d"), tunel3d=lambda: tunel("tunel3d", True), olowki=olowki, tunel=tunel, slowa=slowa, mozg=mozg, ladowanie=ladowanie)
if __name__ == "__main__":
    for n in sys.argv[1:] or ALL: ALL[n]()
