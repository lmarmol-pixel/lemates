import numpy as np, wave
SR=48000; DUR=71.0; N=int(SR*DUR)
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

# --- table clacks while it rocks (rock freq 1.45 Hz -> 2.9 impacts/s) ---
def gap_at(t):
    # coarse: matches animation (rocking with gap) intervals
    if t<4.45: return 1-max(0,(t-3.4)/1.05)
    if 12.0<t<14.6: return 1-(t-12.4)/2.2 if t>12.4 else 1
    if 21.0<t<27.6 or 29.7<t<41.7: return 1
    if 41.7<=t<48.3: return min(1,(t-41.75)/2.6)
    if 48.3<=t<49.6: return max(0,1-(t-48.3)/1.3)
    if 58.6<t<59.3 or 61.1<t<62.2: return 1
    return 0
k=0
while True:
    t=(k+0.5)/2.9/1.0; t=k/(2*1.45)+0.25/1.45
    if t>DUR: break
    g=gap_at(t)
    if g>0.05: add(sfx,t,clack(),0.18*g + (0.15*g if t<4.5 else 0))
    k+=1
# glass rattle in hook
for i in range(int(4.4*60)):
    t=i/60; 
    if rng.random()<0.35: add(sfx,t,tone(2400+rng.random()*900,0.03,0.001,0.006),0.05)

events=[
 (0.05,whoosh(0.4),0.5),(1.38,thud(),0.9),(1.9,whoosh(0.55),0.8),(3.0,whoosh(0.35),0.4),(4.5,ding(1568),0.35),
 (6.62,whoosh(0.35),0.4),(6.7,pop(500),0.6),(6.87,pop(600),0.6),(7.04,pop(700),0.6),
 (8.45,buzz(),0.55),(10.45,buzz(),0.55),
 (11.5,whoosh(0.45),0.6),(12.15,whoosh(0.5),0.5),(14.9,success(),0.6),
 (16.35,thud(),0.5),(16.45,click(),0.6),(19.3,whoosh(0.4),0.35),
 (20.3,thud(),1.0),(21.9,whoosh(0.6),0.5),
 (22.5,pop(800),0.35),(22.58,pop(850),0.35),(22.66,pop(900),0.35),(22.74,pop(950),0.35),
 (23.9,whoosh(0.35),0.35),(24.2,whoosh(0.35),0.35),
 (25.9,boing(),0.6),(27.5,whoosh(0.5),0.4),(28.25,tick(1600),0.5),(28.35,tick(2000),0.5),
 (29.8,whoosh(0.5),0.5),(30.0,thud(),0.4),
 (30.4,pop(700),0.45),(30.65,pop(900),0.45),(30.9,pop(700),0.45),(31.15,pop(700),0.45),
 (31.45,whoosh(0.5),0.45),(32.4,tick(1800),0.6),(34.0,tick(2200),0.6),(35.5,ding(988),0.4),
 (35.3,pop(600),0.4),(38.9,whoosh(0.4),0.45),(40.6,pop(650),0.4),
 (41.55,ding(1175),0.45),(44.3,tick(2200),0.5),(45.0,whoosh(0.6),0.3),
 (49.6,chime_glow(),0.6),(50.6,pop(650),0.4),(53.0,whoosh(0.5),0.45),(54.4,success(),0.6),
 (55.55,thud(),0.4),(56.55,click(),0.9),(56.62,tone(1800,0.2,0.002,0.05),0.4),
 (57.5,whoosh(0.6),0.4),(59.4,tick(1500),0.5),(61.1,whoosh(0.5),0.5),(62.2,success(),0.6),
 (64.85,pop(600),0.6),(65.7,pop(750),0.6),(66.6,pop(900),0.6),
 (68.3,whoosh(0.7),0.6),(68.9,chime_glow(),0.5),
]
for t0,x,g in events: add(sfx,t0,x,g)

# --- music: soft pluck arpeggios, 104 bpm ---
def pluck(f,d=0.9):
    n=int(d*SR); p=int(SR/f); buf=rng.uniform(-1,1,p); out=np.zeros(n)
    for i in range(n):
        out[i]=buf[i%p]; buf[i%p]=0.996*0.5*(buf[i%p]+buf[(i+1)%p])
    return out*env(n,0.002,0.5)
bpm=104; beat=60/bpm; eighth=beat/2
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
