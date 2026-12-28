import os,importlib; V=importlib.import_module('s005'); import audio as A
from audio import *
F=V.F
A.END=V.END; A.N=int((V.END+.05)*SR); A.EP=V.EP; A.TL=V.TL
for k in ('TS','T9','TV','T12','T16'): setattr(F,k,900.)
F.TS=V.TI-.40; F.T9=V.T2+.02; F.T13b=V.T8-4.2      # the band dies with the television; stadium murmur only around the final
S,WD=V.S,V.WD; Q=A.Q; n=A.n; hit=A.hit
# a Paris musette waltz (one eighth of the grid = one beat), D minor; it turns to F major when the stadium stands, and ends as a lullaby
DM=((57,62,65,69),38); GM=((55,58,62,67),43); A7=((55,57,61,64),45); BB=((58,62,65,70),46); FF=((57,60,65,69),41); C7=((55,58,60,64),36); C_=((55,60,64,67),48); DD=((57,62,66,69),38); GG=((55,59,62,67),43)
def waltz(t0,t1,prog,v=58,gt='gtr',drums=True,step=1):
    t=Q(t0); b=0
    while t<t1-.05:
        c,r=prog[(b//(3*step)//2)%len(prog)]; k=(b//step)%3
        if b%step==0:
            if k==0: n('bass',t,.5*step,r if (b//(3*step))%2==0 else r+7,v+12)
            else: n(gt,t,.2*step,c,v-(4 if k==2 else 0))
            if drums: n('drm',t,.1,41 if k==0 else 37,v-18-(8 if k else 0))
        t+=A.B; b+=1
def tune(k,t0,t1,v,seq,st=1.):
    for b,d,m in seq:
        t=Q(t0)+b*A.B*st
        if t<t1-.1: n(k,t,min(d*A.B*st*.95,t1-t),m,v)
MUS=[(0,2,74),(2,1,73),(3,2,74),(5,1,77),(6,3,81),(9,2,79),(11,1,77),(12,2,76),(14,1,77),(15,2,79),(17,1,76),(18,3,74)]
COLD=[(0,3,81),(3,2,80),(5,1,81),(6,3,77),(9,3,74),(12,2,76),(14,1,73),(15,4,74)]
JOY=[(0,1,77),(1,1,79),(2,1,81),(3,2,84),(5,1,81),(6,2,82),(8,1,79),(9,3,76),(12,1,77),(13,1,81),(14,1,84),(15,3,89)]
LUL=[(0,2,81),(2,1,77),(3,3,74),(6,2,79),(8,1,76),(9,3,72),(12,2,77),(14,1,74),(15,3,70),(18,2,69),(20,1,73),(21,4,74)]
def score():
    # the party on television, then silence and an empty chair
    hit(.05,[41,53,57,60,65,69],96,('brs','str'),.7); n('orc',.05,1.5,49,70,0); waltz(.6,V.TI,[FF,C7],64); tune('acc',.6,V.TI,68,JOY); n('pno',V.TI+.30,1.2,[38,50],1)
    # falling through the years
    for i,m in enumerate((86,85,81,77,74,73,69,65,62,61,57,53)): n('pizz',V.T2+.12+.2*i,.2,m,56+2*i,0); n('vib',V.T2+.12+.2*i,.3,m-12,42,0)
    hit(V.YL,[38,50,57,62],84,('pno','str'),1.0)
    # winter
    n('trem',V.T3+.1,V.T4-V.T3-.2,[69,74],40); tune('vib',V.T3+.2,V.T4,58,COLD); n('pno',V.T3+.2,2.,[38,45,57],48); n('pno',V.TE_+.5,1.6,[37,49,57],52)
    waltz(V.T4+.05,V.TOT-.1,[DM,GM,A7,DM],54); tune('acc',V.T4+.1,V.TOT-.1,60,MUS)
    n('mut',V.TOT+.1,.3,69,56); n('mut',V.TOT+.4,.3,68,56); hit(V.TPA+.02,[43,55,58,61,64],82,('brs','pno'),.35)
    n('str',V.TIN+.1,V.T5-V.TIN-.1,[50,57,62,65],52); tune('cla',V.TIN+.2,V.T5,54,[(0,2,77),(2,1,76),(3,3,74)])
    # supper, item by item
    n('pizz',V.T5+.1,.2,[50,57],50); waltz(V.T5+.3,V.TC1-.1,[A7],48,drums=False)
    for x,ch in ((V.TC1,[57,62,65]),(V.TC1+.16,[60,65,69]),(V.TC2,[58,62,67]),(V.TC3,[61,64,69])): n('pizz',x,.3,ch,66,0); n('vib',x,.8,ch[-1]+12,52,0)
    n('bass',V.TC1,.6,38,60); n('bass',V.TC2,.6,43,60); n('bass',V.TC3,.8,45,60)
    # the years run, the ground opens
    t=Q(V.T6+.05); i=0
    while t<V.TSF-.1: n('pizz',t,.14,[53,57,60,65,60,57][i%6]+(0 if i<6 else 2),46+2*i); n('bass',t,.4,[41,43,45,46,48][min(4,i//3)],54+i) if i%3==0 else None; n('timp',t,.2,41,30+3*i) if i>5 else None; t+=.3; i+=1
    n('str',V.T6,V.TSF-V.T6,[53,57,60],46); hit(V.TSF+.02,[41,53,60,65,69,72],108,('brs','str','pno'),.9); n('orc',V.TSF+.02,1.5,49,84,0); n('timp',V.TSF+.02,1.,41,100,0)
    # the ticket
    waltz(V.T7+.05,V.T8,[FF,C_,BB,C7],58); tune('acc',V.T7+.1,V.TRK,62,JOY); [n('timp',Q(V.TRK)+.15*k,.12,43 if k%2 else 36,42+4*k) for k in range(8)]; hit(V.TBR+.1,[46,58,62,65],78,('brs',),.3)
    # weak in the air ... or not
    n('mut',V.T8+.45,.3,67,58); n('mut',V.T8+.75,.3,66,58); n('mut',V.T8+1.05,.5,65,58); n('pizz',V.T8+.3,.2,[53,60],54); hit(V.TZY+.03,[41,44,47,53],70,('pno',),.4)
    n('trem',V.TAM,V.TG1-V.TAM-.05,[60,67,70],56); hit(V.TG1+.2,[41,53,57,60,65],100,('brs','str'),.35); n('trem',V.TG1+.6,max(.1,V.TG2-V.TG1-.62),[62,70,74],56); hit(V.TG2+.2,[41,53,60,65,69,77],116,('brs','str','pno'),.9); n('orc',V.TG2+.2,1.5,49,92,0); n('timp',V.TG2+.2,1.,41,104,0)
    # the garden: a slow waltz on two instruments
    n('str',V.T9+.6,V.T10-V.T9-.6,[53,57,62],36); g=Q(V.T9+.7)
    for i,(c,r) in enumerate((DM,C_,BB,A7)): 
        if g+1.8*i<V.T10-.3: n('pno',g+1.8*i,1.6,[r],50); n('gtr',g+1.8*i+.6,.6,c[1:],40); n('gtr',g+1.8*i+1.2,.6,c[1:],38)
    tune('vib',V.T9+.7,V.T10,58,LUL)
    # three knocks of joy
    for i,x in enumerate(V.TD): n('pizz',x-.3,.12,60,46); hit(x+.03,[[41,53,57,60,65],[43,55,58,62,67],[45,57,60,65,69,77]][i],[80,88,100][i],('brs','str'),.4)
    # the whisper
    n('str',V.T11,V.T12-V.T11+.1,[50,57,62,65],44); n('pno',V.T11+.1,2.,[38,57],50); tune('vib',V.TAH-.1,V.T12+.2,62,[(0,3,81),(3,2,79),(5,1,77),(6,5,78)]); n('pno',V.TAH,2.,[43,55,62],54); n('pno',V.TS2,2.4,[38,50,57,66],58)
    # the question
    e=Q(V.E('z')+.12); waltz(V.T12+.05,e,[DD,GG,A7,DD],58); tune('acc',V.T12+.1,V.TZ,60,[(0,2,78),(2,1,79),(3,2,81),(5,1,78),(6,3,83),(9,2,81),(11,1,79),(12,2,76),(14,1,78),(15,3,79)]); hit(e,[38,57,62,66,69,74],94,('brs','pno','gtr'),.25); n('bass',e,.3,38,90)
A.score=score
if __name__=='__main__': A.build(f'{V.EP}/mix.wav')
