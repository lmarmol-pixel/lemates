import {AbsoluteFill, useCurrentFrame} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {theme} from '../theme';
import {World} from '../three/World';
import {camaraEn} from '../three/CameraRig';
import {CuerpoA} from '../three/personaje/CuerpoA';
import {CuerpoB} from '../three/personaje/CuerpoB';
import {QUIETO} from '../three/personaje/pose';
// Composición de prueba: opción A (izquierda) y opción B (derecha), quietos y caminando
export const PruebaPersonajes: React.FC = () => {
  const f = useCurrentFrame();
  const t = f / theme.lienzo.fps;
  const cam = camaraEn(f, [{f: 0, pos: [1.0, 1.0, 2.2], mira: [1.0, 0.62, -2]}]);
  const camina = f >= 30;
  return (
    <AbsoluteFill>
      <ThreeCanvas width={theme.lienzo.ancho} height={theme.lienzo.alto} shadows="soft" camera={{fov: 40}}>
        <World cam={cam} t={t}>
          <group position={[0.45, 0, -2]} rotation-y={camina ? 0.9 : 0.25}>
            <CuerpoA pose={camina ? {...QUIETO, fase: t * 8, paso: 0.8, brazoDer: [-Math.sin(t * 8) * 0.4, 0.12]} : QUIETO} />
          </group>
          <group position={[1.55, 0, -2]} rotation-y={camina ? -0.9 : -0.25}>
            <CuerpoB anim={camina ? 'walk' : 'idle'} tiempo={t} />
          </group>
        </World>
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
