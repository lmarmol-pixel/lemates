import * as THREE from 'three';
// Texturas procedurales (deterministas): ruido de valor con varias octavas
const hash = (x: number, y: number, s: number) => {
  const h = Math.sin(x * 127.1 + y * 311.7 + s * 74.7) * 43758.5453;
  return h - Math.floor(h);
};
const ruido = (x: number, y: number, s: number) => {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const a = hash(xi, yi, s), b = hash(xi + 1, yi, s), c = hash(xi, yi + 1, s), d = hash(xi + 1, yi + 1, s);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
};
export const fbm = (x: number, y: number, s = 0, oct = 4) => {
  let t = 0, amp = 0.5, f = 1;
  for (let i = 0; i < oct; i++) { t += amp * ruido(x * f, y * f, s + i); f *= 2.03; amp *= 0.5; }
  return t / (1 - Math.pow(0.5, oct));
};
const hex = (h: string) => new THREE.Color(h);
// THREE.Color trabaja en lineal: al escribir en el lienzo hay que volver a sRGB
const srgb = (c: THREE.Color): [number, number, number] => { const o = c.clone().convertLinearToSRGB(); return [o.r * 255, o.g * 255, o.b * 255]; };
const mezcla = (a: THREE.Color, b: THREE.Color, t: number) => a.clone().lerp(b, Math.min(1, Math.max(0, t)));
const suave = (a: number, b: number, x: number) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); };

type Pal = {pasto: string; pastoOscuro: string; pastoClaro: string; tierra: string; tierraOscura: string};
// Color del pasto en (x, y) en metros: manchas claras y oscuras + moteado fino
const colorPasto = (P: Pal, x: number, y: number) => {
  const m = fbm(x * 0.18, y * 0.18, 1, 4), fino = fbm(x * 2.2, y * 2.2, 7, 3);
  let c = mezcla(hex(P.pastoOscuro), hex(P.pasto), suave(0.3, 0.5, m));
  c = mezcla(c, hex(P.pastoClaro), suave(0.55, 0.72, m));
  return c.multiplyScalar(0.86 + fino * 0.28);
};
const aTextura = (w: number, h: number, f: (i: number, j: number) => [number, number, number, number]) => {
  const cv = document.createElement('canvas'); cv.width = w; cv.height = h;
  const ctx = cv.getContext('2d')!; const img = ctx.createImageData(w, h);
  for (let j = 0; j < h; j++) for (let i = 0; i < w; i++) {
    const [r, g, b, a] = f(i, j); const k = (j * w + i) * 4;
    img.data[k] = r; img.data[k + 1] = g; img.data[k + 2] = b; img.data[k + 3] = a;
  }
  ctx.putImageData(img, 0, 0);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8;
  return t;
};
// Suelo general: un único lienzo para todo el campo (sin costuras de mosaico)
export const texturaCampo = (P: Pal, tam: number, px: number, orilla: (x: number, z: number) => number) => aTextura(px, px, (i, j) => {
  const x = (i / px - 0.5) * tam, z = (j / px - 0.5) * tam;
  const t = fbm(x * 1.2, z * 1.2, 51, 3);
  const tierra = mezcla(hex(P.tierraOscura), hex(P.tierra), 0.3 + t);
  const c = mezcla(colorPasto(P, x, z), tierra, orilla(x, z));
  return [...srgb(c), 255];
});
// Terreno de obra: tierra apisonada con borde irregular que se funde con el pasto
// (cx, cz, ancho, largo) en metros; el lienzo cubre `tam` metros alrededor de (cx, cz)
export const texturaObra = (P: Pal, cx: number, cz: number, ancho: number, largo: number, tam: number, px: number) =>
  aTextura(px, px, (i, j) => {
    const x = cx + (i / px - 0.5) * tam, z = cz + (j / px - 0.5) * tam;
    // distancia «redondeada» al rectángulo + ruido en el borde
    const dx = Math.max(0, Math.abs(x - cx) - ancho / 2), dz = Math.max(0, Math.abs(z - cz) - largo / 2);
    const d = Math.hypot(dx, dz) - 0.25 + (fbm(x * 0.55, z * 0.55, 21, 4) - 0.5) * 1.6;
    const pasto = colorPasto(P, x, z);
    const t = fbm(x * 1.5, z * 1.5, 31, 4), fino = fbm(x * 7, z * 7, 41, 2);
    let tierra = mezcla(hex(P.tierraOscura), hex(P.tierra), 0.35 + t * 0.9).multiplyScalar(0.92 + fino * 0.16);
    // ribete más oscuro y pisoteado en el borde
    tierra = mezcla(tierra, hex(P.tierraOscura).multiplyScalar(0.85), suave(-0.35, 0.05, d) * 0.6);
    const c = mezcla(tierra, pasto, suave(0.0, 0.35, d));
    // el lienzo se desvanece hacia sus bordes para fundirse con el campo
    const borde = Math.min(i, j, px - 1 - i, px - 1 - j) / (px * 0.08);
    return [...srgb(c), Math.min(1, borde) * 255];
  });
// Degradado del cielo para el fondo
export const texturaCielo = (alto: string, horizonte: string) => {
  const cv = document.createElement('canvas'); cv.width = 4; cv.height = 256;
  const ctx = cv.getContext('2d')!; const g = ctx.createLinearGradient(0, 0, 0, 256);
  g.addColorStop(0, alto); g.addColorStop(0.75, horizonte); g.addColorStop(1, horizonte);
  ctx.fillStyle = g; ctx.fillRect(0, 0, 4, 256);
  const t = new THREE.CanvasTexture(cv); t.colorSpace = THREE.SRGBColorSpace; return t;
};
// Sombra de contacto: mancha radial difusa
export const texturaSombra = () => {
  const cv = document.createElement('canvas'); cv.width = cv.height = 128;
  const ctx = cv.getContext('2d')!; const g = ctx.createRadialGradient(64, 64, 0, 64, 64, 64);
  g.addColorStop(0, 'rgba(0,0,0,0.55)'); g.addColorStop(1, 'rgba(0,0,0,0)');
  ctx.fillStyle = g; ctx.fillRect(0, 0, 128, 128);
  return new THREE.CanvasTexture(cv);
};

// Detalle fino del pasto (mosaico sin costuras): se multiplica sobre el color base
// en coordenadas del mundo, así el suelo se ve nítido incluso a ras de tierra.
const ruidoP = (x: number, y: number, s: number, P: number) => {
  const xi = Math.floor(x), yi = Math.floor(y), xf = x - xi, yf = y - yi;
  const u = xf * xf * (3 - 2 * xf), v = yf * yf * (3 - 2 * yf);
  const m = (k: number) => ((k % P) + P) % P;
  const a = hash(m(xi), m(yi), s), b = hash(m(xi + 1), m(yi), s), c = hash(m(xi), m(yi + 1), s), d = hash(m(xi + 1), m(yi + 1), s);
  return a + (b - a) * u + (c - a) * v + (a - b - c + d) * u * v;
};
export const texturaDetalle = (px = 512) => {
  const cv = document.createElement('canvas'); cv.width = cv.height = px;
  const ctx = cv.getContext('2d')!; const img = ctx.createImageData(px, px);
  for (let j = 0; j < px; j++) for (let i = 0; i < px; i++) {
    let t = 0, amp = 0.5, P = 8;
    for (let o = 0; o < 5; o++) { t += amp * ruidoP(i / px * P, j / px * P, 60 + o, P); P *= 2; amp *= 0.5; }
    // trazos alargados tipo brizna
    const briz = ruidoP(i / px * 128, j / px * 32, 90, 128) * ruidoP(i / px * 32, j / px * 128, 91, 32);
    const g = Math.min(255, Math.max(0, (t / 0.97) * 200 + briz * 90 - 10));
    const k = (j * px + i) * 4; img.data[k] = img.data[k + 1] = img.data[k + 2] = g; img.data[k + 3] = 255;
  }
  ctx.putImageData(img, 0, 0);
  const tx = new THREE.CanvasTexture(cv); tx.wrapS = tx.wrapT = THREE.RepeatWrapping; tx.anisotropy = 8; return tx;
};
// Material de suelo con detalle en coordenadas de mundo
export const materialSuelo = (map: THREE.Texture, det: THREE.Texture, transparente = false) => {
  const m = new THREE.MeshStandardMaterial({map, roughness: 1, transparent: transparente, depthWrite: !transparente});
  m.onBeforeCompile = (sh) => {
    sh.uniforms.tDet = {value: det};
    sh.vertexShader = sh.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vMundo;')
      .replace('#include <begin_vertex>', '#include <begin_vertex>\nvMundo = (modelMatrix * vec4(position, 1.0)).xyz;');
    sh.fragmentShader = sh.fragmentShader.replace('#include <common>', '#include <common>\nvarying vec3 vMundo;\nuniform sampler2D tDet;')
      .replace('#include <map_fragment>', `#include <map_fragment>
        float d1 = texture2D(tDet, vMundo.xz * 0.23).r;
        float d2 = texture2D(tDet, vMundo.xz * 1.1 + 0.37).r;
        diffuseColor.rgb *= 0.72 + 0.56 * (d1 * 0.45 + d2 * 0.55);`);
  };
  return m;
};
