import {AbsoluteFill, Sequence, useCurrentFrame, continueRender, delayRender} from 'remotion';
import {ThreeCanvas} from '@remotion/three';
import {useEffect, useState} from 'react';
import '@fontsource/montserrat/800.css';
import {theme} from '../../theme';
import {LogoLeMa} from '../../components/LogoLeMa';
import {Caption} from '../../components/Caption';
import {MeasureLabel} from '../../components/MeasureLabel';
import {EquationBox} from '../../components/EquationBox';
import {ContextTag} from '../../components/ContextTag';
import {GeoLayer} from '../../components/GeoLayer';
import {progreso} from '../../components/anim';
import {World, Estaca} from '../../three/World';
import {camaraEn, proyectar} from '../../three/CameraRig';
import guion from './script.json';

type P3 = [number, number, number];
const {fps, ancho, alto} = theme.lienzo;
const F = (s: number) => Math.round(s * fps); // segundos -> fotogramas
const E = guion.eventos;
const {A, B, C} = guion.puntos as unknown as Record<string, P3>;
const claves = guion.camaras.map((c) => ({f: F(c.t), pos: c.pos as P3, mira: c.mira as P3}));
const medio = (p: P3, q: P3): P3 => [(p[0] + q[0]) / 2, 0, (p[2] + q[2]) / 2];

export const duracionAlbanil = F(guion.duracion);

export const Albanil: React.FC = () => {
  const f = useCurrentFrame();
  // Espera a que carguen las fuentes antes de pintar
  const [h] = useState(() => delayRender('fuentes'));
  useEffect(() => { document.fonts.ready.then(() => continueRender(h)); }, [h]);

  const cam = camaraEn(f, claves);
  const pr = (p: P3, dx = 0, dy = 0) => { const q = proyectar(cam, p); return {x: q.x + dx, y: q.y + dy}; };
  const c = theme.color;
  const lAB = pr(medio(A, B), 0, 62), lAC = pr(medio(A, C), -95, 0), lBC = pr(medio(B, C), 100, 0), pA = pr(A, -40, 70);

  return (
    <AbsoluteFill style={{background: c.cielo}}>
      <ThreeCanvas width={ancho} height={alto} shadows="soft" camera={{fov: 40}}>
        <World cam={cam} t={f / fps}>
          <Estaca p={A} alto={progreso(f, F(E.estacaA), 8)} />
          <Estaca p={B} alto={progreso(f, F(E.estacaB), 8)} />
          <Estaca p={C} alto={progreso(f, F(E.estacaC), 8)} />
        </World>
      </ThreeCanvas>

      <GeoLayer cam={cam}
        relleno={{pts: [A, B, C], inicio: F(E.relleno)}}
        lineas={[
          {a: A, b: B, color: c.amarillo, inicio: F(E.lineaAB)},
          {a: A, b: C, color: c.turquesa, inicio: F(E.lineaAC)},
          {a: B, b: C, color: c.blanco, inicio: F(E.lineaBC), punteada: F(E.bcConfirmada)},
        ]}
        puntos={[{p: A, inicio: F(E.estacaA)}, {p: B, inicio: F(E.estacaB)}, {p: C, inicio: F(E.estacaC)}]}
        recto={{v: A, u1: [1, 0, 0], u2: [0, 0, -1], inicio: F(E.recto)}}
      />

      {f >= F(E.pregunta) && f < F(E.preguntaFin) && <MeasureLabel {...pA} tex={'90^\\circ\\,?'} inicio={F(E.pregunta)} borde={c.amarillo} colorTexto={c.amarillo} />}
      {f >= F(E.etiqueta3) && <MeasureLabel {...lAB} tex={'3\\,\\text{m}'} inicio={F(E.etiqueta3)} borde={c.amarillo} />}
      {f >= F(E.etiqueta4) && <MeasureLabel {...lAC} tex={'4\\,\\text{m}'} inicio={F(E.etiqueta4)} />}
      {f >= F(E.etiqueta5) && <MeasureLabel {...lBC} tex={'5\\,\\text{m}'} inicio={F(E.etiqueta5)} borde={c.blanco} />}

      {f < F(E.resultado) && <EquationBox x={540} y={1440} pasos={E.ecuacion.map(([t, tex]) => ({inicio: F(t as number), tex: tex as string}))} />}
      {f >= F(E.resultado) && <EquationBox x={540} y={1440} pasos={[{inicio: F(E.resultado), tex: E.resultadoTex}]} resultado />}

      <ContextTag x={lAB.x} y={lAB.y + 70} texto="PRIMERA PARED" inicio={F(E.tagPared[0])} fin={F(E.tagPared[1])} />
      <ContextTag x={540} y={1560} texto="RECÍPROCO DE PITÁGORAS" inicio={F(E.tagReciproco[0])} fin={F(E.tagReciproco[1])} />

      {guion.bloques.map((b, i) => (
        <Sequence key={i} from={F(b.t)} durationInFrames={F(b.fin) - F(b.t)} layout="none">
          <Caption texto={b.texto} clave={b.clave} inicio={0} />
        </Sequence>
      ))}
      <LogoLeMa />
    </AbsoluteFill>
  );
};
