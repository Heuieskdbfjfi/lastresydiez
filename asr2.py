import os,sherpa_onnx as so,numpy as np
W="/home/claude/canal/voces/wsm/small-";_r=so.OfflineRecognizer.from_whisper(encoder=W+"encoder.int8.onnx",decoder=W+"decoder.int8.onnx",tokens=W+"tokens.txt",language=os.environ.get("IDIOMA","es"),num_threads=2)
def asr(x,sr):
    s=_r.create_stream();s.accept_waveform(sr,np.pad(x.astype(np.float32),sr//3));_r.decode_stream(s);return s.result.text.strip()
