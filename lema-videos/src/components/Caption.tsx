import {useCurrentFrame} from 'remotion';
import {theme} from '../theme';
import {pop} from './anim';
type Props = {texto: string; clave: string[]; inicio: number};
// Divide el texto en trozos normales y palabras clave
const trocear = (texto: string, clave: string[]) => {
  if (!clave.length) return [{t: texto, k: false}];
  const re = new RegExp(`(${clave.map((c) => c.replace(/[.*+?^${}()|[\]\\]/g, '\\$&')).join('|')})`, 'g');
  return texto.split(re).filter(Boolean).map((t) => ({t, k: clave.includes(t)}));
};
export const Caption: React.FC<Props> = ({texto, clave, inicio}) => {
  const f = useCurrentFrame();
  const {escala, opacidad} = pop(f, inicio, theme.anim.pop);
  const s = theme.subtitulo;
  const sombra = '0 0 3px rgba(0,0,0,.9), 0 2px 2px rgba(0,0,0,.8), 0 4px 12px rgba(0,0,0,.55)';
  return (
    <div style={{position: 'absolute', top: s.top, left: s.izq, right: s.der, textAlign: 'center',
      transform: `scale(${escala})`, opacity: opacidad, fontFamily: theme.fuente.titulo, fontWeight: theme.fuente.peso,
      fontSize: s.tam, lineHeight: 1.12, color: theme.color.blanco, textShadow: sombra, letterSpacing: 0.5}}>
      {trocear(texto, clave).map((p, i) => p.k ? (
        <span key={i} style={{color: theme.color.clave, borderBottom: `${s.subrayado}px solid ${theme.color.clave}`,
          boxShadow: '0 3px 4px -2px rgba(0,0,0,.6)'}}>{p.t}</span>
      ) : <span key={i}>{p.t}</span>)}
    </div>
  );
};
