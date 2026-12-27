import os,importlib; V=importlib.import_module('s004'); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.TN+.06-.42; F.T9=V.TP+.03; F.T13b=V.T5       # the band stops while the net stretches; stadium murmur from 1959 on
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit
# an Aegean 9/8 zeybek feel: 2+2+2+3 eighths, clarinet and accordion over plucked strings, in A with a flattened second
AM=((57,60,64,69),45); BB=((58,62,65,70),46); GM=((55,58,62,67),43); DM=((57,62,65,69),38); E_=((56,59,62,64),40); FF=((57,60,65,69),41); CC=((55,60,64,67),48); AA=((57,61,64,69),45); DD=((57,62,66,69),38); EE=((56,59,64,68),40)
def nine(t0,t1,prog,v=60,drums=True,gt='gtr'):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//9)%len(prog)]; k=b%9
        if k in (0,4): n('bass',t,.5,r if k==0 else r+7,v+12)
        if k==6: n('bass',t,.8,r,v+8)
        if k in (0,2,4,6): n(gt,t,.45,c,v+(6 if k==0 else 0))
        elif k in (7,8): n(gt,t,.14,c[1:],v-10)
        if drums:
            if k in (0,6): n('drm',t,.1,41,v+2)
            if k in (2,4,7,8): n('drm',t,.05,54 if k<7 else 37,v-22)
        t+=A.B; b+=1
def pick(t0,t1,prog,v=52,per=6):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//per)%len(prog)]; n('gtr',t,.8,c[[0,2,3,1,2,3][b%6]],v+(6 if b%per==0 else 0)); n('bass',t,1.4,r,v) if b%per==0 else None; t+=A.B; b+=1
def tune(k,t0,t1,v,seq,tr=0):
    for b,d,m in seq:
        t=Q(t0)+b*A.B
        if t<t1-.1: n(k,t,min(d*A.B*.95,t1-t),m+tr,v)
ZEY=[(0,2,76),(2,1,77),(3,1,76),(4,2,74),(6,3,72),(9,2,74),(11,1,76),(12,1,74),(13,2,72),(15,3,70),(18,1,72),(19,1,70),(20,4,69)]
BOY=[(0,3,69),(3,2,72),(5,1,70),(6,3,69),(9,3,67),(12,6,69)]
SUN=[(0,2,73),(2,1,74),(3,1,76),(4,2,78),(6,3,76),(9,2,74),(11,1,73),(12,2,71),(14,1,69),(15,4,69)]
def score():
    hit(.12,[45,57,64,69],78,('pno','gtr'),.5); n('cla',.45,.8,76,60); tune('cla',.9,V.TW-.1,58,[(0,1,77),(1,1,76)]); hit(V.TW+.30,[46,58,62,65,70],88,('brs','str'),.8); pick(V.TW+.6,V.T2,[BB],54)
    nine(V.T2+.05,V.TD-.45,[AM],56); n('trem',V.TD-.9,.8,[64,70],54); hit(V.TD+.02,[45,57,64,69,72],100,('brs','str','pno'),.6); nine(V.TD+.45,V.T3-.05,[AM],64); tune('acc',V.TD+.5,V.T3,64,ZEY[:4])
    # Izmir
    pick(V.T3+.05,V.T4-.05,[FF,CC],54); tune('cla',V.T3+.1,V.T4,56,BOY); [n('pizz',V.T3+.25+.42*i,.1,45,50) for i in range(6)]
    nine(V.T4+.05,V.TC-.15,[DM,AM],54,drums=False); tune('vib',V.TSG,V.TSG+1.,50,[(0,1,69),(1,1,72),(2,1,74)]); n('pizz',WD('b2','Karşılığı'),.3,[63,69],66)
    hit(V.TC+.05,[50,57,62,66],82,('brs','gtr'),.35); nine(V.TC+.3,V.T5,[DD],66); tune('acc',V.TC+.3,V.T5,68,[(0,1,78),(1,1,79),(2,2,81)])
    # 1959
    [n('timp',Q(V.T5+.1)+.3*i,.2,45 if i%4 else 40,42+3*i) for i in range(int((V.TM-V.T5)/.3))]; n('str',V.T5,V.TM-V.T5,[45,52,57],44); [n('pizz',Q(V.T5+.1)+.3*i,.15,[57,58,60,58][i%4],50+2*i) for i in range(10)]
    n('trem',V.TM,V.TK-V.TM-.05,[57,64,70],60); hit(V.TK,[40,52,59],84,('pno','brs'),.25); n('trem',V.TN,.06,[64],40)
    hit(V.TP+.05,[45,57,61,64,69,73],112,('brs','str','pno'),.7); n('orc',V.TP+.05,1.5,49,92); n('timp',V.TP+.05,1.,45,100,0)
    # out? the search
    n('mut',V.TAU+.1,.3,69,62); n('mut',V.TAU+.4,.6,68,62)
    t=Q(V.TL_+.1); i=0
    while t<V.TY-.05: n('pizz',t,.14,[57,60,58,62,60,64,63,66][i%8],52+2*i); n('bass',t,.3,40,48) if i%4==0 else None; t+=.3; i+=1
    n('vib',V.TY,1.2,[68,74,77],62); n('trem',V.TY+.1,V.TG-V.TY-.15,[64,68,71],58)
    hit(V.TG+.02,[45,57,61,64,69,73,76],114,('brs','str','pno'),.8); n('orc',V.TG+.02,1.5,49,92); n('timp',V.TG+.02,1.,45,104,0)
    # ten pages of a calendar
    for i,y in enumerate(V.YF): n('vib',y,.4,[69,71,72,74,76,77,79,81,83,84,88][i],52,0); n('pizz',y,.2,[45,45,47,48,50,52,53,55,56,57,57][i],54,0)
    pick(V.TVE,V.T9,[FF,GM],56); tune('acc',V.TVE+.1,V.TON,58,[(0,2,72),(2,2,74),(4,2,76)]); hit(V.TON+.14,[43,55,59,62,67],84,('brs','str'),.5)
    # the condition: a clock, then the zeybek returns
    t=Q(V.T9+.1); i=0
    while t<V.TFO: n('pizz',t,.12,[64,57][i%2],54); n('drm',t,.05,[76,77][i%2],44); t+=.3; i+=1
    n('str',V.T9,V.TFO-V.T9,[52,57,60],38); hit(V.TFO+.1,[46,58,62,65],72,('str','pno'),.5); n('trem',V.TFO+.5,V.T10-V.TFO-.5,[58,65],42)
    n('str',V.T10,V.TE-V.T10,[53,57,60,65],56); n('pno',WD('e3','Şeref'),1.8,[41,53,60,69],70); n('acc',WD('e3','Şeref')+.3,1.2,[72],56)
    nine(V.TE+.05,V.TX2,[DM],64); hit(V.TX2,[45,57,61,64,69],96,('brs','str'),.4); nine(V.TX2+.3,V.T11,[AA],70); tune('acc',V.TX2+.3,V.T11,74,SUN)
    # hands
    n('str',V.T11,V.T12-V.T11,[54,57,62,66],54); n('pno',V.T11+.05,.9,[38,50],60); n('pno',V.THS,2.4,[43,50,59,62,67],74); tune('cla',V.THS+.2,V.T12,62,[(0,2,74),(2,2,78),(4,3,81)])
    # the question
    e=Q(V.E('z')+.12); nine(V.T12+.05,e,[DD,AA,EE],56); tune('vib',V.T12+.05,V.TZ,54,SUN); hit(e,[45,57,61,64,69,73],92,('brs','pno','gtr'),.25); n('bass',e,.3,45,90)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
