import os,importlib; V=importlib.import_module('s008'); import audio as A
from audio import *
F=V.F
A.END=V.END+.7; A.N=int(round(V.END*SR)); A.EP=V.EP; A.TL=V.TL          # no fade: the last bar runs into the first
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.T6-.44; F.T9=V.TBB+.02; F.T13b=V.T9                                # no music at all under "Peki, neden?"
for k,p,g,pan,s in (('twa',(0,27),.95,-.22,.34),('mut2',(0,28),.80,.28,.12),('whi',(0,78),.42,.10,.42),('bel',(0,14),.60,-.10,.40),('cel',(0,8),.95,.22,.34),('stg',(0,25),.85,.30,.14)): A.PRG[k]=p; A.EV[k]=[]; A.GAIN[k]=g; A.PAN[k]=pan; A.SEND[k]=s
F.SFX[:]=[(t,nm,g*.78,p) for t,nm,g,p in F.SFX]      # the voice stays in front
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit; B=A.B
# a showdown in the rain: twanging guitar, a whistler, a bell and a galloping snare in E minor;
# a celesta for the child; the gallop turns to E major at the goal. Ends on B7, which falls into the first bar.
EM=((55,59,64,67),40); CM=((55,60,64,67),36); DM=((57,62,66,69),38); B7=((57,59,63,66),47); AM=((57,60,64,69),45); GM=((55,59,62,67),43); EJ=((56,59,64,68),40); AJ=((57,61,64,69),45); BJ=((59,63,66,71),47)
def gallop(t0,t1,prog,v=60,per=8,drums=1.,gtr=True):
    """dum, da-da: bass on the beat, snare in between"""
    t=Q(t0); i=0
    while t<t1-.05:
        c,r=prog[(i//per)%len(prog)]; j=i%2
        if j==0: n('bass',t,.26,r+(7 if i%8==4 and r<45 else 0),v+16); n('drm',t,.1,36,(v-2)*drums) if drums else None
        else:
            if gtr: n('stg',t,.12,c[1:],v+2); n('stg',t+.15,.10,c[1:],v-8)
            if drums: n('drm',t,.05,38,(v-14)*drums); n('drm',t+.15,.05,38,(v-22)*drums)
        if gtr: n('mut2',t,.10,c[(0,2,1,3)[i%4]],v-6)
        t+=B; i+=1
def tune(k,t0,t1,v,seq,tr=0,leg=.94):
    for b,d,m in seq:
        t=Q(t0)+b*B
        if t<t1-.08: n(k,t,min(d*B*leg,t1-t),m+tr,v,.003)
DUEL=[(0,1,64),(1,.5,67),(1.5,.5,66),(2,2,64),(4,1,59),(5,1,62),(6,2,64),(8,1,67),(9,.5,69),(9.5,.5,67),(10,2,66),(12,1,62),(13,1,59),(14,2,64)]
WHI=[(0,1.5,76),(1.5,.5,79),(2,2,78),(4,1,76),(5,1,74),(6,2,71),(8,1.5,72),(9.5,.5,74),(10,2,76),(12,1,79),(13,1,78),(14,2,76)]
CRA=[(0,1,76),(1,1,79),(2,1,83),(3,1,81),(4,1,79),(5,1,78),(6,1,76),(7,1,71),(8,1,72),(9,1,76),(10,1,79),(11,1,78),(12,2,76),(14,2,74)]
def score():
    # the barrier: bell and twang, at once
    n('bel',0.,2.,[52,64],84,0); n('bass',0.,.5,40,80,0); gallop(0.,V.T2-.05,[EM],60); tune('twa',0.,V.T2,86,DUEL); hit(V.TYA+.12,[40,52,59,64],84,('brs','str'),.3); n('timp',V.TYA+.12,.6,40,88,0)
    hit(V.TBR,[40,52,59,64,67,71],108,('brs','str','pno'),.5); n('orc',V.TBR,1.3,49,84,0)
    # the car park from above: the gallop sets off, somebody whistles
    gallop(V.TOT,V.T4-.05,[EM,CM,DM,EM],64); tune('whi',V.TOT+.05,V.T3,72,WHI[:7]); hit(V.TPA+.03,[43,55,59,62,67],80,('brs',),.18); tune('twa',V.T3+.1,V.T4,82,DUEL[4:]); [n('pno',V.TAR+.08+.09*i,.2,[64,67,71,74,76][i],62,0) for i in range(5)]
    # the club telephone: a nervous low line; the paper
    t=Q(V.T4); i=0
    while t<V.TSK-.05: n('pizz',t,.12,[40,41,40,43][i%4]+12,66); n('bass',t,.2,[40,41,40,43][i%4],62); t+=B; i+=1
    n('trem',V.TSK,V.TOD-V.TSK-.05,[55,58,64],58); n('bass',V.TSK+.28,.7,34,88,0); n('pno',V.TSK+.28,1.4,[34,46,52],86,0); t=Q(V.TSK+.7); i=0
    while t<V.TOD-.1: n('drm',t,.05,38,34+5*i); n('drm',t+.15,.05,38,28+5*i); t+=B; i+=1
    hit(V.TOD+.02,[41,53,56,59,62],100,('brs','str','pno'),.6); n('timp',V.TOD+.02,.8,41,96,0)
    # he does not listen: full gallop, coins on top
    gallop(V.T5+.05,V.T6-.02,[EM,AM,CM,B7],72,4,1.15); tune('tpt',V.T5+.1,V.T6-.05,80,[(0,1,76),(1,.5,79),(1.5,.5,78),(2,2,76),(4,1,79),(5,1,81),(6,3,83),(9,2,82)],-12); tune('twa',V.TSI,V.T6-.05,80,DUEL[7:],12)
    # why? silence. then a celesta
    e=Q(V.TBB+.05); tune('cel',e,V.T7,60,CRA); n('str',e,V.T7-e,[55,59,64],42)
    # the road to France: the same tune hopeful, then the purse
    t=Q(V.T7+.05); i=0
    while t<V.TAI-.05: c,r=[GM,DM][(i//4)%2]; n('stg',t,.5,c[(0,2,1,3)[i%4]],58); n('bass',t,.9,r,54) if i%4==0 else None; t+=B; i+=1
    tune('whi',V.T7+.1,V.TAI,54,[(0,1,74),(1,1,79),(2,2,83),(4,2,81)]); n('str',V.TAI,V.T8-V.TAI-.05,[52,55,60],46); [n('pno',Q(V.TAI+.1)+.6*i,.7,m,58) for i,m in enumerate((67,66,64))]; n('cel',V.TYK,.5,[71],50); n('cel',V.TYK+.3,.5,[70],46); n('bass',V.TYK,1.2,36,66)
    # the opinion: a swaggering half-time
    t=Q(V.T8+.1); i=0
    while t<V.TBY-.05: n('bass',t,.24,[40,None,47,43,None,40,38,39][i%8],78) if [1,0,1,1,0,1,1,1][i%8] else None; n('drm',t,.1,36 if i%4==0 else 40 if i%4==2 else 42,58); n('mut2',t+.15,.08,[64,67],50); t+=B; i+=1
    n('twa',V.TDK,.5,[52,59],84); hit(V.TBY+.14,[40,52,59,64,68,71],112,('brs','str'),.6); n('timp',V.TBY+.14,.9,40,100,0); tune('twa',V.TBY+.3,V.T9,84,[(0,.5,64),(.5,.5,68),(1,2,71)])
    # umbrellas: a snare roll that swells
    gallop(V.T9+.05,V.TCM,[EM,CM,DM],64,4,1.1); [n('vib',V.T9+.05+.1*i,.3,64+[0,3,7,10,12,15,19][i%7],50+i) for i in range(16) if V.T9+.05+.1*i<V.TCM-.1]; tune('whi',V.T9+.1,V.TCM,66,WHI[5:],0)
    hit(V.TCM+.11,[28,40,47,52],108,('pno','brs'),.7); n('timp',V.TCM+.11,1.,40,104,0); n('bel',V.TCM+.11,1.2,[52],70,0)
    # he spares nothing; the slalom climbs a step with every man beaten
    gallop(V.T10+.05,V.TGO-.1,[EM,AM,CM,DM,B7],74,4,1.25); tune('twa',V.T10+.05,V.TSV,88,DUEL[:5],12); m=[(i*.5,.5,x) for i,x in enumerate((64,67,71,67, 66,69,72,69, 67,71,74,71, 69,72,76,78, 79,81,83,84))]; tune('tpt',V.TSV+.05,V.TGO-.1,74,m); n('trem',V.TSV,V.TGO-V.TSV-.06,[59,64,66],54)
    hit(V.TGO,[40,52,56,59,64,68,71,76],120,('brs','str','pno'),.7); n('orc',V.TGO,1.5,49,94,0); n('timp',V.TGO,1.,40,108,0)
    # the money: E major, warm
    gallop(V.TGO+.5,V.TPK-.1,[EJ,AJ,BJ],64,4,.9); tune('whi',V.T11,V.TPK-.1,60,[(0,1,76),(1,1,80),(2,2,83),(4,1,81),(5,2,80)]); n('cel',V.TPK-.42,.9,[76,80,83],66,0)
    # the door: one held chord, a clock
    n('str',V.TPK,V.T12-V.TPK,[52,57,60,66],48); t=Q(V.TPK+.05); i=0
    while t<V.T12-.05: n('pizz',t,.1,[76,71][i%2],46); t+=B; i+=1
    # the question: light gallop, a chime for each plate
    gallop(V.T12+.1,V.T13-.1,[GM,CM,DM,B7],54,8,.7); [n('vib',V.TYR+.04+.24*i,.5,[79,83,86][i],72,0) for i in range(3)]; n('vib',V.TAB+.1,.7,[83,86,91],70,0); tune('twa',V.TYO+.3,V.T13-.1,58,[(0,1,67),(1,1,71),(2,2,69),(4,1,66),(5,1,69),(6,2,71)])
    # seventeen years: the child's tune comes back grown up
    tune('cel',V.T13+.05,V.TKR,60,[(i*.5,.5,x) for i,x in enumerate((64,66,67,69,71,72,74,76,78,79))]); g=Q(V.TKR); n('str',g,V.TRE-g,[52,56,59,64],54); tune('twa',g,V.TRE,74,[(0,1,76),(1,1,80),(2,2,83),(4,1,81),(5,1,80)],-12); tune('cel',g,V.TRE,56,[(0,1,76),(1,1,80),(2,2,83)]); n('bass',g,1.1,40,66); n('bass',g+1.2,1.1,45,66)
    hit(V.TTE,[52,59,64,68,71],78,('str','pno'),.5)
    # rain again: B7 falls into the first bar
    r=Q(V.TRE+.05); gallop(r,V.END-.02,[B7],60); tune('twa',r,V.END,80,[(0,.5,71),(.5,.5,69),(1,.5,66),(1.5,.5,63),(2,.5,66),(2.5,.45,63)][:max(2,int((V.END-r)/.15))]); n('timp',V.TDN,.3,47,84,0)
A.score=score
if __name__=='__main__':
    A.build(f'{V.EP}/mix.wav'); import soundfile as sf
    x,sr=sf.read(f'{V.EP}/mix.wav'); d=lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9); print('join: last .2 s',round(d(x[-int(.2*sr):]),1),'first .2 s',round(d(x[:int(.2*sr)]),1)); sf.write(f'{V.EP}/join.wav',np.vstack([x[-3*sr:],x[:3*sr]]),sr)
