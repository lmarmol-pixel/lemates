import {Composition} from 'remotion';
import {theme} from './theme';
import {Albanil, duracionAlbanil} from './videos/albanil/Albanil';
import {PruebaPersonajes} from './videos/PruebaPersonajes';
// Registro de composiciones
export const RemotionRoot: React.FC = () => (
  <>
  <Composition id="PruebaPersonajes" component={PruebaPersonajes} durationInFrames={60}
    fps={theme.lienzo.fps} width={theme.lienzo.ancho} height={theme.lienzo.alto} />
  <Composition id="Albanil" component={Albanil} durationInFrames={duracionAlbanil}
    fps={theme.lienzo.fps} width={theme.lienzo.ancho} height={theme.lienzo.alto} />
  </>
);
