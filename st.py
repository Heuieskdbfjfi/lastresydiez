import sherpa_onnx as so,numpy as np,os
D="/home/claude/canal/voces/st3/"
_t=so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+"duration_predictor.int8.onnx",text_encoder=D+"text_encoder.int8.onnx",vector_estimator=D+"vector_estimator.int8.onnx",vocoder=D+"vocoder.int8.onnx",tts_json=D+"tts.json",unicode_indexer=D+"unicode_indexer.bin",voice_style=D+"voice.bin"),num_threads=2)))
def say(t,sid,speed=1.05,steps=16):
    g=so.GenerationConfig();g.sid=sid;g.speed=speed;g.num_steps=steps;g.extra={"lang":os.environ.get("IDIOMA","es")}
    a=_t.generate(t,g);return np.array(a.samples,dtype=np.float32),a.sample_rate
N=_t.num_speakers
W="/home/claude/canal/voces/whisper/base-"
def asr(x,sr):
    global _r
    try:_r
    except NameError:_r=so.OfflineRecognizer.from_whisper(encoder=W+"encoder.onnx",decoder=W+"decoder.onnx",tokens=W+"tokens.txt",language=os.environ.get("IDIOMA","es"),num_threads=2)
    s=_r.create_stream();s.accept_waveform(sr,x);_r.decode_stream(s);return s.result.text
