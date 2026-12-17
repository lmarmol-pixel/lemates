import * as THREE from 'three';
import {useCurrentFrame} from 'remotion';
import {theme} from '../theme';
import {proyectar} from '../three/CameraRig';
import {progreso} from './anim';
type P3 = [number, number, number];
export type Linea = {a: P3; b: P3; color: string; inicio: number; punteada?: number};
// Capa geométrica: puntos 3D del suelo proyectados con la misma cámara del 3D
export const GeoLayer: React.FC<{cam: THREE.Camera; lineas: Linea[]; puntos: {p: P3; inicio: number}[];
  relleno?: {pts: P3[]; inicio: number}; recto?: {v: P3; u1: P3; u2: P3; inicio: number}}> = ({cam, lineas, puntos, relleno, recto}) => {
  const f = useCurrentFrame();
  const g = theme.geo;
  const pr = (p: P3) => proyectar(cam, p);
  return (
    <svg width={theme.lienzo.ancho} height={theme.lienzo.alto} style={{position: 'absolute', inset: 0}}>
      {relleno && f >= relleno.inicio && (
        <polygon points={relleno.pts.map(pr).map((q) => `${q.x},${q.y}`).join(' ')} fill={theme.color.rellenoTri}
          opacity={progreso(f, relleno.inicio, theme.anim.fundido)} />
      )}
      {lineas.map((l, i) => {
        const A = pr(l.a), B = pr(l.b);
        
        const t = progreso(f, l.inicio, theme.anim.trazo);
        if (t <= 0) return null;
        const X = A.x + (B.x - A.x) * t, Y = A.y + (B.y - A.y) * t;
        const punteada = l.punteada !== undefined && f < l.punteada;
        return (
          <g key={i}>
            <line x1={A.x} y1={A.y} x2={X} y2={Y} stroke="rgba(0,0,0,.35)" strokeWidth={g.grosor + 4} strokeLinecap="round"
              strokeDasharray={punteada ? '14 14' : undefined} />
            <line x1={A.x} y1={A.y} x2={X} y2={Y} stroke={l.color} strokeWidth={g.grosor} strokeLinecap="round"
              strokeDasharray={punteada ? '14 14' : undefined} />
          </g>
        );
      })}
      {recto && f >= recto.inicio && (() => {
        const s = 0.4;
        const v = recto.v, a = [v[0] + recto.u1[0] * s, 0, v[2] + recto.u1[2] * s] as P3, b = [v[0] + recto.u2[0] * s, 0, v[2] + recto.u2[2] * s] as P3;
        const c = [a[0] + recto.u2[0] * s, 0, a[2] + recto.u2[2] * s] as P3;
        const q = [a, c, b].map(pr);
        return <polyline points={q.map((z) => `${z.x},${z.y}`).join(' ')} fill="rgba(255,255,255,.25)" stroke="#fff" strokeWidth={5}
          opacity={progreso(f, recto.inicio, theme.anim.fundido)} />;
      })()}
      {puntos.filter((p) => f >= p.inicio).map((p, i) => {
        const q = pr(p.p);
        return <circle key={i} cx={q.x} cy={q.y} r={g.punto} fill="#fff" stroke={theme.color.oscuro} strokeWidth={g.bordePunto} />;
      })}
    </svg>
  );
};
