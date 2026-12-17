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
    // medidos en LeMa-Rio (percentiles 15/50/85); agua: zona sin gráficos, percentiles 10/50/90
    cielo: '#C4C8B3',
    cieloAlto: '#A9C2BC',
    pasto: '#7F8F5A',
    pastoOscuro: '#667449',
    pastoClaro: '#A6AB6C',
    tierra: '#C4B89A',
    tierraOscura: '#A0927A',
    agua: '#15707C',
    aguaOscura: '#0E6372',
    aguaClara: '#2A939A',
    montana: '#8E9890',
    madera: '#9A6B3F',
    rojoEstaca: '#D9412B',
    arbolVerde: ['#4F7A3A', '#6F9240', '#3B6638', '#8FA04A'],
    arbolOtono: ['#D9482A', '#F08A24', '#F5B82E', '#F7CF4A'],
    ladrillo: '#B5542F',
  },
  fuente: {
    titulo: "'Montserrat', sans-serif",
    peso: 800,
  },
  logo: {x: 48, y: 138, alto: 86, radio: 20, fondo: '#10282A'}, // medido en la referencia
  subtitulo: {top: 170, izq: 280, der: 40, tam: 64, subrayado: 6},
  etiqueta: {tam: 46, radio: 12, borde: 3, padX: 18, padY: 4},
  ecuacion: {tam: 78, radio: 16, borde: 3},
  contexto: {tam: 24},
  geo: {grosor: 8, punto: 15, bordePunto: 3},
  anim: {pop: 6, trazo: 16, fundido: 8},
} as const;
