import {Config} from '@remotion/cli/config';
// WebGL por software para que el 3D funcione sin GPU
Config.setChromiumOpenGlRenderer('angle');
Config.setVideoImageFormat('jpeg');
