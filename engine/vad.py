import sherpa_onnx,wave,numpy as np,json
w=wave.open('a16.wav');a=np.frombuffer(w.readframes(-1),np.int16).astype(np.float32)/32768
c=sherpa_onnx.VadModelConfig();c.silero_vad.model='vad.onnx';c.silero_vad.min_silence_duration=0.2;c.silero_vad.min_speech_duration=0.15;c.silero_vad.threshold=0.4;c.silero_vad.max_speech_duration=20;c.sample_rate=16000
v=sherpa_onnx.VoiceActivityDetector(c,buffer_size_in_seconds=300)
for i in range(0,len(a)-512,512):v.accept_waveform(a[i:i+512])
v.flush();o=[]
while not v.empty():
    s=v.front;o.append([s.start/16000,(s.start+len(s.samples))/16000]);v.pop()
json.dump(o,open('vad.json','w'));print(len(o));print([(round(x,2),round(y,2)) for x,y in o])
