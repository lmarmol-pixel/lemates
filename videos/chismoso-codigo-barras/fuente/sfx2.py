import numpy as np, wave
SR=48000; DUR=58.8; N=int(SR*DUR)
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

S=1.12
def errpip(): # cash register error beep
    return 0.55*np.concatenate([tone(880,0.12,0.002,0.1,'sq'),tone(587,0.3,0.002,0.2,'sq')])
def key(): return tone(1500+rng.random()*400,0.04,0.001,0.01)*0.7+0.3*noise(0.04,0.5)*env(int(0.04*SR),0.001,0.008)
ev=[]
for i in range(13): ev.append((i*1.25/13,key(),0.5))
for i in range(8): ev.append((28.75+i*0.15,key(),0.5))
O=[(1.3,errpip(),0.9),(3.1,pop(500),0.6),(3.15,whoosh(0.4),0.4),(6.85,pop(400),0.4),(6.7,whoosh(0.6),0.45),
 (7.9,whoosh(0.4),0.4),(11.1,pop(700),0.5),(14.85,thud(),0.5),(14.9,click(),0.5),(16.0,whoosh(0.5),0.35),
 (17.0,whoosh(0.6),0.5)]
O+=[(17.25+i*0.05,tick(1800+i*60),0.25) for i in range(12)]
O+=[(t,pop(650+i*25),0.45) for i,t in enumerate([18.45,19.3,19.85,20.35,20.6,20.7,20.8,20.9,21.0,21.1,21.2,21.3])]
O+=[(21.1+i*0.13+0.15,tick(2400),0.4) for i in range(12)]
O+=[(22.7,ding(988),0.45),(22.75,pop(600),0.35),(23.9,whoosh(0.4),0.35),(25.1,whoosh(0.8),0.45),(26.2,ding(1319),0.5),
 (27.2,whoosh(0.5),0.45),(27.85,success(),0.6),(28.55,whoosh(0.4),0.4),(30.75,thud(),0.5),(31.55,whoosh(0.6),0.35)]
O+=[(31.55+i*0.06,tick(2200),0.25) for i in range(12)]
O+=[(33.15,whoosh(0.7),0.4),(34.6,boing(),0.4),(36.45,errpip(),1.0),(36.5,thud(),0.6),(38.4,thud(),1.0),(40.3,whoosh(0.5),0.4),
 (40.7,whoosh(0.6),0.45)]
O+=[(41.75+i*0.17,pop(500+i*40),0.35) for i in range(10)]
O+=[(43.7+i*0.07,tick(2600),0.3) for i in range(10)]
O+=[(44.6,success(),0.55),(45.1,pop(600),0.35),(48.1,ding(1175),0.35),(50.3,ding(1568),0.3),(51.1,whoosh(0.5),0.45),
 (51.75,click(),1.0),(51.82,tone(1800,0.2,0.002,0.05),0.4),(51.3,whoosh(0.6),0.4)]
O+=[(53.1+i*0.35,pop(700+i*60),0.5) for i in range(4)]
O+=[(56.8,whoosh(0.6),0.45),(57.5,tone(120,0.3,0.01,0.1),0.4),(58.7,pop(400),0.5),(59.5,pop(650),0.5),
 (60.3,key(),0.5),(60.6,key(),0.5),(60.9,key(),0.5),(60.8,pop(800),0.55),(63.05,boing(),0.35)]
for t0,x,g in ev+O: add(sfx,t0/S,x,g)
# --- music: soft pluck arpeggios, 104 bpm ---
def pluck(f,d=0.9):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.996*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*env(n,0.002,0.5)
bpm=112; beat=60/bpm; eighth=beat/2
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
