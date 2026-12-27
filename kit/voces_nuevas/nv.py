import numpy as np,sys,json,re,difflib,soundfile as sf,librosa,scipy.signal as S
sys.path[:0]=["/home/claude/canal"];import sherpa_onnx as so
D="/home/claude/canal/voces/st3/";b=open(D+"voice.bin","rb").read();h=np.frombuffer(b[:48],np.int64);f=np.frombuffer(b[48:],np.float32)
T=f[:128000].reshape(10,50,256);P=f[128000:].reshape(10,8,16)
def guarda(M,fn):
    """M: lista de pesos {sid:peso} (ttl) y, si se da, otros para el ritmo"""
    t=np.stack([sum(w*T[k] for k,w in m[0].items()) for m in M]).astype(np.float32);p=np.stack([sum(w*P[k] for k,w in m[1].items()) for m in M]).astype(np.float32)
    n=len(M);open(fn,"wb").write(np.array([n,50,256,n,8,16],np.int64).tobytes()+t.tobytes()+p.tobytes())
def motor(fn):return so.OfflineTts(so.OfflineTtsConfig(model=so.OfflineTtsModelConfig(supertonic=so.OfflineTtsSupertonicModelConfig(duration_predictor=D+"duration_predictor.int8.onnx",text_encoder=D+"text_encoder.int8.onnx",vector_estimator=D+"vector_estimator.int8.onnx",vocoder=D+"vocoder.int8.onnx",tts_json=D+"tts.json",unicode_indexer=D+"unicode_indexer.bin",voice_style=fn),num_threads=2)))
def di(tts,t,sid,vel=.95,pasos=24):
    g=so.GenerationConfig();g.sid=sid;g.speed=vel;g.num_steps=pasos;g.extra={"lang":"es"};a=tts.generate(t,g);x=np.array(a.samples,np.float32);i=np.where(np.abs(x)>.012*np.abs(x).max())[0];return x[max(0,i[0]-900):i[-1]+3000],a.sample_rate
def f0(x,sr):
    q=librosa.pyin(librosa.resample(x,orig_sr=sr,target_sr=16000),fmin=50,fmax=330,sr=16000,frame_length=1024)[0];q=q[~np.isnan(q)];return float(np.median(q)),float(np.std(12*np.log2(q/np.median(q))))
