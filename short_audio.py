import os,importlib; V=importlib.import_module(os.environ.get('SHORT','short')); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL; F.NG=V.NG
for k in ('TS','T9','TV','T12','T13b','T16'): setattr(F,k,900.)
F.TS=V.TS; F.T9=V.T4-.25          # silence after the tear, until Bruey walks in
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit; pompe=A.pompe; mel=A.mel; TH=A.TH
def score():
    for i,h in enumerate(V.HIT): n('pizz',h,.3,[52+i,64+i],64+3*i,0); n('pno',h,.25,40+i,60+3*i,0)
    hit(V.T13,[45,57,60,64,69],92,('brs','str'),1.); n('orc',V.T13,1.5,49,84,0)
    t=Q(V.T13+.5); b=0
    while t<V.T3-.1: n('pizz',t,.2,[45,52,45,53][b%4],56); n('bass',t,.3,45,60) if b%4==0 else None; n('drm',t,.1,40,34) if b%2 else None; t+=B; b+=1
    n('vib',V.TF+.2,2.,[69,76,81],64); n('trem',V.T3+.1,V.TS-V.T3-.15,[57,60,63],54); hit(V.TS,[44,50,53,59],96,('brs',),.35)
    A4=[(53,57,60,65),(48,55,60,64),(50,57,62,65),(55,59,62,67)]; t=Q(S('c4')); b=0; z=Q(V.T6)
    while t<z-.01: c=A4[(b//4)%4]; n('gtr',t,.7,c[[0,2,1,3][b%4]]+(12 if b%4==3 else 0),56); (n('bass',t,1.1,c[0]-12 if c[0]>50 else c[0],58),n('str',t,1.18,c[1:],38)) if b%4==0 else None; t+=B; b+=1
    e=Q(S('e2')); pompe(z,round((e-z)/B),['Am6'],66); t=e; b=0
    while t<V.NG[0]-.4: n('bass',t,.25,[40,40,52,40][b%4],58+b*.5); n('pizz',t,.12,[64,68,71,68][b%4],40+b*.8); n('drm',t,.1,40 if b%2 else 38,26+b*.7); t+=B; b+=1
    n('trem',S('e3'),V.NG[0]-.35-S('e3'),[52,59,64,68],54)
    for j,(g,c) in enumerate(zip(V.NG,([45,57,60,64,69],[47,59,62,65,71],[52,59,62,68,74],[48,60,64,67,72,76,84]))):
        g=Q(g); hit(g,c,94+9*j,('brs','str','pno'),.55 if j<3 else 1.8); n('orc',g,1.5,49,70+12*j)
        if j<3: [n('timp',g+q*B,.2,41+2*j,46+6*q) for q in range(1,4)]
    w=Q(V.NG[3]); pompe(w,round((Q(V.T8)-w)/B),['C6','Am7','Dm7','G7'],78,per=4); mel('acc',w,A.WIN[:1],92); mel('tpt',w,A.WIN[:1],84,-12)
    t=Q(S('i2')); b=0
    while t<V.TI2-1.: n('gtr',t,.4,[45,57,60,64,52,57,60,64][b%8],52); n('bass',t,.6,[45,40][(b//4)%2],54) if b%4==0 else None; t+=B; b+=1
    n('pno',V.TI1,1.2,[45,57,60],70); hit(V.TI2,[45,57,61,64,69,73],104,('brs','str','pno'),.7); n('orc',V.TI2,1.5,49,84)
    s=Q(S('s2')-.3); e=Q(V.E('s2')+.6); pompe(s,round((e-s)/B),['Am6','Dm6','E7','Am6'],64,per=4); mel('acc',s,TH[:1],70); hit(e,[45,57,60,64,66,69],92,('brs','pno','gtr'),.16); n('bass',e,.3,45,96)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
