import * as THREE from 'three';
import {interpolate, Easing} from 'remotion';
import {theme} from '../theme';
export type Clave = {f: number; pos: [number, number, number]; mira: [number, number, number]; fov?: number};
// Cámara por keyframes: entre claves se interpola con ease-in-out; la misma cámara
// sirve para el render 3D y para proyectar la capa geométrica (así no se «desliza»).
export const camaraEn = (f: number, claves: Clave[]) => {
  const ease = Easing.inOut(Easing.cubic);
  const fs = claves.map((c) => c.f);
  const comp = (sel: (c: Clave) => number) =>
    interpolate(f, fs, claves.map(sel), {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: ease});
  const cam = new THREE.PerspectiveCamera(comp((c) => c.fov ?? 40), theme.lienzo.ancho / theme.lienzo.alto, 0.1, 400);
  cam.position.set(comp((c) => c.pos[0]), comp((c) => c.pos[1]), comp((c) => c.pos[2]));
  cam.lookAt(comp((c) => c.mira[0]), comp((c) => c.mira[1]), comp((c) => c.mira[2]));
  cam.updateMatrixWorld();
  cam.updateProjectionMatrix();
  return cam;
};
// Punto 3D del terreno -> píxel de pantalla
export const proyectar = (cam: THREE.Camera, p: [number, number, number]) => {
  const v = new THREE.Vector3(...p).project(cam);
  return {x: (v.x + 1) / 2 * theme.lienzo.ancho, y: (1 - v.y) / 2 * theme.lienzo.alto};
};
