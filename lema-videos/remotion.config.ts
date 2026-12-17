import {Config} from '@remotion/cli/config';
// WebGL por software para que el 3D funcione sin GPU
Config.setChromiumOpenGlRenderer('angle');
Config.setConcurrency(1); // en paralelo WebGL corrompe fotogramas (mosaico)
Config.setVideoImageFormat('jpeg');
