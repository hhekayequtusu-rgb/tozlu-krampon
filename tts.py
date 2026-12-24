"""Voice every line: several takes, keep the one the recognizer understands best."""
import json,sys,os,re,numpy as np,soundfile as sf,sherpa_onnx
import vtest as v
try: from mos import mos
except Exception as e: mos=None; print('no naturalness rater, choosing takes by clarity and pitch only:',e)
ONES=['','bir','iki','üç','dört','beş','altı','yedi','sekiz','dokuz']; TENS=['','on','yirmi','otuz','kırk','elli','altmış','yetmiş','seksen','doksan']
def words(n):
    if n==0: return 'sıfır'
    o=[]
    if n>=1000: o+=([] if n//1000==1 else [words(n//1000)])+['bin']; n%=1000
    if n>=100: o+=([] if n//100==1 else [ONES[n//100]])+['yüz']; n%=100
    if n>=10: o.append(TENS[n//10]); n%=10
    if n: o.append(ONES[n])
    return ' '.join(o)
def norm(s):
    s=s.replace('4,5','dört buçuk').replace('4.5','dört buçuk').replace('İ','i').replace('I','ı').lower()
    s=re.sub(r'\d+',lambda m:' '+words(int(m[0]))+' ',s)
    s=s.replace('â','a').replace('î','i').replace('û','u')
    return re.sub(r"[^a-zçğıöşü]",'',s)
def cer(a,b):
    a,b=norm(a),norm(b); d=np.arange(len(b)+1)
    for i,x in enumerate(a,1):
        p=d.copy(); d[0]=i
        for j,y in enumerate(b,1): d[j]=min(p[j]+1,d[j-1]+1,p[j-1]+(x!=y))
    return d[-1]/max(1,len(a))
def trim(x,sr,pad=.03):
    n=int(.01*sr); r=np.sqrt(np.array([(x[i:i+n]**2).mean() for i in range(0,len(x)-n,n)])+1e-12); th=max(r.max()*.012,1e-4)
    k=np.where(r>th)[0]; a=max(0,k[0]*n-int(pad*sr)); b=min(len(x),(k[-1]+1)*n+int((pad+.05)*sr)); y=x[a:b].copy()
    f=int(.008*sr); y[:f]*=np.linspace(0,1,f); y[-f:]*=np.linspace(1,0,f); return y
def pauses(x,sr,minlen=.11):
    n=int(.01*sr); r=np.sqrt(np.array([(x[i:i+n]**2).mean() for i in range(0,len(x)-n,n)])+1e-12); q=r<r.max()*.03
    out=[];i=0
    while i<len(q):
        if q[i]:
            j=i
            while j<len(q) and q[j]: j+=1
            if (j-i)*.01>=minlen and i>5 and j<len(q)-5: out.append((round(i*.01,3),round(j*.01,3)))
            i=j
        else: i+=1
    return out
def synth(m,text,sid,steps,speed):
    g=sherpa_onnx.GenerationConfig(); g.sid=sid; g.num_steps=steps; g.speed=speed; g.extra={'lang':'tr'}
    a=m.generate(text,g); return np.array(a.samples,dtype=np.float32),a.sample_rate
if __name__=='__main__':
    ep=sys.argv[1]; only=sys.argv[2].split(',') if len(sys.argv)>2 else None; takes=int(sys.argv[3]) if len(sys.argv)>3 else 5
    S=json.load(open(f'{ep}/script.json')); V=S['voice']; m=v.st(); os.makedirs(f'{ep}/vo',exist_ok=True)
    P=f'{ep}/vo/lines.json'; L=json.load(open(P)) if os.path.exists(P) else {}
    for id_,disp,say,*sp in S['lines']:
        if only and id_ not in only: continue
        best=None
        for k in range(takes):
            x,sr=synth(m,say or disp,V['sid'],V['steps'],sp[0] if sp else V['speed']); x=trim(x,sr); t=v.asr(x,sr); c=cer(say or disp,t); f=v.f0(x,sr); rg=12*np.log2(f[2]/f[1]) if f[1] else 0
            n=mos(x,sr) if mos else 0
            sc=c-.004*rg-.3*n   # clear, lively, natural
            if best is None or sc<best[0]: best=(sc,c,t,x,rg,k,n)
        _,c,t,x,rg,k,n=best; sf.write(f'{ep}/vo/{id_}.wav',x,sr); L[id_]={'dur':round(len(x)/sr,3),'pauses':pauses(x,sr),'cer':round(float(c),3),'natural':round(float(n),2),'heard':t}
        print(id_,f"{len(x)/sr:.2f}s take{k} cer {c:.2f} rng {rg:.1f}st natural {n:.2f}",L[id_]['pauses'],'|',t,flush=True)
    json.dump(L,open(P,'w'),ensure_ascii=False,indent=1); print('speech',round(sum(L[i]['dur'] for i,*_ in S['lines']),1),'s')
