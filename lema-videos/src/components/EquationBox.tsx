import {useCurrentFrame, interpolate} from 'remotion';
import {theme} from '../theme';
import {pop} from './anim';
import {Tex} from './Tex';
type Paso = {inicio: number; tex: string};
type Props = {x: number; y: number; pasos: Paso[]; resultado?: boolean};
// Caja de ecuación: cada paso nuevo entra con fundido y sube 10 px
export const EquationBox: React.FC<Props> = ({x, y, pasos, resultado}) => {
  const f = useCurrentFrame();
  const visibles = pasos.filter((p) => f >= p.inicio);
  if (!visibles.length) return null;
  const actual = visibles[visibles.length - 1];
  const caja = pop(f, pasos[0].inicio, theme.anim.pop);
  const o = interpolate(f, [actual.inicio, actual.inicio + theme.anim.fundido], [0, 1], {extrapolateRight: 'clamp'});
  const e = theme.ecuacion;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: `translate(-50%,-50%) scale(${caja.escala})`, opacity: caja.opacidad,
      background: theme.color.fondoCaja, border: `${e.borde}px solid ${resultado ? theme.color.clave : theme.color.bordeCaja}`,
      borderRadius: e.radio, padding: '14px 30px', fontSize: resultado ? e.tam * 1.12 : e.tam, color: theme.color.crema,
      boxShadow: '0 8px 22px rgba(0,0,0,.4)', whiteSpace: 'nowrap'}}>
      <div style={{opacity: o, transform: `translateY(${(1 - o) * 10}px)`}}><Tex tex={actual.tex} /></div>
    </div>
  );
};
