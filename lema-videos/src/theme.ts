// Todos los colores, fuentes y tamaños. Medidos en la referencia (ref/ANALISIS.md).
export const theme = {
  lienzo: {ancho: 1080, alto: 1920, fps: 30},
  color: {
    amarillo: '#FFD938', // línea principal (medido #FFD938)
    clave: '#F5C62E', // palabras clave del subtítulo
    turquesa: '#63F2DF', // segmentos de construcción (medido #63F2DF)
    blanco: '#FFFFFF',
    crema: '#EDE6CC',
    fondoCaja: 'rgba(15,44,45,0.93)', // medido #0F2C2D
    bordeCaja: '#CFE3DA',
    rellenoTri: 'rgba(63,224,168,0.30)',
    oscuro: '#0E292C',
    // mundo 3D
    cielo: '#BFD8CF',
    pasto: '#9DA15C',
    tierra: '#C9B48A',
    agua: '#248491',
    montana: '#8E9893',
    madera: '#9A6B3F',
    rojoEstaca: '#D9412B',
    arbolVerde: ['#5E8A3A', '#7FA24A', '#3F6E3E'],
    arbolOtono: ['#F08A24', '#F5B82E', '#D9482A'],
    ladrillo: '#B5542F',
  },
  fuente: {
    titulo: "'Montserrat', sans-serif",
    peso: 800,
  },
  logo: {x: 44, y: 136, alto: 84, radio: 20},
  subtitulo: {top: 170, izq: 280, der: 40, tam: 64, subrayado: 6},
  etiqueta: {tam: 46, radio: 12, borde: 3, padX: 18, padY: 4},
  ecuacion: {tam: 78, radio: 16, borde: 3},
  contexto: {tam: 24},
  geo: {grosor: 8, punto: 15, bordePunto: 3},
  anim: {pop: 6, trazo: 16, fundido: 8},
} as const;
