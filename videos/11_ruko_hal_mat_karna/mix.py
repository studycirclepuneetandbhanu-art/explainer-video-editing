import numpy as np,json,soundfile as sf
from scipy.signal import butter,sosfilt
R=44100;J=json.load(open('tl.json'));S=J['S'];T=J['T'];N=int(T*R);rng=np.random.default_rng(4)
F=lambda i,f:S[i]['s']+S[i]['d']*f
vo=np.zeros(N+R);mu=np.zeros(N+R);fx=np.zeros(N+R)
def add(b,x,t,g=1):
    i=max(0,int(t*R)); x=x[:len(b)-i]; b[i:i+len(x)]+=g*x
for i,s in enumerate(S):
    a,_=sf.read(f'vo/f{i:02d}.wav'); add(vo,a/np.sqrt((a[np.abs(a)>.01]**2).mean())*.14,s['s'])
vo=sosfilt(butter(2,85,'hp',fs=R,output='sos'),vo); vo=np.tanh(vo*1.5)/1.5
t=lambda d:np.arange(int(d*R))/R
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'bp',fs=R,output='sos'),x)
# music: 108 bpm, Am F C G
B=60/108;ch=[[57,60,64,69],[53,57,60,65],[48,55,60,64],[55,59,62,67]];hz=lambda m:440*2**((m-69)/12)
def kick():x=t(.28);return np.sin(2*np.pi*(48*x+22*(1-np.exp(-x*28))/5))*np.exp(-x*13)
def hat():x=t(.06);return bp(rng.normal(size=len(x)),6000,14000)*np.exp(-x*70)
def clap():x=t(.16);return bp(rng.normal(size=len(x)),900,4500)*np.exp(-x*26)
def pl(m,d=.42):x=t(d);f=hz(m);return sum(np.sin(2*np.pi*f*k*x)*np.exp(-x*(7+4*k))/k for k in(1,2,3))*np.minimum(1,x/.004)
def bs(m):x=t(B*.9);f=hz(m-12 if m>50 else m);return np.tanh(2*np.sin(2*np.pi*f*x))*np.exp(-x*3)*np.minimum(1,x/.006)
k=0;tb=S[1]['s']-B*0
while tb+k*B/2<T-.5:
    x=tb+k*B/2;c=ch[(k//8)%4];full=x<S[9]['s'] or x>S[10]['s']
    add(mu,pl(c[[0,2,1,3,2,1,3,2][k%8]]+12),x,.11)
    if full:
        if k%2==0:add(mu,kick(),x,.5 if k%4==0 else .33)
        if k%4==2:add(mu,clap(),x,.3)
        add(mu,hat(),x,.1)
        if k%4 in(0,3):add(mu,bs(c[0]),x,.13)
    k+=1
# ducking under the voice
e=np.convolve(np.abs(vo),np.ones(4410)/4410,'same');mu*=1-.5*np.clip(e/.05,0,1)
def whoosh(d=.35):x=t(d);return bp(rng.normal(size=len(x)),500,5000)*np.sin(np.pi*x/d)**2
def popf(f=520):x=t(.11);return np.sin(2*np.pi*(f*x+900*x*x))*np.exp(-x*34)
def ding(m):x=t(.9);return sum(a*np.sin(2*np.pi*hz(m)*r*x)*np.exp(-x*q) for a,r,q in((1,1,5),(.4,2.0,8),(.2,3.01,12)))*np.minimum(1,x/.003)
def boom():x=t(.6);return np.sin(2*np.pi*(45*x+5*(1-np.exp(-x*18))))*np.exp(-x*7)+.35*bp(rng.normal(size=len(x)),200,2500)*np.exp(-x*28)
add(fx,boom(),.0,.55);add(fx,boom(),F(0,.38),.35)
for a in(S[1]['s']-.2,S[2]['s']-.15,S[6]['s']-.1,S[7]['s']-.15,S[8]['s']-.15,S[9]['s']-.15,S[10]['s']-.2,S[11]['s']-.15):add(fx,whoosh(),a,.28)
for a in(S[1]['s'],F(1,.44),F(10,.2),F(10,.52)):add(fx,popf(430),a,.22)
for i in range(3):
    add(fx,popf(450+120*i),S[2]['s']+.25+i*.16,.24);add(fx,popf(450+120*i),S[11]['s']+.05+i*.12,.24);add(fx,whoosh(.2),S[9]['s']+.02+i*.11,.14)
    add(fx,popf(600),S[3+i]['s']+.36,.2)
add(fx,ding(76),F(3,.52),.13);add(fx,ding(76),F(4,.6),.13)
x=t(.35);add(fx,np.tanh(3*np.sin(2*np.pi*150*x))*np.exp(-x*9),F(5,.52),.12)
for a,m in((F(6,.77),69),(F(7,.6),79),(F(8,.68),81)):add(fx,boom(),a,.45);add(fx,ding(m),a+.03,.13)
add(fx,ding(81),F(11,.42),.13);add(fx,ding(88),F(11,.42)+.1,.1)
o=(vo+mu*.42+fx*.62)[:N];o[-int(.5*R):]*=np.linspace(1,0,int(.5*R))
sf.write('mix.wav',np.stack([o,o],1)/max(1,np.abs(o).max()/.98),R);rms=lambda z:20*np.log10(np.sqrt((z[:N]**2).mean()))
print('voice %.1f music %.1f fx %.1f dB'%(rms(vo),rms(mu*.42),rms(fx*.62)))
