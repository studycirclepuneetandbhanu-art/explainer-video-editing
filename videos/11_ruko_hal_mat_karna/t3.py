import sys,json,numpy as np; k=int(sys.argv[1])
from tts import *; from L import L
from faster_whisper import WhisperModel
from scipy.signal import resample_poly
m=WhisperModel('wm',device='cpu',compute_type='int8',cpu_threads=2)
for i in range(k,len(L),2):
    a,r=say(L[i],6,{0:1.0,3:.95,4:.95,5:.95,6:1.03,7:1.03,8:1.05,9:.98,11:1.02}.get(i,1.14),14)
    e=np.convolve(np.abs(a),np.ones(441)/441,'same'); w=np.where(e>.012)[0]; a=a[max(0,w[0]-900):w[-1]+2600]
    a[-900:]*=np.linspace(1,0,900); sf.write(f'vo/f{i:02d}.wav',a,r)
    s,_=m.transcribe(resample_poly(a,160,441).astype('float32'),language='hi',beam_size=3,word_timestamps=True)
    W=[(x.word.strip(),round(float(x.start),2)) for g in s for x in g.words]
    json.dump(dict(d=len(a)/r,w=W),open(f'vo/f{i:02d}.json','w')); print(i,round(len(a)/r,2),W,flush=True)
