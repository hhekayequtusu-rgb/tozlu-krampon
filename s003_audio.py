import os,importlib; V=importlib.import_module('s003'); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.TYT-.80; F.T9=V.TYT+.04; F.T13b=V.T6         # a held breath before "yetmiyordu"; stadium murmur in the debut
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit
# a milonga: guitar in 3-3-2, bandoneon on top. (guitar voicing, bass)
DM=((57,62,65,69),38); GM=((58,62,67,70),43); A7=((57,61,64,67),45); BB=((58,62,65,70),46); F_=((57,60,65,69),41); C7=((55,58,60,64),48); D_=((57,62,66,69),38); G_=((55,59,62,67),43); A_=((57,61,64,69),45)
def arp(t0,t1,prog,v=54,per=8,bass=True):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//per)%len(prog)]; n('gtr',t,.7,c[[0,2,1,3,2,1,3,2][b%8]],v+(6 if b%4==0 else 0))
        if bass and b%4==0: n('bass',t,1.05,r,v+2)
        t+=A.B; b+=1
def milonga(t0,t1,prog,v=62,per=8,drums=True):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//per)%len(prog)]; k=b%8
        if k in (0,3,6): n('bass',t,.4,r if k!=6 else r+7,v+14); n('gtr',t,.24,c,v+6)
        elif k in (2,5,7): n('gtr',t,.13,c[1:],v-8)
        if drums:
            if k in (0,3,6): n('drm',t,.1,36,v-6)
            n('drm',t,.05,42,v-22); n('drm',t,.05,37,v-10) if k in (2,4) else None
        t+=A.B; b+=1
def tune(k,t0,t1,v,seq,tr=0):
    for b,d,m in seq:
        t=Q(t0)+b*A.B
        if t<t1-.1: n(k,t,min(d*A.B*.94,t1-t),m+tr,v)
SONG=[(0,3,69),(3,1,70),(4,2,69),(6,2,65),(8,3,67),(11,1,69),(12,4,62),(16,3,65),(19,1,67),(20,2,65),(22,2,64),(24,6,62)]
RUN=[(0,1,74),(1,1,73),(2,1,74),(3,2,77),(5,1,76),(6,2,74),(8,1,72),(9,1,70),(10,1,69),(11,2,70),(13,1,69),(14,2,67),(16,1,69),(17,1,73),(18,1,76),(19,2,79),(21,1,77),(22,2,76),(24,4,74)]
SUN=[(0,2,69),(2,1,71),(3,2,74),(5,1,73),(6,2,71),(8,3,69),(11,1,66),(12,4,67),(16,2,71),(18,1,73),(19,3,76)]
def score():
    # the table: a lullaby that goes wrong
    n('vib',0.,1.2,[62,69],58); arp(0.,V.T2-.1,[DM,GM],56); tune('acc',.3,V.T1Y,52,SONG); hit(V.T1Y+.05,[38,45,50,56],76,('pno','brs'),.4)
    n('str',V.T2,V.TYE-V.T2-.1,[50,57,61],44); [n('pno',Q(V.T2+.1)+.6*i,.8,p,50) for i,p in enumerate((69,68,65))]
    n('pno',V.TYE,1.6,[38,50,57],74); [n('pizz',V.TYE+.28+.04*i,.2,74-2*i,58) for i in range(8)]
    # Fiorito
    arp(V.T3+.05,V.T4-.1,[GM,DM,A7,DM],58,4); tune('cla',V.T3+.1,V.T3b,50,[(0,3,70),(3,1,69),(4,3,67),(8,2,69),(10,1,67),(11,3,65)]); [n('pizz',V.T8K+.07*i,.2,[62,65,67,69,70,72,74,77][i],58) for i in range(8)]
    n('pno',V.T3b+.1,1.1,[33,45],66); n('vib',V.T3b+.8,.6,81,56)
    # pencil marks: a scale climbs with the boy
    n('str',V.T4,V.T5-V.T4-.1,[53,57],40)
    for i in range(9): n('pizz',V.lerp(V.T4+.15,V.T13,i/8),.2,[57,58,60,62,64,65,67,69,70][i],58+2*i)
    n('vib',V.T13+.02,1.2,[69,74],62); n('pno',V.T13+.02,1.2,[46,58],60)
    # nine plates
    for i,f in enumerate(V.FT): n('vib',f,.5,[74,72,70,69,67,65,64,62][i],54,0); n('gtr',f,.5,[62,60,58,57,55,53,52,50][i],56,0)
    n('str',V.T5,V.TYT-V.T5-.45,[50,58,62],42); n('pno',V.TYT+.05,2.2,[26,38,45,53],98,0); n('str',V.TYT+.1,V.T6-V.TYT-.2,[50,53,57],54); tune('acc',V.TYT+.3,V.T6,58,[(0,2,69),(2,2,68),(4,3,65)])
    # the debut
    milonga(V.T6+.05,V.TNM-.35,[DM,GM,A7,DM],64); tune('acc',V.T6+.05,V.TSH-.1,66,RUN[:7]); [n('cla',Q(V.TSH+.15)+.3*i,.22,p,58) for i,p in enumerate((69,68,67,66,65,64))]
    n('trem',V.TNM-.6,.5,[64,67,73],60); hit(V.TNM+.02,[38,50,57,62,66,69],108,('brs','str','pno'),.5); n('orc',V.TNM,1.3,49,84); milonga(V.TNM+.35,V.T8-.1,[D_],72); tune('tpt',V.TNM+.3,V.T8,72,[(0,1,74),(1,1,78),(2,2,81)])
    # the envelope, the pizzeria: the same song in a major key
    n('drm',V.T8,.1,54,40); [n('pizz',Q(V.T8+.1)+.3*i,.15,p,58) for i,p in enumerate((62,66,69,62,67,71)) if Q(V.T8+.1)+.3*i<V.TPZ-.1]
    hit(V.TPZ+.28,[50,57,62,66],74,('str','pno'),.3); milonga(V.TPZ+.3,V.T9-.05,[D_,G_,A_,D_],58,4); tune('acc',V.TPZ+.3,V.TH,64,SUN); n('vib',V.TH+.2,.8,[78,81,86],60)
    arp(V.T9,V.T10-.1,[G_,D_],60,4); n('str',V.T9,V.T10-V.T9-.1,[55,62,66,71],52); tune('acc',V.T9+.1,V.T10,60,[(0,2,71),(2,2,74),(4,3,78)]); n('vib',V.TAN+.05,1.4,[74,78,81],58)
    # 1986
    milonga(V.T10,V.TK10-.3,[DM,BB,C7,F_],74,4); [n('timp',V.T10+.3*i,.2,38,44+5*i) for i in range(int((V.TK10-V.T10)/.3))]; tune('acc',V.T10,V.TK10-.2,74,RUN)
    n('trem',V.TK10-.9,.8,[64,69,73],64); hit(V.TK10+.15,[38,50,57,62,66,69,74],112,('brs','str','pno'),.9); n('orc',V.TK10+.15,1.6,49,92); n('timp',V.TK10+.15,1.,38,100,0); milonga(V.TK10+.6,V.T11-.15,[D_],76); tune('tpt',V.TK10+.5,V.T11,78,[(0,1,78),(1,1,81),(2,2,86)])
    # the plate
    for i,(p,b) in enumerate(((66,38),(69,None),(74,None),(73,43),(71,None),(69,None),(66,45),(69,None),(74,38))): 
        t=Q(V.T11+.15)+.3*i
        if t<V.T12-.1: n('pno',t,.9,p,54); n('pno',t,1.6,[b,b+12],46) if b else None
    n('str',V.T11+.2,V.T12-V.T11-.3,[50,57,62],42); n('acc',V.TU+.05,1.3,[74],50)
    # the question
    e=Q(V.E('z')+.12); milonga(V.T12+.05,e,[D_,G_,A_,D_],56,4); tune('vib',V.T12+.05,V.TZ-.1,56,[(0,2,78),(2,1,79),(3,2,81),(5,1,78),(6,2,74)]); [n('pizz',V.TMO+.06*i,.2,p,64) for i,p in enumerate((69,73,76,81))]; hit(e,[38,50,57,62,66,74],90,('brs','pno','gtr'),.25); n('bass',e,.3,38,90)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
