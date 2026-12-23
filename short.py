import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,sole,logo,SFX
EP=os.path.join(HERE,'ep1s'); tl.GAP.update({'a1':1.2,'a2':.35,'a3':.4,'s1':.45,'c4':.45,'c5':.3,'d7':.45,'e2':.4,'e3':.3,'n':.4,'i2':1.8,'i3':.45,'s2':1.0})
TL=tl.build(EP); TL['end']=round(TL['lines']['s2']['t1']+1.5,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540
_r=random.Random(5); CONF=[(_r.uniform(-60,1140),_r.uniform(-2000,-40),_r.uniform(520,900),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,G1,G2,L1,C1]),_r.uniform(16,30)) for _ in range(150)]
def confetti(c,t,t0):
    u=t-t0
    for x,y,v,a,w,col,s in CONF:
        yy=y+v*u+160
        if -40<yy<1960:
            with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
def fit(f,s,w): return w/f.w(s,1)
# 1 thirteen goals
T13=WD('a1','on üç')+.04; HIT=[.18+(T13-.18)*(i/12)**.96 for i in range(13)]; TR=WD('a2','kırılamadı')+.22; T2=S('a3')-.3
_r=random.Random(12); HP=[(_r.uniform(170,910),_r.uniform(500,1200)) for _ in range(13)]; HP[0]=(540,800); HP[12]=(540,800)
REST=[(CX+(i-3)*138,1560) for i in (3,1,5,0,2,6,4)]+[(CX+(i-2.5)*138,1441) for i in (2,0,4,1,5,3)]
for i,h in enumerate(HIT): sfx(h,'net',.42+.03*i,(HP[i][0]-540)/800)
sfx(HIT[0],'kick',1.); sfx(T13,'boom',.9); sfx(TR,'thunk',.9,.3); sfx(T2,'whoosh',.8)
def v1(c,t):
    bg(c,G1); k=sum(shake(t,h,11,13,14) for h in HIT); n=sum(t>=h for h in HIT); c.save(); c.translate(k*.6,k); big=n>=13; z=1300; my=830
    hits=[(x,y,1.1*math.exp(-5.5*(t-h))*math.cos(11*(t-h)),230) for (x,y),h in zip(HP,HIT) if 0<=t-h<.8]
    def num():
        p=1+(.30 if big else .16)*(1-out3(ph(t,HIT[n-1],HIT[n-1]+(.3 if big else .16))))
        with at(c,CX+shake(t,TR,-30,12,6),my,p,shake(t,TR,.03,9,5)): text(c,LG,str(n),0,LG.cap*z/2,z,A1 if big else C1,.5)
    if n and not big: num()
    net(c,-60,-60,1140,1630,86,hits,al(C1,.30),3.4); c.rectangle(-60,1626,1200,400); fill(c,G0)
    if big: num()
    for i,h in enumerate(HIT):
        (x,y),(fx,fy)=HP[i],REST[i]
        if h-.2<=t<h: p=ph(t,h-.2,h); ballq(c,lerp(CX+(x-CX)*2,x,p),lerp(1900,y,p),69*(1+8*(1-p)**2),p*3)
        elif t>=h:
            u=t-h; tf=math.sqrt(2*max(1,fy-y)/5200)
            if u<tf: ballq(c,lerp(x,fx,u/tf),y+2600*u*u,69,3+u*5)
            else: v=u-tf; ballq(c,fx,fy-60*abs(math.sin(math.pi*v/.24))*math.exp(-6.5*v),69,3+tf*5+i)
    c.restore()
    if big: burst(c,CX,my,t,T13,460,860,16,C1,16,.3); fade(c,J6,'TEK DÜNYA KUPASI’NDA',CX,262,58,C1,t,T13+.12,.5,.08)
    if t>=TR-.34:
        if t<TR: p=ph(t,TR-.34,TR); x,y=lerp(1240,860,p),lerp(100,560,p)
        else: u=t-TR; x,y=860+620*u,560-800*u+1700*u*u
        ballq(c,x,y,80,t*9); burst(c,830,575,t,TR,40,180,9,C1,12)
# 2 whose boots
TF=WD('a3','onun')-.1; sfx(TF+.1,'flip',.9); sfx(TF+.2,'ding',.55)
def v2(c,t):
    bg(c,C1); c.arc(CX,840,500,0,7); fill(c,A1); c.rectangle(0,1250,1080,700); fill(c,G1); c.move_to(0,1250); c.line_to(1080,1250); stroke(c,G0,10,0); z=1+.08*io(ph(t,T2,T3)); tx,ty=214+374*.8,1206-466*.8
    with at(c,tx,900,z):
        c.translate(-tx,-900); pair(c,214,1206,.8); new,f=flip(t,TF,.42); sw=.1*math.exp(-1.1*(t-T2))*math.sin(5*(t-T2))+shake(t,TF+.2,.07,2.2,2.2)
        tag(c,tx,ty+16,sw,'SAHİBİ' if new else 'DÜNYA KUPASI','S. BRUEY' if new else '1958',f,1.02,C1 if new else A1)
    rise(c,LG,'BU KRAMPONLAR' if 0 else 'KİMİN KRAMPONU?',CX,330,fit(LG,'KİMİN KRAMPONU?',860),G0,t,T2+.15,.5)
# 3 torn
T3=S('s1')-.2; TS=WD('s1','parçalandı')+.02; sfx(T3+.5,'step',.6); sfx(T3+1.,'step',.7); sfx(TS,'rip',1.); sfx(TS+.02,'boom',.7); sfx(TS+.5,'tick',.6,.4)
def v3(c,t):
    bg(c,C1); u=t-TS
    if u>0:
        k=back(cl(u/.22),1.8); poly(c,[(620+(610 if i%2 else 455)*k*math.cos(i*math.pi/18+.05),930+(610 if i%2 else 455)*k*1.1*math.sin(i*math.pi/18+.05)) for i in range(36)]); fill(c,A1)
    c.rectangle(0,1290,1080,700); fill(c,G1); c.move_to(0,1290); c.line_to(1080,1290); stroke(c,G0,10,0); hop=0
    for h in (T3+.5,T3+1.): v=ph(t,h-.34,h); hop+=70*math.sin(math.pi*v) if 0<v<1 else 0
    so=.20*spring(t,TS,3.2,5.5); boot(c,70+shake(t,TS,26,15,6)+(7*ph(t,TS-.6,TS)**2*math.sin(t*95) if u<0 else 0),1248-hop-230*so*(u>0),.97,rot=-.60*so,sole=so,laced=1. if u<0 else .5,bow=u<0,missing=() if u<0 else (4,5))
    if u>0:
        for j,(vx,vy,s,col) in enumerate(F.BITS):
            x,y=620+vx*560*u,1130+vy*820*u+1500*u*u
            if y<1300:
                with at(c,x,y,1,u*9*vx+j): c.rectangle(-s/2,-s/3,s,s*.66); fill(c,col)
    rise(c,LG,'1958',CX,440,330,G1,t,T3-.02,.5,st=.04)
# 4 Bruey
T4=S('c4')-.2; TA=WD('c4','Ayak')-.12; TE=WD('c4','aynıydı')-.05; sfx(T4+.1,'whoosh',.6); sfx(WD('c4','Stefan'),'ding',.5); sfx(TA,'thunk',.6); sfx(TE,'kick',.7)
def v4(c,t):
    if t<TA:
        bg(c,G1); p=back(ph(t,T4+.1,T4+.6),1.1); c.arc(CX,720,430,0,7); fill(c,G2); shirt(c,lerp(1500,CX,p),730,1.5,'15',col=C1,trim=A1,rot=.12*(1-p)+.02*math.sin(t*2)); fade(c,J6,'Yedek forvet',CX,262,58,C1,t,WD('c4','takımın'),.5)
        rise(c,LG,'STÉPHANE',CX,1330,230,C1,t,WD('c4','Stefan')-.12,.5); rise(c,LG,'BRUEY',CX,1590,320,A1,t,WD('c4','Brüe')-.1,.5)
    else:
        bg(c,C1); c.arc(CX,820,470,0,7); fill(c,C2); p=io5(ph(t,TA+.15,TE)); d=lerp(300,0,p); k=1+.08*math.exp(-7*max(0,t-TE))*math.sin(22*max(0,t-TE)); sole(c,CX+d,820,1.5*k,.1*(1-p),A1,G0); sole(c,CX-d,820,1.5*k,-.1*(1-p),L2,G0,1. if p<1 else .82); burst(c,CX,820,t,TE,470,600,18,A1,14,.3); rise(c,LG,'AYNI NUMARA',CX,1540,fit(LG,'AYNI NUMARA',860),G1,t,TE+.02,.5)
# 5 the loan
T5=S('c5')-.1; TH=WD('c5','kendi')+.1; TK=WD('c5','ödünç')+.1; sfx(TH+.05,'slide',.9); sfx(TK+.05,'thunk',.7,-.4); sfx(TK+.35,'ding',.45,-.4)
def v5(c,t):
    bg(c,G1); c.rectangle(0,0,1080,430); fill(c,mix(G1,G0,.55)); c.move_to(0,430); c.line_to(1080,430); stroke(c,G0,10,0)
    for x in range(0,1100,216): c.move_to(x,430); c.line_to(x,1290); stroke(c,mix(G1,G0,.5),4,0)
    rr(c,40,1280,1000,66,14); fill(c,L2,True); stroke(c,L0,8)
    for x in (150,930): rr(c,x-32,1346,64,700,6); fill(c,L1,True); stroke(c,L0,8)
    p=io5(ph(t,TH,TK)); v=io5(ph(t+.05,TH,TK))-io5(ph(t-.05,TH,TK))
    for x in (290,790): rr(c,x-14,392,28,56,8); fill(c,A2,True); stroke(c,K,5)
    shirt(c,290,610,.88,'17',col=A1,trim=C1,rot=.03*math.sin(t*2.3)+shake(t,TK,.05,2.5,2.5)); shirt(c,790,610,.88,'15',rot=.03*math.sin(t*2.1)); x=lerp(600,100,p); pair(c,x,1248,.44); tag(c,x+165,1052,-1.7*v+shake(t,TK,.35,1.7,1.7),'SAHİBİ','S. BRUEY',1,.56); rise(c,LG,'ÖDÜNÇ',CX,310,250,A1,t,WD('c5','ödünç')-.1,.5)
# 6 nine
T6=S('d7')-.2; GO=[T6+.12+.09*i for i in range(9)]; [sfx(g,'goal',.6,-.5+.12*i) for i,g in enumerate(GO)]
def v6(c,t):
    bg(c,G1); rise(c,LG,'5 MAÇ',CX,540,330,C1,t,T6,.5); rise(c,LG,'9 GOL',CX,900,400,A1,t,WD('d7','dokuz')-.1,.5)
    for i in range(13):
        r_=0 if i<5 else 1 if i<9 else 2; q=(i,i-5,i-9)[r_]; x=CX+(q-(2 if r_==0 else 1.5))*176; y=1090+r_*176; c.new_path(); c.arc(x,y,68,0,7); fill(c,al(G0,.75),True); stroke(c,al(C1,.42),5,0,dash=[14,11])
        if i<9 and t>=GO[i]-.2: p=ph(t,GO[i]-.2,GO[i]); ballq(c,x,lerp(y-500,y,p*p),72*(1+.6*(1-p)),i*1.2+p*3); burst(c,x,y,t,GO[i],78,120,10,A1,8,.24)
# 7 the record
T7=S('e2')-.1; BY,BR=1520,44; LY=BY-22*BR-6; KXX,FX=230,590; TK1=WD('e2','Macar'); TL1=WD('e2','On bir')-.1; T9=S('e3'); TN3=WD('e3','üç gol'); NG=[S('n')+1.2*i+.03 for i in range(4)]
for i in range(11): sfx(TK1+.055*i,'tick',.5,-.4)
for i in range(9): sfx(T9+.045*i,'tick',.55,.1)
sfx(TL1,'zip',.7)
for i,g in enumerate(NG): sfx(g-.2,'whoosh',.5+.1*i,.4); sfx(g,'kick',.8+.07*i); sfx(g,'goal',.7+.1*i)
sfx(NG[2]+.02,'snap',1.); sfx(NG[3],'boom',1.); sfx(NG[3]+.02,'crowd',1.)
def v7(c,t):
    win=t>=NG[3]; bg(c,A1 if win else G1); fg=G0 if win else C1; k=sum(t>=g for g in NG)
    if win: rays(c,FX,800,2200,16,(t-NG[3])*.16,al(A2,.55))
    sh=sum(shake(t,g,12+7*i,14,8) for i,g in enumerate(NG)); c.save(); c.translate(sh*.5,sh); c.rectangle(60,BY,960,9); fill(c,fg)
    def col(x,n,t0,dt,gray):
        for i in range(n):
            h=t0+dt*i
            if t>=h-.12: p=ph(t,h-.12,h); ballq(c,x,BY-BR-i*2*BR-(1-p)**2*240,BR,i*1.3,cl(p*3),gray)
    col(KXX,11,TK1,.055,True); col(FX,9,T9,.045,False)
    for x,nm,yr,t0 in ((KXX,'KOCSIS','1954',TK1),(FX,'FONTAINE','1958',T9)): fade(c,J8,nm,x,BY+60,44,fg,t,t0,.5,.03); fade(c,J6,yr,x,BY+108,38,fg,t,t0,.5)
    if k==0: rise(c,LG,'11',KXX+62,BY-24,230,C2,t,TK1+.35); rise(c,LG,'9',FX+62,BY-24,230,A1,t,T9+.25)
    p=io5(ph(t,TL1,TL1+.5)); v=shake(t,NG[1],18,9,3)
    if p>0 and t<NG[2]: X=np.linspace(60,1020,50); lace(c,np.c_[X,LY+v*np.sin((X-60)/960*math.pi)],p,w=20); fade(c,J8,'REKOR',70,LY-42,58,A1,t,TL1+.3,0,.05)
    elif t>=NG[2]:
        w=t-NG[2]; q=np.linspace(0,1,40)
        for xa,xb in ((60,FX-70),(1020,FX+70)):
            kk=out3(w/.5); Y=LY+900*w*w*q**1.6+90*kk*np.sin(q*9-w*7)*q+max(0,w-.5)**2*1500
            if Y[0]<1950: lace(c,np.c_[xa+(xb-xa)*q*(1-.45*kk),Y],1,w=20,tips=False)
    if TN3<=t<NG[2]+.05:
        for i in range(9,12):
            if t<NG[i-9]: c.new_path(); c.arc(FX,BY-BR-i*2*BR,BR-3,0,7); fill(c,al(A1,.11+.11*math.cos((t-TN3)*5-i)),True); stroke(c,A1,7,0,dash=[15,11])
    for i,g in enumerate(NG):
        y=BY-BR-(9+i)*2*BR
        if g-.26<=t<g: p=ph(t,g-.26,g); ballq(c,lerp(1300,FX,p),lerp(1100,y,out3(p))-160*math.sin(math.pi*p),lerp(150,BR,p),p*9)
        elif t>=g: ballq(c,FX,y,BR*(1+.5*(1-out3(ph(t,g,g+.2)))),i*1.3); burst(c,FX,y,t,g,56,190+30*i,12,C1,12,.26)
    if k:
        g=NG[k-1]; pop=1+(.35 if k==4 else .18)*(1-out5(ph(t,g,g+.3)))
        with at(c,852,900,pop): text(c,LG,str(9+k),0,LG.cap*300,600 if k<4 else 640,(C1 if win or k<3 else A1),.5)
        if win: fade(c,J8,'YENİ',852,1210,64,G0,t,g+.3,.5,.05); fade(c,J8,'REKOR',852,1280,64,G0,t,g+.35,.5,.05)
    c.restore()
    if win: confetti(c,t,NG[3])
# 8 loan card
T8=S('i2')-.3; TI1=WD('i2','geri')+.12; TI2=WD('i3','kimseye')+.1; sfx(T8,'paper',.8); sfx(TI1,'stamp',.9); sfx(TI2,'stamp',1.); sfx(TI2+.02,'boom',.8)
def v8(c,t):
    bg(c,G1); c.arc(CX,880,620,0,7); fill(c,mix(G1,G2,.55)); p=back(ph(t,T8-.05,T8+.45),.9); k=shake(t,TI1,8,12,9)+shake(t,TI2,14,12,8)
    with at(c,CX,lerp(2600,880,p)+k,1+.04*io(ph(t,T8,T8+6)),-.02-.2*(1-p)):
        rr(c,-436,-566,900,1160,34); fill(c,al(K,.28)); rr(c,-450,-580,900,1160,34); fill(c,C1,True); stroke(c,G0,9); c.save(); rr(c,-450,-580,900,1160,34); c.clip(); c.rectangle(-450,-580,900,220); fill(c,G0); c.restore(); c.new_path(); text(c,LG,'ÖDÜNÇ KARTI',0,-410,180,C1,.5,.02)
        for y0,a,b,al_ in ((-340,'1 ÇİFT KRAMPON','Kimden: S. Bruey',1.),(130,'GOL REKORU','Kimden: S. Kocsis',ph(t,S('i3')-.15,S('i3')+.15))): text(c,LG,a,-390,y0+140,140,al(G0,al_)); text(c,J6,b,-390,y0+205,46,al(L1,al_))
        c.rectangle(-390,108,780,6); fill(c,al(G0,.5)); stamp(c,60,-20,'İADE EDİLDİ',-.06,G2,ph(t,TI1-.1,TI1+.06),1.05); stamp(c,40,452,'İADE EDİLMEDİ',-.07,L1,ph(t,TI2-.1,TI2+.06),1.12)
# 9 sign-off
T9e=S('s2')-.4; sfx(T9e+.05,'step',.8); sfx(T9e+.07,'puff',.8)
def v9(c,t):
    bg(c,G1); rays(c,CX,700,1900,18,.03*(t-T9e),al(G2,.35)); logo(c,CX,700,350*back(ph(t,T9e-.2,T9e+.12),1.1)+.1,t,T9e+.05); rise(c,LG,'TOZLU',CX,1300,250,C1,t,T9e+.3,.5); rise(c,LG,'KRAMPON',CX,1530,250,C1,t,T9e+.42,.5); fade(c,J6,'Hikâyenin tamamı kanalda',CX,1622,54,A1,t,T9e+.7,.5)
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T4,v4),(T5,v5),(T6,v6),(T7,v7),(T8,v8),(T9e,v9)]; _S=None
def frame(t):
    global _S
    if _S is None: _S=surf(W,H)
    s,c=_S; f=[f for a,f in SHOTS if t>=a-1e-6][-1]; c.save(); c.new_path(); f(c,t); c.restore(); s.flush(); return finish(s)
if __name__=='__main__':
    import sys; json.dump(TL,open(f'{EP}/timeline.json','w'),ensure_ascii=False)
    print('END',END,[(round(a,1),f.__name__) for a,f in SHOTS]); I=[]
    for t in map(float,sys.argv[1].split(',')): I.append(cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA))
    while len(I)%7: I.append(I[0]*0)
    cv2.imwrite('stills.png',np.vstack([np.hstack(I[i:i+7]) for i in range(0,len(I),7)]))
