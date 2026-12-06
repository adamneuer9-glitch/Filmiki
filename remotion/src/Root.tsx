import {Composition} from 'remotion';
import {Explainer, explainerSchemaDefaults, calcDuration} from './Explainer';
import {Reel, reelDefaults, reelDuration} from './Reel';
import {VT3D, vt3dDefaults, vt3dDuration} from './VT3D';
export const Root = () => (
  <>
    <Composition id="Explainer" component={Explainer} width={1920} height={1080} fps={30}
      durationInFrames={300} defaultProps={explainerSchemaDefaults}
      calculateMetadata={({props}) => ({durationInFrames: calcDuration(props)})} />
    <Composition id="Reel" component={Reel} width={1080} height={1920} fps={30}
      durationInFrames={300} defaultProps={reelDefaults}
      calculateMetadata={({props}) => ({durationInFrames: reelDuration(props)})} />
    <Composition id="VT3D" component={VT3D} width={1080} height={1920} fps={30}
      durationInFrames={600} defaultProps={vt3dDefaults}
      calculateMetadata={({props}) => ({durationInFrames: vt3dDuration(props)})} />
  </>
);
