import {Img, staticFile} from 'remotion';
import {theme} from '../theme';
// Logo LeMa: se usa el PNG oficial tal cual, siempre en el mismo sitio
export const LogoLeMa: React.FC = () => {
  const {x, y, alto, radio} = theme.logo;
  return (
    <div style={{position: 'absolute', left: x, top: y, height: alto, borderRadius: radio, overflow: 'hidden',
      background: theme.logo.fondo, border: '2px solid rgba(0,0,0,0.35)', boxShadow: '0 3px 10px rgba(0,0,0,.35)'}}>
      <Img src={staticFile('LeMa.png')} style={{height: '100%', display: 'block'}} />
    </div>
  );
};
