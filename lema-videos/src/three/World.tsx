import * as THREE from 'three';
import {useThree} from '@react-three/fiber';
import {useLayoutEffect, useMemo} from 'react';
import {mergeGeometries} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
import {RoundedBoxGeometry} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {theme} from '../theme';
import {texturaCampo, texturaObra, texturaCielo, texturaDetalle, materialSuelo, fbm} from './texturas';
import {Water} from './Water';
const C = theme.color;
// Generador pseudoaleatorio fijo: la escena es idéntica en cada fotograma
const rnd = (s: number) => { const x = Math.sin(s * 127.1 + 1.3) * 43758.5453; return x - Math.floor(x); };

// Disposición de la escena (metros). El río corre a lo largo del eje x.
export const ESCENA = {
  obra: {cx: 1.5, cz: -2.0, ancho: 4.2, largo: 5.0},
  rio: {z: -8.6, ancho: 6},
};
const dentroObra = (x: number, z: number, m = 0.6) => Math.abs(x - ESCENA.obra.cx) < ESCENA.obra.ancho / 2 + m && Math.abs(z - ESCENA.obra.cz) < ESCENA.obra.largo / 2 + m;
const enRio = (z: number, m = 0) => Math.abs(z - ESCENA.rio.z) < ESCENA.rio.ancho / 2 + m;

// Caché de texturas a nivel de módulo (se calculan una sola vez por pestaña)
let cache: {campo: THREE.Material; obra: THREE.Material; cielo: THREE.Texture} | null = null;
const texturas = () => {
  if (cache) return cache;
  const P = {pasto: C.pasto, pastoOscuro: C.pastoOscuro, pastoClaro: C.pastoClaro, tierra: C.tierra, tierraOscura: C.tierraOscura};
  const o = ESCENA.obra;
  const det = texturaDetalle();
  cache = {
    campo: materialSuelo(texturaCampo(P, 120, 2048, (x, z) => {
      // orillas de tierra clara a ambos lados del río, con borde irregular
      const d = Math.abs(z - ESCENA.rio.z) - ESCENA.rio.ancho / 2 + (fbm(x * 0.7, z * 0.7, 5) - 0.5) * 0.8;
      return d < 1.1 ? 1 - Math.max(0, d - 0.6) / 0.5 : 0;
    }), det),
    obra: materialSuelo(texturaObra(P, o.cx, o.cz, o.ancho, o.largo, 12, 2048), det, true),
    cielo: texturaCielo(C.cieloAlto, C.cielo),
  };
  return cache;
};

// Geometrías en caché: crear una por fotograma agota la memoria de Chrome en renders largos
const geoCache = new Map<number, THREE.SphereGeometry>();
const esfera = (r: number) => {
  const k = Math.round(r * 1000);
  if (!geoCache.has(k)) geoCache.set(k, new THREE.SphereGeometry(k / 1000, 32, 24));
  return geoCache.get(k)!;
};
// Árbol tipo «bola»: copa hecha de esferas suaves
const Arbol: React.FC<{p: [number, number, number]; s: number; colores: readonly string[]; semilla: number; bolas?: number}> = ({p, s, colores, semilla, bolas = 13}) => {
  const copa = useMemo(() => Array.from({length: bolas}, (_, i) => {
    const a = rnd(semilla + i) * Math.PI * 2, r = rnd(semilla + i * 3) * 0.75;
    return {x: Math.cos(a) * r, y: 2.3 + (rnd(semilla + i * 7) - 0.3) * (bolas > 30 ? 1.5 : 1.1), z: Math.sin(a) * r,
      rad: (bolas > 30 ? 0.24 : bolas > 16 ? 0.38 : 0.45) + rnd(semilla + i * 5) * (bolas > 30 ? 0.16 : 0.25), c: colores[Math.floor(rnd(semilla + i * 11) * colores.length)]};
  }), [semilla, bolas, colores]);
  return (
    <group position={p} scale={s}>
      <mesh position={[0, 0.9, 0]} castShadow receiveShadow><cylinderGeometry args={[0.1, 0.17, 1.9, 16]} /><meshStandardMaterial color={C.madera} roughness={0.9} /></mesh>
      {copa.map((b, i) => (
        <mesh key={i} position={[b.x, b.y, b.z]} geometry={esfera(b.rad)} castShadow receiveShadow>
          <meshStandardMaterial color={b.c} roughness={0.85} />
        </mesh>
      ))}
    </group>
  );
};
// Arbusto: una masa compacta de esferas suaves del mismo tono
const Arbusto: React.FC<{p: [number, number, number]; s: number; semilla: number}> = ({p, s, semilla}) => {
  const color = new THREE.Color(C.arbolVerde[semilla % C.arbolVerde.length]).multiplyScalar(0.9 + rnd(semilla + 1) * 0.2);
  return (
    <group position={p} scale={s}>
      {Array.from({length: 4}, (_, i) => {
        const a = (i / 4) * Math.PI * 2 + rnd(semilla) * 3;
        const centro = i === 0;
        return <mesh key={i} position={centro ? [0, 0.32, 0] : [Math.cos(a) * 0.22, 0.2, Math.sin(a) * 0.22]}
          geometry={esfera(centro ? 0.34 : 0.24)} castShadow receiveShadow>
          <meshStandardMaterial color={color} roughness={0.9} />
        </mesh>;
      })}
    </group>
  );
};
// Estaca de madera con punta y franjas roja y blanca
export const Estaca: React.FC<{p: [number, number, number]; alto: number}> = ({p, alto}) => alto <= 0.001 ? null : (
  <group position={p} scale={[1, alto, 1]}>
    <mesh position={[0, 0.33, 0]} castShadow><cylinderGeometry args={[0.045, 0.045, 0.62, 16]} /><meshStandardMaterial color={C.madera} roughness={0.8} /></mesh>
    <mesh position={[0, 0.01, 0]} rotation-x={Math.PI}><coneGeometry args={[0.045, 0.06, 16]} /><meshStandardMaterial color={C.madera} /></mesh>
    {[0, 1, 2].map((k) => (
      <mesh key={k} position={[0, 0.48 + k * 0.08, 0]} castShadow><cylinderGeometry args={[0.048, 0.048, 0.08, 16]} />
        <meshStandardMaterial color={k % 2 ? '#F4F1E8' : C.rojoEstaca} roughness={0.6} /></mesh>
    ))}
  </group>
);

export const World: React.FC<React.PropsWithChildren<{cam: THREE.PerspectiveCamera; t: number}>> = ({cam, t, children}) => {
  const {set, scene, gl} = useThree();
  const tx = texturas();
  useLayoutEffect(() => { set({camera: cam}); }, [cam, set]);
  useLayoutEffect(() => {
    scene.background = tx.cielo;
    scene.fog = new THREE.Fog(C.cielo, 22, 85);
    gl.shadowMap.type = THREE.PCFSoftShadowMap;
    gl.toneMapping = THREE.ACESFilmicToneMapping; gl.toneMappingExposure = 1.05;
  }, [scene, gl, tx]);

  // Decorado disperso: arbustos, piedras y matas de pasto (fuera de la obra y del río)
  const deco = useMemo(() => {
    const arbustos: {x: number; z: number; s: number}[] = [], piedras: {x: number; z: number; s: number}[] = [];
    for (let i = 0; arbustos.length < 90 && i < 4000; i++) {
      const cerca = i % 3 !== 0;
      const a = rnd(i) * Math.PI * 2, r = cerca ? 3.4 + rnd(i + 500) * 3 : 6 + rnd(i + 500) * 16;
      const x = 1.5 + Math.cos(a) * r, z = -2 + Math.sin(a) * r;
      if (dentroObra(x, z, 0.9) || enRio(z, 1.2) || Math.hypot(x + 1.9, z - 0.9) < 1.8 || Math.hypot(x - 5.3, z - 0.4) < 1.4
        || (x > -1.8 && x < 5 && z > 0.6 && z < 1.6) || (x > -0.5 && x < 4 && z > 4.5 && z < 9)) continue;
      arbustos.push({x, z, s: 0.7 + rnd(i + 9) * 0.6});
    }
    for (let i = 0; i < 60; i++) {
      // piedras grises redondeadas, sobre todo en las orillas
      const lado = rnd(i + 70) > 0.5 ? 1 : -1;
      const x = -14 + rnd(i + 80) * 30, z = ESCENA.rio.z + lado * (ESCENA.rio.ancho / 2 + 0.2 + rnd(i + 90) * 1.2);
      piedras.push({x, z, s: 0.12 + rnd(i + 99) * 0.25});
    }
    for (let i = 0; i < 18; i++) {
      const x = -6 + rnd(i + 300) * 14, z = -5 + rnd(i + 310) * 9;
      if (!dentroObra(x, z, 0.2) && Math.hypot(x - 1.4, z + 1.9) < 7) piedras.push({x, z, s: 0.08 + rnd(i + 320) * 0.14});
    }
    return {arbustos, piedras};
  }, []);
  const matas = useMemo(() => {
    // geometría de una mata: 4 hojas finas inclinadas
    const hojas = Array.from({length: 4}, (_, k) => {
      const g = new THREE.ConeGeometry(0.018, 0.22, 4); g.translate(0, 0.11, 0);
      g.rotateZ((k - 1.5) * 0.25); g.rotateY(k * 1.4); return g;
    });
    const geo = mergeGeometries(hojas)!;
    const pos: THREE.Matrix4[] = [], col: THREE.Color[] = [];
    for (let i = 0; pos.length < 3500 && i < 20000; i++) {
      const x = -12 + rnd(i * 1.7) * 26, z = -26 + rnd(i * 2.3 + 5) * 34;
      if (dentroObra(x, z, 0.3) || enRio(z, 0.4)) continue;
      const s = 0.45 + rnd(i + 3) * 0.6;
      pos.push(new THREE.Matrix4().compose(new THREE.Vector3(x, 0, z), new THREE.Quaternion().setFromAxisAngle(new THREE.Vector3(0, 1, 0), rnd(i) * 6), new THREE.Vector3(s, s, s)));
      col.push(new THREE.Color(C.pastoOscuro).lerp(new THREE.Color(C.pastoClaro), rnd(i + 11)));
    }
    const m = new THREE.InstancedMesh(geo, new THREE.MeshStandardMaterial({roughness: 1}), pos.length);
    pos.forEach((p, i) => { m.setMatrixAt(i, p); m.setColorAt(i, col[i]); });
    m.receiveShadow = true;
    return m;
  }, []);
  const bloque = useMemo(() => new RoundedBoxGeometry(0.4, 0.2, 0.2, 3, 0.025), []);

  return (
    <>
      <hemisphereLight args={['#EAF2EC', '#78805A', 0.9]} />
      <directionalLight position={[-9, 12, 7]} intensity={2.3} color="#FFEFD6" castShadow
        shadow-mapSize={[4096, 4096]} shadow-camera-left={-18} shadow-camera-right={18} shadow-camera-top={18} shadow-camera-bottom={-18}
        shadow-camera-far={60} shadow-bias={-0.0004} shadow-normalBias={0.02} shadow-radius={6} />
      {/* campo de pasto con manchas y orillas */}
      <mesh rotation-x={-Math.PI / 2} receiveShadow material={tx.campo}><planeGeometry args={[120, 120]} /></mesh>
      {/* tierra apisonada de la obra, fundida con el pasto */}
      <mesh rotation-x={-Math.PI / 2} position={[ESCENA.obra.cx, 0.004, ESCENA.obra.cz]} receiveShadow material={tx.obra}><planeGeometry args={[12, 12]} /></mesh>
      <Water t={t} pos={[0, 0.03, ESCENA.rio.z]} ancho={ESCENA.rio.ancho} largo={140} />
      {/* montañas suaves al fondo */}
      {[[-30, -70, 22, 16], [-6, -78, 26, 20], [20, -72, 20, 14], [42, -80, 26, 18], [-50, -82, 24, 15]].map(([x, z, r, h], i) => (
        <mesh key={i} position={[x, -2, z]} scale={[1, h / r, 0.7]}><sphereGeometry args={[r, 48, 24, 0, Math.PI * 2, 0, Math.PI / 2]} />
          <meshStandardMaterial color={C.montana} roughness={1} /></mesh>
      ))}
      {/* árbol protagonista otoñal en la otra orilla y árboles verdes */}
      <Arbol p={[-0.8, 0, -14.2]} s={1.9} colores={C.arbolOtono} semilla={3} bolas={70} />
      {[[-6, -15], [4, -16], [8, -13.5], [-11, -14], [13, -17], [-3.5, -19], [1.5, -21], [-8, -20], [10, -20], [12, -3], [-11, 1], [14, 5]].map(([x, z], i) => (
        <Arbol key={i} p={[x, 0, z]} s={1.1 + rnd(i) * 0.6} colores={C.arbolVerde} semilla={20 + i * 13} />
      ))}
      {deco.arbustos.map((a, i) => <Arbusto key={i} p={[a.x, 0, a.z]} s={a.s} semilla={i * 7 + 1} />)}
      {deco.piedras.map((p, i) => (
        <mesh key={i} position={[p.x, p.s * 0.35, p.z]} scale={[1, 0.6, 0.8]} rotation-y={rnd(i) * 3} geometry={esfera(p.s)} castShadow receiveShadow>
          <meshStandardMaterial color={new THREE.Color('#8F918A').multiplyScalar(0.85 + rnd(i + 4) * 0.3)} roughness={0.85} />
        </mesh>
      ))}
      <primitive object={matas} />
      {/* pila de bloques de concreto (utilería de obra) */}
      {Array.from({length: 11}, (_, i) => {
        const fila = i < 5 ? 0 : i < 9 ? 1 : 2, k = i < 5 ? i : i < 9 ? i - 5 : i - 9;
        return <mesh key={i} geometry={bloque} position={[4.7 + k * 0.42 + fila * 0.21, 0.1 + fila * 0.2, 0.4]} castShadow receiveShadow>
          <meshStandardMaterial color="#B7B3A8" roughness={0.95} /></mesh>;
      })}
      {children}
    </>
  );
};
