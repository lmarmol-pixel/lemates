import {useCurrentFrame} from 'remotion';
import {theme} from '../theme';
import {pop} from './anim';
import {Tex} from './Tex';
type Props = {x: number; y: number; tex: string; inicio: number; borde?: string; colorTexto?: string};
// Pastilla de medida («3 m»), centrada en (x, y) de pantalla
export const MeasureLabel: React.FC<Props> = ({x, y, tex, inicio, borde = theme.color.turquesa, colorTexto = theme.color.crema}) => {
  const f = useCurrentFrame();
  const {escala, opacidad} = pop(f, inicio, theme.anim.pop);
  const e = theme.etiqueta;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${escala})`, opacity: opacidad,
      background: theme.color.fondoCaja, border: `${e.borde}px solid ${borde}`, borderRadius: e.radio,
      padding: `${e.padY}px ${e.padX}px`, fontSize: e.tam, color: colorTexto, whiteSpace: 'nowrap',
      boxShadow: '0 4px 10px rgba(0,0,0,.35)'}}>
      <Tex tex={tex} />
    </div>
  );
};
