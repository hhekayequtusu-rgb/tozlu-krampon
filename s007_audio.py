import os,importlib; V=importlib.import_module('s007'); import audio as A
from audio import *
F=V.F
A.END=V.END+.7; A.N=int(round(V.END*SR)); A.EP=V.EP; A.TL=V.TL          # no fade: the last bar runs into the first
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.TVU-.95-.42; F.T9=V.TVU+.05; F.T13b=V.TAG-1.                      # silence while he looks at the ball
for k,p,g,pan,s in (('mbx',(0,10),.95,.22,.34),('mnd',(0,25),.80,-.26,.18),('hrp',(0,46),1.05,-.12,.30)): A.PRG[k]=p; A.EV[k]=[]; A.GAIN[k]=g; A.PAN[k]=pan; A.SEND[k]=s
F.SFX[:]=[(t,nm,g*.78,p) for t,nm,g,p in F.SFX]      # the voice stays in front
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit; B=A.B
# a lullaby that cannot fall asleep: music box in A minor, a mandolin serenade in between, A major only when the ball goes in.
# 19 bars of eight; the last beat is an E7 that falls into the first bar again
AM=((57,60,64,69),45); FM=((57,60,65,69),41); DM=((57,62,65,69),38); E7=((56,59,62,64),40); CM=((55,60,64,67),48); GM=((55,59,62,67),43); AJ=((57,61,64,69),45); DJ=((57,62,66,69),50); BM=((54,59,62,66),47)
LUL=[[76,None,81,83,84,None,83,81],[77,None,81,84,86,None,84,81],[74,None,77,81,83,81,77,74],[76,None,80,83,86,None,83,80]]
def box(t0,t1,v=62,bars=LUL,k='mbx',tr=0,every=1):
    t=Q(t0); i=0
    while t<t1-.05:
        m=bars[(i//8)%len(bars)][i%8]
        if m and i%every==0: n(k,t,.8,m+tr,v+(6 if i%8==0 else 0),.002)
        t+=B; i+=1
def rock(t0,t1,prog,v=52,bass=True,drums=0.):
    """a slow rocking left hand"""
    t=Q(t0); i=0
    while t<t1-.05:
        c,r=prog[(i//8)%len(prog)]; j=i%8
        n('hrp',t,.7,c[(0,2,1,3,2,3,1,2)[j]],v+(6 if j%4==0 else 0))
        if bass and j in (0,5): n('bass',t,.8 if j==0 else .5,r if j==0 else r+7,v+12)
        if drums and j%2==0: n('drm',t,.1,36 if j%4==0 else 40,int((v-8)*drums)); n('drm',t+.15,.1,42,int((v-22)*drums))
        t+=B; i+=1
def sere(t0,t1,prog,v=62,drums=1.):
    """mandolins strumming a quick Neapolitan two-step"""
    t=Q(t0); i=0
    while t<t1-.05:
        c,r=prog[(i//8)%len(prog)]; j=i%4
        if j%2==0: n('bass',t,.26,r if j==0 else (r+7 if r<45 else r-5),v+16)
        if j%2: n('gtr',t,.14,c[1:],v); n('mnd',t+.15,.1,[x+12 for x in c[2:]],v-12)
        else: n('mnd',t,.1,[c[1]+12,c[3]+12],v-8)
        if drums: n('drm',t,.1,54,int((v-16)*drums)); n('drm',t,.1,36 if j==0 else 40 if j==2 else 42,int((v-(6 if j%2==0 else 26))*drums))
        t+=B; i+=1
def trm(k,t0,t1,v,seq):
    """long notes the way a mandolin holds them: by trembling"""
    for b,d,m in seq:
        t=Q(t0)+b*B; e=min(t+d*B*.94,t1)
        while t<e: n(k,t,.09,m,v+5*math.sin((t-t0)*3),.004); t+=.075
import math
def score():
    # the penalty that repeats: the same bar three times, a little higher each time; the kicks keep the beat
    box(0,V.T2,66,[[76,None,81,83,84,None,83,81]]); n('bass',.0,.8,45,64,0); n('str',.05,V.T2,[57,60,64],40)
    for i,h in enumerate(V.KT): n('timp',h,.4,45,72+6*i,0); hit(h,[57+i,60+i,64+i],60+6*i,('brs',),.10)
    # in bed: only the box and the harp, and a wrong note when sleep breaks
    rock(V.T2,V.TU2,[FM],46); box(V.T2,V.TU2,56,[LUL[1]]); hit(V.TU2+.02,[56,59,62,65],62,('pno',),.5); t=Q(V.TU2)
    while t<V.T3: n('pizz',t,.1,[64,65][int(t/B)%2],50); t+=B
    # the plank: a low line that leans over
    for i,m in enumerate((45,44,43,42,41,40,38)): n('bass',V.T3+.05+.3*i,.3,m,66); n('pizz',V.T3+.05+.3*i,.15,m+24,54)
    n('trem',V.TKC,V.TBR-V.TKC,[57,60,63],56); hit(V.TBR+.1,[41,53,57,60,65],92,('brs','str','pno'),.6); n('timp',V.TBR+.1,.9,41,92,0)
    # never over the bar: the serenade, sure of itself
    sere(V.T4+.1,V.TAT-.1,[CM,GM],58); [n('vib',h,.35,72+[0,2,4,5,7,9,11,12,14,16][i],64,0) for i,h in enumerate(V.HT4)]; hit(V.TAT+.03,[48,55,60,64,72],104,('brs','str','pno'),.5); n('orc',V.TAT+.03,1.1,49,70,0)
    # the drawing: the music box alone, in major
    box(V.T5+.1,V.T6,60,[[76,None,79,84,83,None,79,76],[77,None,81,84,86,84,81,77]]); rock(V.T5+.2,V.T6-.1,[CM,FM],44,True); n('str',V.TCO,V.T6-V.TCO,[60,65,69],46)
    # the knee
    n('trem',V.T6+.1,V.TPR-V.T6-.12,[57,60,64],52); hit(V.TPR+.01,[33,45,51,57,58],108,('pno','brs'),.8); n('timp',V.TPR+.01,1.2,38,106,0)
    t=Q(V.TDK); i=0
    while t<V.TDN-.25: n('pizz',t,.1,[57,60,64,69,72,76,81,84][min(7,i//2)],52+3*i); n('mnd',t+.15,.08,[57,60,64,69,72,76,81,84][min(7,i//2)],46+3*i); n('bass',t,.25,45,60+2*i); t+=B; i+=1
    hit(V.TDN+.05,[45,57,61,64,69,76],106,('brs','str','pno'),.7); n('orc',V.TDN+.05,1.3,49,82,0); trm('mnd',V.TDN+.05,V.T7,74,[(0,1.5,81),(1.5,1.5,85)])
    # three number tens: a strutting two-step, stabs on the names
    sere(V.T7+.1,V.TBB,[AM,DM],62,1.1); [hit(x+.03,c,82,('brs',),.16) for x,c in ((V.TTT,[57,60,64]),(V.TDP,[57,62,65]))]; hit(V.TBB+.05,[45,57,61,64,69,73],112,('brs','str'),.6); n('timp',V.TBB+.05,.9,45,100,0)
    # two minutes: the clock, a held breath, then the net
    t=Q(V.T8+.1); i=0
    while t<V.TAG-.1: n('pizz',t,.1,[52,64][i%2]+(i//8),52+2*i); n('bass',t,.2,40,54+2*i) if i%2==0 else None; n('drm',t,.1,42,40+i); t+=B; i+=1
    n('trem',V.T2D,V.TAG-V.T2D-.05,[64,68,71],56); hit(V.TAG+.02,[45,57,61,64,69,73,76],116,('brs','str','pno'),.7); n('orc',V.TAG+.02,1.4,49,92,0); n('timp',V.TAG+.02,1.,45,104,0)
    # the tower
    sere(V.TAG+.55,V.T10-.05,[AJ,DJ],70,1.2); trm('mnd',V.T9+.05,V.T10-.1,74,[(0,1,76),(1,1,78),(2,2,81),(4,1,81),(5,1,83),(6,2,85)])
    for i,r in enumerate(V.ROW): hit(r[3]+.12,[[57,61,64],[59,62,66],[61,64,69]][i],84+5*i,('brs',),.14)
    # the moment: heartbeat, silence, the kick, and a phrase that climbs and does not come down
    for x in (.05,.45): n('timp',V.T10+x,.3,40,70,0)
    n('str',V.T10,V.TVU-V.T10-.9,[57,64],44); n('timp',V.TVU+.06,.8,40,110,0)
    for i,m in enumerate((64,68,71,74,77,80,83,86,89)): n('hrp',V.TVU+.12+.11*i,.8,m,66-2*i,0)
    n('trem',V.TVU+.15,V.TUS-V.TVU-.1,[68,71,74],60); n('pno',V.TUS+.08,2.2,[40,52,56,62,65],78,0); n('str',V.TUS+.1,V.T11-V.TUS+.3,[56,62,65],44)
    # three lamps
    rock(V.T11+.05,V.T12,[AM,FM],50); [n('pno',x+.03,1.2,m,60,0) for x,m in ((V.T11+.02,[57,69]),(V.T11+.14,[60,72]),(V.T11+.26,[64,76]))]
    trm('mnd',V.TAK+.3,V.T12-.05,50,[(0,2,76),(2,1,74),(3,3,72)])
    # the question: light on its feet
    sere(V.T12+.1,V.T13-.1,[FM,GM],58,.9); [n('vib',V.TYR+.02+.22*i,.5,[77,81,84][i],72,0) for i in range(3)]
    # eyes shut: the lullaby comes home
    g=Q(V.T13+.1); rock(g,V.TVR,[AM],46); box(g,V.TVR,60,[LUL[0]]); n('str',V.T13+.1,V.TVR-V.T13,[57,60,64],40)
    hit(V.TVR,[57,62,64],56,('str',),V.TGL-V.TVR-.1); n('timp',V.TVR,.5,45,78,0)
    for i,m in enumerate((69,71,73,74,76,78,80,81,83,85)): n('hrp',V.TVR+.08+.135*i,.7,m,52+3*i,0)
    n('trem',V.TBK,V.TGL-V.TBK-.04,[64,68,71],60); hit(V.TGL+.01,[45,57,61,64,69,73,76],108,('brs','str','pno'),.42); n('orc',V.TGL+.01,.55,49,84,0); n('timp',V.TGL+.01,.5,45,100,0)
    n('mbx',V.END-.3,.3,[80],62,0); n('mbx',V.END-.15,.2,[83],62,0); n('bass',V.END-.3,.28,40,66,0)          # E7: back to the start
A.score=score
if __name__=='__main__':
    A.build(f'{V.EP}/mix.wav'); import soundfile as sf
    x,sr=sf.read(f'{V.EP}/mix.wav'); d=lambda y: 20*np.log10(np.sqrt((y**2).mean())+1e-9); print('join: last .2 s',round(d(x[-int(.2*sr):]),1),'first .2 s',round(d(x[:int(.2*sr)]),1)); sf.write(f'{V.EP}/join.wav',np.vstack([x[-3*sr:],x[:3*sr]]),sr)
