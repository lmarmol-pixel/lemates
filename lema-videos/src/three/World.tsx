import * as THREE from 'three';
import {useThree} from '@react-three/fiber';
import {useLayoutEffect, useMemo} from 'react';
import {theme} from '../theme';
const C = theme.color;
// Generador pseudoaleatorio fijo: la escena es idéntica en cada fotograma
const rnd = (s: number) => { const x = Math.sin(s * 127.1) * 43758.5453; return x - Math.floor(x); };

// Árbol tipo «bola»
const Arbol: React.FC<{p: [number, number, number]; s: number; colores: readonly string[]}> = ({p, s, colores}) => (
  <group position={p} scale={s}>
    <mesh position={[0, 0.9, 0]} castShadow><cylinderGeometry args={[0.12, 0.18, 1.8, 8]} /><meshStandardMaterial color={C.madera} /></mesh>
    {[[0, 2.2, 0, 1], [0.6, 1.9, 0.2, 0.7], [-0.55, 1.95, -0.1, 0.72], [0.1, 2.7, -0.2, 0.7]].map(([x, y, z, r], i) => (
      <mesh key={i} position={[x, y, z]} castShadow><icosahedronGeometry args={[r, 2]} />
        <meshStandardMaterial color={colores[i % colores.length]} flatShading roughness={0.9} /></mesh>
    ))}
  </group>
);
// Estaca de madera con franja roja y blanca
export const Estaca: React.FC<{p: [number, number, number]; alto: number}> = ({p, alto}) => alto <= 0.001 ? null : (
  <group position={p} scale={[1, alto, 1]}>
    <mesh position={[0, 0.35, 0]} castShadow><cylinderGeometry args={[0.05, 0.05, 0.7, 10]} /><meshStandardMaterial color={C.madera} /></mesh>
    <mesh position={[0, 0.62, 0]}><cylinderGeometry args={[0.052, 0.052, 0.1, 10]} /><meshStandardMaterial color={C.rojoEstaca} /></mesh>
    <mesh position={[0, 0.52, 0]}><cylinderGeometry args={[0.052, 0.052, 0.1, 10]} /><meshStandardMaterial color="#fff" /></mesh>
  </group>
);

export const World: React.FC<React.PropsWithChildren<{cam: THREE.PerspectiveCamera}>> = ({cam, children}: React.PropsWithChildren<{cam: THREE.PerspectiveCamera}>) => {
  const {set, scene} = useThree();
  useLayoutEffect(() => { set({camera: cam}); }, [cam, set]);
  useLayoutEffect(() => { scene.background = new THREE.Color(C.cielo); scene.fog = new THREE.Fog(C.cielo, 25, 70); }, [scene]);
  // Matorrales y piedras repartidos alrededor de la obra
  const deco = useMemo(() => Array.from({length: 110}, (_, i) => {
    const a = rnd(i) * Math.PI * 2, r = 3.6 + rnd(i + 99) * 14;
    return {x: 1.5 + Math.cos(a) * r, z: -2 + Math.sin(a) * r, s: 0.3 + rnd(i + 7) * 0.5, piedra: rnd(i + 3) > 0.7, c: i % 3};
  }), []);
  return (
    <>
      <hemisphereLight args={['#FFF4DA', '#6E7A3A', 0.9]} />
      <directionalLight position={[-8, 12, 6]} intensity={1.6} color="#FFE2B0" castShadow
        shadow-mapSize={[2048, 2048]} shadow-camera-left={-15} shadow-camera-right={15} shadow-camera-top={15} shadow-camera-bottom={-15} />
      {/* pasto */}
      <mesh rotation-x={-Math.PI / 2} receiveShadow><planeGeometry args={[200, 200]} /><meshStandardMaterial color={C.pasto} roughness={1} /></mesh>
      {deco.slice(0, 40).map((d, i) => (
        <mesh key={'m' + i} rotation-x={-Math.PI / 2} position={[d.x * 0.8 + 0.3, 0.005, d.z * 0.8 - 0.4]} receiveShadow>
          <circleGeometry args={[0.8 + d.s * 2, 12]} /><meshStandardMaterial color={i % 2 ? '#8C9450' : '#A8AA66'} roughness={1} /></mesh>
      ))}
      {/* solar de tierra donde va la obra */}
      <mesh rotation-x={-Math.PI / 2} position={[1.6, 0.01, -2.1]} receiveShadow><planeGeometry args={[4.6, 5.6]} /><meshStandardMaterial color={C.tierra} roughness={1} /></mesh>
      {/* arroyo lejano y montañas */}
      <mesh rotation-x={-Math.PI / 2} position={[0, 0.02, -24]}><planeGeometry args={[120, 5]} /><meshStandardMaterial color={C.agua} roughness={0.3} /></mesh>
      {[[-20, -55, 14], [0, -60, 18], [22, -52, 13], [40, -58, 16]].map(([x, z, h], i) => (
        <mesh key={i} position={[x, h / 2 - 1, z]}><coneGeometry args={[h * 0.9, h, 7]} /><meshStandardMaterial color={C.montana} flatShading /></mesh>
      ))}
      {/* árbol protagonista otoñal y árboles verdes */}
      <Arbol p={[-2.2, 0, -7.5]} s={1.7} colores={C.arbolOtono} />
      {[[6, -9], [9, -4], [-6, -3], [-5, 3], [8, 4], [3, -13], [-9, -12]].map(([x, z], i) => (
        <Arbol key={i} p={[x, 0, z]} s={1 + rnd(i) * 0.6} colores={C.arbolVerde} />
      ))}
      {deco.map((d, i) => (
        <mesh key={i} position={[d.x, d.s * 0.4, d.z]} scale={[d.s, d.s * 0.75, d.s]} castShadow receiveShadow>
          <icosahedronGeometry args={[0.6, 1]} />
          <meshStandardMaterial color={d.piedra ? '#9A9C95' : C.arbolVerde[d.c]} flatShading />
        </mesh>
      ))}
      {/* pila de bloques (utilería de obra) */}
      {Array.from({length: 9}, (_, i) => (
        <mesh key={i} position={[4.6 + (i % 3) * 0.42, 0.13 + Math.floor(i / 3) * 0.22, 0.6]} castShadow receiveShadow>
          <boxGeometry args={[0.4, 0.2, 0.2]} /><meshStandardMaterial color="#B9B6AC" />
        </mesh>
      ))}
      {children}
    </>
  );
};
