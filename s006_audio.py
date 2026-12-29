import os,importlib; V=importlib.import_module('s006'); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.TMI+.35; F.T9=V.TKN+.12; F.T13b=V.T14-2.0      # the party dies as he takes the microphone, silence until the knees touch the floor
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit
# a Paris musette waltz (one eighth of the grid = one beat), D minor; it turns to F major when the stadium stands, and ends as a lullaby
DM=((57,62,65,69),38); GM=((55,58,62,67),43); A7=((55,57,61,64),45); BB=((58,62,65,70),46); FF=((57,60,65,69),41); C7=((55,58,60,64),36); C_=((55,60,64,67),48); DD=((57,62,66,69),38); GG=((55,59,62,67),43)
# a West African highlife: two chattering guitars, a walking bass and a bell; it falls silent for the plea and comes home in G
CG=((55,59,62,67),43); CC=((55,60,64,67),48); CD=((57,62,66,69),50); CE=((55,59,64,67),40); AM=((57,60,64,69),45); BM=((54,59,62,66),47); GM=((55,58,62,67),43); CM_=((55,60,63,67),48); D7=((54,57,60,62),38); EB=((55,58,63,67),51)
def life(t0,t1,prog,v=58,drums=1.,lead=True,hi=12):
    """one chord a bar of eight; the two guitars answer each other"""
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//8)%len(prog)]; k=b%8
        if k in (0,3,4,7): n('bass',t,.26,{0:r,3:r+7,4:r+12 if r<44 else r,7:r+7}[k],v+14)
        if k in (1,2,4,6,7): n('gtr',t,.16,c[(k*3)%4:][:2],v-4)
        if lead: n('pizz',t,.14,c[[0,2,3,1,3,2,1,2][k]]+hi,v-6+(6 if k==0 else 0)); n('pizz',t+.15,.1,c[[2,3,1,3,2,1,2,0][k]]+hi,v-20) if k%2 else None
        if drums:
            n('drm',t,.1,70,int((v-20)*drums)); 
            if k in (0,2,3,5,7): n('drm',t,.1,56,int((v-24)*drums))
            if k in (0,4): n('drm',t,.1,36,int((v-4)*drums))
            if k in (2,3,6): n('drm',t,.1,63 if k!=3 else 62,int((v-10)*drums)); n('drm',t+.15,.1,64,int((v-22)*drums))
        t+=A.B; b+=1
def tune(k,t0,t1,v,seq,st=1.):
    for b,d,m in seq:
        t=Q(t0)+b*A.B*st
        if t<t1-.1: n(k,t,min(d*A.B*st*.95,t1-t),m,v)
HOME=[(0,1,79),(1,1,83),(2,2,86),(4,1,83),(5,1,84),(6,2,83),(8,1,81),(9,1,79),(10,2,76),(12,1,79),(13,1,81),(14,2,79),(16,1,83),(17,1,86),(18,2,88),(20,1,86),(21,3,83)]
SAD=[(0,3,74),(3,1,75),(4,3,79),(7,1,77),(8,2,75),(10,2,74),(12,4,70),(16,3,72),(19,1,74),(20,4,75)]
def score():
    # before the camera: a held breath, then he drops
    n('trem',.05,V.TK-.05,[62,67,70],56); hit(.05,[43,55,62],88,('pno',),1.0); n('timp',.05,.6,43,84,0)
    hit(V.TK+.18,[31+12,55,58,62,67],112,('brs','str','pno'),.9); n('timp',V.TK+.18,1.,43,108,0); n('orc',V.TK+.18,1.5,49,74,0); n('str',V.TY,V.T2-V.TY,[55,60,63,67],56); tune('acc',V.TY,V.T2+.1,62,[(0,2,75),(2,2,74),(4,3,79)])
    # shrinking on the wall chart: down the scale
    for i,m in enumerate((91,88,86,83,81,79,76,74,71,69,67)): n('vib',V.T2+.3+.17*i,.3,m,54,0); n('pizz',V.T2+.3+.17*i,.15,m-12,48,0)
    # the flight: the highlife guitars alone, small and hopeful
    life(V.T3+.05,V.T4-.1,[CG,CC],54,.6); tune('vib',V.T3+.2,V.T4,58,[(0,1,79),(1,1,83),(2,2,86),(4,2,84),(6,1,83),(7,3,81)])
    # the window: the same tune in minor
    n('str',V.T4,V.TG-V.T4,[55,58,62],44); n('pno',V.T4+.1,2.2,[43,55],52); tune('cla',V.T4+.1,V.TG,58,SAD); n('pno',V.TYR[0],1.2,[39,55],50)
    hit(V.TG+.05,[43,55,59,62,67,71],84,('gtr','str','pno'),.7); life(V.TG+.1,V.T5-.05,[CG],60,.8)
    # two cards, one suitcase
    n('bass',V.T5+.1,.5,40,58); tune('cla',V.T5+.1,V.TIS-.1,54,[(0,2,71),(2,1,69),(3,1,67),(4,2,64)]); hit(V.TIS+.02,[40,51,55,58],84,('pno','brs'),.3); hit(V.TIS+.18,[39,50,54,57],90,('pno','brs'),.4)
    for i in range(4): n('pizz',Q(V.TYF)+.15*i,.12,[55,59,62,67][i],60+4*i,0)
    n('str',V.TYF,V.T6-V.TYF,[55,60,64],46)
    # the shadow grows into a star
    t=Q(V.T6+.05); i=0
    while t<V.TCH-.08: n('pizz',t,.14,[55,59,62,67][i%4]+(i//4)*2,50+4*i); n('timp',t,.2,43,34+7*i); t+=.15; i+=1
    hit(V.TCH+.02,[43,55,59,62,67,74],108,('brs','str','pno'),.7); n('orc',V.TCH+.02,1.4,49,80,0); life(V.TCH+.3,V.T7,[CC,CD],66)
    # a cheeky opinion: walking bass, stabs on the names
    life(V.T7+.05,V.TBY,[CE,AM],60,1.,False); hit(V.TDG+.03,[52,55,59,64],84,('brs',),.18); hit(V.TET+.03,[52,57,60,64],78,('brs',),.18); hit(V.TBY+.03,[43,55,59,62,67,71],112,('brs','str'),.5); n('timp',V.TBY+.03,.8,43,96,0)
    # one country, then two
    n('str',V.T8+.1,V.TBL-V.T8-.1,[55,60,64,67],50); tune('acc',V.T8+.15,V.TBL,56,[(0,2,79),(2,2,83),(4,2,81),(6,2,79)]); hit(V.TBL+.1,[36,42,54,60,61],104,('pno','brs'),.5); n('timp',V.TBL+.1,1.2,38,104,0); n('trem',V.TBL+.3,V.T9-V.TBL-.35,[54,60,63],58)
    # the ticket
    life(V.T9+.1,V.TST-.05,[CG,CD],60); tune('tpt',V.T9+.2,V.TST,50,[(0,1,67),(1,1,71),(2,1,74),(4,1,74),(5,1,76),(6,2,78)]); hit(V.TST+.03,[43,55,59,62,67,71,79],114,('brs','str','pno'),.8); n('orc',V.TST+.03,1.5,49,88,0)
    # the party in the dressing room, cut off as he takes the microphone
    life(V.TST+.35,V.TMI-.05,[CG,CC,CG,CD],72,1.15); tune('acc',V.T10+.05,V.TMI-.1,70,HOME)
    hit(V.TKN+.14,[31+12,50,55,58,62],96,('pno','str'),1.1); n('timp',V.TKN+.14,1.2,43,100,0)
    # the plea: a bare piano and a breath of strings
    n('str',V.T11,V.T12-V.T11+.1,[55,58,62],40); g=V.S('d4')-.02
    for x,c in ((g,(43,55,62,70)),(V.TAF+.03,(39,51,63,67)),(V.TSB+.03,(41,53,60,69))): n('pno',x,2.0,c,60,0)
    tune('vib',V.TSB+.5,V.T12+.2,54,[(0,1,81),(1,1,79),(2,3,74)])
    # two years, then the ball rolls over the line: the guitars return one by one
    n('str',V.T12+.1,V.TA-V.T12-.1,[55,58,62,65],42); n('pno',V.T12+.15,1.6,[43,50,58],50); n('pizz',V.TA+.12,.2,[62,67],56); n('pizz',V.TA+.4,.2,[64,69],58)
    life(V.TA+.6,V.TTS-.1,[CC,CD],52,.5); life(V.TTS-.1,V.T13,[CE,CD],60,.9); tune('cla',V.TMM+.05,V.T13,56,[(0,2,76),(2,1,78),(3,2,79),(5,1,81),(6,2,83),(8,3,86)]); hit(V.TTS+.66,[43,55,59,62,67],90,('brs','str'),.5)
    # five
    for i,h in enumerate(V.HT): hit(h,[[43,55,59,62],[45,57,60,64],[47,59,62,66],[48,60,64,67]][i],74+7*i,('brs',),.10); n('pizz',h,.12,[67,69,71,72][i],74,0)
    n('trem',V.TSG,V.H5-V.TSG-.08,[62,66,69,72],62); hit(V.H5+.03,[43,55,59,62,67,71,79],118,('brs','str','pno'),.9); n('orc',V.H5+.03,1.5,49,92,0); n('timp',V.H5+.03,1.,43,106,0)
    # one stand: the whole band
    life(V.H5+.6,V.T15-.05,[CG,CC,CG,CD],66,1.1); tune('acc',V.T14+.05,V.T15,66,HOME); tune('tpt',V.TTZ,V.T15,54,[(0,1,74),(1,1,76),(2,2,79),(4,1,79),(5,2,83)])
    # the question
    e=Q(V.TBG+.03); life(V.T15+.05,e,[CC,CD],60); tune('cla',V.T15+.1,V.TZ,56,[(0,1,76),(1,1,79),(2,2,84),(4,1,83),(5,1,81),(6,2,78)]); hit(e,[43,55,59,62,67,71,79],100,('brs','pno','gtr'),.3); n('bass',e,.3,43,96)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
