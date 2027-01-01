import json,subprocess,os,numpy as np
from audio_io import rd,wr,SR
P=json.load(open('plan.json'));SP=P['SP'];E=os.path.dirname(os.path.abspath(__file__))
subprocess.run(['ffmpeg','-v','error','-y','-i','a48.wav','-af',f'highpass=f=75,arnndn=m={E}/dl/bd.rnnn:mix=0.92','dn.wav'],check=True)
a=rd('dn.wav');o=[];F=int(.012*SR)
for s,e,_,n in P['edl']:
    L=int(round(n*SP/30*SR));x=a[int(s*SR):int(s*SR)+L].copy();x=np.pad(x,(0,L-len(x)));x[:F]*=np.linspace(0,1,F);x[-F:]*=np.linspace(1,0,F);o.append(x)
wr('cut.wav',np.concatenate(o))
subprocess.run(['ffmpeg','-v','error','-y','-i','cut.wav','-af',"agate=threshold=0.012:ratio=3:attack=4:release=120:range=0.15,"+(f"atempo={SP}," if SP!=1 else "")+
 "equalizer=f=150:t=q:w=0.9:g=3.5,equalizer=f=420:t=q:w=1.1:g=-2.5,equalizer=f=3200:t=q:w=0.9:g=3,treble=g=2.5:f=9000,deesser=i=0.25,"
 "acompressor=threshold=0.09:ratio=3.5:attack=6:release=90:makeup=2.2,dynaudnorm=f=250:g=9:p=0.9:m=4,alimiter=limit=0.9",'-ar','48000','voice.wav'],check=True)
