import sherpa_onnx as s,numpy as np,soundfile as sf,sys
d='vm/'
c=s.OfflineTtsConfig(model=s.OfflineTtsModelConfig(supertonic=s.OfflineTtsSupertonicModelConfig(d+'duration_predictor.onnx',d+'text_encoder.onnx',d+'vector_estimator.onnx',d+'vocoder.onnx',d+'tts.json',d+'unicode_indexer.bin',d+'voice.bin'),num_threads=2))
T=s.OfflineTts(c)
def say(t,sid,speed=1.05,steps=16):
    g=s.GenerationConfig(); g.sid=sid; g.speed=speed; g.num_steps=steps; g.extra={'lang':'hi'}
    a=T.generate(t,g); return np.array(a.samples,dtype=np.float32),a.sample_rate
