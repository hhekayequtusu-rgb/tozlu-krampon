"""Original score (synth instruments), sound effects and final mix."""
import numpy as np, soundfile as sf, json, os, random, subprocess, sys
import tinysoundfont, scipy.signal as ss
import film as F
SR=48000; EP=F.EP; TL=F.TL; END=TL['end']; N=int((END+.05)*SR); S,E,WD=F.S,F.E,F.WD
R=random.Random(9); G=np.random.default_rng(9)
# ---------- sequencer ----------
PRG={'acc':(0,21),'gtr':(0,24),'bass':(0,32),'pizz':(0,45),'str':(0,48),'pno':(0,0),'vib':(0,11),'tpt':(0,56),'mut':(0,59),'cla':(0,71),'trem':(0,44),'brs':(0,61),'drm':(128,40),'orc':(128,48),'timp':(0,47)}
EV={k:[] for k in PRG}
def n(k,t,d,p,v,h=.006): 
    for q in (p if isinstance(p,(list,tuple)) else [p]): EV[k].append((max(0,t+R.uniform(-h,h)),d,int(q),int(max(1,min(127,v+R.uniform(-5,5))))))
def render(k):
    s=tinysoundfont.Synth(samplerate=SR); i=s.sfload(os.path.join(F.HERE,'sf/gu.sf2')); b,p=PRG[k]; ch=9 if b==128 else 0; s.program_select(ch,i,b,p,b==128) if b==128 else s.program_select(ch,i,b,p)
    q=[]
    for t,d,p,v in EV[k]: q+=[(int(t*SR),1,p,v),(int((t+d)*SR),0,p,0)]
    q.sort(key=lambda e:(e[0],e[1])); out=np.zeros((N+SR*3,2),np.float32); c=0
    def adv(to):
        nonlocal c
        while c<to: m=min(to-c,SR); out[c:c+m]=np.frombuffer(bytes(s.generate(m)),dtype=np.float32).reshape(-1,2)[:m]; c+=m
    for t,on,p,v in q:
        if t>=N: break
        adv(t); s.noteon(ch,p,v) if on else s.noteoff(ch,p)
    adv(N); return out[:N]
B=.3; SW=.10                       # beat at 200 bpm, swung eighths
def sw(b): f=b-int(b); return (int(b)+(f if abs(f-.5)>.01 else .5+SW*1.2))*B
CH={'Am6':([57,60,64,66],45),'Dm6':([57,59,62,65],50),'E7':([56,59,62,64],40),'C6':([55,57,60,64],48),'A7':([55,57,61,64],45),'Dm7':([57,60,62,65],50),'G7':([55,59,62,65],43),'F6':([57,60,62,65],41),'A6':([57,61,64,66],45),'Fm6':([56,60,62,65],41),'Am7':([57,60,64,67],45)}
Q=lambda t: round(round(t/B)*B,4)      # one pulse for the whole film: every spoken line starts on it too
def pompe(t0,beats,prog,v=62,drums=True,bass=True,gv=1.,per=8):
    t0=Q(t0)
    for b in range(beats):
        t=t0+b*B; ch,r=CH[prog[(b//per)%len(prog)]]
        n('gtr',t,(.20 if b%2 else .27),ch,(v+13 if b%2 else v-4)*gv)
        if b%4==3 and R.random()<.6: n('gtr',t+B*.62,.09,ch[1:],v*.55*gv)
        if bass and b%2==0: n('bass',t,.42,[r if b%4==0 else (r+7 if r<45 else r-5)],v+22)
        if drums:
            n('drm',t,.2,40 if b%2 else 38,(v-6 if b%2 else v-26)); n('drm',t,.1,51 if b%2==0 else 44,v-24)
            if b%2: n('drm',t+B*.62,.1,51,v-34)
TH=[[(0,1,76),(1,.5,75),(1.5,1,76),(2.5,.5,72),(3,1,69)],[(0,.5,72),(.5,.5,74),(1,.5,76),(1.5,1.5,78),(3,1,76)],[(0,1,77),(1,.5,76),(1.5,1,77),(2.5,.5,74),(3,1,71)],[(0,.5,69),(.5,.5,71),(1,.5,74),(1.5,1.5,77),(3,1,74)],[(0,1,76),(1,.5,68),(1.5,.5,71),(2,1,74),(3,.5,72),(3.5,.5,71)],[(0,1,80),(1,.5,77),(1.5,1,76),(2.5,.5,74),(3,1,71)],[(0,1,72),(1,.5,71),(1.5,2.4,69)]]
WIN=[[(0,1,79),(1,.5,78),(1.5,1,79),(2.5,.5,76),(3,1,72)],[(0,.5,76),(.5,.5,79),(1,.5,81),(1.5,1.5,84),(3,1,81)],[(0,1,81),(1,.5,79),(1.5,1,77),(2.5,.5,74),(3,.5,76),(3.5,.5,77)],[(0,2,79),(2,.5,79),(2.5,.5,81),(3,1,83)]]
def mel(k,t0,bars,v,tr=0,stretch=1.,leg=.92,cutoff=1e9):
    t0=Q(t0)
    for i,b in enumerate(bars):
        for p,d,m in b:
            t=t0+(i*4*B+sw(p))*stretch
            if t<cutoff: n(k,t,d*B*stretch*leg,m+tr,v)
def hit(t,ch,v=100,ks=('brs','str'),d=.5):
    for k in ks: n(k,t,d,ch,v,0)
def score():
    # A: the thirteen-goal burst, then a question
    for i,h in enumerate(F.HIT): n('pizz',h,.3,[52+i,64+i],64+3*i,.0); n('pno',h,.25,40+i,60+3*i,0)
    hit(F.T13,[45,57,60,64,69],92,('brs','str'),1.1); n('orc',F.T13,1.5,49,84,0); n('timp',F.T13,1.,45,100,0)
    t=F.T13+.6; i=0
    while t<F.TT-.5:
        if t<5.7 or t>6.1: n('pizz',t,.2,[45,52,45,53][i%4],56+8*(i%4==0)); n('bass',t,.3,45,60) if i%4==0 else None
        if i%2: n('drm',t,.2,40,34)
        t+=.3; i+=1
    for j,p in enumerate((81,78,75,72,69,66,63)): n('pizz',5.72+.055*j,.2,p,62)
    for p,q in ((6.6,72),(7.2,75),(7.8,69)): n('vib',p,1.4,q,56)
    n('vib',F.TF+.2,2.,[69,76,81],64)
    for j in range(4): n('drm',F.TT-.6+.15*j,.1,38,46+13*j)
    # title: the theme
    pompe(F.TT,10,['Am6','Dm6'],74); mel('acc',F.TT,TH[:3],94,cutoff=F.T3-.35); mel('cla',F.TT,TH[:3],54,-12,cutoff=F.T3-.35); n('orc',F.TT,1.,49,74)
    hit(F.T3-.3,[52,56,59,62],74,('brs',),.18)
    # B: setting off, light swing under the voice
    pompe(F.T3,58,['Am6','Dm6','E7','Am6'],52)
    for a,k,bars,v,tr in ((15.0,'cla',TH[2:3],44,0),(17.4,'vib',TH[4:5],44,0),(F.TN+.1,'acc',TH[0:2],60,0),(24.6,'cla',TH[2:3],46,0),(F.TG+.5,'acc',TH[4:5],52,0)): mel(k,a,bars,v,tr)
    # C: things come apart
    for b in range(13):
        t=Q(S('c1'))+b*B; n('bass',t,.3,[50,57,50,53][b%4],62) if b%2==0 else None; n('pizz',t,.16,[62,65,69,65][b%4],50); n('drm',t,.1,40,30) if b%2 else None
    n('trem',F.T8+.2,F.TS-F.T8-.25,[57,60,63],50); n('trem',F.T8+.9,F.TS-F.T8-.95,[66,69,72],62)
    hit(F.TS,[44,50,53,59],96,('brs',),.35); n('orc',F.TS,.8,49,60)
    for w,p in ((F.TY1,[40,52]),(F.TY2,[38,50])): n('pno',w,1.3,p,78); n('pizz',w,.3,[p[1]+12],70)
    n('pno',F.T9,.6,[45,57],58); n('pno',WD('c3','Yedek')-.1,.6,[43,55],58)
    A=[(53,57,60,65),(48,55,60,64),(50,57,62,65),(55,59,62,67)]
    for b in range(18):
        t=Q(S('c4'))+b*B; c=A[(b//4)%4]; n('gtr',t,.7,c[[0,2,1,3][b%4]]+(12 if b%4==3 else 0),56); n('bass',t,1.1,c[0]-12 if c[0]>50 else c[0],58) if b%4==0 else None; n('str',t,1.18,c[1:],36) if b%4==0 and b<17 else None
    n('vib',F.TE,1.6,[72,76,79],58)
    for b in range(12):
        t=Q(S('c5'))+b*B; c=[(48,55,60,64),(53,57,60,65),(52,56,59,62)][b//4]; n('str',t,1.18,c[1:],44) if b%4==0 else None; n('gtr',t,.6,c[[0,2,3,1][b%4]],56); n('bass',t,1.1,c[0]-12 if c[0]>50 else c[0],60) if b%4==0 else None
    mel('acc',Q(S('c5'))+2.4,[[(0,.5,64),(.5,.5,67),(1,1,72),(2,.5,71),(2.5,.5,69),(3,1,68)]],64)
    # D: the run
    pompe(F.T12,round((Q(F.T13b)-Q(F.T12))/B),['Am6','Am6','Dm6','E7'],64); 
    for r in F.RUN: hit(S(r[0])-.12+.13,[57,60,64,69],60,('brs',),.12)
    for i,g in enumerate(F.GO): n('vib',g,.5,[69,71,72,74,76,77,79,81][i],72,0)
    mel('cla',Q(F.T13b)-1.2,TH[6:7],52)
    for b in range(24):                                                     # Brazil: a soft samba
        t=Q(F.T13b)+b*B
        if t>F.TAT-.25: break
        c=[(57,60,64,67),(57,60,62,66)][(b//8)%2]; n('gtr',t,.2,c[1:],58) if b%8 in (0,3,4,6) else None; n('gtr',t+.15,.12,c[1:],50) if b%8 in (1,6) else None; n('bass',t,.4,[45,52][b%4==2],66) if b%2==0 else None; n('drm',t,.05,42,40); n('drm',t+.15,.05,42,28)
    hit(F.TAT,[57,61,64,69,73],100,('brs','str'),.7); n('orc',F.TAT,1.2,49,80)
    for j,(p,d) in enumerate(((76,.28),(75,.28),(74,.28),(73,.9))): n('mut',F.TL2+.30+.33*j,d,p,72)
    pompe(F.T14,6,['Am6'],60); n('vib',F.T14+.35,.8,[74,81],78)
    # E: the last match
    n('bass',F.T15,.8,40,70); n('trem',F.T15+.1,F.TW-F.T15-.2,[52,59],40); n('trem',F.TW,F.T16-F.TW,[52,59,64],46)
    b=0; t=Q(S('e2'))
    while t<F.NG[0]-.5: n('bass',t,.25,[40,40,52,40][b%4],58+b*.5); n('pizz',t,.12,[64,68,71,68][b%4],40+b*.7); n('drm',t,.1,40 if b%2 else 38,24+b*.7); t+=B; b+=1
    n('trem',F.T9b,F.NG[0]-.35-F.T9b,[52,59,64,68],54)
    for j,(g,c) in enumerate(zip(F.NG,([45,57,60,64,69],[47,59,62,65,71],[52,59,62,68,74],[48,60,64,67,72,76,84]))):
        g=Q(g); hit(g,c,94+9*j,('brs','str','pno'),.55 if j<3 else 2.0); n('timp',g,.8,c[0]-0 if c[0]<53 else 41,96+8*j,0); n('orc',g,1.5,49,70+12*j)
        if j<3:
            for q in range(1,4): n('timp',g+q*B,.2,41+2*j,46+6*q); n('drm',g+q*B,.1,38,40+8*q)
            n('trem',g+.6,.5,[c[-1],c[-1]+3],60+8*j)
    w=Q(F.NG[3]); pompe(w+.0,round((Q(F.T18)-.3-w)/B),['C6','Am7','Dm7','G7'],78,per=4); mel('tpt',w+.0,WIN,84,-12); mel('acc',w,WIN,92,0); n('orc',w+2.4,1.,49,70); hit(Q(F.T18)-.3,[48,55,60,64,72],92,('brs','str'),.25)
    # F: an empty plinth, then an odd prize
    for j,(p,d) in enumerate(((67,.14),(67,.14),(72,.9))): n('tpt',WD('f2','Altın')-.05+.17*j,d,p,58)
    n('str',F.T18+.1,F.TV-F.T18,[48,55,60],38); n('pizz',F.TV+.2,.4,[40,41],84)
    for b in range(15):
        t=Q(S('f3'))+b*B; n('pizz',t,.15,[45,64,52,64,44,62,52,62][b%8],56+8*(b%4==0)); n('drm',t,.1,40,28) if b%2 else None
    mel('cla',F.TU+.35,[[(0,.5,69),(.5,.5,72),(1,.5,71),(1.5,.5,75),(2,1.6,76)]],62)
    # G: the road, and the break
    H=[(53,60,65,69),(48,55,64,67),(50,57,62,65),(55,59,62,67)]
    for b in range(14): t=Q(F.T20)+b*B; c=H[(b//4)%4]; n('str',t,1.18,c[1:],46) if b%4==0 else None; n('gtr',t,.9,c[[0,2,3,1][b%4]]+(12 if b%4==2 else 0),60); n('bass',t,1.1,c[0]-12 if c[0]>50 else c[0],56) if b%4==0 else None
    mel('acc',F.T20+.6,[[(0,2,72),(2,1,74),(3,1,76)],[(0,3,79),(3,1,77)]],46)
    n('str',F.T21,F.TQ1-F.T21-.02,[45,52],48); n('trem',F.T21+1.4,F.TQ1-F.T21-1.42,[57,60,64],46)
    n('pno',F.TQ1,3.,[33,45],100,0); n('pno',S('g3')+.12,.4,[60],54); n('pno',S('g3')+.36,.4,[64],58); n('pno',F.TKN,1.,[57,60,69],64); n('trem',F.TKN+.2,F.TQ2-F.TKN-.22,[64,68],44); n('pno',F.TQ2,3.4,[28,40],104,0)
    P=[(0,69,45),(1.2,72,None),(1.8,71,None),(2.4,76,41),(3.0,75,None)]
    for d,p,b_ in P: n('pno',Q(S('g4'))+d,1.3,p,56); n('pno',Q(S('g4'))+d,2.3,[b_,b_+12],46) if b_ else None
    for d,p,b_ in ((0,72,48),(.6,76,None),(1.2,79,None),(1.8,81,53),(2.4,79,None),(3.0,76,None)): n('pno',Q(S('g5'))+d,1.1,p,58); n('pno',Q(S('g5'))+d,1.7,[b_,b_+7],50) if b_ else None
    n('str',F.T23,3.4,[60,64,69],40)
    # H: years go by, nobody arrives
    t=Q(F.T24); b=0
    while t<F.TYY-.1: n('pizz',t,.12,[57,64,60,64][b%4],46); n('drm',t,.05,[76,77][b%2],38); n('bass',t,.5,[45,41,48,40][(b//8)%4],56) if b%4==0 else None; t+=B; b+=1
    n('str',F.T24,F.TYY-F.T24,[57,64],32)
    for x,_,_,k,h in F.H3:
        for i in range(k): n('vib',h+.05*i,.3,[57,59,60,62,64,65,67,69,71,72][i],50,0)
        n('pizz',h+.05*k+.1,.4,[63,51],72)
    n('pno',F.TYY,1.6,[41,48,56],64)
    # I: farewell, and the two stamps
    I=[(0,[45,52,60,64]),(1.8,[41,48,57,65]),(3.6,[40,52,56,62])]
    for d,c in I: n('gtr',F.T25+d,1.7,c[0],52); [n('gtr',F.T25+d+.16*j,1.5,q,48) for j,q in enumerate(c[1:],1)]; n('str',F.T25+d,1.75,c[1:],36)
    for d,l,p in ((.3,1.4,76),(1.7,.4,75),(2.1,1.0,76),(3.1,.5,72),(3.6,1.6,71)): n('acc',F.T25+d,l,p,50)
    for b in range(12):
        t=F.T26+b*B
        if t<F.TI2-1.: n('gtr',t,.4,[45,57,60,64,52,57,60,64][b%8],50); n('bass',t,.6,[45,40][(b//4)%2],52) if b%4==0 else None
    n('pno',F.TI1,1.2,[45,57,60],70); n('trem',S('i3')-.1,F.TI2-S('i3')+.05,[56,62,64],44); hit(F.TI2,[45,57,61,64,69,73],104,('brs','str','pno'),.7); n('timp',F.TI2,1.,45,110,0); n('orc',F.TI2,1.5,49,84)
    t27=Q(S('j1')-.3); z=F.TI2+.62; m=int((t27-z)/B); z=t27-m*B; pompe(z,m,['A6'],66)
    # J: sign-off
    e=Q(E('j1')+1.2); pompe(t27,round((e-t27)/B),['Am6','Dm6','E7','Am6'],62,per=4); mel('acc',t27,TH[0:1],72); mel('acc',e-1.2,[[(0,.5,76),(.5,.5,74),(1,.5,72),(1.5,.5,71),(2,.4,69)]],88)
    hit(e,[45,57,60,64,66,69],92,('brs','pno','gtr'),.16); n('bass',e,.3,45,96); n('orc',e,.8,49,50); n('vib',e+.6,1.6,[69,76,78,84],58); n('bass',e+.6,.9,33+12,70)
# ---------- effects ----------
def env(k,a,d): t=np.arange(k)/SR; return np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/d)
def nz(k): return G.standard_normal(k)
def bp(x,lo,hi,o=2): return ss.sosfilt(ss.butter(o,[lo,min(hi,SR/2-100)],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return ss.sosfilt(ss.butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return ss.sosfilt(ss.butter(o,f,'high',fs=SR,output='sos'),x)
def tone(f0,f1,d,tau,g=1.): k=int(d*SR); t=np.arange(k)/SR; f=f1+(f0-f1)*np.exp(-t/(d*.22)); return g*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/tau)*np.minimum(1,t/.002)
def mixs(*a): m=max(len(x) for x in a); o=np.zeros(m); [o.__setitem__(slice(0,len(x)),o[:len(x)]+x) for x in a]; return o
def late(x,d): return np.r_[np.zeros(int(d*SR)),x]
def sweep(d,f0,f1,q=1.2,pk=.55):
    k=int(d*SR); x=nz(k); o=np.zeros(k); h=1024; w=np.hanning(2*h)
    for i in range(0,k-2*h,h): f=f0*(f1/f0)**(i/k); o[i:i+2*h]+=bp(x[i:i+2*h],f/q,f*q,1)*w
    t=np.linspace(0,1,k); return o*np.where(t<pk,(t/pk)**2,((1-t)/(1-pk))**1.5)
def crowd(d,at_=.18,dec=1.4,hold=1.2):
    k=int(d*SR); o=np.zeros((k,2)); t=np.arange(k)/SR; e=np.minimum(1,(t/at_)**1.4)*np.where(t<hold,1,np.exp(-(t-hold)/dec))
    for c in range(2):
        x=nz(k); y=bp(x,420,760,2)*1.0+bp(nz(k),900,1500,2)*.75+bp(nz(k),2100,3200,2)*.28+bp(nz(k),180,340,2)*.5
        m=ss.resample(np.abs(lp(nz(int(d*60)+8),9 if 0 else 6,1) if 0 else G.random(int(d*9)+4)),k); y=y*(.75+.35*m); 
        for _ in range(26):                                        # individual shouts poking out
            s=int(G.uniform(.05,max(.1,hold))*SR); l=int(G.uniform(.25,.7)*SR); 
            if s+l>=k: continue
            tt=np.arange(l)/SR; f=G.uniform(230,520)*(1+.12*np.sin(np.pi*tt/tt[-1])); v=ss.sawtooth(2*np.pi*np.cumsum(f)/SR); y[s:s+l]+=bp(v,500,1700,1)*np.hanning(l)*G.uniform(.05,.17)
        o[:,c]=y*e
    return o/np.abs(o).max()
def lib():
    D={}
    D['kick']=mixs(tone(190,58,.30,.085),bp(nz(int(.05*SR)),700,2600)*env(int(.05*SR),.001,.012)*.55,lp(nz(int(.03*SR)),6000)*env(int(.03*SR),.0005,.004)*.25)
    D['net']=mixs(tone(150,70,.16,.045,.7),hp(nz(int(.20*SR)),2600)*env(int(.20*SR),.012,.045)*.16)
    D['goal']=mixs(tone(175,64,.24,.065,.9),bp(nz(int(.04*SR)),800,2400)*env(int(.04*SR),.001,.01)*.4,late(hp(nz(int(.26*SR)),2400)*env(int(.26*SR),.02,.06)*.16,.02))
    D['boom']=np.tanh(tone(96,36,1.3,.42,1.5))*.9+0
    D['whoosh']=sweep(.42,500,3200)*.5
    D['thunk']=mixs(tone(170,150,.22,.045),tone(430,410,.12,.022,.5),bp(nz(int(.03*SR)),1200,4200)*env(int(.03*SR),.0005,.006)*.35)
    c=lambda g,f:mixs(bp(nz(int(.035*SR)),f*.7,f*1.5)*env(int(.035*SR),.0005,.007)*g,tone(f*.42,f*.4,.05,.012,g*.3))
    D['flip']=mixs(*[late(c(.5+.3*(i==5),2300+240*(i%3)),.028*i) for i in range(6)],late(tone(210,190,.1,.03,.5),.16))
    D['ding']=sum(tone(f,f,1.4,d,g) for f,d,g in ((1318.5,.42,.5),(2637,.26,.25),(3951,.12,.10)))*.6
    k=int(.09*SR); t=np.arange(k)/SR; D['pop']=np.sin(2*np.pi*np.cumsum(360+620*(t/.09))/SR)*np.exp(-t/.022)*np.minimum(1,t/.002)*.8
    k=int(.46*SR); g=np.repeat(G.random(k//260+1)**2.2,260)[:k]; D['rip']=bp(nz(k),900,5200,1)*lp(g,700,1)*env(k,.02,.22)*1.7
    D['tick']=mixs(bp(nz(int(.02*SR)),1800,5200)*env(int(.02*SR),.0004,.0035)*.55,tone(900,820,.04,.009,.4))
    D['zip']=sweep(.26,900,5200,1.35,.7)*.55
    D['slide']=bp(nz(int(.62*SR)),320,1500,1)*np.hanning(int(.62*SR))*.5
    D['snap']=mixs(hp(nz(int(.05*SR)),900)*env(int(.05*SR),.0003,.008)*1.3,tone(420,88,.7,.17,.75),tone(1250,300,.2,.04,.4))
    k=int(1.1*SR); t=np.arange(k)/SR; f=26+30*(t/1.1)+4*np.sin(9*t); D['creak']=bp(ss.sawtooth(2*np.pi*np.cumsum(f)/SR),380,1500,1)*np.hanning(k)*.9
    D['stamp']=mixs(tone(130,52,.34,.09,1.1),bp(nz(int(.07*SR)),500,2600)*env(int(.07*SR),.0008,.016)*.8)
    k=int(.42*SR); D['paper']=hp(nz(k),1600,1)*lp(np.repeat(G.random(k//500+1),500)[:k],160,1)*np.hanning(k)*.55
    D['step']=mixs(tone(120,56,.16,.045,.9),*[late(c(.32,3000+300*i),.012*i) for i in range(4)])
    D['cloth']=bp(nz(int(.22*SR)),500,2600,1)*env(int(.22*SR),.03,.05)*.5
    k=int(.55*SR); t=np.arange(k)/SR; D['whistle']=(np.sin(2*np.pi*np.cumsum(2820+70*np.sign(np.sin(2*np.pi*31*t)))/SR)+.35*np.sin(2*np.pi*3010*t))*np.minimum(1,t/.02)*np.minimum(1,(.55-t)/.05)*(.75+.25*np.sin(2*np.pi*31*t))*.4
    D['click']=mixs(c(.8,2600),late(c(.5,1900),.03)); D['puff']=lp(nz(int(.5*SR)),900,1)*env(int(.5*SR),.03,.12)*.7
    D['crowd']=crowd(5.2,.16,1.1,2.6); D['crowd2']=crowd(3.0,.12,.6,1.7)*.8
    return D
def place(o,x,t,g,p=0.):
    a=int(t*SR); 
    if x.ndim==1: th=(np.clip(p,-1,1)+1)*np.pi/4; x=np.c_[x*np.cos(th),x*np.sin(th)]*1.25
    b=min(len(o),a+len(x)); 
    if a<0 or b<=a: return
    o[a:b]+=x[:b-a]*g
def verb(x,rt=1.1,pre=.012,seed=1,lo=250,hi=5200):
    g=np.random.default_rng(seed); k=int(rt*SR); t=np.arange(k)/SR; ir=g.standard_normal((k,2))*np.exp(-6.9*t/rt)[:,None]; ir=np.stack([bp(ir[:,i],lo,hi,1) for i in (0,1)],1); ir/=np.sqrt((ir**2).sum(0)); d=int(pre*SR)
    y=np.stack([ss.fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in (0,1)],1); return np.vstack([np.zeros((d,2)),y])[:len(x)]
def shelf(x,f,db,q=.9):                                            # peaking eq
    A=10**(db/40); w=2*np.pi*f/SR; a=np.sin(w)/(2*q); b=[1+a*A,-2*np.cos(w),1-a*A]; c=[1+a/A,-2*np.cos(w),1-a/A]; return ss.lfilter(np.array(b)/c[0],np.array(c)/c[0],x,axis=0)
def lufs(x):
    y=ss.lfilter([1.53512485958697,-2.69169618940638,1.19839281085285],[1,-1.69065929318241,.73248077421585],x,axis=0); y=ss.lfilter([1,-2,1],[1,-1.99004745483398,.99007225036621],y,axis=0)
    w=int(.4*SR); h=int(.1*SR); c=np.vstack([np.zeros((1,y.shape[1])),np.cumsum(y**2,0)]); i=np.arange(0,len(y)-w,h); p=((c[i+w]-c[i])/w).sum(1); l=-.691+10*np.log10(p+1e-12); k=l>-70; r=-.691+10*np.log10(p[k].mean())-10; return -.691+10*np.log10(p[k&(l>r)].mean())
def limit(x,ceil=.87):
    from scipy.ndimage import minimum_filter1d,uniform_filter1d
    up=np.abs(ss.resample_poly(x,4,1,axis=0)).max(1)[:len(x)*4].reshape(-1,4).max(1); need=np.minimum(1,ceil/np.maximum(up,1e-9)); a=int(.045*SR); m=minimum_filter1d(need,a); m=uniform_filter1d(m,int(.012*SR)); m=np.minimum(m,uniform_filter1d(minimum_filter1d(need,int(.006*SR)),int(.004*SR))); return x*m[:,None]
def comp(x,th=-24,ratio=3.,att=.006,rel=.12,make=0.):
    e=np.abs(x) if x.ndim==1 else np.abs(x).max(1); h=48; p=np.sqrt(np.array([ (e[i:i+h]**2).mean() for i in range(0,len(e),h)])+1e-12); a,r=np.exp(-.001/att),np.exp(-.001/rel); q=np.empty_like(p); c=0.
    for i,v in enumerate(p): c=(a if v>c else r)*c+(1-(a if v>c else r))*v; q[i]=c
    d=20*np.log10(q+1e-9); g=-np.maximum(0,d-th)*(1-1/ratio)+make; g=np.interp(np.arange(len(e)),np.arange(len(g))*h+h/2,g); g=10**(g/20); return x*(g if x.ndim==1 else g[:,None])
def load(id_): x,sr=sf.read(f'{EP}/vo/{id_}.wav'); return ss.resample_poly(x,160,147) if sr==44100 else ss.resample_poly(x,320,147)
def voice():
    v=np.zeros(N)
    for id_,l in TL['lines'].items():
        x=load(id_); x=x*(10**(-17/20)/np.sqrt(np.mean(x[np.abs(x)>.02*np.abs(x).max()]**2)))*.72
        if id_=='n':
            P=l['pauses']; cuts=[0]+[int((a*.35+b*.65)*SR) for a,b in P[:3]]+[len(x)]
            for i in range(4):
                y=x[cuts[i]:cuts[i+1]].copy(); k=int(.012*SR); y[:k]*=np.linspace(0,1,k); y[-k:]*=np.linspace(1,0,k); o=np.argmax(np.abs(y)>.12*np.abs(y).max()); a=int((F.NG[i]-.10)*SR)-o; v[a:a+len(y)]+=y*1.35
        else: a=int(l['t0']*SR); v[a:a+len(x)]+=x[:N-a]
    v=hp(v,72); v=shelf(v,240,-2.2,.8); v=shelf(v,3300,2.6,.8); v=shelf(v,9500,1.8,.7); v=comp(v,-25,2.6,.006,.13,3.); return v
GAIN={'acc':.50,'gtr':.95,'bass':1.0,'pizz':.95,'str':1.25,'pno':1.30,'vib':.85,'tpt':.55,'mut':.55,'cla':.55,'trem':2.3,'brs':.52,'drm':.85,'orc':.75,'timp':.85}
PAN={'acc':.16,'gtr':-.30,'bass':0,'pizz':.24,'str':0,'pno':-.08,'vib':.34,'tpt':-.16,'mut':.12,'cla':-.22,'trem':0,'brs':.08,'drm':.06,'orc':0,'timp':-.04}
SEND={'acc':.20,'gtr':.12,'bass':.03,'pizz':.22,'str':.30,'pno':.24,'vib':.30,'tpt':.26,'mut':.26,'cla':.24,'trem':.30,'brs':.26,'drm':.10,'orc':.20,'timp':.22}
def build(out):
    score(); dry=np.zeros((N,2)); wet=np.zeros((N,2))
    for k in PRG:
        if not EV[k]: continue
        x=render(k).astype(float)*GAIN[k]; p=PAN[k]; x=np.c_[x[:,0]*(1-max(0,p)),x[:,1]*(1-max(0,-p))]; dry+=x; wet+=x*SEND[k]
    mus=dry+verb(wet,1.25,.018,3)*2.2
    # everything stops dead when the leg breaks and when the shoe tears
    t=np.arange(N)/SR; g=np.ones(N)
    for a,b,f in ((F.TS+.42,F.T9-.05,.05),(F.TV+.12,F.TV+.19,.03)): g*=1-np.clip((t-a)/f,0,1)*np.clip((b-t)/.03,0,1)
    h=960; p=np.array([(mus[i:i+h]**2).mean() for i in range(0,N,h)]); w=np.hanning(91); lv_=10*np.log10(np.convolve(p,w/w.sum(),'same')+1e-10); ref=np.percentile(lv_,82)-5.; b=np.clip(ref-lv_,-3.,11.)*np.clip((lv_+62)/8,0,1); b=np.convolve(b,np.hanning(41)/np.hanning(41).sum(),'same'); mus=mus*(10**(np.interp(np.arange(N),np.arange(len(b))*h+h/2,b)/20))[:,None]
    mus=mus*g[:,None]; mus=np.stack([hp(mus[:,i],34) for i in (0,1)],1)
    D=lib(); fx=np.zeros((N,2)); big=np.zeros((N,2))
    for a,nm,gg,p in F.SFX: place(big if nm in('crowd','crowd2') else fx,D[nm],a,gg*{'crowd':.34,'crowd2':.26,'boom':.62,'kick':.62,'goal':.42,'net':.55,'whoosh':.34,'tick':.34,'flip':.30,'ding':.30,'thunk':.55,'pop':.32,'rip':.60,'snap':.62,'zip':.45,'slide':.34,'creak':.20,'stamp':.70,'paper':.45,'step':.50,'cloth':.5,'whistle':.24,'click':.5,'puff':.4}[nm],p)
    bed=crowd(12.5,1.2,2.,9.5)*.050; place(big,bed,F.T12-.2,1.); place(big,crowd(9.,1.,1.5,7.)*.045,F.T13b,1.); place(big,crowd(12.,2.,1.,10.5)*.06,F.T16+2.,1.)
    fx=fx+verb(fx*.30,.7,.008,5)*.9
    v=voice(); vs=np.c_[v,v]+verb(np.c_[v,v]*.10,.42,.010,7,300,4200)
    e=np.abs(v); h=480; r=np.array([np.sqrt((e[i:i+h]**2).mean()) for i in range(0,N,h)]); on=(r>.012).astype(float); L=len(on); q=np.zeros(L); 
    for i in np.where(on>0)[0]: q[max(0,i-14):i+22]=1
    q=np.convolve(q,np.hanning(25)/np.hanning(25).sum(),'same'); q=np.interp(np.arange(N),np.arange(L)*h+h/2,q)
    lv=lufs(np.c_[v,v]); lm=lufs(mus); print('voice',round(lv,1),'music raw',round(lm,1),'fx',round(lufs(fx+big),1))
    v_g=10**((-16.0-lv)/20); m_g=10**((-19.5-lm)/20); duck=10**(-(10.5*q)/20); dfx=10**(-(3.0*q)/20)
    M=mus*m_g*duck[:,None]; X=(fx+big)*dfx[:,None]*1.0; V=vs*v_g; mix=M+X+V
    fo=np.clip((END-t)/.7,0,1)[:,None]; mix=mix*fo
    for _ in range(3): mix=mix*10**((-14.3-lufs(mix))/20); mix=limit(mix)
    print('mix',round(lufs(mix),2),'peak',round(20*np.log10(np.abs(ss.resample_poly(mix,4,1,axis=0)).max()),2),'dBTP')
    act=q>.5; print('under speech: voice/music dB',round(20*np.log10(np.sqrt((V[act]**2).mean())/np.sqrt((M[act]**2).mean())),1),' voice/fx',round(20*np.log10(np.sqrt((V[act]**2).mean())/np.sqrt((X[act]**2).mean()+1e-12)),1))
    sf.write(out,mix,SR,subtype='PCM_16'); np.save('/tmp/m.npy',M.astype(np.float32)); return mix
if __name__=='__main__': build(sys.argv[1])
