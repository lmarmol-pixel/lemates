import * as THREE from 'three';
import {useMemo} from 'react';
import {theme} from '../theme';
// Agua turquesa con ondas y brillos animados; `t` es el tiempo en segundos (determinista)
const vert = `varying vec2 vUv; varying vec3 vPos;
void main(){ vUv = uv; vec4 w = modelMatrix * vec4(position,1.0); vPos = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`;
const frag = `uniform float uT; uniform vec3 cOsc; uniform vec3 cMed; uniform vec3 cCla; uniform vec3 cNiebla; uniform float nCerca; uniform float nLejos;
varying vec2 vUv; varying vec3 vPos;
float h(vec2 p){ return fract(sin(dot(p, vec2(127.1,311.7)))*43758.5453); }
float n(vec2 p){ vec2 i=floor(p), f=fract(p); vec2 u=f*f*(3.0-2.0*f);
  return mix(mix(h(i),h(i+vec2(1,0)),u.x), mix(h(i+vec2(0,1)),h(i+vec2(1,1)),u.x), u.y); }
float fbm(vec2 p){ float t=0.0, a=0.5; for(int i=0;i<5;i++){ t+=a*n(p); p=p*2.03+vec2(1.7,9.2); a*=0.5; } return t; }
void main(){
  vec2 p = vPos.xz; p.x -= uT*0.55;                 // corriente hacia un lado
  float w = fbm(p*vec2(0.9,2.2) + vec2(0.0, uT*0.15));
  float ondas = fbm(p*vec2(2.5,6.0) - vec2(uT*0.4, 0.0));
  vec3 c = mix(cOsc, cMed, smoothstep(0.25, 0.65, w));
  c = mix(c, cCla, smoothstep(0.62, 0.8, ondas)*0.6);
  float brillo = smoothstep(0.78, 0.86, ondas) * smoothstep(0.4, 0.7, w);
  c += vec3(0.85,0.97,0.95) * brillo * 0.7;
  // destellos finos que corren con la corriente
  float chispa = smoothstep(0.86, 0.9, fbm(p*vec2(5.0,14.0) + vec2(uT*0.9, 3.0)));
  c += vec3(1.0) * chispa * 0.35;
  // orillas un poco más claras (agua poco profunda)
  float orilla = 1.0 - smoothstep(0.0, 0.12, min(vUv.y, 1.0 - vUv.y));
  c = mix(c, cCla, orilla*0.45);
  float d = length(cameraPosition - vPos);
  c = mix(c, cNiebla, smoothstep(nCerca, nLejos, d));
  gl_FragColor = vec4(c, 1.0);
  #include <colorspace_fragment>
}`;
export const Water: React.FC<{t: number; pos: [number, number, number]; ancho: number; largo: number}> = ({t, pos, ancho, largo}) => {
  const C = theme.color;
  const mat = useMemo(() => new THREE.ShaderMaterial({
    vertexShader: vert, fragmentShader: frag,
    uniforms: {uT: {value: 0}, cOsc: {value: new THREE.Color(C.aguaOscura)}, cMed: {value: new THREE.Color(C.agua)},
      cCla: {value: new THREE.Color(C.aguaClara)}, cNiebla: {value: new THREE.Color(C.cielo)}, nCerca: {value: 30}, nLejos: {value: 90}},
  }), [C]);
  mat.uniforms.uT.value = t;
  return (
    <mesh rotation-x={-Math.PI / 2} position={pos} material={mat} receiveShadow>
      <planeGeometry args={[largo, ancho, 1, 1]} />
    </mesh>
  );
};
