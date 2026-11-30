import numpy as np, wave
SR=48000; DUR=151.2; N=int(SR*DUR)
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
W=0.5   # camera/transition whooshes at half volume (user preference)
def zap(d=0.35):
    n=int(d*SR);t=np.arange(n)/SR;fr=1800*np.exp(-t*6)+400;return np.sin(2*np.pi*np.cumsum(fr)/SR)*env(n,0.002,0.12)*0.6
def lampclick(): return click()*0.8+tone(1200,0.03,0.001,0.02)*0.4
def rise(d,f0=300,f1=1200):
    n=int(d*SR);t=np.arange(n)/SR;fr=f0+(f1-f0)*(t/d)**2;return np.sin(2*np.pi*np.cumsum(fr)/SR)*0.35*np.minimum(1,(d-t)*6)
def boop(): return tone(220,0.35,0.005,0.2,'tri')*0.7
O=[(0.1,whoosh(0.5),0.4*W),(0.16,pop(600),0.3),(0.56,pop(750),0.3),(1.08,zap(),0.35),(8.1,pop(800),0.35),
 (9.9,whoosh(0.5),0.4*W),(10.7,whoosh(0.7),0.3*W),(11.7,tick(2000),0.4),(12.4,tick(1600),0.3),
 (14.36,lampclick(),0.7),(16.1,whoosh(0.6),0.3*W),(17.8,pop(700),0.3),(18.9,lampclick(),0.7),(20.6,whoosh(0.6),0.3*W),(21.8,pop(800),0.3),
 (24.2,zap(0.5),0.45),(25.7,tick(2400),0.5),(26.3,whoosh(0.4),0.3*W),(28.3,whoosh(0.5),0.3*W),(30.3,success(),0.45),
 (30.7,whoosh(0.5),0.4*W),(34.9,whoosh(0.6),0.4*W)]
O+=[(t,tick(1800+i*150),0.4) for i,t in enumerate([36.0,36.55,37.1,38.1,38.7])]
O+=[(40.3+i*0.95,pop(500+i*90),0.35) for i in range(5)]+[(46.25,ding(1319),0.4)]
O+=[(t,tick(2200),0.35) for t in [47.95,48.7,49.4,51.0,52.7]]+[(53.47,ding(1568),0.35),(53.7,whoosh(0.6),0.3*W)]
O+=[(56.45,whoosh(0.6),0.4*W),(57.7,pop(600),0.3)]+[(t,zap(0.3),0.3) for t in [59.4,61.9,64.3]]+[(t,pop(800),0.3) for t in [60.2,63.1,65.1]]
O+=[(66.85,whoosh(0.5),0.4*W),(67.0,zap(0.5),0.3),(69.6,rise(1.0),0.4),(72.85,boop(),0.6),(74.2,pop(600),0.3),
 (76.15,whoosh(0.5),0.4*W),(77.6,pop(700),0.4),(80.6,tick(2000),0.4),(82.2,pop(800),0.4),(83.8,chime_glow(),0.35)]
import sys; sys.path.insert(0,'..')
from plan import *
# original events: o-time -> original video time -> new video time
for t0,x,g in O: add(sfx,remap_video_t(t0/S),x,g)
# insert events (raw insert-audio times -> new video time)
starts=[];acc=0
for c,n in zip(CUTF,NFR):
    starts.append((c+acc)/30); acc+=n
def ins_t(k,raw): return starts[k]+LEAD+(raw-SEGS[k][0])/SP
IE=[(0,0.1,whoosh(0.5),0.4*W),(0,5.3,pop(600),0.3),(0,8.4,pop(650),0.3),(0,11.9,pop(700),0.3),(0,15.1,pop(750),0.3),(0,21.0,zap(0.4),0.3),(0,30.62,success(),0.4),
 (1,31.2,whoosh(0.5),0.4*W),(1,39.4,whoosh(0.6),0.3*W),(1,41.2,tick(1800),0.35),(1,44.8,pop(600),0.3),(1,50.4,ding(1319),0.35),(1,51.0,whoosh(0.6),0.3*W),(1,54.1,pop(650),0.3),(1,60.05,success(),0.4),
 (2,60.85,whoosh(0.5),0.4*W),(2,64.0,pop(600),0.3),(2,66.4,whoosh(0.6),0.3*W),(2,69.5,ding(1568),0.3),
 (3,70.35,whoosh(0.5),0.4*W),(3,71.5,pop(600),0.3),(3,76.4,pop(700),0.3),(3,80.3,pop(800),0.3),(3,82.15,success(),0.35),
 (4,83.5,pop(600),0.3),(4,87.2,boop(),0.5)]
for k,raw,x,g in IE: add(sfx,ins_t(k,raw),x,g)
# ---- voice track ----
import wave as wv
def rd(p):
    with wv.open(p) as f: return np.frombuffer(f.readframes(f.getnframes()),dtype=np.int16).astype(np.float32)/32768
vo=rd('../../v5/audio/voz.wav'); vi=rd('ins_fast.wav')
voice=np.zeros(N); pos=0; prev=0
for k,(c,n) in enumerate(zip(CUTF,NFR)):
    a=int(prev/30*SR); b=int(c/30*SR); seg_=vo[a:b]; voice[pos:pos+len(seg_)]=seg_[:N-pos]; pos+=len(seg_)
    ia=int(SEGS[k][0]/SP*SR); ib=int(SEGS[k][1]/SP*SR); s2=vi[ia:ib]
    # short fades to avoid clicks
    f=min(480,len(s2)//4); s2=s2.copy(); s2[:f]*=np.linspace(0,1,f); s2[-f:]*=np.linspace(1,0,f)
    st=pos+int(LEAD*SR); voice[st:st+len(s2)]+=s2[:max(0,N-st)]
    pos+=int(n/30*SR); prev=c
a=int(prev/30*SR); seg_=vo[a:]; voice[pos:pos+len(seg_)]=seg_[:N-pos]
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

w('voice.wav',voice)
