import {mat, esf, PIEL, PIEL_OSC, GORRA, CANAS, BIGOTE} from './estilo';
// Cabeza caricaturesca grande: nariz grande, bigote canoso, cejas, orejas y gorra con visera.
// Origen en la base del cuello; mide ~0.55 m de alto.
export const Cabeza: React.FC<{parpadeo?: number}> = ({parpadeo = 1}) => (
  <group>
    <mesh position={[0, 0.27, 0]} scale={[1, 1.06, 0.96]} geometry={esf(0.25)} material={mat(PIEL, 0.55)} castShadow />
    {/* orejas */}
    {[-1, 1].map((s) => <mesh key={s} position={[s * 0.245, 0.25, -0.01]} scale={[0.5, 1, 0.8]} geometry={esf(0.06)} material={mat(PIEL_OSC, 0.6)} />)}
    {/* nariz grande */}
    <mesh position={[0, 0.23, 0.245]} scale={[1, 0.95, 1.15]} geometry={esf(0.068)} material={mat(PIEL_OSC, 0.5)} castShadow />
    {/* ojos con pupila */}
    {[-1, 1].map((s) => (
      <group key={s} position={[s * 0.085, 0.31, 0.205]}>
        <mesh scale={[1, parpadeo, 0.7]} geometry={esf(0.047)} material={mat('#FBF8F2', 0.3)} />
        <mesh position={[0, -0.004, 0.034]} scale={[1, parpadeo, 0.6]} geometry={esf(0.025)} material={mat('#2A1E18', 0.3)} />
      </group>
    ))}
    {/* cejas */}
    {[-1, 1].map((s) => <mesh key={s} position={[s * 0.088, 0.37, 0.215]} rotation-z={s * -0.15} scale={[1.9, 0.5, 0.6]} geometry={esf(0.03)} material={mat(BIGOTE, 0.8)} />)}
    {/* bigote */}
    {[-1, 1].map((s) => <mesh key={s} position={[s * 0.055, 0.165, 0.235]} rotation-z={s * 0.35} scale={[1.5, 0.6, 0.7]} geometry={esf(0.045)} material={mat(BIGOTE, 0.9)} castShadow />)}
    {/* boca */}
    <mesh position={[0, 0.115, 0.225]} scale={[1.4, 0.45, 0.5]} geometry={esf(0.025)} material={mat('#7A3A30', 0.6)} />
    {/* canas a los lados y atrás */}
    {[-1, 1].map((s) => <mesh key={s} position={[s * 0.2, 0.3, -0.06]} scale={[0.6, 0.9, 1.1]} geometry={esf(0.1)} material={mat(CANAS, 0.9)} />)}
    <mesh position={[0, 0.3, -0.13]} scale={[1.6, 0.9, 0.7]} geometry={esf(0.13)} material={mat(CANAS, 0.9)} />
    {/* gorra: copa + visera */}
    <mesh position={[0, 0.36, -0.01]} scale={[1.04, 0.72, 1.04]} material={mat(GORRA, 0.65)} castShadow>
      <sphereGeometry args={[0.255, 32, 16, 0, Math.PI * 2, 0, Math.PI / 2]} />
    </mesh>
    <mesh position={[0, 0.375, 0.22]} rotation-x={0.12} scale={[1, 1, 0.75]} material={mat(GORRA, 0.65)} castShadow>
      <cylinderGeometry args={[0.16, 0.16, 0.025, 32, 1, false, -Math.PI / 2, Math.PI]} />
    </mesh>
    <mesh position={[0, 0.535, -0.01]} geometry={esf(0.022)} material={mat(GORRA, 0.65)} />
  </group>
);
