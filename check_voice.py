import json,sys,numpy as np,soundfile as sf,scipy.signal as ss
import vtest as v, tts, sherpa_onnx
TL=json.load(open(sys.argv[2])); x,sr=sf.read(sys.argv[1]); m=x.mean(1) if x.ndim>1 else x; m=ss.resample_poly(m,1,3).astype(np.float32) if sr==48000 else m
tot=[]
for k,l in TL['lines'].items():
    a=int((l['t0']-.25)*16000); b=int((l['t1']+.35)*16000); s=v.rec.create_stream()
    try: s.set_option('max_tokens_per_second','12')
    except Exception: pass
    s.accept_waveform(16000,np.r_[m[max(0,a):b],np.zeros(4000,np.float32)]); v.rec.decode_stream(s); h=s.result.text.strip(); c=tts.cer(l['say'],h); tot.append(c)
    if c>.12 or '-v' in sys.argv: print(k,round(c,2),'|',h)
print('mean CER',round(float(np.mean(tot)),3))
