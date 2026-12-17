// Pose del albañil (ángulos en radianes). Sirve para las dos opciones de cuerpo.
export type Pose = {
  fase: number; paso: number; // ciclo de caminar y su amplitud (0 = quieto)
  agacha: number; // 0 = de pie, 1 = rodilla al suelo
  brazoDer: [number, number]; codoDer: number; // [adelante(+)/atrás, abrir hacia el lado]
  brazoIzq: [number, number]; codoIzq: number;
  cabeza: [number, number]; // [asentir, girar]
  torso: number; // inclinación hacia delante
  pulgar: boolean; cinta: boolean; mazo: boolean;
};
export const QUIETO: Pose = {fase: 0, paso: 0, agacha: 0, brazoDer: [0, 0.12], codoDer: 0.25, brazoIzq: [0, 0.12], codoIzq: 0.25,
  cabeza: [0, 0], torso: 0, pulgar: false, cinta: false, mazo: false};
// Mezcla dos poses (t entre 0 y 1)
export const mezclar = (a: Pose, b: Pose, t: number): Pose => {
  const L = (x: number, y: number) => x + (y - x) * t;
  const L2 = (x: [number, number], y: [number, number]): [number, number] => [L(x[0], y[0]), L(x[1], y[1])];
  return {fase: L(a.fase, b.fase), paso: L(a.paso, b.paso), agacha: L(a.agacha, b.agacha), brazoDer: L2(a.brazoDer, b.brazoDer),
    codoDer: L(a.codoDer, b.codoDer), brazoIzq: L2(a.brazoIzq, b.brazoIzq), codoIzq: L(a.codoIzq, b.codoIzq),
    cabeza: L2(a.cabeza, b.cabeza), torso: L(a.torso, b.torso), pulgar: t < 0.5 ? a.pulgar : b.pulgar, cinta: t < 0.5 ? a.cinta : b.cinta, mazo: t < 0.5 ? a.mazo : b.mazo};
};
