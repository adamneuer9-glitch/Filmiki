# rolki/pro – montaż "premium" (od 6.12.2026)

Projekt montażowy w **Remotion** (React → wideo, klatka po klatce). Wszystko da się później edytować: tekst, czasy, ujęcia i kolory są w plikach `.tsx`.

## Struktura
- `FINAL/` – gotowe rolki do publikacji (1080×1920, MP4 H.264 + AAC).
- `PROJECTS/remotion_src/` – źródła projektu (dowiązanie do `remotion/src/pro/`):
  - `Noc2347.tsx` – rolka kinowa z lektorem („23:47"), 30 kl./s
  - `Dni49.tsx` – motion design pod bit 120 BPM („49 dni"), 60 kl./s
  - `Dzien1.tsx` – montaż cięty pod bit („Dzień 1"), 30 kl./s
  - `common.tsx` – wspólne elementy: ziarno, winieta, ujęcie z dojazdem, błysk, przeciek światła
- `ASSETS/video/` – ujęcia stockowe przycięte do projektu (1080p, bez dźwięku)
- `ASSETS/inspiracje_tiktok/` – 5 filmików przesłanych jako inspiracja (tylko wzorzec, nie są użyte w montażu)
- `AUDIO/` – lektor, muzyka, efekty; `beats.json` – wykryte bity
- `EXPORTS/` – mastery prosto z renderu (wysoki bitrate)

## Render
```bash
cd remotion && npm install
npx remotion render src/index.ts Noc2347 ../rolki/pro/EXPORTS/Noc2347_master.mp4 --public-dir=../rolki/pro --crf=16
```
(tak samo `Dni49`, `Dzien1`). Podgląd na żywo: `npx remotion studio src/index.ts --public-dir=../rolki/pro`.

## Źródła i licencje
- Ujęcia: Mixkit (Mixkit Stock Video Free License – użycie komercyjne bez atrybucji), pobrane ze zbioru `wlsaidhi/Mixkit-2k` na Hugging Face.
- Muzyka: 3 oryginalne podkłady wygenerowane w ElevenLabs Music (`music_cinematic`, `music_tech`, `music_phonk`) – bez wokalu, nie są to utwory z TikToka.
- Lektor: ElevenLabs, głos Darek (eleven_v4).
- Efekty: `sfx_subhit`, `sfx_riser` zsyntezowane w ffmpeg; `tick/whoosh/pop` z `rolki/sfx/`.
- Liczby w „49 dni": 96 odblokowań dziennie – Asurion 2019; 3 h 15 min dziennie – RescueTime 2019; 3,25 h × 365 = 1186 h ≈ 49 dni.
- „Dzień 1": 1,01^365 ≈ 37,8.

## Analiza inspiracji (dźwięk)
| Plik | Co to | Tempo | Wniosek |
|---|---|---|---|
| insp1 | fragment rozmowy (klip) | – | mowa, bez podkładu do wykorzystania |
| insp2 | siłownia, trend dźwiękowy | ~117 BPM | dźwięk niesie całość, obraz statyczny |
| insp3 | auto, pokaz zdjęć | ~117 BPM, mocny bas | twarde cięcia dokładnie na stopę → wzór dla „Dzień 1" |
| insp4 | digitalsale – lektor + B-roll | spokojny podkład | cienkie napisy słowo po słowie, ujęcia kinowe → wzór dla „23:47" |
| insp5 | edit z serialu | ~80/160 BPM | zwolnienia + błysk na drop → wzór dla przerwy i dropu w „Dzień 1" |
