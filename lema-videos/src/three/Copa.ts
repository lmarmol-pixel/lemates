import * as THREE from 'three';
import {mergeVertices} from 'three/examples/jsm/utils/BufferGeometryUtils.js';
// Copa de árbol / arbusto: UNA sola malla suave con bultos (ruido) y color variable por vértice
const h3 = (x: number, y: number, z: number, s: number) => { const v = Math.sin(x * 127.1 + y * 311.7 + z * 74.7 + s * 19.3) * 43758.5453; return v - Math.floor(v); };
const n3 = (x: number, y: number, z: number, s: number) => {
  const xi = Math.floor(x), yi = Math.floor(y), zi = Math.floor(z);
  const f = (t: number) => t * t * (3 - 2 * t);
  const u = f(x - xi), v = f(y - yi), w = f(z - zi);
  const L = (a: number, b: number, t: number) => a + (b - a) * t;
  const c = (dx: number, dy: number, dz: number) => h3(xi + dx, yi + dy, zi + dz, s);
  return L(L(L(c(0, 0, 0), c(1, 0, 0), u), L(c(0, 1, 0), c(1, 1, 0), u), v), L(L(c(0, 0, 1), c(1, 0, 1), u), L(c(0, 1, 1), c(1, 1, 1), u), v), w);
};
const cache = new Map<string, THREE.BufferGeometry>();
export const geoCopa = (semilla: number, colores: readonly string[], bulto = 0.17, freq = 1.7) => {
  const k = `${semilla}|${colores.join()}|${bulto}|${freq}`;
  if (cache.has(k)) return cache.get(k)!;
  let g: THREE.BufferGeometry = new THREE.SphereGeometry(1, 96, 64);
  g.deleteAttribute('uv'); g.deleteAttribute('normal');
  g = mergeVertices(g);
  const pos = g.attributes.position as THREE.BufferAttribute;
  const cols = new Float32Array(pos.count * 3);
  const pal = colores.map((c) => new THREE.Color(c));
  const tmp = new THREE.Color();
  for (let i = 0; i < pos.count; i++) {
    const x = pos.getX(i), y = pos.getY(i), z = pos.getZ(i);
    // bultos grandes redondeados + uno más fino
    const b = n3(x * freq, y * freq, z * freq, semilla) * 0.75 + n3(x * freq * 2.3, y * freq * 2.3, z * freq * 2.3, semilla + 5) * 0.25;
    const r = 1 + (b - 0.5) * 2 * bulto;
    pos.setXYZ(i, x * r, y * r * 0.92, z * r);
    // color: mezcla suave entre tonos de la paleta + más claro arriba
    const m = n3(x * 1.6 + 7, y * 1.6, z * 1.6, semilla + 9) * (pal.length - 1);
    const i0 = Math.floor(m), t = m - i0;
    tmp.copy(pal[i0]).lerp(pal[Math.min(pal.length - 1, i0 + 1)], t * t * (3 - 2 * t));
    tmp.multiplyScalar(0.9 + 0.22 * (y * 0.5 + 0.5) * (0.7 + b * 0.3));
    cols[i * 3] = tmp.r; cols[i * 3 + 1] = tmp.g; cols[i * 3 + 2] = tmp.b;
  }
  g.setAttribute('color', new THREE.BufferAttribute(cols, 3));
  g.computeVertexNormals();
  cache.set(k, g);
  return g;
};
