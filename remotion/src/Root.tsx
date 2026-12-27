import {Composition} from 'remotion';
import {Czat, CZAT_FPS} from './Czat';
import {R1112Ban, R1112_FPS, R1112_FRAMES} from './R1112Ban';
import {Explainer, explainerSchemaDefaults, calcDuration} from './Explainer';
import {Reel, reelDefaults, reelDuration} from './Reel';
import {VT3D, vt3dDefaults, vt3dDuration} from './VT3D';
import {VT3D2} from './VT3D2';
import {VT3D3} from './VT3D3';
import {Zarobki, zarobkiDefaults, zarobkiDuration} from './Zarobki';
import {LekturaV3, lv3Defaults, lv3Duration} from './LekturaV3';
import {LekturaStory, lsDefaults, lsDuration} from './LekturaStory';
import {Noc2347, NOC_DURATION, NOC_FPS} from './pro/Noc2347';
import {Dni49, DNI_DURATION, DNI_FPS} from './pro/Dni49';
import {Dzien1, DZ_DURATION, DZ_FPS} from './pro/Dzien1';
import {Doba24, DOBA_DURATION, Piata, PIATA_DURATION, SystemReel, SYSTEM_DURATION, TT_FPS} from './pro/TikTokSounds';
import {DramaWatch, DramaKoc, DramaAi, DWATCH_FRAMES, DKOC_FRAMES, DAI_FRAMES, DR_FPS, NewsSpor, NewsAi, NewsPaczka, NewsUokik, N16_FRAMES, N17_FRAMES, N18_FRAMES, N19_FRAMES, VtPodrobka, VtWeryfikacja, VtMetka, V23_FRAMES, V24_FRAMES, V25_FRAMES, ReplyBan, R26_FRAMES} from './r0912/Drama';
import {ReelKoc, ReelWatch, ReelAi, KOC_FRAMES, WATCH_FRAMES, AI_FRAMES, R0912_FPS} from './r0912/AiReels';
import {R0712B4, R0712M6, R0712Karton, B4_FRAMES, M6_FRAMES, KARTON_FRAMES, R0712_FPS} from './r0712/Hooks';
import {GymCzas, GymPiata, GymSystem, GYM_A_DURATION, GYM_B_DURATION, GYM_C_DURATION, GYM_FPS, GymNikt, GymJutro, GymDosc, GymZasady, SHORT_EDIT_DURATION, SHORT_AUTO_DURATION} from './pro/Gym';
import {YtLong, YTL_BAN, YTL_KASA, YTL_ZASADY, ytlDuration} from './ytlong/YtLong';
import {Cs, CS_LEN} from './beat/Cs';
import {CsPro} from './beat/CsPro';
import {Klasa3D, Stos3D, B3_KLASA, B3_STOS, Slowa3, B3_SLOWA} from './beat/Beat3D';
import {Olowki, Tunel, Slowa, Mozg, Ladowanie, BEAT_FPS, B_OLOWKI, B_TUNEL, B_SLOWA, B_MOZG, B_LADOWANIE} from './beat/Beat';
export const Root = () => (
  <>
      <Composition id="CsPro" component={CsPro} fps={60} width={1080} height={1920} durationInFrames={1000} calculateMetadata={({props}) => ({durationInFrames: props.len})} defaultProps={{id: 'donk', nick: 'DONK', top: 'SPIRIT', sub: '2 ASY', len: 1000, drop: 129, beat: 25.7, cuts: [0], hits: [129]}} />
      <Composition id="Cs" component={Cs} durationInFrames={CS_LEN} fps={60} width={1920} height={1080} />
      <Composition id="Slowa3" component={Slowa3} durationInFrames={B3_SLOWA} fps={30} width={1080} height={1920} />
      <Composition id="Klasa3D" component={Klasa3D} durationInFrames={B3_KLASA} fps={30} width={1080} height={1920} />
      <Composition id="Stos3D" component={Stos3D} durationInFrames={B3_STOS} fps={30} width={1080} height={1920} defaultProps={{dni: 128, data: 'licząc od 27.12.2026 do 4.05.2027'}} />
    <Composition id="BeatOlowki" component={Olowki} width={1080} height={1920} fps={BEAT_FPS} durationInFrames={B_OLOWKI} />
    <Composition id="BeatTunel" component={Tunel as any} width={1080} height={1920} fps={BEAT_FPS} durationInFrames={B_TUNEL} defaultProps={{dni: 127, data: 'licząc od 28.12.2026 do 4.05.2027'} as any} />
    <Composition id="BeatSlowa" component={Slowa} width={1080} height={1920} fps={BEAT_FPS} durationInFrames={B_SLOWA} />
    <Composition id="BeatMozg" component={Mozg} width={1080} height={1920} fps={BEAT_FPS} durationInFrames={B_MOZG} />
    <Composition id="BeatLadowanie" component={Ladowanie} width={1080} height={1920} fps={BEAT_FPS} durationInFrames={B_LADOWANIE} />
    <Composition id="YtlBan" component={YtLong as any} width={1920} height={1080} fps={30} durationInFrames={ytlDuration(YTL_BAN)} defaultProps={YTL_BAN as any} />
    <Composition id="YtlKasa" component={YtLong as any} width={1920} height={1080} fps={30} durationInFrames={ytlDuration(YTL_KASA)} defaultProps={YTL_KASA as any} />
    <Composition id="YtlZasady" component={YtLong as any} width={1920} height={1080} fps={30} durationInFrames={ytlDuration(YTL_ZASADY)} defaultProps={YTL_ZASADY as any} />
    <Composition id="Zarobki" component={Zarobki as any} width={1920} height={1080} fps={30}
      durationInFrames={300} defaultProps={zarobkiDefaults as any}
      calculateMetadata={({props}) => ({durationInFrames: zarobkiDuration(props as any)})} />
    <Composition id="Explainer" component={Explainer} width={1920} height={1080} fps={30}
      durationInFrames={300} defaultProps={explainerSchemaDefaults}
      calculateMetadata={({props}) => ({durationInFrames: calcDuration(props)})} />
    <Composition id="Reel" component={Reel} width={1080} height={1920} fps={30}
      durationInFrames={300} defaultProps={reelDefaults}
      calculateMetadata={({props}) => ({durationInFrames: reelDuration(props)})} />
    <Composition id="VT3D2" component={VT3D2 as any} width={1080} height={1920} fps={30}
      durationInFrames={600} defaultProps={{...vt3dDefaults, say: 7, broll: {hook: '', word: '', why: '', proof: '', cta: ''}} as any}
      calculateMetadata={({props}) => ({durationInFrames: vt3dDuration(props as any)})} />
    <Composition id="VT3D3" component={VT3D3 as any} width={1080} height={1920} fps={30}
      durationInFrames={600} defaultProps={{...vt3dDefaults, say: 7, l1: '', l2: ''} as any}
      calculateMetadata={({props}) => ({durationInFrames: vt3dDuration(props as any)})} />
    <Composition id="VT3D" component={VT3D} width={1080} height={1920} fps={30}
      durationInFrames={600} defaultProps={vt3dDefaults}
      calculateMetadata={({props}) => ({durationInFrames: vt3dDuration(props)})} />
    <Composition id="LekturaV3" component={LekturaV3 as any} width={1080} height={1920} fps={30}
      durationInFrames={300} defaultProps={lv3Defaults as any}
      calculateMetadata={({props}) => ({durationInFrames: lv3Duration(props as any)})} />
    <Composition id="LekturaStory" component={LekturaStory as any} width={1080} height={1920} fps={30}
      durationInFrames={150} defaultProps={lsDefaults as any}
      calculateMetadata={({props}) => ({durationInFrames: lsDuration(props as any)})} />
    <Composition id="Noc2347" component={Noc2347} width={1080} height={1920} fps={NOC_FPS} durationInFrames={NOC_DURATION} />
    <Composition id="Dni49" component={Dni49} width={1080} height={1920} fps={DNI_FPS} durationInFrames={DNI_DURATION} />
    <Composition id="Dzien1" component={Dzien1} width={1080} height={1920} fps={DZ_FPS} durationInFrames={DZ_DURATION} />
    <Composition id="Doba24" component={Doba24} width={1080} height={1920} fps={TT_FPS} durationInFrames={DOBA_DURATION} />
    <Composition id="Piata" component={Piata} width={1080} height={1920} fps={TT_FPS} durationInFrames={PIATA_DURATION} />
    <Composition id="SystemReel" component={SystemReel} width={1080} height={1920} fps={TT_FPS} durationInFrames={SYSTEM_DURATION} />
    <Composition id="GymCzas" component={GymCzas} width={1080} height={1920} fps={GYM_FPS} durationInFrames={GYM_A_DURATION} />
    <Composition id="GymPiata" component={GymPiata} width={1080} height={1920} fps={GYM_FPS} durationInFrames={GYM_B_DURATION} />
    <Composition id="GymSystem" component={GymSystem} width={1080} height={1920} fps={GYM_FPS} durationInFrames={GYM_C_DURATION} />
    <Composition id="DramaWatch" component={DramaWatch} width={1080} height={1920} fps={DR_FPS} durationInFrames={DWATCH_FRAMES} />
    <Composition id="DramaKoc" component={DramaKoc} width={1080} height={1920} fps={DR_FPS} durationInFrames={DKOC_FRAMES} />
    <Composition id="DramaAi" component={DramaAi} width={1080} height={1920} fps={DR_FPS} durationInFrames={DAI_FRAMES} />
    <Composition id="NewsSpor" component={NewsSpor} width={1080} height={1920} fps={DR_FPS} durationInFrames={N16_FRAMES} />
    <Composition id="NewsAi" component={NewsAi} width={1080} height={1920} fps={DR_FPS} durationInFrames={N17_FRAMES} />
    <Composition id="NewsPaczka" component={NewsPaczka} width={1080} height={1920} fps={DR_FPS} durationInFrames={N18_FRAMES} />
    <Composition id="NewsUokik" component={NewsUokik} width={1080} height={1920} fps={DR_FPS} durationInFrames={N19_FRAMES} />
    <Composition id="VtPodrobka" component={VtPodrobka} width={1080} height={1920} fps={DR_FPS} durationInFrames={V23_FRAMES} />
    <Composition id="VtWeryfikacja" component={VtWeryfikacja} width={1080} height={1920} fps={DR_FPS} durationInFrames={V24_FRAMES} />
    <Composition id="VtMetka" component={VtMetka} width={1080} height={1920} fps={DR_FPS} durationInFrames={V25_FRAMES} />
    <Composition id="ReplyBan" component={ReplyBan} width={1080} height={1920} fps={DR_FPS} durationInFrames={R26_FRAMES} />
    <Composition id="R0912Koc" component={ReelKoc} width={1080} height={1920} fps={R0912_FPS} durationInFrames={KOC_FRAMES} />
    <Composition id="R0912Watch" component={ReelWatch} width={1080} height={1920} fps={R0912_FPS} durationInFrames={WATCH_FRAMES} />
    <Composition id="R0912Ai" component={ReelAi} width={1080} height={1920} fps={R0912_FPS} durationInFrames={AI_FRAMES} />
    <Composition id="Czat" component={Czat as any} width={1080} height={1920} fps={CZAT_FPS} durationInFrames={300} calculateMetadata={({props}: any) => ({durationInFrames: Math.round(props.seconds * CZAT_FPS)})} defaultProps={{name: "x", avatar: "🙂", msgs: [], lyric: [], music: "czat/m.mp3", seconds: 10} as any} />
    <Composition id="R1112Ban" component={R1112Ban} width={1080} height={1920} fps={R1112_FPS} durationInFrames={R1112_FRAMES} />
    <Composition id="R0712B4" component={R0712B4} width={1080} height={1920} fps={R0712_FPS} durationInFrames={B4_FRAMES} />
    <Composition id="R0712M6" component={R0712M6} width={1080} height={1920} fps={R0712_FPS} durationInFrames={M6_FRAMES} />
    <Composition id="R0712Karton" component={R0712Karton} width={1080} height={1920} fps={R0712_FPS} durationInFrames={KARTON_FRAMES} />
    <Composition id="GymNikt" component={GymNikt} width={1080} height={1920} fps={GYM_FPS} durationInFrames={SHORT_EDIT_DURATION} />
    <Composition id="GymJutro" component={GymJutro} width={1080} height={1920} fps={GYM_FPS} durationInFrames={SHORT_AUTO_DURATION} />
    <Composition id="GymDosc" component={GymDosc} width={1080} height={1920} fps={GYM_FPS} durationInFrames={SHORT_EDIT_DURATION} />
    <Composition id="GymZasady" component={GymZasady} width={1080} height={1920} fps={GYM_FPS} durationInFrames={SHORT_AUTO_DURATION} />
  </>
);
