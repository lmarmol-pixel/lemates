import {useCurrentFrame, interpolate} from 'remotion';
import {theme} from '../theme';
type Props = {x: number; y: number; texto: string; inicio: number; fin: number};
// Pastilla pequeña de contexto (en la referencia: amarilla con texto oscuro)
export const ContextTag: React.FC<Props> = ({x, y, texto, inicio, fin}) => {
  const f = useCurrentFrame();
  const d = theme.anim.fundido;
  const o = interpolate(f, [inicio, inicio + d, fin - d, fin], [0, 1, 1, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  if (o <= 0) return null;
  return (
    <div style={{position: 'absolute', left: x, top: y, transform: 'translate(-50%,-50%)', opacity: o,
      background: theme.color.clave, color: theme.color.oscuro, fontFamily: theme.fuente.titulo, fontWeight: theme.fuente.peso,
      fontSize: theme.contexto.tam, letterSpacing: 2, padding: '6px 16px', borderRadius: 999,
      border: `2px solid ${theme.color.oscuro}`, whiteSpace: 'nowrap'}}>{texto}</div>
  );
};
