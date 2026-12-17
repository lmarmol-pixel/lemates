import * as THREE from 'three';
import {useLayoutEffect, useMemo, useRef, useState, useEffect} from 'react';
import {delayRender, continueRender, cancelRender, staticFile} from 'remotion';
import {GLTFLoader, GLTF} from 'three/examples/jsm/loaders/GLTFLoader.js';
import * as SkeletonUtils from 'three/examples/jsm/utils/SkeletonUtils.js';
import {mat, esf, cap, CHALECO, CAMISA, MOCHILA, PANTALON} from './estilo';
import {Cabeza} from './Cabeza';
// OPCIÓN B: esqueleto y animaciones de Mixamo (Xbot, del repositorio de three.js),
// recoloreado, con la cabeza original encogida y la cabeza caricaturesca, chaleco y mochila montados en los huesos.
const promesas = new Map<string, Promise<GLTF>>();
const cargar = (url: string) => {
  if (!promesas.has(url)) promesas.set(url, new GLTFLoader().loadAsync(url));
  return promesas.get(url)!;
};
export const CuerpoB: React.FC<{anim: 'idle' | 'walk'; tiempo: number}> = ({anim, tiempo}) => {
  const [gltf, setGltf] = useState<GLTF | null>(null);
  const [h] = useState(() => delayRender('Xbot'));
  useEffect(() => { cargar(staticFile('models/Xbot.glb')).then((g) => { setGltf(g); continueRender(h); }).catch(cancelRender); }, [h]);
  const datos = useMemo(() => {
    if (!gltf) return null;
    const raiz = SkeletonUtils.clone(gltf.scene) as THREE.Group;
    raiz.traverse((o) => {
      const m = o as THREE.SkinnedMesh;
      if (m.isMesh) {
        m.castShadow = true;
        // superficies del maniquí -> ropa de trabajo; articulaciones -> guantes/pantalón oscuro
        m.material = (m.material as THREE.Material).name.includes('Joints') ? mat(PANTALON, 0.85) : mat(CAMISA, 0.8);
      }
    });
    const hueso = (n: string) => raiz.getObjectByName(n) as THREE.Bone;
    const mixer = new THREE.AnimationMixer(raiz);
    const acciones = Object.fromEntries(gltf.animations.map((a) => [a.name, mixer.clipAction(a)]));
    return {raiz, mixer, acciones, cabeza: hueso('mixamorigHead'), pecho: hueso('mixamorigSpine2')};
  }, [gltf]);
  const gCabeza = useRef<THREE.Group>(null), gPecho = useRef<THREE.Group>(null);
  useLayoutEffect(() => {
    if (!datos) return;
    const {mixer, acciones, raiz} = datos;
    mixer.stopAllAction();
    acciones[anim].play();
    mixer.setTime(tiempo);
    datos.cabeza.scale.setScalar(0.001); // escondemos la cabeza del maniquí
    // actualizar desde la raíz de la escena para que las matrices de los huesos estén al día
    let top: THREE.Object3D = raiz; while (top.parent) top = top.parent;
    top.updateMatrixWorld(true);
    // los accesorios siguen la posición/rotación del hueso (sin heredar su escala)
    const colocar = (g: THREE.Group | null, b: THREE.Bone) => {
      if (!g) return;
      const p = new THREE.Vector3(), q = new THREE.Quaternion(), s = new THREE.Vector3();
      b.matrixWorld.decompose(p, q, s);
      const inv = g.parent!.matrixWorld.clone().invert();
      const m = new THREE.Matrix4().compose(p, q, new THREE.Vector3(1, 1, 1)).premultiply(inv);
      m.decompose(g.position, g.quaternion, g.scale);
    };
    colocar(gCabeza.current, datos.cabeza);
    colocar(gPecho.current, datos.pecho);
  });
  if (!datos) return null;
  return (
    <group>
      <group scale={0.68}><primitive object={datos.raiz} /></group>
      {/* el grupo de accesorios vive fuera de la escala del maniquí */}
      <group ref={gCabeza}><group position={[0, -0.04, 0.02]} scale={0.95}><Cabeza /></group></group>
      <group ref={gPecho}>
        <group position={[0, -0.05, 0.0]}>
          <mesh scale={[1.12, 1.05, 0.95]} geometry={cap(0.14, 0.16)} material={mat(CHALECO, 0.6)} castShadow />
          <mesh position={[0, 0.02, -0.17]} scale={[1.2, 1.4, 0.7]} geometry={esf(0.12)} material={mat(MOCHILA, 0.8)} castShadow />
        </group>
      </group>
    </group>
  );
};
