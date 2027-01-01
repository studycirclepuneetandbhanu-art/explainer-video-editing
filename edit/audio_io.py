import wave,numpy as np
SR=48000
def rd(f):
    w=wave.open(f);return np.frombuffer(w.readframes(-1),np.int16).astype(np.float64)/32768
def wr(f,a):
    w=wave.open(f,'wb');w.setnchannels(1 if a.ndim==1 else 2);w.setsampwidth(2);w.setframerate(SR);w.writeframes((np.clip(a,-1,1)*32767).astype(np.int16).tobytes());w.close()
