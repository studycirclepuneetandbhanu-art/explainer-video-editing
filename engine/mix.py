import json,numpy as np,subprocess
from audio_io import rd,wr,SR
from scipy.signal import butter,sosfilt
P=json.load(open('plan.json'));D=P['N']/30;n=int(D*SR)+SR;rng=np.random.default_rng(4)
import sys,os;sys.path.insert(0,os.getcwd());import spec;MU=getattr(spec,'MUSIC',(100,0));NOMUSIC=MU is None;MU=MU or (100,0)   # MUSIC=None: voice and effects only
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a:sosfilt(butter(2,a,'low',fs=SR,output='sos'),x); hp=lambda x,a:sosfilt(butter(2,a,'high',fs=SR,output='sos'),x)
T=lambda d:np.arange(int(d*SR))/SR
def add(b,x,t,g=1,pan=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    e=min(b.shape[1],i+len(x))
    if e>i: b[0,i:e]+=x[:e-i]*g*(1-max(0,pan));b[1,i:e]+=x[:e-i]*g*(1+min(0,pan))
# --- original music, 100 bpm
M=np.zeros((2,n));bt=60/MU[0];f=lambda m:440*2**((m-69)/12)
def kick():t=T(.3);return np.sin(2*np.pi*(48*t+9*(1-np.exp(-t*32))))*np.exp(-t*13)
def clap():t=T(.2);return bp(rng.normal(size=len(t)),900,3800)*np.exp(-t*24)*1.4
def hat(d=45):t=T(.09);return hp(rng.normal(size=len(t)),7500)*np.exp(-t*d)
def pluck(m,d=.5):t=T(d);return (np.sin(2*np.pi*f(m)*t)+.35*np.sin(4*np.pi*f(m)*t)*np.exp(-t*9)+.15*np.sin(6*np.pi*f(m)*t)*np.exp(-t*16))*np.exp(-t*7)*np.minimum(1,t*400)
def pad(ms,d):t=T(d);x=sum(np.sin(2*np.pi*f(m)*t*(1+c))+.3*np.sin(4*np.pi*f(m)*t*(1-c)) for m in ms for c in(-.0025,.0025));return lp(x,1400)*np.minimum(1,t/.15)*np.minimum(1,(d-t)/.2)
def bass(m,d):t=T(d);return np.tanh(1.6*np.sin(2*np.pi*f(m)*t))*np.exp(-t*3.2)*np.minimum(1,t*200)
K,Cp,H=kick(),clap(),hat();ch=[[(57,60,64,67),(53,57,60,64),(60,64,67,71),(55,59,62,69)],[(53,57,60,64),(55,59,62,65),(52,55,59,62),(57,60,64,67)],[(60,64,67,71),(57,60,64,67),(53,57,60,64),(55,59,62,65)],[(62,65,69,72),(58,62,65,69),(53,57,60,64),(60,64,67,70)]][MU[1]]
bar=0
while bar*4*bt<D:
    c=ch[bar%4];t0=bar*4*bt;add(M,pad(c,4*bt),t0,.045)
    full=bar>=1
    for b in range(4):
        if b in(0,2) : add(M,K,t0+b*bt,.55)
        if b==2: add(M,K,t0+(b+.75)*bt,.3)
        if b in(1,3) and full:add(M,Cp,t0+b*bt,.16)
        for h in range(2):add(M,H,t0+(b+h/2)*bt,.05 if h else .03,.3)
    for b,d in((0,.5),(.75,.3),(2,.5),(3.25,.3)):add(M,bass(c[0]-24+(12 if c[0]<56 else 0),d*1.6),t0+b*bt,.22)
    for k,i in enumerate([0,2,1,3,2,1,3,2] if bar%2 else [3,1,2,0,2,3,1,2]):
        if full or k%2==0:add(M,pluck(c[i]+12),t0+k*bt/2,.085,-.35 if k%2 else .35)
    bar+=1
M=M[:, :n]
# --- sfx
def whoosh(d=.42,up=1):
    t=T(d);x=rng.normal(size=len(t));o=np.zeros_like(t);B=1024;w=np.hanning(2*B)
    for i in range(0,len(t)-2*B,B):
        u=i/len(t);fc=400*(14**(np.sin(np.pi*u*.85)));X=np.fft.rfft(x[i:i+2*B]*w);q=np.fft.rfftfreq(2*B,1/SR);o[i:i+2*B]+=np.fft.irfft(X*np.exp(-(np.log((q+1)/fc)/.45)**2))
    return o/np.abs(o).max()*np.sin(np.pi*np.minimum(1,t/d))**1.3
def pop():t=T(.11);return np.sin(2*np.pi*(380*t+9*(1-np.exp(-t*55))*1.6))*np.exp(-t*38)
def tick():t=T(.05);return np.sin(2*np.pi*1900*t)*np.exp(-t*110)
def bell(m,d):t=T(d);return (np.sin(2*np.pi*f(m)*t)+.4*np.sin(2*np.pi*f(m)*2.01*t)*np.exp(-t*4)+.22*np.sin(2*np.pi*f(m)*3.02*t)*np.exp(-t*8))*np.exp(-t*4.2)*np.minimum(1,t*600)
def chime(ns,gap,d):
    o=np.zeros(int((len(ns)*gap+d)*SR)+9)
    for k,m in enumerate(ns):b=bell(m,d);i=int(k*gap*SR);o[i:i+len(b)]+=b
    return o/np.abs(o).max()
def boom():t=T(.7);return (np.sin(2*np.pi*(42*t+6*(1-np.exp(-t*20))))*np.exp(-t*6)+.25*lp(rng.normal(size=len(t)),900)*np.exp(-t*18))
def riser():t=T(2/1.5*1.5*.69);u=t/t[-1];return bp(rng.normal(size=len(t)),600,7000)*u**2*.5+np.sin(2*np.pi*np.cumsum(200+700*u**2)/SR)*u**2*.25
def click():t=T(.06);return (bp(rng.normal(size=len(t)),1500,6000)*np.exp(-t*140)+.6*np.sin(2*np.pi*900*t)*np.exp(-t*90))
def swish():
    w=whoosh(.2);o=np.zeros(int(.5*SR));o[:len(w)]+=w;o[int(.24*SR):int(.24*SR)+len(w)]+=w*.9;return o
G=dict(whoosh=.30,pop=.42,tick=.16,ding=.20,chime=.42,chime2=.24,boom=.6,riser=.28,click=.5,swish=.3)
W={k:fn for k,fn in dict(whoosh=whoosh,pop=pop,tick=tick,ding=lambda:bell(84,.6),chime=lambda:chime([72,76,79,84],.085,1.3),chime2=lambda:chime([79,84],.09,.8),boom=boom,riser=riser,click=click,swish=swish).items()}
X=np.zeros((2,n));last={}
for t,k,g in sorted(json.load(open('sfx.json'))):
    if t-last.get(k,-9)<.12: continue
    last[k]=t;x=W[k]();off=.16 if k=='whoosh' else 0;add(X,x,t-off,G[k]*g,rng.uniform(-.25,.25) if k in('whoosh','tick') else 0)
v=rd('voice.wav');v=np.pad(v,(0,max(0,n-len(v))))[:n]
env=np.sqrt(np.convolve(v**2,np.ones(4800)/4800,'same'));duck=1-.62*np.clip(env/.06,0,1);duck=np.convolve(duck,np.hanning(9600)/np.hanning(9600).sum(),'same')
t=np.arange(n)/SR;fade=np.minimum(1,t/.15)*np.clip((D-t)/1.0,0,1)
vr=np.sqrt((v[np.abs(v)>.02]**2).mean());M*=vr*10**(-11/20)/np.sqrt((M**2).mean())*(not NOMUSIC)
mix=np.stack([v,v])+M*duck*fade+X*.75*np.clip((D-t)/.15,0,1)
mix=mix[:,:int(D*SR)];mix/=max(1,np.abs(mix).max())/.97
wr('mix.wav',mix.T)
mm=(M*duck*fade)[0];sp=env>.06;print('voice rms',20*np.log10(vr),'music under voice','none' if NOMUSIC else 20*np.log10(np.sqrt((mm[sp]**2).mean())))
subprocess.run(['ffmpeg','-v','error','-y','-i','mix.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=7,alimiter=limit=0.87:level=0','-ar','48000','final.wav'],check=True)
