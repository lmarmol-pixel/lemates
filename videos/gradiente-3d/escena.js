// «¿Qué es el gradiente?» · estilo Plató claro (videos/estilos/plato-claro.md)
// Una montaña de bloques biselados z = f(x, y) flota en plató gris perla y gira sin parar.
// Cada ~2,3 s un golpe: la montaña da un giro seco y una tarjeta se voltea con el mensaje siguiente.
// Aparecen la bolita, la flecha del gradiente, las flechas en todos los puntos y su tamaño;
// la bolita sube a la cima saltando de bloque en bloque siguiendo las flechas.
export const ajustes = {
  duracion: 13.5, formato: '9:16', fps: 25,
  post: {
    tonemap: 'neutro', exposicion: 0.95,
    bloom: { fuerza: 0.06, umbral: 2.5 },
    ao: { fuerza: 1, radio: 0.3 },
    dof: { apertura: 0.28 },
    grano: 0.02, vineta: 0.16, aberracion: 0.3,
    grado: { contraste: 1.03, saturacion: 1.0, temperatura: 0.02, sombras: '#3a4250', luces: '#fff4e8', mezcla: 0.06 },
  },
};

// Paleta cerrada: gris perla + colores planos + acento ámbar
const PERLA = '#cfccc8', PERLA_OSC = '#a9a6a2';
const TINTA = '#2f3e55', PIZARRA = '#5d6782', BOSQUE = '#2f5a4c', MELOCOTON = '#e9a48d', FRAMBUESA = '#b84a4f', CREMA = '#eeeae4';
const ACENTO = '#ffc65c', BLANCO = '#fbf8f3';

// Golpes: momento en que termina cada uno (el mensaje k queda de frente)
const LLEGA = [0, 2.3, 4.6, 6.9, 9.2, 11.5];
const GOLPE = 0.55;

export async function crear(THREE, ctx) {
  for (const [fam, archivo] of [['KMath', 'KaTeX_Math-Italic.woff2'], ['KMain', 'KaTeX_Main-Regular.woff2']]) {
    try { const f = new FontFace(fam, `url(/escena/${archivo})`); await f.load(); document.fonts.add(f); } catch (e) { console.warn('fuente', fam, e); }
  }

  ctx.fondo({ tipo: 'radial', centro: '#dcd9d5', medio: PERLA, borde: PERLA_OSC, y: 0.5, radio: 0.9 });
  ctx.luces.estudio({ intensidad: 1.25, direccion: [-3, 8, 5], ambiente: 0.32, relleno: 0.32, contra: 0.6 });
  ctx.entornoEstudio({ paneles: [
    { pos: [-5, 5, 6], tam: [5, 4], color: '#ffffff', fuerza: 0.9 },
    { pos: [6, 2, 3], tam: [1, 8], color: '#ffffff', fuerza: 0.7 },
  ] });

  const plastico = (c, extra = {}) => ctx.mat.plastico(c, { roughness: 0.36, clearcoat: 0.35, clearcoatRoughness: 0.3, ...extra });

  // ---------- La montaña: rejilla de bloques con altura f(x, y) ----------
  const N = 4, PASO = 0.42, LADO = 0.39;                  // 9×9 bloques
  const f = (x, z) => Math.exp(-(x * x + z * z) / 1.5);
  const ALTO = 2.1, BASE = 0.12;
  const grad = (x, z) => { const v = f(x, z) * ALTO; return [-(2 * x / 1.5) * v, -(2 * z / 1.5) * v]; }; // ∇ de la altura
  const BANDAS = [TINTA, PIZARRA, BOSQUE, MELOCOTON, FRAMBUESA];
  const montana = new THREE.Group();
  const bloques = [];
  for (let i = -N; i <= N; i++) for (let j = -N; j <= N; j++) {
    const x = i * PASO, z = j * PASO;
    const h = BASE + ALTO * f(x, z);
    const banda = Math.min(BANDAS.length - 1, Math.floor(f(x, z) * BANDAS.length * 0.999));
    const m = ctx.caja(LADO, h, LADO, plastico(BANDAS[banda]), 0.05);
    m.geometry.translate(0, h / 2, 0);                    // crece desde el suelo
    m.position.set(x, 0, z);
    montana.add(m);
    bloques.push({ m, i, j, x, z, h, d: Math.hypot(i, j) });
  }
  const placa = ctx.caja(PASO * 9 + 0.18, 0.16, PASO * 9 + 0.18, plastico(CREMA), 0.06);
  placa.position.y = -0.09;
  montana.add(placa);
  const altura = (i, j) => BASE + ALTO * f(i * PASO, j * PASO);

  // ---------- Flechas del gradiente ----------
  const flechaMat = plastico(ACENTO, { roughness: 0.3 });
  const hacerFlecha = () => {
    const g = new THREE.Group();
    const cuerpo = ctx.cilindro(0.055, 0.055, 1, flechaMat); cuerpo.rotation.z = -Math.PI / 2;
    const punta = ctx.cono(0.14, 0.3, flechaMat); punta.rotation.z = -Math.PI / 2;
    const ejeC = new THREE.Group(); ejeC.add(cuerpo);
    g.add(ejeC, punta);
    g.userData = { ejeC, punta };
    return g;
  };
  // estira el cuerpo a una longitud L (la punta siempre del mismo tamaño)
  const largo = (fl, L) => { const { ejeC, punta } = fl.userData; ejeC.scale.set(L, 1, 1); ejeC.position.x = L / 2; punta.position.x = L + 0.15; };
  // coloca una flecha sobre la ladera en (x, z), apuntando cuesta arriba e inclinada como el terreno
  const hs = (x, z) => BASE + ALTO * f(x, z);
  const apuntar = (fl, x, z, L) => {
    largo(fl, L);
    const [gx, gz] = grad(x, z); const n = Math.hypot(gx, gz) || 1;
    const dx = gx / n, dz = gz / n, lejos = L + 0.55;
    const pitch = Math.atan2(Math.max(0, hs(x + dx * lejos, z + dz * lejos) - hs(x, z)), lejos);
    fl.position.set(x, hs(x, z) + 0.2, z);
    fl.rotation.order = 'YZX';
    fl.rotation.set(0, Math.atan2(-gz, gx), pitch);
  };
  const flechas = [];
  let gmax = 0;
  for (const b of bloques) gmax = Math.max(gmax, Math.hypot(...grad(b.x, b.z)));
  for (const b of bloques) {
    const par = b.i % 2 === 0 && b.j % 2 === 0 && b.d >= 2, anillo = (Math.abs(b.i) === 3 && Math.abs(b.j) === 1) || (Math.abs(b.i) === 1 && Math.abs(b.j) === 3);
    if (!par && !anillo) continue;
    const [gx, gz] = grad(b.x, b.z);
    const n = Math.hypot(gx, gz);
    if (n < 0.02) continue;
    const fl = hacerFlecha();
    fl.scale.setScalar(0.0001);
    montana.add(fl);
    flechas.push({ fl, b, n: n / gmax, orden: b.d });
  }
  flechas.sort((a, b) => b.orden - a.orden);

  // ---------- La bolita y su flecha ----------
  const bola = ctx.esfera(0.19, ctx.mat.plastico(BLANCO, { roughness: 0.25, clearcoat: 0.6 }));
  montana.add(bola);
  const CAMINO = [[-3, 0], [-2, 0], [-1, 0], [0, 0]];        // sube siguiendo el gradiente
  const SALTOS = [8.0, 10.2, 12.3];
  const flechaBola = hacerFlecha();
  montana.add(flechaBola);

  ctx.escena.add(montana);
  ctx.sombraContacto([0, -1.55, 0], { radio: 2.4, opacidad: 0.14 });

  // ---------- La tarjeta que se voltea (texto impreso en ella) ----------
  const W = 2048, H = 1024;
  const centrar = (g, piezas, x, y) => {
    let w = 0; for (const p of piezas) { g.font = p[1]; w += g.measureText(p[0]).width; }
    let cx = x - w / 2; g.textAlign = 'left'; g.textBaseline = 'alphabetic';
    for (const p of piezas) { g.font = p[1]; g.fillStyle = p[2]; g.fillText(p[0], cx, y); cx += g.measureText(p[0]).width; }
  };
  const versal = (g, txt, y, color, tam) => {
    g.font = `700 ${tam}px Inter`; g.fillStyle = color; g.textAlign = 'center'; g.textBaseline = 'alphabetic';
    if ('letterSpacing' in g) g.letterSpacing = `${Math.round(tam * 0.12)}px`;
    g.fillText(txt, W / 2, y);
    if ('letterSpacing' in g) g.letterSpacing = '0px';
  };
  const marca = (g, c) => { g.font = '400 54px "Archivo Black"'; g.fillStyle = c; g.globalAlpha = 0.45; g.textAlign = 'right'; g.textBaseline = 'alphabetic'; g.fillText('LeMates', W - 90, H - 80); g.globalAlpha = 1; };
  const fondo = (g, c, lineas) => {
    g.fillStyle = c; g.fillRect(0, 0, W, H);
    g.globalAlpha = 0.08; g.strokeStyle = lineas; g.lineWidth = 4;
    for (let r = 120; r < 1600; r += 80) { g.beginPath(); g.ellipse(W * 0.86, H * 0.12, r * 1.3, r, 0.3, 0, Math.PI * 2); g.stroke(); }
    g.globalAlpha = 1;
  };
  const math = (tam, partes, color) => partes.map(([t, fam]) => [t, `${tam}px ${fam}`, color]);
  const MENSAJES = [
    (g) => { fondo(g, TINTA, BLANCO); versal(g, '¿QUÉ ES EL', 250, '#cfd8e8', 84);
      centrar(g, math(300, [['∇', 'KMain'], ['f', 'KMath']], BLANCO), W / 2, 600);
      g.font = '400 150px "Archivo Black"'; g.fillStyle = ACENTO; g.textAlign = 'center'; g.textBaseline = 'alphabetic'; g.fillText('GRADIENTE?', W / 2, 860); },
    (g) => { fondo(g, MELOCOTON, TINTA); versal(g, 'UNA MONTAÑA DE NÚMEROS', 270, TINTA, 76);
      centrar(g, math(220, [['z', 'KMath'], [' = ', 'KMain'], ['f', 'KMath'], ['(', 'KMain'], ['x', 'KMath'], [', ', 'KMain'], ['y', 'KMath'], [')', 'KMain']], TINTA), W / 2, 620);
      versal(g, 'CADA PUNTO TIENE SU ALTURA', 820, '#7a3f35', 54); marca(g, TINTA); },
    (g) => { fondo(g, BOSQUE, BLANCO);
      centrar(g, math(300, [['∇', 'KMain'], ['f', 'KMath']], ACENTO), W / 2, 520);
      versal(g, 'ES UNA FLECHA QUE', 720, BLANCO, 80); versal(g, 'APUNTA CUESTA ARRIBA', 840, BLANCO, 80); },
    (g) => { fondo(g, FRAMBUESA, BLANCO); versal(g, 'EN CADA PUNTO', 360, '#f6d3d2', 84);
      versal(g, 'SEÑALA HACIA DONDE', 560, BLANCO, 104); versal(g, 'MÁS SUBE', 700, ACENTO, 104); marca(g, BLANCO); },
    (g) => { fondo(g, PIZARRA, BLANCO);
      centrar(g, math(260, [['|', 'KMain'], ['∇', 'KMain'], ['f', 'KMath'], ['|', 'KMain']], BLANCO), W / 2, 500);
      versal(g, 'QUÉ TAN EMPINADO', 690, ACENTO, 96);
      versal(g, 'MÁS EMPINADO · FLECHA MÁS LARGA', 840, '#d5daea', 54); },
    (g) => { fondo(g, CREMA, TINTA); versal(g, 'EL GRADIENTE', 230, FRAMBUESA, 76);
      // ∇f = ( ∂f/∂x , ∂f/∂y )
      const T = 150, y0 = 610; g.fillStyle = TINTA; g.textBaseline = 'alphabetic'; g.textAlign = 'left';
      const an = (t, fam, tam = T) => { g.font = `${tam}px ${fam}`; return g.measureText(t).width; };
      const anF = (ps) => ps.reduce((s, p) => s + an(p[0], p[1]), 0);
      const fr = (num, den) => ({ fr: true, num, den, w: Math.max(anF(num), anF(den)) + 40 });
      const it = [{ t: '∇', f: 'KMain', k: 1.3 }, { t: 'f', f: 'KMath', k: 1.3 }, { t: '=', f: 'KMain', k: 1.3, pad: 50 }, { t: '(', f: 'KMain', k: 2.4 },
        fr([['∂', 'KMain'], ['f', 'KMath']], [['∂', 'KMain'], ['x', 'KMath']]), { t: ',', f: 'KMain', k: 1.3, pad: 30 },
        fr([['∂', 'KMain'], ['f', 'KMath']], [['∂', 'KMain'], ['y', 'KMath']]), { t: ')', f: 'KMain', k: 2.4 }];
      let w = 0; for (const e of it) w += e.fr ? e.w : an(e.t, e.f, T * e.k) + 2 * (e.pad || 0);
      let x = W / 2 - w / 2;
      g.fillStyle = TINTA;
      const fila = (ps, cx, y) => { let xx = cx - anF(ps) / 2; for (const p of ps) { g.font = `${T}px ${p[1]}`; g.fillText(p[0], xx, y); xx += g.measureText(p[0]).width; } };
      for (const e of it) {
        if (e.fr) { fila(e.num, x + e.w / 2, y0 - 50); g.fillRect(x + 10, y0 - 12, e.w - 20, 9); fila(e.den, x + e.w / 2, y0 + 130); x += e.w; }
        else { x += e.pad || 0; g.font = `${T * e.k}px ${e.f}`; g.fillText(e.t, x, e.k > 2 ? y0 + 80 : y0 + 30); x += g.measureText(e.t).width + (e.pad || 0); }
      }
      versal(g, 'LA FLECHA QUE SIEMPRE SUBE', 900, TINTA, 58); },
  ];
  const texturas = MENSAJES.map((dib) => ctx.textura2d(W, H, (g) => dib(g)));
  const canto = plastico(CREMA);
  const caraA = plastico('#ffffff', { map: texturas[0] }), caraB = plastico('#ffffff', { map: texturas[1] });
  const tarjeta = ctx.caja(3.6, 1.8, 0.16, [canto, canto, canto, canto, caraA, caraB], 0.06);
  ctx.escena.add(tarjeta);

  // ---------- Cámara: fija, un poco desde arriba, con deriva mínima ----------
  const cam = ctx.camaraPorClaves([
    { t: 0, pos: [0, 4.2, 11.8], mira: [0, 1.75, 0], fov: 26, apertura: 0.28, foco: [0, 0.6, 0] },
    { t: 11.3, pos: [0.2, 4.0, 11.2], mira: [0, 1.75, 0], fov: 26, apertura: 0.28, foco: [0, 0.6, 0] },
    { t: 13.5, pos: [0, 3.8, 10.4], mira: [0, 1.8, 0], fov: 26, apertura: 0.28, foco: [0, 0.6, 0], ease: 'suave' },
  ], { deriva: 0.02 });

  return {
    momentos: [
      { t: 1.4, nombre: 'portada' }, { t: 3.6, nombre: 'montaña' }, { t: 5.9, nombre: 'la flecha' },
      { t: 8.4, nombre: 'en cada punto' }, { t: 10.6, nombre: 'tamaño' }, { t: 13.1, nombre: 'cierre' },
    ],
    pintar(t) {
      cam(t);
      const golpe = (n) => ctx.ease.suaveFuerte(ctx.entre(t, LLEGA[n] - GOLPE, LLEGA[n]));
      let giros = 0; for (let n = 1; n < LLEGA.length; n++) giros += golpe(n);
      const rebote = (n) => { const p = ctx.entre(t, LLEGA[n], LLEGA[n] + 0.5); return Math.sin(p * Math.PI * 2) * (1 - p) * 0.08; };
      let reb = 0; for (let n = 1; n < LLEGA.length; n++) reb += rebote(n);

      // Montaña: giro lento continuo + giro seco de 60° en cada golpe
      montana.position.set(0, -1.35, 0);
      montana.rotation.set(0, -0.5 + t * 0.07 + giros * (Math.PI / 3) + reb, 0);

      // Bloques: brotan del centro hacia fuera al empezar (escalonado, con rebote)
      for (const b of bloques) {
        const p = ctx.muelle(t, 0.05 + b.d * 0.07, { frecuencia: 2.4, amortigua: 6 });
        b.m.scale.set(1, Math.max(0.02, p), 1);
      }
      placa.scale.setScalar(Math.max(0.01, ctx.muelle(t, 0, { frecuencia: 2, amortigua: 6 })));

      // Bolita: cae al bloque de salida en el tramo 2 y salta hacia la cima
      let s = 0; while (s < SALTOS.length && t >= SALTOS[s]) s++;
      let bx, bz, by;
      if (s > 0 && t < SALTOS[s - 1] + 0.45) {
        const a = CAMINO[s - 1], c = CAMINO[s], p = ctx.ease.suave(ctx.entre(t, SALTOS[s - 1], SALTOS[s - 1] + 0.45));
        bx = ctx.mezcla(a[0], c[0], p) * PASO; bz = ctx.mezcla(a[1], c[1], p) * PASO;
        by = ctx.mezcla(altura(...a), altura(...c), p) + Math.sin(p * Math.PI) * 0.55 + 0.19;
      } else {
        const c = CAMINO[s];
        bx = c[0] * PASO; bz = c[1] * PASO; by = altura(...c) + 0.19;
        if (s === 0) by += ctx.caida(t, LLEGA[2] - 0.3, { altura: 3, rebote: 0.35 }).y;
      }
      bola.position.set(bx, by, bz);
      bola.scale.setScalar(t < LLEGA[2] - 0.3 ? 0.0001 : 1);

      // Flecha de la bolita (tramo 2): aparece con rebote y apunta cuesta arriba
      const pf = ctx.muelle(t, LLEGA[2] + 0.2, { frecuencia: 2.2, amortigua: 6 }) * (1 - ctx.entre(t, LLEGA[3] - 0.4, LLEGA[3] - 0.1));
      const cb = CAMINO[0];
      apuntar(flechaBola, cb[0] * PASO, cb[1] * PASO, 0.75);
      flechaBola.position.y += 0.25;
      flechaBola.scale.setScalar(Math.max(0.0001, pf * 1.4));

      // Flechas en todos los puntos (tramo 3), luego su longitud según lo empinado (tramo 4)
      const pl = ctx.ease.suaveFuerte(ctx.entre(t, LLEGA[4] - 0.2, LLEGA[4] + 0.6));
      flechas.forEach((F, n) => {
        const ap = ctx.muelle(t, LLEGA[3] + 0.1 + n * 0.035, { frecuencia: 2.4, amortigua: 6 });
        F.fl.scale.setScalar(Math.max(0.0001, ap));
        apuntar(F.fl, F.b.x, F.b.z, ctx.mezcla(0.4, 0.08 + 0.8 * F.n, pl));
      });

      // Tarjeta: flota arriba; se voltea (giro en Y de 180°) en cada golpe
      let sG = 0; for (let n = 1; n < LLEGA.length; n++) if (t >= LLEGA[n] - GOLPE) sG = n;
      const msg = (par) => texturas[Math.max(0, sG % 2 === par ? sG : sG - 1)];
      caraA.map = msg(0); caraB.map = msg(1);
      const entTar = ctx.muelle(t, 0.25, { frecuencia: 1.8, amortigua: 5 });
      tarjeta.position.set(0, 3.55 + (1 - entTar) * 3 + Math.sin(t * 1.1) * 0.04, 0.6);
      tarjeta.rotation.set(-0.12 + Math.sin(t * 0.8) * 0.02, giros * Math.PI + Math.sin(t * 0.9) * 0.05 + reb * 1.5, Math.sin(t * 0.7) * 0.015);
    },
    // Marca de agua LeMa (fija, arriba a la izquierda, sin animar)
    dibujar2d(g) {
      const k = ctx.alto / 1920;
      g.save(); g.globalAlpha = 0.55;
      g.font = `400 ${Math.round(46 * k)}px "Archivo Black"`; g.textBaseline = 'top'; g.textAlign = 'left'; g.fillStyle = TINTA;
      g.fillText('LeMa', Math.round(60 * k), Math.round(80 * k));
      g.restore();
    },
  };
}
