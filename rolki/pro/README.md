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

## Rolki z dźwiękami wyciętymi z inspiracji (6.12, na wyraźną prośbę użytkownika)
Źródło: `remotion/src/pro/TikTokSounds.tsx` (kompozycje `Doba24`, `Piata`, `SystemReel`).
| Rolka | Dźwięk | Skąd | Zgranie |
|---|---|---|---|
| `FINAL/04_24_godziny.mp4` (12 s) | `AUDIO/tt_auto.wav` | insp3 (auto), 0–12 s | drop 3,32 s, cięcie co 2 uderzenia (0,519 s) |
| `FINAL/05_piata_rano.mp4` (21,6 s) | `AUDIO/tt_run.wav` | insp2 (siłownia), 0–21,6 s | frazy 5,17 / 9,37 / 13,64 s, bit od 17,06 s co 0,528 s |
| `FINAL/06_system.mp4` (12,4 s) | `AUDIO/tt_edit.wav` | insp5 (edit), 17,6–30 s | narastanie ~1,1 s, uderzenia od 1,94 s co 0,731 s |
Uwaga: to cudze utwory wgrane w plik (nie dźwięk z biblioteki TikToka) – TikTok może je rozpoznać i podpisać, ale może też wyciszyć film lub ograniczyć zasięg. Dźwięków z insp1 (rozmowa) i insp4 (lektor innego twórcy) nie użyto.

## Wersje „sala treningowa” (6.12, po uwagach)

Uwaga właściciela: dźwięki OK, ale tła mają być poważniejsze – mężczyźni ciężko pracujący na sali – plus lepsze przejścia i hak od 1. sekundy.

- `FINAL/07_system_sala.mp4` (GymSystem, dźwięk `tt_edit`), `08_nie_mam_czasu.mp4` (GymCzas, `tt_auto`), `09_piata_sala.mp4` (GymPiata, `tt_run`).
- Kod: `remotion/src/pro/Gym.tsx` – komponent `Seq` (przejścia: punch, whip L/R/U, zoom-through), `Hit` (słowo na bicie z rozszczepieniem barw), puls kadru na bicie, pasek postępu.
- Ujęcia: `ASSETS/video/g_*.mp4` – Mixkit (licencja Mixkit, bez atrybucji), pobrane z zestawu `FastVideo/Mixkit-Src` na Hugging Face. Nagrań Davida Gogginsa nie używamy (cudzy wizerunek i prawa autorskie) – tylko ujęcia stockowe w tym klimacie.
- Jedna gradacja dla wszystkich ujęć (prawie mono, mocny kontrast), ciemne klipy neonowe rozjaśniane osobno (`DARK`, `DARK2`).
