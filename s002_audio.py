import os,importlib; V=importlib.import_module('s002'); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL
for k in ('TS','T9','TV','T13b','T16'): setattr(F,k,900.)
F.TS=V.TY-.05; F.T9=V.T2+.05; F.T12=V.T8          # silence after the watch breaks; stadium murmur in the final
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit
# chords of the Rio tune (guitar voicing, bass): F, G/F, Em, Am, Dm, G
RIO=[((57,60,64,69),41),((57,60,65,69),50),((55,60,62,65),43),((55,59,64,67),48)]
MIN=[((57,62,65,69),50),((58,62,65,70),46),((55,58,62,67),43),((57,61,64,67),45)]
TUNE=[(0,2,72),(2,1,69),(3,3,76),(6,2,74),(8,2,77),(10,1,76),(11,3,74),(14,2,72),(16,2,71),(18,1,74),(19,3,77),(22,2,76),(24,3,79),(27,1,76),(28,4,72)]
def samba(t0,t1,prog,v=58,full=False,per=8):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//per)%len(prog)]
        if b%8 in (0,3,4,6): n('gtr',t,.24,c,v+4)
        if b%8 in (1,6): n('gtr',t+.15,.12,c[1:],v-8)
        if b%2==0: n('bass',t,.42,r if b%4==0 else r+7 if r<46 else r-5,v+10)
        n('drm',t,.05,42,v-20); n('drm',t+.15,.05,42,v-32)
        if full:
            n('drm',t,.1,36 if b%4 in(0,3) else 37,v-4 if b%4 in (0,3) else v-14); n('drm',t+.15,.05,70,v-22)
            if b%2: n('drm',t,.1,54,v-18)
        t+=A.B; b+=1
def tune(k,t0,t1,v,tr=0,seq=TUNE,s=0.3):
    for b,d,m in seq:
        t=Q(t0)+b*s
        if t<t1-.1: n(k,t,min(d*s*.92,t1-t),m+tr,v)
def score():
    # the watch
    t=0.; b=0
    while t<V.TY-.1: n('drm',t,.05,[76,77][b%2],58); n('pizz',t,.14,[50,57,53,57][b%4],52+b); n('bass',t,.3,38,58+b) if b%4==0 else None; t+=A.B/2 if t>=V.T6 else A.B; b+=1
    for i,m in enumerate(V.MN): n('pno',m,.3,[62+i,74+i],62+4*i,0)
    n('trem',V.T6,V.TY-V.T6,[62,68],58); hit(V.TY,[38,44,50,56],100,('brs','pno'),.5)
    # Rome
    t=Q(V.T2+.1); b=0
    while t<V.TB: n('bass',t,.25,[38,38,45,38][b%4],62); n('pizz',t,.13,[62,65,69,65,62,65,70,65][b%8],48+b); n('drm',t,.05,40 if b%2 else 38,30+b); t+=A.B; b+=1
    n('trem',V.TB-.6,V.TP-V.TB+.55,[57,62,65],56); n('trem',V.TB,V.TP-V.TB-.03,[68,74],64); hit(V.TP,[37,44,49,55],104,('brs','pno'),.4); n('pno',V.TP+.35,.8,[33,45],72)
    # Rio
    samba(V.T3+.1,V.TQ,RIO,54); tune('vib',V.T3+.2,V.TQ,58); tune('cla',V.T3+.2,V.TQ,40,-12)
    for j,(p,d) in enumerate(((69,.55),(68,.55),(64,1.2))): n('cla',V.TQ+.2+.5*j,d,p,50)
    n('str',V.TQ+.1,V.T4-V.TQ-.2,[52,57,60],44); n('pno',V.TO+.1,1.1,[45,52],56)
    # X-ray, crutches
    for i,p in enumerate((62,None,65,64,None,61,62)):
        if p: n('pno',Q(V.T4+.3)+.6*i,1.2,[p,p+12],50)
    n('str',V.T4+.2,V.TD-V.T4,[50,57],40); n('str',V.TD,V.T5-V.TD-.1,[46,53,58],44); n('bass',V.TW,1.4,33,72); n('trem',V.TW,V.T5-V.TW-.1,[61,64,70],44)
    # the season, the stairs
    t=Q(V.T5); b=0
    while t<V.TS0: n('pizz',t,.12,[57,56,55,54,53,52][b%6],58); n('drm',t,.05,[76,77][b%2],46); t+=A.B; b+=1
    hit(V.TS0+.1,[45,51,57],82,('brs','pno'),.35)
    for i,s in enumerate(V.STP): n('str',s,.32,[[50,57,62],[52,59,64],[53,60,65],[55,62,67]][i],62+6*i); n('bass',s,.3,[38,40,41,43][i],70+5*i); n('timp',s,.3,[38,40,41,43][i],60+8*i); n('brs',s,.2,[62,64,65,67][i],56+6*i)
    # 2002, the microphones
    samba(V.T6m,V.TM,RIO,62,True); tune('tpt',V.T6m+.1,V.TM,54,-12,[(1,1,72),(2,1,76),(3,3,79),(6,1,77),(7,2,76)])
    t=Q(V.TM); b=0
    while t<V.T7: n('pizz',t,.12,[52,59,55,58,52,58,54,57][b%8],58); n('drm',t,.05,40,30) if b%2 else None; t+=A.B; b+=1
    n('trem',V.TM+.4,V.T7-V.TM-.4,[64,67,70],42)
    # the barber
    t=Q(V.T7); b=0
    while t<V.TK-.1: n('pizz',t,.12,[60,63,67,64,61,64,68,65][b%8],62); n('cla',t+.0,.2,[72,71,70,69,70,71,73,74][b%8],48); n('bass',t,.2,[36,43][b%2],58); t+=A.B; b+=1
    hit(V.TK+.05,[48,55,60,64,69],88,('brs','str'),.3); samba(V.TK+.3,V.T8,RIO[2:],62,True); tune('acc',V.TK+.3,V.T8,66,0,[(0,1,76),(1,1,79),(2,3,81)])
    # the final
    t=Q(V.T8+.1); b=0; g0=V.G1T
    while t<g0-.5: n('bass',t,.25,[41,41,48,41][b%4],62+b); n('drm',t,.1,41 if b%2==0 else 45,40+2*b); n('timp',t,.2,41,38+3*b) if b%2==0 else None; n('pizz',t,.12,[65,69,72,69][b%4],44+b); t+=A.B; b+=1
    n('trem',g0-1.6,1.2,[60,65,67],56); n('trem',g0+.45,V.G2T-g0-.5,[64,67,70],66)
    hit(g0,[41,53,57,60,65],98,('brs','str','pno'),.4); n('orc',g0,1.2,49,72); hit(V.G2T,[48,55,60,64,67,72],112,('brs','str','pno'),.7); n('orc',V.G2T,1.5,49,92)
    # champions
    samba(V.T9,V.T10,RIO,78,True,4); tune('tpt',V.T9,V.T10,80,-12); tune('acc',V.T9,V.T10,78)
    for i in range(8): n('vib',V.T9b+.07*i,.4,[65,69,72,77,81,84,89,93][i],70,0)
    hit(V.T10-.12,[41,53,57,60],70,('str',),.2)
    # from the watch to the summit
    n('pno',V.T10+.1,1.6,[38,50],72); n('pno',V.T10+1.,1.2,[65,69],48); n('str',V.T10+.1,V.TI-V.T10-.1,[50,57],42)
    t=V.TI; k=0
    while t<V.TZ-.08: n('gtr',t,.4,[50,57,62,65,69,74,77,81,86,89][min(k,9)],58+3*k); n('str',t,.4,[50,57,62,65,69,74,77,81,82,84][min(k,9)],48+4*k); t+=.15; k+=1
    hit(V.TZ,[41,48,53,57,60,65,69,77],104,('brs','str','pno'),1.3); n('orc',V.TZ,1.6,49,88); n('timp',V.TZ,1.,41,100,0)
    # the question
    e=Q(V.E('q')+.15); samba(V.T11+.05,e,RIO[1:],56); tune('vib',V.T11+.05,e-.2,56,0,[(0,2,77),(2,1,76),(3,3,74),(6,2,72),(8,2,71),(10,2,74)]); hit(e,[41,53,57,60,64,69],88,('brs','pno','gtr'),.25); n('bass',e,.3,41,90)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
