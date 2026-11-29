// «¿Qué es el gradiente?» · estilo Cubo giratorio (videos/estilos/cubo-giratorio.md)
// Cubo 3×3 que flota en plató gris claro; cada cara es un panel de la explicación.
// Cada ~2,2 s un golpe: el cubo gira a la cara siguiente y una capa da una vuelta rápida.
export const ajustes = {
  duracion: 13.5, formato: '9:16', fps: 25,
  post: {
    tonemap: 'neutro', exposicion: 0.95,
    bloom: { fuerza: 0.08, umbral: 2.5 },
    ao: { fuerza: 0.9, radio: 0.3 },
    dof: { apertura: 0.3 },
    grano: 0.02, vineta: 0.16, aberracion: 0.3,
    grado: { contraste: 1.03, saturacion: 1.0, temperatura: 0.02, sombras: '#3a4250', luces: '#fff4e8', mezcla: 0.06 },
  },
};

// Paleta cerrada: fondo gris perla + 5 colores sólidos + acento ámbar
const PERLA = '#cfccc8', PERLA_OSC = '#a9a6a2';
const TINTA = '#2f3e55', MELOCOTON = '#e9a48d', BOSQUE = '#2f5a4c', FRAMBUESA = '#b84a4f', PIZARRA = '#5d6782', CREMA = '#eeeae4';
const ACENTO = '#ffc65c', BLANCO = '#fbf8f3', OSCURO = '#1d222b';

export async function crear(THREE, ctx) {
  // Tipografía matemática (KaTeX), desde la carpeta de la escena
  for (const [fam, archivo] of [['KMath', 'KaTeX_Math-Italic.woff2'], ['KMain', 'KaTeX_Main-Regular.woff2']]) {
    try { const f = new FontFace(fam, `url(/escena/${archivo})`); await f.load(); document.fonts.add(f); } catch (e) { console.warn('fuente', fam, e); }
  }

  ctx.fondo({ tipo: 'radial', centro: '#dcd9d5', medio: PERLA, borde: PERLA_OSC, y: 0.45, radio: 0.9 });
  ctx.luces.estudio({ intensidad: 1.25, direccion: [-3, 7, 6], ambiente: 0.3, relleno: 0.3, contra: 0.6 });
  ctx.entornoEstudio({ paneles: [
    { pos: [-5, 4, 6], tam: [5, 4], color: '#ffffff', fuerza: 0.9 },
    { pos: [6, 2, 3], tam: [1, 8], color: '#ffffff', fuerza: 0.8 },
  ] });
  
  // ---------- Dibujo de los paneles (una imagen por cara, se reparte en 9 teselas) ----------
  const S = 1024;
  const centrar = (g, piezas, x, y) => {             // piezas: [texto, fuente, color?]
    let w = 0; for (const p of piezas) { g.font = p[1]; w += g.measureText(p[0]).width; }
    let cx = x - w / 2;
    for (const p of piezas) { g.font = p[1]; if (p[2]) g.fillStyle = p[2]; g.fillText(p[0], cx, y); cx += g.measureText(p[0]).width; }
  };
  const flecha = (g, x1, y1, x2, y2, color, grosor = 10, punta = 30) => {
    const a = Math.atan2(y2 - y1, x2 - x1);
    g.strokeStyle = color; g.fillStyle = color; g.lineWidth = grosor; g.lineCap = 'round';
    g.beginPath(); g.moveTo(x1, y1); g.lineTo(x2 - Math.cos(a) * punta * 0.7, y2 - Math.sin(a) * punta * 0.7); g.stroke();
    g.beginPath(); g.moveTo(x2, y2);
    g.lineTo(x2 - Math.cos(a - 0.45) * punta, y2 - Math.sin(a - 0.45) * punta);
    g.lineTo(x2 - Math.cos(a + 0.45) * punta, y2 - Math.sin(a + 0.45) * punta);
    g.closePath(); g.fill();
  };
  const etiqueta = (g, txt, y, color, tam = 46) => {
    g.font = `700 ${tam}px Inter`; g.fillStyle = color; g.textAlign = 'center'; g.textBaseline = 'middle';
    if ('letterSpacing' in g) g.letterSpacing = '6px';
    g.fillText(txt, S / 2, y);
    if ('letterSpacing' in g) g.letterSpacing = '0px';
  };
  const fondoPanel = (g, c, trama) => {
    g.fillStyle = c; g.fillRect(0, 0, S, S);
    if (trama) { g.globalAlpha = 0.09; g.strokeStyle = trama; g.lineWidth = 3;
      for (let r = 80; r < 900; r += 60) { g.beginPath(); g.ellipse(S * 0.78, S * 0.2, r * 1.2, r, 0.4, 0, Math.PI * 2); g.stroke(); }
      g.globalAlpha = 1; }
  };
  // ∇f grande
  const nablaF = (g, x, y, tam, color) => { g.textBaseline = 'alphabetic'; g.textAlign = 'left'; centrar(g, [['∇', `${tam}px KMain`, color], ['f', `${tam}px KMath`, color]], x, y); };

  // 1 · Portada
  const p1 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, TINTA, BLANCO);
    etiqueta(g, '¿QUÉ ES EL', 170, '#cfd8e8', 58);
    nablaF(g, S / 2, 640, 360, BLANCO);
    g.font = '400 112px "Archivo Black"'; g.fillStyle = ACENTO; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('GRADIENTE?', S / 2, 860);
  });

  // 2 · La montaña z = f(x, y)
  const p2 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, MELOCOTON);
    etiqueta(g, 'UNA MONTAÑA', 130, TINTA, 54);
    const f = (x, y) => 1.7 * Math.exp(-(x * x + y * y) / 1.3);
    const P = (x, y) => [S / 2 + (x - y) * 0.866 * 150, 640 + (x + y) * 0.5 * 150 - f(x, y) * 190];
    g.lineWidth = 3.2; g.strokeStyle = 'rgba(47,62,85,0.85)';
    for (let k = -2; k <= 2.001; k += 0.25) {
      g.beginPath(); for (let s = -2; s <= 2.001; s += 0.05) { const q = P(k, s); s === -2 ? g.moveTo(...q) : g.lineTo(...q); } g.stroke();
      g.beginPath(); for (let s = -2; s <= 2.001; s += 0.05) { const q = P(s, k); s === -2 ? g.moveTo(...q) : g.lineTo(...q); } g.stroke();
    }
    // bolita en la ladera y su flecha cuesta arriba (dirección del gradiente: hacia la cima)
    const [bx, by] = [1.15, 0.55];
    const a = P(bx, by), b = P(bx * 0.45, by * 0.45);
    flecha(g, a[0], a[1], b[0], b[1], FRAMBUESA, 12, 40);
    g.fillStyle = BLANCO; g.beginPath(); g.arc(a[0], a[1], 20, 0, Math.PI * 2); g.fill();
    g.strokeStyle = TINTA; g.lineWidth = 5; g.stroke();
    g.textBaseline = 'alphabetic';
    centrar(g, [['z', '96px KMath', TINTA], [' = ', '96px KMain', TINTA], ['f', '96px KMath', TINTA], ['(', '96px KMain', TINTA], ['x', '96px KMath', TINTA], [', ', '96px KMain', TINTA], ['y', '96px KMath', TINTA], [')', '96px KMain', TINTA]], S / 2, 925);
  });

  // 3 · La fórmula: un vector de pendientes
  const p3 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, BOSQUE, BLANCO);
    etiqueta(g, 'ES UN VECTOR', 140, '#cfe3da', 54);
    const y0 = 560, T = 112;
    g.textBaseline = 'alphabetic'; g.textAlign = 'left'; g.fillStyle = BLANCO;
    // ∇f = ( ∂f/∂x , ∂f/∂y )
    const piezas = [];
    const ancho = (t, fnt) => { g.font = fnt; return g.measureText(t).width; };
    const fr = (num, den) => ({ frac: true, num, den, w: Math.max(ancho(num.map(p => p[0]).join(''), `${T}px KMath`), ancho(den.map(p => p[0]).join(''), `${T}px KMath`)) + 30 });
    const items = [
      { t: '∇', f: `${T * 1.25}px KMain` }, { t: 'f', f: `${T * 1.25}px KMath` }, { t: '=', f: `${T * 1.25}px KMain`, pad: 40 },
      { t: '(', f: `${T * 2.3}px KMain`, big: true },
      fr([['∂', 'KMain'], ['f', 'KMath']], [['∂', 'KMain'], ['x', 'KMath']]),
      { t: ', ', f: `${T * 1.25}px KMain` },
      fr([['∂', 'KMain'], ['f', 'KMath']], [['∂', 'KMain'], ['y', 'KMath']]),
      { t: ')', f: `${T * 2.3}px KMain`, big: true },
    ];
    let w = 0; for (const it of items) w += it.frac ? it.w : ancho(it.t, it.f) + 2 * (it.pad || 0);
    let x = S / 2 - w / 2;
    const fila = (ps, cx, y) => { let ww = 0; for (const p of ps) ww += ancho(p[0], `${T}px ${p[1]}`); let xx = cx - ww / 2; for (const p of ps) { g.font = `${T}px ${p[1]}`; g.fillText(p[0], xx, y); xx += g.measureText(p[0]).width; } };
    for (const it of items) {
      if (it.frac) {
        const cx = x + it.w / 2;
        fila(it.num, cx, y0 - 40);
        g.fillRect(x + 8, y0 - 10, it.w - 16, 7);
        fila(it.den, cx, y0 + 95);
        x += it.w;
      } else {
        x += it.pad || 0; g.font = it.f; g.fillText(it.t, x, it.big ? y0 + 60 : y0 + 20); x += g.measureText(it.t).width + (it.pad || 0);
      }
    }
    g.font = '600 50px Inter'; g.fillStyle = '#cfe3da'; g.textAlign = 'center';
    g.fillText('pendiente en x', S * 0.42, 800); g.fillText('pendiente en y', S * 0.71, 885);
    g.strokeStyle = '#cfe3da'; g.lineWidth = 3;
    g.beginPath(); g.moveTo(S * 0.42, 750); g.lineTo(S * 0.42, 680); g.stroke();
    g.beginPath(); g.moveTo(S * 0.71, 830); g.lineTo(S * 0.71, 680); g.stroke();
  });

  // 4 · Curvas de nivel: el gradiente apunta a donde más sube
  const p4 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, FRAMBUESA);
    etiqueta(g, 'VISTO DESDE ARRIBA', 110, '#f6d3d2', 46);
    const cx = S / 2, cy = 520;
    g.strokeStyle = 'rgba(251,248,243,0.9)'; g.lineWidth = 4;
    for (let r = 1; r <= 5; r++) { g.beginPath(); g.ellipse(cx, cy, 62 * r * 1.25, 62 * r, -0.25, 0, Math.PI * 2); g.stroke(); }
    g.fillStyle = BLANCO; g.font = '700 34px Inter'; g.textAlign = 'center'; g.textBaseline = 'middle'; g.fillText('▲ cima', cx, cy);
    for (let i = 0; i < 8; i++) {
      const a = i / 8 * Math.PI * 2 + 0.3;
      const ex = (r) => [cx + Math.cos(a) * r * 1.25 * Math.cos(-0.25) - Math.sin(a) * r * Math.sin(-0.25), cy + Math.cos(a) * r * 1.25 * Math.sin(-0.25) + Math.sin(a) * r * Math.cos(-0.25)];
      const p = ex(62 * 4.6), q = ex(62 * 2.9);
      flecha(g, p[0], p[1], q[0], q[1], ACENTO, 9, 30);
    }
    etiqueta(g, 'APUNTA HACIA', 880, BLANCO, 50);
    etiqueta(g, 'DONDE MÁS SUBE', 950, ACENTO, 50);
  });

  // 5 · Su tamaño: qué tan empinado
  const p5 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, PIZARRA);
    g.textBaseline = 'alphabetic';
    centrar(g, [['|', '110px KMain', BLANCO], ['∇', '110px KMain', BLANCO], ['f', '110px KMath', BLANCO], ['|', '110px KMain', BLANCO]], S / 2, 210);
    etiqueta(g, 'QUÉ TAN EMPINADO', 290, ACENTO, 48);
    // curvas juntas a la izquierda (empinado), separadas a la derecha (suave)
    g.strokeStyle = 'rgba(251,248,243,0.8)'; g.lineWidth = 4;
    const xs = [150, 205, 255, 300, 345, 390, 520, 680, 870];
    for (const x of xs) { g.beginPath(); g.moveTo(x, 390); g.bezierCurveTo(x + 30, 520, x - 30, 650, x, 780); g.stroke(); }
    flecha(g, 400, 585, 120, 585, ACENTO, 13, 40);
    flecha(g, 860, 585, 760, 585, ACENTO, 9, 28);
    g.font = '600 40px Inter'; g.fillStyle = BLANCO; g.textAlign = 'center';
    g.fillText('empinado', 260, 860); g.fillText('suave', 810, 860);
    g.font = '500 34px Inter'; g.fillStyle = '#d5daea';
    g.fillText('flecha larga', 260, 910); g.fillText('flecha corta', 810, 910);
  });

  // 6 · Cierre
  const p6 = ctx.textura2d(S, S, (g) => {
    fondoPanel(g, CREMA, TINTA);
    nablaF(g, S / 2, 450, 300, TINTA);
    etiqueta(g, 'LA FLECHA QUE', 600, TINTA, 54);
    etiqueta(g, 'SIEMPRE SUBE', 680, FRAMBUESA, 54);
    g.font = '400 70px "Archivo Black"'; g.fillStyle = TINTA; g.textAlign = 'center'; g.textBaseline = 'middle';
    g.fillText('LeMates', S / 2, 880);
  });

  // ---------- El cubo ----------
  // Orden de materiales de una caja: +x, -x, +y, -y, +z, -z. Ejes u/v de cada cara (como BoxGeometry).
  const CARAS = [
    { n: [1, 0, 0], u: [0, 0, -1], v: [0, 1, 0], tex: p2 },
    { n: [-1, 0, 0], u: [0, 0, 1], v: [0, 1, 0], tex: p4 },
    { n: [0, 1, 0], u: [1, 0, 0], v: [0, 0, -1], tex: p3 },
    { n: [0, -1, 0], u: [1, 0, 0], v: [0, 0, 1], tex: p5 },
    { n: [0, 0, 1], u: [1, 0, 0], v: [0, 1, 0], tex: p1 },
    { n: [0, 0, -1], u: [-1, 0, 0], v: [0, 1, 0], tex: p6 },
  ];
  const interior = ctx.mat.plastico(OSCURO, { roughness: 0.5 });
  const dot = (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2];
  const cubo = new THREE.Group();
  const piezas = [];
  const PASO = 1.0, LADO = 0.955;
  for (let a = -1; a <= 1; a++) for (let b = -1; b <= 1; b++) for (let c = -1; c <= 1; c++) {
    if (!a && !b && !c) continue;
    const pos = [a, b, c];
    const mats = CARAS.map((F) => {
      if (dot(pos, F.n) !== 1) return interior;
      const t = F.tex.clone();
      t.repeat.set(1 / 3, 1 / 3);
      t.offset.set((dot(F.u, pos) + 1) / 3, (dot(F.v, pos) + 1) / 3);
      t.needsUpdate = true;
      return ctx.mat.plastico('#ffffff', { map: t, roughness: 0.36, clearcoat: 0.35, clearcoatRoughness: 0.3 });
    });
    const m = ctx.caja(LADO, LADO, LADO, mats, 0.07);
    m.position.set(a * PASO, b * PASO, c * PASO);
    cubo.add(m);
    piezas.push({ m, pos: new THREE.Vector3(a * PASO, b * PASO, c * PASO), idx: pos });
  }
  ctx.escena.add(cubo);
  ctx.sombraContacto([0, -3.4, 0], { radio: 2.2, opacidad: 0.14 });

  // Orientación que deja una cara de frente en tres cuartos (derecha o izquierda), derecha y legible
  const V3 = (p) => new THREE.Vector3(...p);
  const pose = (F, lado) => {
    const D = new THREE.Vector3(0.34 * lado, 0.3, 1).normalize();
    const up = new THREE.Vector3(0, 1, 0);
    const Vt = up.clone().sub(D.clone().multiplyScalar(up.dot(D))).normalize();
    const Ut = new THREE.Vector3().crossVectors(Vt, D);
    const A = new THREE.Matrix4().makeBasis(Ut, Vt, D);
    const B = new THREE.Matrix4().makeBasis(V3(F.u), V3(F.v), V3(F.n));
    A.multiply(B.transpose());
    return new THREE.Quaternion().setFromRotationMatrix(A);
  };
  // Secuencia de caras: portada → montaña → fórmula → curvas → tamaño → cierre
  const ORDEN = [4, 0, 2, 1, 3, 5];
  const LLEGA = [0, 2.2, 4.6, 7.0, 9.4, 11.6];        // momento en que cada cara queda de frente
  const GIRO = 0.62;                                  // duración del golpe
  const poses = ORDEN.map((i, k) => pose(CARAS[i], k % 2 ? -1 : 1));
  // Capa que da la vuelta en cada golpe: [eje, valor]
  const CAPAS = [null, ['y', 1], ['x', -1], ['y', -1], ['x', 1], ['y', 0]];

  const qTmp = new THREE.Quaternion(), qDeriva = new THREE.Quaternion(), qCapa = new THREE.Quaternion();
  const EJES = { x: new THREE.Vector3(1, 0, 0), y: new THREE.Vector3(0, 1, 0), z: new THREE.Vector3(0, 0, 1) };

  const cam = ctx.camaraPorClaves([
    { t: 0, pos: [0, 0.8, 11.6], mira: [0, 0.1, 0], fov: 27, apertura: 0.3 },
    { t: 11.4, pos: [0.2, 0.9, 11.0], mira: [0, 0.1, 0], fov: 27, apertura: 0.3 },
    { t: 13.5, pos: [0, 0.95, 10.2], mira: [0, 0.15, 0], fov: 27, apertura: 0.3, ease: 'suave' },
  ], { deriva: 0.02 });

  return {
    momentos: [
      { t: 0.9, nombre: 'portada' }, { t: 3.2, nombre: 'montaña' }, { t: 5.6, nombre: 'fórmula' },
      { t: 8.0, nombre: 'curvas de nivel' }, { t: 10.3, nombre: 'tamaño' }, { t: 13.0, nombre: 'cierre' },
    ],
    pintar(t) {
      cam(t);
      // ¿en qué tramo estamos?
      let k = 0; while (k < LLEGA.length - 1 && t >= LLEGA[k + 1] - GIRO) k++;
      const inicioGiro = LLEGA[k] - GIRO;
      let q;
      if (k > 0 && t < LLEGA[k]) {
        const p = ctx.ease.suaveFuerte(ctx.entre(t, inicioGiro, LLEGA[k]));
        q = qTmp.copy(poses[k - 1]).slerp(poses[k], p);
      } else q = qTmp.copy(poses[k]);
      // deriva continua: nunca está quieto
      const dz = Math.sin(t * 1.3) * 0.05, dy = Math.sin(t * 0.9 + 1) * 0.09 + (t - LLEGA[k]) * 0.03;
      qDeriva.setFromEuler(new THREE.Euler(dz * 0.6, dy, dz));
      cubo.quaternion.copy(qDeriva).multiply(q);
      // entrada: cae girando desde arriba en el primer medio segundo
      const ent = ctx.muelle(t, 0, { frecuencia: 1.6, amortigua: 5 });
      cubo.position.set(0, 0.35 + (1 - ent) * 4, 0);
      cubo.rotateY((1 - ent) * 1.6);
      // golpe: pequeño latido de escala y vuelta rápida de una capa
      const pg = k > 0 ? ctx.entre(t, inicioGiro, LLEGA[k] + 0.05) : 1;
      cubo.scale.setScalar(1 - Math.sin(pg * Math.PI) * 0.06);
      const capa = CAPAS[k];
      const ang = capa ? ctx.ease.suaveFuerte(ctx.entre(t, inicioGiro - 0.05, LLEGA[k] + 0.12)) * Math.PI * 2 : 0;
      if (capa) qCapa.setFromAxisAngle(EJES[capa[0]], ang);
      for (const P of piezas) {
        const en = capa && ang > 0 && ang < Math.PI * 2 && P.idx['xyz'.indexOf(capa[0])] === capa[1];
        if (en) { P.m.position.copy(P.pos).applyQuaternion(qCapa); P.m.quaternion.copy(qCapa); }
        else { P.m.position.copy(P.pos); P.m.quaternion.identity(); }
      }
    },
    // Marca de agua LeMa (fija, arriba a la izquierda, sin animar)
    dibujar2d(g) {
      const k = ctx.alto / 1920;
      g.save();
      g.globalAlpha = 0.55;
      g.font = `400 ${Math.round(46 * k)}px "Archivo Black"`;
      g.textBaseline = 'top'; g.textAlign = 'left';
      g.fillStyle = TINTA;
      g.fillText('LeMa', Math.round(60 * k), Math.round(80 * k));
      g.restore();
    },
  };
}
