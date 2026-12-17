import {Img, staticFile} from 'remotion';
import {theme} from '../theme';
// Logo LeMa: se usa el PNG oficial tal cual, siempre en el mismo sitio
export const LogoLeMa: React.FC = () => {
  const {x, y, alto, radio} = theme.logo;
  return (
    <div style={{position: 'absolute', left: x, top: y, height: alto, borderRadius: radio, overflow: 'hidden',
      border: '2px solid rgba(255,255,255,0.25)', boxShadow: '0 4px 14px rgba(0,0,0,.45)'}}>
      <Img src={staticFile('LeMa.png')} style={{height: '100%', display: 'block'}} />
    </div>
  );
};
