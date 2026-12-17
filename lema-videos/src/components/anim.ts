import {interpolate, Easing} from 'remotion';
// Utilidades de animación compartidas
export const pop = (f: number, inicio: number, dur: number) => {
  const p = interpolate(f, [inicio, inicio + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.out(Easing.back(2))});
  const o = interpolate(f, [inicio, inicio + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return {escala: 0.92 + 0.08 * p, opacidad: o};
};
export const progreso = (f: number, inicio: number, dur: number) =>
  interpolate(f, [inicio, inicio + dur], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: Easing.inOut(Easing.cubic)});
