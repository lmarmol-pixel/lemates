import {mat, esf, cap, CHALECO, CAMISA, PANTALON, BOTA, MOCHILA, PIEL, CINTA} from './estilo';
import {Cabeza} from './Cabeza';
import {Pose} from './pose';
// OPCIÓN A: cuerpo construido en Three.js, proporciones cabezonas (≈1.25 m), animación por código
const Brazo: React.FC<{lado: 1 | -1; ang: [number, number]; codo: number; pulgar?: boolean; cinta?: boolean; mazo?: boolean}> = ({lado, ang, codo, pulgar, cinta, mazo}) => (
  <group position={[lado * 0.215, 0.84, 0]} rotation={[-ang[0], 0, lado * ang[1]]}>
    <mesh position={[0, -0.1, 0]} geometry={cap(0.052, 0.12)} material={mat(CAMISA, 0.8)} castShadow />
    <group position={[0, -0.2, 0]} rotation-x={-codo}>
      <mesh position={[0, -0.08, 0]} geometry={cap(0.047, 0.1)} material={mat(CAMISA, 0.8)} castShadow />
      <group position={[0, -0.19, 0]}>
        <mesh scale={[1, 1.1, 0.9]} geometry={esf(0.055)} material={mat(PIEL, 0.55)} castShadow />
        {pulgar && <mesh position={[0, 0.06, 0.02]} geometry={cap(0.018, 0.04)} material={mat(PIEL, 0.55)} />}
        {cinta && <group position={[0, -0.05, 0.04]}>
          <mesh scale={[0.7, 1, 1]} geometry={esf(0.06)} material={mat(CINTA, 0.4)} castShadow />
          <mesh position={[0.045, 0, 0]} scale={[0.25, 0.5, 0.5]} geometry={esf(0.06)} material={mat('#2A2A2A', 0.5)} />
        </group>}
        {mazo && <group position={[0, -0.02, 0.03]} rotation-x={Math.PI / 2}>
          <mesh position={[0, 0.1, 0]}><cylinderGeometry args={[0.014, 0.014, 0.22, 10]} /><meshStandardMaterial color="#8A5A34" /></mesh>
          <mesh position={[0, 0.22, 0]} rotation-z={Math.PI / 2} geometry={cap(0.035, 0.06)} material={mat('#4A4F55', 0.4)} castShadow />
        </group>}
      </group>
    </group>
  </group>
);
const Pierna: React.FC<{lado: 1 | -1; muslo: number; rodilla: number}> = ({lado, muslo, rodilla}) => (
  <group position={[lado * 0.09, 0.44, 0]} rotation-x={muslo}>
    <mesh position={[0, -0.11, 0]} geometry={cap(0.068, 0.13)} material={mat(PANTALON, 0.85)} castShadow />
    <group position={[0, -0.22, 0]} rotation-x={rodilla}>
      <mesh position={[0, -0.08, 0]} geometry={cap(0.062, 0.1)} material={mat(PANTALON, 0.85)} castShadow />
      <group position={[0, -0.19, 0.03]} rotation-x={-muslo - rodilla}>
        <mesh scale={[1, 0.7, 1.55]} geometry={esf(0.075)} material={mat(BOTA, 0.7)} castShadow />
        <mesh position={[0, -0.04, 0.005]} scale={[1.05, 0.25, 1.6]} geometry={esf(0.075)} material={mat('#5A3820', 0.8)} />
      </group>
    </group>
  </group>
);
export const CuerpoA: React.FC<{pose: Pose}> = ({pose: p}) => {
  const sw = Math.sin(p.fase) * p.paso;
  const rebote = Math.abs(Math.cos(p.fase)) * 0.025 * p.paso;
  const baja = p.agacha * 0.2;
  return (
    <group position={[0, rebote - baja, 0]}>
      <Pierna lado={1} muslo={-sw * 0.6 - p.agacha * 1.3} rodilla={Math.max(0, sw) * 0.7 + p.agacha * 1.4} />
      <Pierna lado={-1} muslo={sw * 0.6 - p.agacha * 0.2} rodilla={Math.max(0, -sw) * 0.7 + p.agacha * 1.9} />
      <group position={[0, 0.45, 0]} rotation-x={p.torso + p.agacha * 0.35}>
        <group position={[0, -0.45, 0]}>
          {/* cadera y torso con camisa */}
          <mesh position={[0, 0.5, 0]} scale={[1, 0.8, 0.8]} geometry={esf(0.16)} material={mat(PANTALON, 0.85)} castShadow />
          <mesh position={[0, 0.68, 0]} scale={[1, 1, 0.82]} geometry={cap(0.175, 0.2)} material={mat(CAMISA, 0.8)} castShadow />
          {/* chaleco naranja abierto */}
          <mesh position={[0, 0.66, 0]} scale={[1.04, 1, 0.86]} geometry={cap(0.18, 0.16)} material={mat(CHALECO, 0.6)} castShadow />
          <mesh position={[0, 0.66, 0.152]} scale={[0.22, 1.6, 0.2]} geometry={esf(0.12)} material={mat(CAMISA, 0.8)} />
          {/* mochila con correas */}
          <mesh position={[0, 0.7, -0.19]} scale={[1.25, 1.5, 0.75]} geometry={esf(0.12)} material={mat(MOCHILA, 0.8)} castShadow />
          {[-1, 1].map((s) => <mesh key={s} position={[s * 0.1, 0.75, 0.12]} rotation-x={0.2} scale={[0.25, 1.7, 0.2]} geometry={esf(0.08)} material={mat(MOCHILA, 0.8)} />)}
          <Brazo lado={1} ang={p.brazoDer} codo={p.codoDer} pulgar={p.pulgar} cinta={p.cinta} mazo={p.mazo} />
          <Brazo lado={-1} ang={[p.brazoIzq[0] + sw * 0.5, p.brazoIzq[1]]} codo={p.codoIzq} />
          <group position={[0, 0.87, 0.01]} rotation={[p.cabeza[0], p.cabeza[1], 0]}>
            <mesh position={[0, 0.02, 0]} geometry={cap(0.06, 0.04)} material={mat(PIEL, 0.55)} />
            <Cabeza />
          </group>
        </group>
      </group>
    </group>
  );
};
