import sherpa_onnx, numpy as np, soundfile as sf, time, sys, re
import os
T=os.path.join(os.path.dirname(os.path.abspath(__file__)),'tts')
def piper(name):
    d=f'{T}/{name}'
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        vits=sherpa_onnx.OfflineTtsVitsModelConfig(model=f'{d}/tr_TR-{name}-medium.onnx',tokens=f'{d}/tokens.txt',data_dir=f'{d}/espeak-ng-data'),num_threads=2))
    return sherpa_onnx.OfflineTts(c)
def st():
    d=f'{T}/supertonic'
    c=sherpa_onnx.OfflineTtsConfig(model=sherpa_onnx.OfflineTtsModelConfig(
        supertonic=sherpa_onnx.OfflineTtsSupertonicModelConfig(duration_predictor=f'{d}/duration_predictor.int8.onnx',text_encoder=f'{d}/text_encoder.int8.onnx',vector_estimator=f'{d}/vector_estimator.int8.onnx',vocoder=f'{d}/vocoder.int8.onnx',tts_json=f'{d}/tts.json',unicode_indexer=f'{d}/unicode_indexer.bin',voice_style=f'{d}/voice.bin'),num_threads=2))
    return sherpa_onnx.OfflineTts(c)
rec=sherpa_onnx.OfflineRecognizer.from_whisper(encoder=f'{T}/whisper/small-encoder.int8.onnx',decoder=f'{T}/whisper/small-decoder.int8.onnx',tokens=f'{T}/whisper/small-tokens.txt',language='tr',task='transcribe',num_threads=2)
def asr(x,sr):
    s=rec.create_stream()
    try: s.set_option('max_tokens_per_second','12')
    except Exception: pass
    s.accept_waveform(sr,x); rec.decode_stream(s); return s.result.text.strip()
def f0(x,sr):
    # autocorrelation pitch on voiced frames
    import scipy.signal as ss
    y=ss.resample_poly(x,1,max(1,sr//11025)); r=sr/ max(1,sr//11025)
    n=int(.04*r); h=int(.01*r); out=[]
    for i in range(0,len(y)-n,h):
        w=y[i:i+n]*np.hanning(n)
        if np.sqrt((w**2).mean())<.02: continue
        a=np.correlate(w,w,'full')[n-1:]; lo=int(r/350); hi=int(r/65)
        k=lo+a[lo:hi].argmax()
        if a[k]>.45*a[0]: out.append(r/k)
    return (np.median(out),np.percentile(out,10),np.percentile(out,90)) if out else (0,0,0)
TXT=["Bir Dünya Kupası'nda tam on üç gol attı. Bu rekor hâlâ kırılamadı.",
"Yardımına takımın yedek oyuncusu Stefan Brüe yetişti. Ayak numaraları aynıydı. Bruey kendi kramponlarını ona ödünç verdi.".replace('Bruey','Brüe'),
"Kramponları sahibine geri vermişti. Rekoru ise hâlâ kimseye vermedi."]
if __name__=='__main__':
    for n in ['fettah','fahrettin']:
        m=piper(n)
        for i,t in enumerate(TXT):
            t0=time.time(); a=m.generate(t,sid=0,speed=1.0); x=np.array(a.samples,dtype=np.float32)
            sf.write(f'vt/{n}_{i}.wav',x,a.sample_rate); print(n,i,f'{len(x)/a.sample_rate:.2f}s gen {time.time()-t0:.1f}s f0 {np.round(f0(x,a.sample_rate))} | {asr(x,a.sample_rate)}',flush=True)
    m=st(); print('speakers',m.num_speakers,'sr',m.sample_rate)
    for sid in range(m.num_speakers):
        for i,t in enumerate(TXT):
            g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.num_steps=8; g.speed=1.0; g.extra={'lang':'tr'}
            t0=time.time(); a=m.generate(t,g); x=np.array(a.samples,dtype=np.float32)
            sf.write(f'vt/st{sid}_{i}.wav',x,a.sample_rate); print('st',sid,i,f'{len(x)/a.sample_rate:.2f}s gen {time.time()-t0:.1f}s f0 {np.round(f0(x,a.sample_rate))} | {asr(x,a.sample_rate)}',flush=True)
