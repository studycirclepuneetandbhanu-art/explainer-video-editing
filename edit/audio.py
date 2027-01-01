import json,subprocess,wave,numpy as np
P=json.load(open('plan.json'));SR=48000
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(-1),np.int16).astype(np.float64)/32768
def wr(f,a):
    w=wave.open(f,'wb');w.setnchannels(1 if a.ndim==1 else 2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());w.close()
a=rd('dn.wav');o=[];F=int(.012*SR)
for s,e,_,n in P['edl']:
    L=int(round(n*1.5/30*SR));x=a[int(s*SR):int(s*SR)+L].copy();x=np.pad(x,(0,L-len(x)))
    x[:F]*=np.linspace(0,1,F);x[-F:]*=np.linspace(1,0,F);o.append(x)
wr('cut.wav',np.concatenate(o))
# no pitch change: time-stretch only; body + presence EQ; level; loud
subprocess.run(['ffmpeg','-v','error','-y','-i','cut.wav','-af',
 "agate=threshold=0.012:ratio=3:attack=4:release=120:range=0.15,atempo=1.5,"
 "equalizer=f=150:t=q:w=0.9:g=3.5,equalizer=f=420:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=0.9:g=3,treble=g=2.5:f=9000,deesser=i=0.25,"
 "acompressor=threshold=0.09:ratio=3.5:attack=6:release=90:makeup=2.2,dynaudnorm=f=250:g=9:p=0.9:m=4,alimiter=limit=0.9",
 '-ar','48000','voice.wav'],check=True)
v=rd('voice.wav');print(len(v)/SR,P['N']/30)
