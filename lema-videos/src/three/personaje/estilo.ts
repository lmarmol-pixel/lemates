import * as THREE from 'three';
// Colores del personaje (estilo de los personajes del video del río)
export const PIEL = '#F1B48A', PIEL_OSC = '#DE9470', GORRA = '#25313A', CHALECO = '#EE7A2B', CAMISA = '#2B3940',
  PANTALON = '#2E3B48', BOTA = '#B8692E', MOCHILA = '#28323A', CANAS = '#9A9893', BIGOTE = '#76716B', CINTA = '#F2C230';
const cache = new Map<string, THREE.MeshStandardMaterial>();
// Materiales compartidos (uno por color) para no crear objetos en cada fotograma
export const mat = (c: string, rough = 0.7) => {
  const k = c + rough;
  if (!cache.has(k)) cache.set(k, new THREE.MeshStandardMaterial({color: c, roughness: rough}));
  return cache.get(k)!;
};
const geos = new Map<string, THREE.BufferGeometry>();
export const esf = (r: number) => { const k = 's' + r; if (!geos.has(k)) geos.set(k, new THREE.SphereGeometry(r, 32, 24)); return geos.get(k)!; };
export const cap = (r: number, l: number) => { const k = `c${r}|${l}`; if (!geos.has(k)) geos.set(k, new THREE.CapsuleGeometry(r, l, 8, 24)); return geos.get(k)!; };
