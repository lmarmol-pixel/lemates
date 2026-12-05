import numpy as np, wave
SR=48000; DUR=83.3; N=int(SR*DUR)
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
def crack():
    a=noise(0.35,0.6)*env(int(0.35*SR),0.001,0.05)*1.2; b=thud()*0.4; return a+b[:len(a)]
def fall(d=0.8):
    n=int(d*SR);t=np.arange(n)/SR;fr=900-600*(t/d);return np.sin(2*np.pi*np.cumsum(fr)/SR)*0.35*np.minimum(1,(d-t)*5)
def rise(d,f0=300,f1=1200):
    n=int(d*SR);t=np.arange(n)/SR;fr=f0+(f1-f0)*(t/d)**2;return np.sin(2*np.pi*np.cumsum(fr)/SR)*0.35*np.minimum(1,(d-t)*6)
O=[(i*0.42,ting(),0.12) for i in range(20)]
O+=[(4.45,pop(700),0.35),(7.8,crack(),0.7),(8.7,whoosh(0.5),0.4*W)]
O+=[(14.4+i*0.1,tick(2000+(i%5)*120),0.12) for i in range(25)]
O+=[(18.0,pop(600),0.3),(20.6,rise(1.6),0.35),(21.4,pop(800),0.3),(22.4,pop(900),0.3),(23.7,pop(650),0.3),
 (27.9,whoosh(0.5),0.4*W),(31.2,pop(700),0.3),(33.1,whoosh(0.5),0.4*W)]
O+=[(34.9+i*0.06,ting(),0.18) for i in range(10)]
O+=[(36.9,ding(1568),0.25),(38.0,whoosh(0.5),0.3*W),(40.1,pop(600),0.4),(41.3,pop(700),0.4),(41.9,pop(800),0.4),(43.3,pop(650),0.3),
 (46.35,whoosh(0.5),0.4*W),(49.3,fall(1.3),0.35),(50.9,pop(600),0.3),(55.6,whoosh(0.8),0.3*W),(56.2,pop(700),0.3),(60.5,success(),0.4),
 (61.4,pop(650),0.3),(62.3,whoosh(0.6),0.3*W),(66.8,ding(1319),0.35),(69.3,crack(),0.35),(70.9,success(),0.45),
 (71.0,whoosh(0.5),0.4*W),(71.8,pop(700),0.3),(76.1,whoosh(0.5),0.4*W),(77.5,ting(),0.3)]
O+=[(79.0+i*0.12,pop(600+i*60),0.3) for i in range(5)]+[(80.5,tick(1800),0.3),(81.9,pop(700),0.3),(84.85,whoosh(0.5),0.4*W)]
O+=[(86.9+i*0.28,pop(550+i*50),0.25) for i in range(5)]+[(89.6+i*0.28,pop(550+i*50),0.25) for i in range(4)]
O+=[(91.4,pop(700),0.35),(93.5,pop(800),0.35),(95.05,chime_glow(),0.35)]
for t0,x,g in O: add(sfx,t0/S,x,g)
# --- music: soft pluck arpeggios, 104 bpm ---
def pluck(f,d=0.9):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.996*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*env(n,0.002,0.5)
bpm=96; beat=60/bpm; eighth=beat/2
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
