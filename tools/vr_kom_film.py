#!/usr/bin/env python3
"""Watek komentarzy (JPG z vr_kom.py) -> film 12 s z bitem. python3 tools/vr_kom_film.py <katalog mp3> [nazwa]
Muzyka: Mixkit, "Mixkit Stock Music Free License", https://assets.mixkit.co/music/<id>/<id>.mp3; start = najglosniejszy fragment, na uderzeniu."""
import os, sys, subprocess, warnings, numpy as np, librosa
warnings.filterwarnings("ignore")
O = os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/rolki/vintageroom/kom/"
M = {"H1_klotnia": 318, "G1_lewandowski": 281, "H2_malysz_jajo": 403, "H3_morawiecki": 369, "H4_tusk": 258, "G6_gessler": 293}
T = 12
for n, m in M.items():
    if len(sys.argv) > 2 and sys.argv[2] not in n: continue
    f = f"{sys.argv[1]}/{m}.mp3"; y, sr = librosa.load(f, sr=16000); r = librosa.feature.rms(y=y)[0]; k = int(T*sr/512)
    s = np.convolve(r, np.ones(k)/k, "valid").argmax()*512/sr; b = librosa.beat.beat_track(y=y, sr=sr, units="time")[1]; s = max(0, b[np.abs(b - s).argmin()] - .03)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-i", O + n + ".jpg", "-ss", f"{s:.3f}", "-t", str(T), "-i", f, "-t", str(T), "-af", f"loudnorm=I=-14:TP=-1.5,afade=t=in:d=0.02,afade=t=out:st={T-.35}:d=0.35", "-c:v", "libx264", "-preset", "veryfast", "-tune", "stillimage", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "44100", "-movflags", "+faststart", O + n + ".mp4"], check=True, stdin=subprocess.DEVNULL); print(n, m, round(s, 2), flush=True)
