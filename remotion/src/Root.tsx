import {Composition} from 'remotion';
import {Explainer, explainerSchemaDefaults, calcDuration} from './Explainer';
export const Root = () => (
  <Composition id="Explainer" component={Explainer} width={1920} height={1080} fps={30}
    durationInFrames={300} defaultProps={explainerSchemaDefaults}
    calculateMetadata={({props}) => ({durationInFrames: calcDuration(props)})} />
);
