import os,importlib; V=importlib.import_module('s010'); import audio as A
from audio import *
F=V.F
A.END=V.END+.7; A.N=int(round(V.END*SR)); A.EP=V.EP; A.TL=V.TL          # no fade: the last bar runs into the first
for k in ('TS','T9','TV','T12','T16','T13b'): setattr(F,k,900.)
F.TS=V.TKY-.36; F.T9=V.TBB-.02; F.T13b=V.T11-.2                            # the radio has spoken: no music until the father is seen
for k,p,g,pan,s in (('bsn',(0,70),.85,-.20,.20),('nyl',(0,24),1.05,-.26,.18),('flt',(0,73),.50,.20,.38),('cav',(0,25),.62,.34,.12),('cel',(0,8),.85,.24,.34),('vcl',(0,42),1.0,-.06,.36),('har',(0,46),.85,.28,.36),('tbn',(0,57),.55,-.12,.24),('mar',(0,12),.95,.16,.22)): A.PRG[k]=p; A.EV[k]=[]; A.GAIN[k]=g; A.PAN[k]=pan; A.SEND[k]=s
F.SFX[:]=[(t,nm,g*.66,p) for t,nm,g,p in F.SFX]
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit; B=A.B
# an office march for the report: bassoon and plucked strings in D minor, a typewriter for a drum. Its tune is D F E D | A.
# the promise is the same tune slowed down on cello and harp; on the pitch it turns to D major and a batucada.
# the last chord is A7, and the stamp drops the piece back onto the first bar.
Dm=((62,65,69),38); Gm=((62,67,70),43); A7=((61,64,67),45); Bb=((62,65,70),46); FF=((60,65,69),41); DD=((62,66,69),38); GG=((62,67,71),43); Em=((59,64,67),40); Bm=((62,66,71),47); AA=((61,64,69),45)
def march(t0,t1,prog,v=60,per=4,key=1.,full=False):
    t=Q(t0); i=0
    while t<t1-.06:
        c,r=prog[(i//per)%len(prog)]; j=i%4
        if j in (0,2): n('bass',t,.22,r if j==0 else r+(7 if r<43 else -5),v+12)
        else: n('pizz',t,.2,c,v)
        if key:
            n('drm',t,.05,37 if j in (1,3) else 75,(v-14)*key); n('drm',t+.15,.05,75,(v-26)*key)
            if full and j==0: n('drm',t,.2,36,v*key)
            if full and j==2: n('drm',t,.15,38,(v-6)*key)
        t+=B; i+=1
def samba(t0,t1,prog,v=66,per=8,g=1.):
    """batucada: surdo on two, tamborim chatter, cavaquinho"""
    t=Q(t0); i=0; TM=(1,0,1,0,1,1,0,1); CV=(1,0,1,1,0,1,0,1)
    while t<t1-.06:
        c,r=prog[(i//per)%len(prog)]; j=i%8
        for h in (0,1): n('drm',t+.15*h,.05,70 if h else 82,(v-20+(8 if h==0 else 0))*g)
        if j in (2,6): n('drm',t,.3,41,(v+14)*g); n('drm',t,.2,36,(v-4)*g)
        elif j in (0,4): n('drm',t,.2,45,(v-6)*g)
        if TM[j]: n('drm',t,.05,76,(v-10)*g)
        if CV[j]: n('cav',t,.13,[m+12 for m in c],v-8)
        if j in (0,3,4,7): n('bass',t,.25,r+(7 if j in (3,7) and r<46 else 0),v+12)
        t+=B; i+=1
def tune(k,t0,t1,v,seq,tr=0,leg=.92):
    for b,d,m in seq:
        t=Q(t0)+b*B
        if t<t1-.08: n(k,t,min(d*B*leg,t1-t),m+tr,v,.004)
def arp(k,t0,t1,prog,v,per=6):
    t=Q(t0); i=0
    while t<t1-.06: c,r=prog[(i//per)%len(prog)]; q=[r+12]+list(c)+[c[0]+12,c[2]]; n(k,t,.9,q[i%len(q)],v); t+=B; i+=1
REP=[(0,1,50),(1,.5,53),(1.5,.5,52),(2,1,50),(3,1,45),(4,1,50),(5,.5,53),(5.5,.5,55),(6,1,57),(7,1,49)]
PRO=[(0,2,62),(2,1,65),(3,1,64),(4,2,62),(6,2,57),(8,2,67),(10,1,65),(11,2,64)]
WIN=[(0,1,74),(1,.5,78),(1.5,.5,76),(2,1,74),(3,1,69),(4,.5,74),(4.5,.5,78),(5,1,81),(6,.5,79),(6.5,.5,78),(7,1,76)]
JMP=[(0,.5,81),(.5,.5,78),(1,.5,81),(1.5,1,83),(2.5,.5,81),(3,1,78),(4,.5,79),(4.5,.5,76),(5,.5,79),(5.5,1,81),(6.5,.5,79),(7,1,76)]
def score():
    march(0.,V.T2-.05,[Dm],64,8,full=True); tune('bsn',0.,V.T2,86,REP); hit(0.,[38,50,57,62],78,('pno',),.3); hit(V.TOY,[37,49,57,61,67],84,('pno','brs'),.22)
    # his own team; the light goes on
    march(V.T2+.02,V.TPS-.05,[Gm,Dm],62,4,full=True); tune('cla',V.T2+.02,V.TPS,66,[(0,.5,70),(.5,.5,69),(1,.5,70),(1.5,.5,74),(2,1,69),(3,1,65)]); hit(V.TPS,[38,49,55,58,64],92,('pno','str'),.3); n('trem',V.TPS,V.T3-V.TPS-.05,[61,64,70],50); tune('bsn',V.TPS+.05,V.T3-.05,74,[(0,.5,49),(.5,.5,50),(1,.5,49),(1.5,1,45)])
    # he shrinks: a slide down the marimba; the flame dies on a tritone
    march(V.T3+.02,V.TCO,[Dm],58); [n('mar',V.TCO+.05*i,.2,86-2*i,70) for i in range(9)]; march(V.TCO+.3,V.TRU-.05,[A7],58); tune('bsn',V.TCO+.3,V.TRU,70,[(0,1,49),(1,1,45)])
    n('trem',V.TRU,V.TYK-V.TRU,[62,65,68],60); n('vcl',V.TRU,V.TYK-V.TRU,[50],66); hit(V.TYK,[38,44,50,56],84,('pno',),.4); n('cla',V.TYK+.3,.5,56,50)
    # the knee beats; the bench
    march(V.T4+.02,V.TIL-.05,[Dm,Bb],60,4,.8,True); tune('cla',V.T4+.05,V.TIL-.05,64,[(0,1,77),(1,1,76),(2,1,74),(3,1,70),(4,1,69)]); march(V.TIL+.02,V.T5-.05,[Gm,A7],58,3); tune('bsn',V.TIL+.05,V.T5-.05,74,[(0,.5,55),(.5,.5,53),(1,1,50),(2,.5,52),(2.5,.5,50),(3,1,49),(4,1,45)])
    # searching: harp and clock; then a door opens onto D major for one bar
    arp('har',V.T5+.02,V.TSO-.1,[Gm,A7],60,4); n('str',V.T5,V.TSO-V.T5,[58,62,67],44); hit(V.TSO,[38,50,57,62,66,69],78,('pno','str'),.45); n('cel',V.TSO+.03,.7,[78,81,86],70,0)
    # the radio: a small waltzless tune on guitar, then nothing; the cello comes in with the father
    arp('nyl',V.T6+.02,V.TKY-.05,[Dm,Gm],60,5); tune('flt',V.T6+.05,V.TKY-.1,54,[(0,1,74),(1,1,77),(2,1,76),(3,2,74),(5,1,79),(6,1,77)]); n('timp',V.TKY,1.,45,100,0); hit(V.TKY,[38,44,49],90,('pno',),.6)
    n('vcl',V.TBB,.85,57,84); n('vcl',V.TBB+.85,V.T7-V.TBB-.85,53,80); n('str',V.TBB,V.T7-V.TBB,[50,53,57],46)
    # the promise
    arp('har',V.T7+.02,V.TOK-.05,[Bb],58); tune('vcl',V.T7+.02,V.TOK,86,[(0,2,62),(2,1,65),(3,2,64)]); n('str',V.T7,V.TOK-V.T7,[53,58,62],46)
    arp('har',V.TOK+.02,V.T8-.05,[DD,GG],64); n('str',V.TOK,V.TKZ-V.TOK,[57,62,66],58); tune('vcl',V.TOK,V.TKZ+.1,90,[(0,1,62),(1,1,66),(2,1,69),(3,1,71)]); hit(V.TKZ,[43,50,59,62,67,71],92,('brs','str','pno'),.6); n('vcl',V.TKZ,V.T8-V.TKZ,74,86); n('cel',V.TKZ+.05,.9,[83,86,91],62,0)
    # the choice: half samba, two voices that answer each other
    samba(V.T8+.02,V.T9-.05,[DD,Bm,GG,AA],60,4,.85); hit(V.T8+.02,[50,62,66,69],82,('brs',),.2); hit(V.TMA,[47,59,62,66],78,('mut',),.2); tune('mar',V.TPD,V.TMD,70,JMP[:6]); n('vib',V.TAB+.1,.6,[81,86,90],76,0); tune('mut',V.TMD,V.T9-.1,58,[(0,.5,71),(.5,.5,74),(1,1,78),(2,.5,76),(2.5,1,73)])
    # the march comes back, is torn, and the samba is behind it
    march(V.T9+.02,V.TDI-.05,[Dm],60,8,full=True); tune('bsn',V.T9+.02,V.TDI,84,REP[:4]); samba(V.TDI+.1,V.T10-.05,[DD,GG],74,4,1.1); tune('flt',V.TDI+.12,V.T10-.05,72,WIN); tune('tbn',V.TSU,V.T10-.05,66,[(0,1,62),(1,1,66),(2,1,69)]); hit(V.TDI+.1,[38,50,62,66,69],96,('brs','pno'),.25)
    # goals
    samba(V.T10+.02,V.T11-.05,[GG,AA,DD],78,4,1.2); [hit(g,[43+i*2,55+i*2,59+i*2,62+i*2,67+i*2],94+4*i,('brs','pno'),.2) for i,g in enumerate(V.GG)]; tune('flt',V.TFI+.05,V.TIK,74,[(0,.5,76),(.5,.5,78),(1,.5,79),(1.5,.5,81),(2,1,83)]); hit(V.TIK,[45,57,61,64,69,73],104,('brs','pno'),.24); hit(V.TIK+.34,[50,62,66,69,74,78],108,('brs','pno','str'),.5); n('orc',V.TIK+.34,1.2,49,80,0)
    samba(V.T11+.02,V.TAM-.1,[DD,GG],76,4,1.2); tune('tbn',V.T11+.02,V.TAM-.05,78,[(0,1,62),(1,.5,66),(1.5,.5,64),(2,1,62),(3,1,57),(4,1,62)]); tune('flt',V.T11+.02,V.TAM-.05,72,WIN)
    # he cries: the cello again, in major now; the line over the sea breaks off on A
    n('vcl',V.TAM,V.TSY-V.TAM,[62],86); n('str',V.TAM,V.TSY-V.TAM,[54,57,62],56); arp('har',V.TAM+.02,V.TSY,[DD],56)
    arp('mar',V.TSY+.02,V.TSY+.95,[Bm,Em],64,3); tune('vcl',V.TSY,V.TSY+.95,84,[(0,1,66),(1,1,69),(2,1,71)]); n('trem',V.TSY+.95,V.T12-V.TSY-1.,[61,64,67],54); n('pno',V.TSY+.95,.8,[33,45],80,0)
    # the question
    march(V.T12+.02,V.T13-.05,[GG,AA,Bm,Em],54,4,.8); [n('vib',V.TYR+.02+.2*i,.5,[74,78,81][i],70,0) for i in range(3)]; tune('mar',V.TYO,V.T13-.05,58,[(0,1,76),(1,1,78),(2,2,73)])
    # the report was right: the promise tune, warm; then A7, and the stamp
    arp('har',V.T13+.02,V.TST,[Bb,Gm],58,5); tune('vcl',V.T13+.05,V.TST,82,[(0,2,62),(2,1,65),(3,1,64),(4,2,62),(6,1,67)]); n('str',V.T13,V.TST-V.T13,[53,58,62],46)
    hit(V.TST+.03,[38,50,57,62,66,69],86,('str','pno','brs'),.6); tune('vcl',V.TST,V.TFL+.1,90,[(0,1,69),(1,1,71),(2,2,74)]); arp('har',V.TST+.03,V.TFL+.05,[DD],62); n('cel',V.TST+.1,1.,[81,86,90],64,0)
    march(V.TFL+.05,V.END-.02,[A7],60,8,full=True); tune('bsn',V.TFL+.05,V.END,80,[(0,.5,45),(.5,.5,49),(1,.5,52)])
A.score=score
if __name__=='__main__':
    A.build(f'{V.EP}/mix.wav'); import soundfile as sf
    x,sr=sf.read(f'{V.EP}/mix.wav'); d=lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9); print('join: last .2 s',round(d(x[-int(.2*sr):]),1),'first .2 s',round(d(x[:int(.2*sr)]),1)); sf.write(f'{V.EP}/join.wav',np.vstack([x[-3*sr:],x[:3*sr]]),sr)
