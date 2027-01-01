import sherpa_onnx,wave,numpy as np,json,sys,time
mode,k,n,lang=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
w=wave.open('a16.wav');a=np.frombuffer(w.readframes(-1),np.int16).astype(np.float32)/32768
v=json.load(open('vad.json'))
if mode=='chunk':
    g=[]
    for s,e in v:
        if g and e-g[-1][0]<24:g[-1][1]=e
        else:g.append([s,e])
    v=g
d='asr/sherpa-onnx-whisper-turbo/turbo-'
r=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=d+'encoder.int8.onnx',decoder=d+'decoder.int8.onnx',tokens=d+'tokens.txt',language=lang,num_threads=2,enable_segment_timestamps=mode=='chunk')
f=open(f'tr_{mode}_{lang}_{k}.txt','w')
for i,(s,e) in enumerate(v):
    if i%n!=k: continue
    st=r.create_stream();st.set_option('max_tokens_per_second','25');st.set_option('max_context_tokens','440');st.accept_waveform(16000,a[int(max(0,s-.15)*16000):int((e+.15)*16000)])
    r.decode_stream(st);x=st.result
    if mode=='chunk':
        for t,du,tx in zip(x.segment_timestamps,x.segment_durations,x.segment_texts): print(f'{s-.15+t:.2f}-{s-.15+t+du:.2f} {tx}',file=f,flush=True)
        if not x.segment_texts: print(f'{s:.2f}-{e:.2f} {x.text}',file=f,flush=True)
    else: print(f'{i:02d} {s:.2f}-{e:.2f} {x.text}',file=f,flush=True)
