"""Place every voiced line on the musical grid (100 bpm, eighth = 0.3 s)."""
import json,sys,re
B=.6; Q=.3
GAP={'a1':1.2,'a2':.4,'a3':.45,'b1':4.0,'b2':.35,'b3':.35,'b4':.35,'c1':.55,'c2':.4,'c3':.6,'c4':.5,'c5':.3,'d1':.9,'d2':.55,'d3':.5,'d4':.5,'d5':.75,'d6':.2,'d7':.5,'e1':.8,'e2':.35,'e3':.35,'n':.5,'f1':2.0,'f2':.45,'f3':.35,'g1':.9,'g2':.5,'g3':.6,'g4':.6,'g5':.4,'h1':.9,'h2':.35,'h3':.35,'i1':1.1,'i2':.6,'i3':.6,'j1':1.9}
def build(ep):
    S=json.load(open(f'{ep}/script.json')); L=json.load(open(f'{ep}/vo/lines.json')); t=0.; o={}
    for id_,disp,say,*_ in S['lines']:
        a=t+GAP[id_]; k=-(-(a-1e-6)//Q); a=round(k*Q,3); d=L[id_]['dur']
        if id_=='n': d=4*2*B           # counted out one goal per two beats
        o[id_]={'t0':a,'t1':round(a+d,3),'text':disp,'say':say or disp,'pauses':L[id_]['pauses']}; t=a+d
    end=round(-(-(t+2.7)//B)*B,3)
    return {'lines':o,'end':end}
def _w(x): return sum(1.35 if ch in 'aeıioöuüâî' else 1.8 if ch in '.!?:' else 1.2 if ch==',' else .25 if ch==' ' else 1. for ch in x.lower())
def at(TL,id_,sub,after=False):
    """time a word starts inside a line: letter counts, pinned to the pauses really heard in the recording"""
    l=TL['lines'][id_]; s=l['say'].rstrip('.!?'); T=l['t1']-l['t0']; W=_w(s); f=lambda k:T*_w(s[:k])/W
    A=[(0,0.,0.)]; used=set()
    for m in re.finditer(r'[.!?:,]\s',s):
        k=m.start(); g=f(k)+.08; c=[(abs((a+b)/2-g),n) for n,(a,b) in enumerate(l['pauses']) if n not in used]
        if c and min(c)[0]<.42: n=min(c)[1]; used.add(n); a,b=l['pauses'][n]; A.append((m.end(),a,b))
    A.append((len(s),T-.04,T)); i=s.lower().index(sub.lower())+(len(sub) if after else 0)
    for (k0,_,t0),(k1,t1,_) in zip(A,A[1:]):
        if k0<=i<k1 or (k1==len(s) and i>=k0): return l['t0']+t0+(t1-t0)*_w(s[k0:i])/max(_w(s[k0:k1].rstrip('.!?:, ')),1e-6)
if __name__=='__main__':
    ep=sys.argv[1]; TL=build(ep); json.dump(TL,open(f'{ep}/timeline.json','w'),ensure_ascii=False,indent=1)
    for k,v in TL['lines'].items(): print(k,v['t0'],v['t1'],v['text'])
    print('END',TL['end'])
