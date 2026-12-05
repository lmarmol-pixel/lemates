import numpy as np, wave
SR=48000; DUR=72.5; N=int(SR*DUR)
rng=np.random.default_rng(7)
sfx=np.zeros(N); mus=np.zeros(N)
def env(n,a=0.005,r=0.2):
    t=np.arange(n)/SR; e=np.minimum(1,t/a)*np.exp(-t/r); return e
def add(buf,t0,x,g=1.0):
    i=int(t0*SR)
    if i>=N: return
    j=min(N,i+len(x)); buf[i:j]+=g*x[:j-i]
def tone(f,d,a=0.005,r=0.2,kind='sin'):
    n=int(d*SR); t=np.arange(n)/SR
    if kind=='sin': w=np.sin(2*np.pi*f*t)
    elif kind=='sq': w=np.sign(np.sin(2*np.pi*f*t))*0.5
    elif kind=='tri': w=2/np.pi*np.arcsin(np.sin(2*np.pi*f*t))
    return w*env(n,a,r)
def noise(d,lp=0.2):
    n=int(d*SR); x=rng.standard_normal(n); y=np.zeros(n); s=0
    for i in range(n): s+=lp*(x[i]-s); y[i]=s
    return y
def lpf(x,a):
    y=np.zeros_like(x); s=0
    for i in range(len(x)): s+=a*(x[i]-s); y[i]=s
    return y
def whoosh(d=0.5,g=1):
    n=int(d*SR); x=rng.standard_normal(n); t=np.arange(n)/n
    sweep=0.02+0.25*np.sin(np.pi*t)**2
    y=np.zeros(n); s=0
    for i in range(n): s+=sweep[i]*(x[i]-s); y[i]=s
    return y*np.sin(np.pi*t)**1.5*g*1.4
def pop(f=520): 
    n=int(0.12*SR); t=np.arange(n)/SR; fr=f*(1+2*np.exp(-t*40))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,0.002,0.04)
def ding(f=1320):
    return 0.6*tone(f,1.2,0.002,0.35)+0.3*tone(f*2,1.2,0.002,0.2)+0.2*tone(f*3.01,1.2,0.002,0.12)
def success():
    out=np.zeros(int(1.2*SR))
    for k,f in enumerate([784,988,1319]):
        x=ding(f)*0.5; i=int(k*0.08*SR); out[i:i+len(x)]+=x[:len(out)-i]
    return out
def buzz():
    return 0.5*(tone(150,0.32,0.005,0.25,'sq')+tone(157,0.32,0.005,0.25,'sq'))
def thud():
    n=int(0.35*SR); t=np.arange(n)/SR; fr=110*(1+1.5*np.exp(-t*30))
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,0.002,0.09)+0.3*noise(0.35,0.3)*env(n,0.001,0.03)
def tick(f=2000): return tone(f,0.05,0.001,0.012)
def clack():
    n=int(0.08*SR); return (noise(0.08,0.5)*0.6+tone(900,0.08,0.001,0.01))*env(n,0.001,0.015)
def click(): return tone(3000,0.03,0.0005,0.006)+0.5*noise(0.03,0.6)*env(int(0.03*SR),0.0005,0.004)
def boing():
    n=int(0.6*SR); t=np.arange(n)/SR; fr=220+80*np.sin(2*np.pi*7*t)*np.exp(-t*4)
    return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,0.01,0.25)
def chime_glow():
    out=np.zeros(int(1.6*SR))
    for k,f in enumerate([1047,1319,1568,2093]):
        x=tone(f,1.4,0.003,0.4)*0.35; i=int(k*0.06*SR); out[i:i+len(x)]+=x[:len(out)-i]
    return out

S=1.15
W=0.5   # transition whooshes at half volume (user preference)
def ting(): return tone(2600,0.12,0.001,0.04)*0.5+tone(3900,0.12,0.001,0.03)*0.3
def blip(f=1200): return tone(f,0.08,0.001,0.03,'tri')*0.6
def fall(d=0.8):
    n=int(d*SR);t=np.arange(n)/SR;fr=900-600*(t/d);return np.sin(2*np.pi*np.cumsum(fr)/SR)*0.35*np.minimum(1,(d-t)*5)
def rise(d,f0=300,f1=1200):
    n=int(d*SR);t=np.arange(n)/SR;fr=f0+(f1-f0)*(t/d)**2;return np.sin(2*np.pi*np.cumsum(fr)/SR)*0.35*np.minimum(1,(d-t)*6)
O=[(0.2,whoosh(0.5),0.4*W),(1.6,pop(500),0.3),(2.0,pop(600),0.3),(2.4,pop(700),0.3)]+[(3.4+i*0.15,blip(900+i*300),0.3) for i in range(3)]
O+=[(4.55,whoosh(0.5),0.4*W),(9.1,thud(),0.5),(11.7,whoosh(0.5),0.4*W),(13.4,boing(),0.25),(14.8,rise(0.8),0.3),(16.2,tick(1800),0.35),(16.8,tick(2100),0.35),
 (19.4,whoosh(0.5),0.4*W),(21.4,pop(700),0.3),(22.6,whoosh(0.5),0.4*W)]
O+=[(23.8+i*0.05,ting(),0.12) for i in range(16)]
O+=[(27.2,pop(600),0.3),(28.0,pop(800),0.3),(29.15,whoosh(0.5),0.4*W),(29.6,rise(1.2,400,900),0.25)]
O+=[(t,boing(),0.15) for t in [30.9,32.2]]+[(33.4,pop(500),0.35),(35.2,tick(1600),0.35),(36.05,whoosh(0.6),0.4*W)]
O+=[(39.3+i*0.55,blip(1000+i*150),0.35) for i in range(4)]+[(42.9,pop(650),0.3),(45.95,success(),0.45),
 (47.4,whoosh(0.5),0.4*W),(48.6,rise(1.0,300,1500),0.3)]
O+=[(52.4+i*0.04,tick(2400+(i%4)*200),0.1) for i in range(25)]
O+=[(54.55,whoosh(0.5),0.4*W),(57.8,pop(500),0.3),(62.9,pop(700),0.35),(67.13,success(),0.45),(67.2,whoosh(0.5),0.3*W),
 (69.6,blip(1400),0.4),(72.7,pop(600),0.35),(73.9,pop(700),0.35),(74.8,pop(800),0.4),(76.85,whoosh(0.6),0.3*W),(79.35,pop(650),0.3),(81.9,pop(800),0.35),(82.35,tick(2400),0.3),(82.6,chime_glow(),0.35)]
for t0,x,g in O: add(sfx,t0/S,x,g)
# --- music: soft pluck arpeggios, 104 bpm ---
def pluck(f,d=0.9):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.996*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*env(n,0.002,0.5)
bpm=100; beat=60/bpm; eighth=beat/2
prog=[[60,64,67,72],[57,60,64,69],[53,57,60,65],[55,59,62,67]]  # C Am F G
mf=lambda m:440*2**((m-69)/12)
cache={}
t=0.0; bar=0
while t<DUR-0.5:
    ch=prog[bar%4]
    pat=[0,1,2,3,2,1,2,3]
    for i,pi in enumerate(pat):
        m=ch[pi]+12
        if m not in cache: cache[m]=pluck(mf(m),0.8)
        add(mus,t+i*eighth,cache[m],0.22 if i%2==0 else 0.16)
    bm=ch[0]-12
    if bm not in cache: cache[bm]=pluck(mf(bm),1.6)
    add(mus,t,cache[bm],0.35); add(mus,t+4*eighth,cache[bm],0.25)
    t+=8*eighth; bar+=1
# fade music out at end, lift during end card
fade=np.ones(N); tt=np.arange(N)/SR
fade*=np.clip((DUR-tt)/1.2,0,1); fade*=np.clip(tt/0.6,0,1)
mus*=fade
def w(name,x):
    x=np.clip(x,-1,1); d=(x*32767).astype(np.int16)
    with wave.open(name,'wb') as f: f.setnchannels(1);f.setsampwidth(2);f.setframerate(SR);f.writeframes(d.tobytes())
w('sfx.wav',sfx*0.8); w('music.wav',mus/ (np.abs(mus).max()+1e-9)*0.9)
print('ok')
