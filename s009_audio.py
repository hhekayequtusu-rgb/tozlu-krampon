import os,importlib; V=importlib.import_module('s009'); import audio as A
from audio import *
F=V.F
A.END=V.END+.7; A.N=int(round(V.END*SR)); A.EP=V.EP; A.TL=V.TL          # no fade: the last bar runs into the first
for k in ('TS','T9','TV','T12','T16','T13b'): setattr(F,k,900.)
F.TS=V.TKK-.30; F.T9=V.T3-.02; F.T13b=V.TAY-.3                            # the music stops with the heart
for k,p,g,pan,s in (('kal',(0,108),1.0,.22,.40),('flt',(0,73),.55,-.18,.40),('nyl',(0,24),1.05,-.26,.16),('whi',(0,78),.40,.12,.42),('cav',(0,25),.62,.34,.12),('cel',(0,8),.90,.24,.34),('vcl',(0,42),.95,-.06,.34)): A.PRG[k]=p; A.EV[k]=[]; A.GAIN[k]=g; A.PAN[k]=pan; A.SEND[k]=s
F.SFX[:]=[(t,nm,g*.76,p) for t,nm,g,p in F.SFX]
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit; B=A.B
# a bossa for a photograph: nylon guitar, thumb piano, flute. The tune E C B A in A minor belongs to the picture;
# when the boy in it smiles the same four notes come back with C sharp. Ends on E7, which falls into the first bar.
Am=((57,60,64,71),45); Dm=((57,60,65,69),38); FM=((57,60,64,65),41); E7=((56,59,62,64),40); AM=((57,61,64,68),45); DM=((57,62,66,69),38); BM=((57,59,62,66),47); EM=((56,59,62,66),40); CM=((55,60,64,71),48); GM=((55,59,62,69),43); FS=((57,61,64,66),42)
GT={0:1,3:.8,5:.9}; GT2={0:.9,2:.7,5:1.}
def bossa(t0,t1,prog,v=58,per=8,drums=1.,bass=True,cav=False):
    t=Q(t0); i=0
    while t<t1-.06:
        c,r=prog[(i//per)%len(prog)]; j=i%8; g=(GT if (i//8)%2==0 else GT2).get(j)
        if g: n('nyl',t,min(.5,t1-t),c,v*g+6)
        if bass and j in (0,3,4,7): n('bass',t,.5 if j in (0,4) else .22,r+(7 if j in (3,4) and r<46 else 0),v+(14 if j in (0,4) else 4))
        if drums:
            n('drm',t,.05,82,(v-16+(6 if j%2==0 else 0))*drums); n('drm',t+.15,.05,82,(v-28)*drums)
            if j in (0,3,6) if (i//8)%2==0 else j in (2,4): n('drm',t,.06,37,(v-8)*drums)
            if j in (0,4): n('drm',t,.2,36,(v-10)*drums)
            if cav and j in (1,2,4,6,7): n('cav',t,.10,[m+12 for m in c[1:]],v-12)
        t+=B; i+=1
def tune(k,t0,t1,v,seq,tr=0,leg=.95):
    for b,d,m in seq:
        t=Q(t0)+b*B
        if t<t1-.08: n(k,t,min(d*B*leg,t1-t),m+tr,v,.004)
def arp(k,t0,t1,prog,v,per=4):
    t=Q(t0); i=0
    while t<t1-.06: c,r=prog[(i//per)%len(prog)]; n(k,t,.7,c[(0,2,1,3)[i%4]],v); t+=B; i+=1
PHO=[(0,1.5,76),(1.5,.5,72),(2,1,71),(3,1,69),(4,1.5,72),(5.5,.5,71),(6,2,69)]; SMI=[(b,d,{72:73}.get(m,m)) for b,d,m in PHO]
RUN=[(0,.5,69),(.5,.5,72),(1,1,76),(2,.5,74),(2.5,.5,72),(3,1,74),(4,.5,71),(4.5,.5,72),(5,1,74),(6,2,76)]
JOY=[(0,1,81),(1,.5,80),(1.5,1,76),(2.5,.5,78),(3,1,76),(4,.5,73),(4.5,.5,76),(5,1,78),(6,1,80),(7,1,81)]
SAM=[(0,.5,69),(.5,.5,73),(1,.5,76),(1.5,1,78),(2.5,.5,76),(3,1,73),(4,.5,74),(4.5,.5,78),(5,.5,81),(5.5,1,80),(6.5,.5,78),(7,1,76)]
def score():
    # the picture: thumb piano over the guitar, at once
    bossa(0.,V.T2-.05,[Am],60,drums=.7); tune('kal',0.,V.T2,88,PHO); n('str',0.,V.T2,[57,64],40); n('cel',V.TFO,.8,[76,83],56,0)
    # the pool: a low string that beats with the heart, then nothing
    n('vcl',V.T2,V.TKK-V.T2,[45,52],70); arp('kal',V.T2,V.TKK,[FM,Dm],58); hit(V.TKK,[33,45,48,51],96,('pno','str'),.35); n('timp',V.TKK,.9,33+12,96,0)
    # the present: bright and a little false
    bossa(V.T3+.02,V.T4-.05,[FM,GM,CM],64,4,1.1,cav=True); tune('flt',V.T3+.25,V.T4-.05,70,[(0,.5,77),(.5,.5,81),(1,1,84),(2,1,83),(3,.5,79),(3.5,.5,81),(4,1,83),(5,1,79),(6,1,76),(7,1,79)]); hit(V.T3+.24,[41,53,57,60],72,('pno',),.3); n('cel',V.TKU+.14,.6,[84,88],62,0); n('pno',V.TVE+.03,.5,[41,52,56],76,0)
    # running home, then the door
    bossa(V.T4+.02,V.TAN-.08,[Am,Dm],66,4,1.25,cav=True); tune('whi',V.T4+.05,V.TAN-.1,74,RUN)
    n('vcl',V.TAN,V.T5-V.TAN-.02,[40,47],66); n('trem',V.TAN,V.T5-V.TAN-.05,[52,56,59],46); tune('kal',V.TAN+.15,V.T5,62,[(0,1,76),(1,1,72),(2,1.5,71)])
    # eight years old: one thumb piano; then the samba opens
    n('pno',V.TSE,1.,[33,45],78,0); arp('kal',V.TSE+.05,V.TAM,[FM,E7],58,3); n('str',V.T5,V.TAM-V.T5,[53,57,60],44)
    hit(V.TAM+.03,[45,57,61,64,69],88,('pno','brs'),.25); bossa(V.TAM+.03,V.T6-.05,[AM,DM],70,4,1.35,cav=True); tune('flt',V.TAM+.05,V.T6-.05,78,JOY); tune('whi',V.TGU,V.T6-.05,54,SMI[:3])
    # the darkroom: a question mark
    arp('kal',V.T6+.02,V.T7-.05,[FM,E7],62,3); n('vcl',V.T6,V.T7-V.T6-.05,[41,48],56); n('cel',V.TFB,.7,[76,80,83],54,0)
    # the opinion and the button: samba, half the band, then all of it
    bossa(V.T7+.02,V.T8-.05,[AM,FS,BM,EM],66,4,1.3,cav=True); tune('pizz',V.T7+.05,V.TYT,78,SAM[:6]); hit(V.TYT+.2,[45,57,61,64,69,73],92,('pno','brs'),.3); tune('flt',V.TYT+.25,V.T8-.05,68,SAM); n('vib',V.TAB+.1,.6,[81,85,88],74,0)
    # twenty-three: a note for every goal, climbing
    bossa(V.T8+.02,V.T9-.05,[DM,EM],74,4,1.5,cav=True); [n('vib',g,.25,69+[0,2,4,7,9,12,14,16,19,21,24][i//2 if i//2<11 else 10],56+i) for i,g in enumerate(V.GT)]; hit(V.TLG,[40,52,56,59,64,68],102,('brs','pno'),.3)
    # Madrid: two blows; then a slow swell for people who get up
    bossa(V.T9+.02,V.TRA-.05,[FS,BM],68,4,1.3); [hit(x,[42,54,57,61,66],100,('brs','pno'),.28) for x in (V.T9+.32,V.TIK+.10)]
    n('trem',V.TRA,V.TAY-V.TRA,[59,62,66],58); hit(V.TAY-.02,[40,52,56,59,64,68,71],108,('brs','str','pno'),.5); n('orc',V.TAY-.02,1.3,49,84,0); bossa(V.TAY+.02,V.T10-.05,[EM,DM],72,4,1.5,cav=True); tune('flt',V.TAY+.05,V.T10,72,JOY)
    # dust
    arp('nyl',V.T10+.02,V.TVK,[Dm,Am],52,3); [n('kal',V.T10+.12+.085*i,.2,64+[0,2,3,5,7,8,10,12,14,15,17][i],48) for i in range(11)]
    hit(V.TVK+.02,[45,57,61,64],84,('pno','brs'),.25); bossa(V.TVK+.02,V.T11-.05,[AM,DM,EM,AM],72,4,1.45,cav=True); tune('whi',V.TVK+.1,V.T11-.05,66,SAM); tune('flt',V.TKR,V.T11-.05,70,JOY[4:]); hit(V.TKR,[45,57,61,64,69],90,('brs',),.25)
    # the question: light
    bossa(V.T11+.02,V.T12-.05,[FS,BM,DM,EM],54,4,.9); [n('vib',V.TYR+.04+.22*i,.5,[78,81,85][i],70,0) for i in range(3)]; tune('pizz',V.TYO,V.T12-.05,58,[(0,1,73),(1,1,76),(2,2,80)])
    # the picture at last: father and son, major; C sharp when he smiles
    arp('nyl',V.T12+.02,V.TFL,[AM,DM,AM],60); n('str',V.T12,V.TFL-V.T12,[57,61,64],50); tune('kal',V.T12+.05,V.TFL+.1,86,SMI); n('vcl',V.T12,V.TFL-V.T12,[45],56); n('cel',V.TSM+.05,1.,[81,85,88],70,0)
    bossa(V.TFL,V.END-.02,[E7],58,drums=.7); n('kal',V.END-.3,.28,74,70)
A.score=score
if __name__=='__main__':
    A.build(f'{V.EP}/mix.wav'); import soundfile as sf
    x,sr=sf.read(f'{V.EP}/mix.wav'); d=lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9); print('join: last .2 s',round(d(x[-int(.2*sr):]),1),'first .2 s',round(d(x[:int(.2*sr)]),1)); sf.write(f'{V.EP}/join.wav',np.vstack([x[-3*sr:],x[:3*sr]]),sr)
