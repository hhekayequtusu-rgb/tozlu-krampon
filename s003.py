import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,fig,SK,SFX
EP=os.path.join(HERE,'s003'); tl.GAP.update({'a1':.10,'a2':.25,'b1':.4,'b2':.35,'b3':.3,'c1':.5,'c2':.25,'d1':.5,'d2':.25,'e1':.5,'f1':.55,'q':.55,'z':.15})
TL=tl.build(EP); TL['end']=round(TL['lines']['z']['t1']+.5,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2')
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.022): z=min(mx,fit(LG,s,w)); rise(c,LG,s,CX,y,z,col,t,t0,.5,st=st); return z
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
_r=random.Random(77); CONF=[(_r.uniform(-60,1140),_r.uniform(-2000,-40),_r.uniform(420,820),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,L2,G3,G1,C1]),_r.uniform(16,30)) for _ in range(130)]
def confetti(c,t,t0):
    u=t-t0
    for x,y,v,a,w,col,s in CONF:
        yy=y+v*u+200
        if -40<yy<1960:
            with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
def curls(c,x,y,sc,rot=0.):
    """a head of curly hair over fig()'s head"""
    with at(c,x,y,sc,rot):
        for i in range(12): a=i*math.pi/6; circ(c,66*math.cos(a),-312+70*math.sin(a),31,K)
        circ(c,0,-312,74,K)
        for i in range(6): a=i*math.pi/3+.3; c.new_path(); c.arc(40*math.cos(a),-312+42*math.sin(a),15,a,a+4); stroke(c,G2,5)
def kid(c,x,y,sc,num='',aL=.12,aR=-.12,col=C1,trim=A1,rot=0.): fig(c,x,y,sc,num,aL,aR,col=col,trim=trim,rot=rot); curls(c,x,y,sc,rot)
# ---- 1-2 the table from above: eight children's plates and hers
TCY=1180; TR0=440; PL=[(CX+300*math.cos(math.pi/2+i*2*math.pi/9),TCY+300*math.sin(math.pi/2+i*2*math.pi/9)) for i in range(9)]
_r=random.Random(3); FOOD=[(_r.uniform(-.38,.38),_r.uniform(-.38,.38),_r.uniform(.07,.13),_r.choice([A1,G3,L1,C2])) for _ in range(9)]
def dish(c,x,y,r,food=1.,rot=0.,edge=G0):
    with at(c,x,y,r/100,rot):
        circ(c,7,9,100,al(K,.25)); circ(c,0,0,100,PAP,edge,5); c.new_path(); c.arc(0,0,72,0,7); stroke(c,C3,4)
        if food>.02:
            q=math.sqrt(food); c.new_path(); poly(c,spline([((58+[0,5,-2,3,-4,2,4][k])*q*math.cos(k*2*math.pi/7),(58+[0,5,-2,3,-4,2,4][k])*q*math.sin(k*2*math.pi/7)) for k in range(7)],6,True)); fill(c,L2,True); stroke(c,L1,4)
            for fx_,fy,fr,col in FOOD: circ(c,fx_*100*q,fy*100*q,fr*100*q,col)
def fork(c,x,y,sc,rot):
    with at(c,x,y,sc,rot):
        c.move_to(0,-20); c.line_to(0,90); stroke(c,C3,13)
        for k in (-1,0,1): c.move_to(k*13,-74); c.line_to(k*13,-30); stroke(c,C3,7)
        c.new_path(); c.arc(0,-32,15,0,math.pi); fill(c,C3)
def cloth(c):
    c.new_path(); c.arc(CX+14,TCY+20,TR0,0,7); fill(c,al(K,.4)); circ(c,CX,TCY,TR0,C1,L0,12); c.save(); c.arc(CX,TCY,TR0-6,0,7); c.clip(); c.new_path()
    for k in range(-5,6): c.rectangle(CX+k*92-23,600,46,1200); fill(c,al(L3,.33)); c.rectangle(0,TCY+k*92-23,1080,46); fill(c,al(L3,.33))
    c.restore(); c.new_path()
T1Y=WD('a1','yalanı')-.05; T2=S('a2')-.18; TYE=WD('a2','yemezdi')+.02; T3=S('b1')-.25
for i in range(9): sfx(.10+.13*i,'pop',.45,-.4+.1*i)
sfx(T1Y+.05,'stamp',1.); sfx(T1Y+.07,'boom',.5); sfx(T2,'whoosh',.6); sfx(T2+.2,'pop',.7); sfx(TYE,'slide',.8); [sfx(TYE+.28+.04*i,'tick',.6,-.5+.13*i) for i in range(8)]
def floor(c):
    bg(c,G1)
    for k in range(14): c.rectangle((k%2)*0,k*150,1080,4); fill(c,G0)
    for k in range(14):
        for j in range(5): c.rectangle(j*240+(120 if k%2 else 0),k*150,4,150); fill(c,G0)
def v1(c,t):
    floor(c); k=shake(t,T1Y+.05,16,13,7); c.save(); c.translate(k,k*.5)
    c.rectangle(-60,0,1200,700); fill(c,G0); c.move_to(-60,700); c.line_to(1140,700); stroke(c,A1,9,0); cloth(c)
    for i,(x,y) in enumerate(PL):
        a=back(ph(t,.10+.13*i-.18,.10+.13*i),1.6) if i else 1.
        if a>0: r=92*a; dish(c,x,y,r,1.,i*.7); fork(c,x+118*math.cos(math.pi/2+i*2*math.pi/9+1.57),y+118*math.sin(math.pi/2+i*2*math.pi/9+1.57),.62*a,i*2*math.pi/9)
    circ(c,PL[0][0],PL[0][1],lerp(112,104,.5+.5*math.sin(t*8)),al(A1,0.),A1,11)
    s='MARADONA’NIN'; z=fit(LG,s,930); text(c,LG,s,CX,214+LG.cap*z,z,C1,.5); z2=250; rise(c,LG,'ANNESİ',CX,214+LG.cap*z+52+LG.cap*z2,z2,A1,t,-.25,.5)
    stamp(c,CX,TCY,'YALAN',-.12,L1,ph(t,T1Y,T1Y+.13),1.75); c.restore()
def bubble(c,x,y,s,p,z,col=C1,ink=G0,tail=1):
    if p<=0: return
    w=LG.w(s,z)+80; h=z*1.4
    with at(c,x,y,back(p,1.6),0): 
        rr(c,-w/2,-h/2,w,h,34); fill(c,col,True); stroke(c,ink,9); poly(c,[(tail*10,h/2-6),(tail*90,h/2-6),(tail*40,h/2+80)]); fill(c,col,True); stroke(c,ink,9); c.rectangle(min(tail*14,tail*86),h/2-22,72,20); fill(c,col); text(c,LG,s,0,LG.cap*z/2,z,ink,.5)
def v2(c,t):
    floor(c); m=io5(ph(t,TYE-.15,TYE+.35)); z=lerp(2.25+.12*ph(t,T2,TYE),1.13,m); fy=lerp(PL[0][1],TCY,m); ty=lerp(1130,1090,m); mx=PL[0]; q=ph(t,TYE,TYE+.42)
    c.save(); c.translate(CX,ty); c.scale(z,z); c.translate(-CX,-fy); cloth(c)
    for i,(x,y) in enumerate(PL):
        got=.72+.28*out3(ph(t,TYE+.28+.04*i,TYE+.45+.04*i)); dish(c,x,y,92*(1+.10*math.sin(math.pi*ph(t,TYE+.28+.04*i,TYE+.5+.04*i))*(i>0)),got if i else 1-io(ph(t,TYE,TYE+.2)),i*.7)
        if m>.5 or i==0: fork(c,x+118*math.cos(math.pi/2+i*2*math.pi/9+1.57),y+118*math.sin(math.pi/2+i*2*math.pi/9+1.57),.62,i*2*math.pi/9)
    for i in range(1,9):
        p=ph(t,TYE+.02+.03*i,TYE+.30+.03*i)
        if 0<p<1: x=lerp(mx[0],PL[i][0],io(p)); y=lerp(mx[1],PL[i][1],io(p)); circ(c,x,y,22+12*math.sin(math.pi*p),L2,L0,4); circ(c,x-6,y-4,8,A1)
    if t>TYE+.2: c.new_path(); c.arc(mx[0],mx[1],104+4*math.sin(t*9),0,7); stroke(c,L1,10,0,dash=[26,18])
    c.restore()
    if m<1: bubble(c,CX,430,'KARNIM AĞRIYOR',ph(t,T2+.12,T2+.34)*(1-m),190,C1,G0)
    if t>TYE+.05: z=big(c,'YEMEZDİ',470,760,A1,t,TYE+.05,330)
# ---- 3 Villa Fiorito
T8K=WD('b1','Sekiz')-.05; TKE=WD('b1','küçücük')-.05; T3b=WD('b1','Evde')-.12; T4=S('b2')-.2
sfx(T3,'whoosh',.5); [sfx(T8K+.07*i,'pop',.55,-.6+.17*i) for i in range(8)]; sfx(TKE,'thunk',.8); sfx(T3b,'whoosh',.5); sfx(T3b+.15,'creak',.9)
_r=random.Random(12); WALL=[(200+i*85,_r.choice([L2,L3,G3,C3,L1]),_r.uniform(-14,14)) for i in range(8)]
def shack(c):
    for x,col,d in WALL: c.rectangle(x,985+d*.0,85,400); fill(c,col,True); stroke(c,G0,6); [(c.move_to(x+20+22*k,1000),c.line_to(x+20+22*k,1380),stroke(c,al(L0,.35),4,0)) for k in range(3)]
    poly(c,[(130,985),(950,985),(900,860),(190,900)]); fill(c,C2,True); stroke(c,G0,8)
    for k in range(17): c.move_to(160+k*46,982); c.line_to(212+k*41,898-k*2.2); stroke(c,C3,7,0)
    for x,y in ((330,945),(700,930)): c.save(); c.translate(x,y); c.scale(1,.55); circ(c,0,0,40,L1,G0,7); c.restore()
    rr(c,300,1080,150,305,6); fill(c,G0,True); stroke(c,K,7); rr(c,610,1090,190,140,6); fill(c,A1,True); stroke(c,G0,9); c.move_to(705,1090); c.line_to(705,1230); stroke(c,G0,8,0); c.rectangle(610,1090,190,140); c.save(); c.clip(); c.rectangle(610,1170,190,60); fill(c,dots(al(A2,.9),14,.34)); c.restore(); c.new_path()
def v3(c,t):
    bg(c,A1); u=t-T3; circ(c,800,730,125,C1); c.rectangle(0,560,1080,700); fill(c,dots(al(A2,.75),24,.30))
    for x,h,w in ((40,120,190),(890,150,230),(250,70,160),(700,90,150)): c.rectangle(x-60,1240-h,w,h+60); fill(c,mix(A2,L2,.6)); poly(c,[(x-76,1240-h),(x-60+w+16,1240-h),(x-60+w,1210-h),(x-60,1216-h)]); fill(c,L1)
    c.rectangle(0,1290,1080,700); fill(c,L1); c.move_to(0,1290); c.line_to(1080,1290); stroke(c,L0,9,0); c.rectangle(0,1400,1080,520); fill(c,dots(al(L0,.85),26,.32))
    k=1-.24*io5(ph(t,TKE-.05,TKE+.25))+.05*math.exp(-6*max(0,t-TKE-.25))*math.sin(24*max(0,t-TKE-.25))*(t>TKE+.25)
    with at(c,545,1385,k): c.translate(-545,-1385); shack(c)
    for x,y in ((190,1425),(930,1400)): c.save(); c.translate(x,y); c.scale(1,.16); circ(c,0,0,110,G3,L0,14); c.restore()
    X=np.linspace(60,1020,60); sag=lambda x:705+60*math.sin((x-60)/960*math.pi)
    for x in (60,1020): c.move_to(x,680); c.line_to(x,1400); stroke(c,L0,24,0)
    c.new_path(); poly(c,[(x,sag(x)) for x in X],False); stroke(c,G0,8)
    for i in range(8):
        a=back(ph(t,T8K+.07*i-.1,T8K+.07*i+.1),1.8); x=127+i*118
        if a>0:
            with at(c,x,sag(x),a*.225,.10*math.sin(t*3.2+i)): shirt(c,0,205,1,'',col=[C1,G3,L3,C1,G2,C2,L2,C1][i],trim=[A1,C1,C1,L2,A1,L1,C1,G3][i]); [(rr(c,s*110-12,-30,24,70,6),fill(c,L0)) for s in (-1,1)]
    fade(c,J8,'BUENOS AIRES',CX,290,62,G0,t,T3-.05,.5,.08); big(c,'VILLA FIORITO',545,930,G0,t,T3+.02,320)
    if T8K-.1<=t<TKE-.05: big(c,'8 ÇOCUK',1600,700,C1,t,T8K,240)
    if t>=TKE-.05: big(c,'KÜÇÜCÜK EV',1600,860,A1,t,TKE,240)
def v3b(c,t):
    u=t-T3b; bg(c,G2); c.rectangle(0,0,1080,1920); fill(c,dots(al(G1,.9),34,.31)); c.save(); c.translate(0,110); circ(c,CX,1060,410,G1)
    c.rectangle(-20,770,420,110); fill(c,C3,True); stroke(c,G0,10); rr(c,150,745,50,160,8); fill(c,C2,True); stroke(c,G0,9)
    c.new_path(); c.move_to(390,745); c.line_to(560,745); c.curve_to(720,745,770,830,770,990); c.line_to(630,990); c.curve_to(630,920,610,905,560,905); c.line_to(390,905); c.close_path(); fill(c,A1,True); c.save(); c.clip(); c.rectangle(390,840,400,160); fill(c,dots(al(A2,.95),16,.34)); c.restore(); c.new_path()
    c.move_to(390,745); c.line_to(560,745); c.curve_to(720,745,770,830,770,990); c.line_to(630,990); c.curve_to(630,920,610,905,560,905); c.line_to(390,905); c.close_path(); stroke(c,G0,11); rr(c,612,975,176,46,10); fill(c,A2,True); stroke(c,G0,9)
    with at(c,480,745,1,.45*math.sin(6*min(u,.75))): rr(c,-26,-110,52,112,8); fill(c,A2,True); stroke(c,G0,9); rr(c,-150,-160,300,62,30); fill(c,L2,True); stroke(c,G0,10)
    c.new_path(); poly(c,[(540,1250),(860,1250),(815,1500),(585,1500)]); fill(c,C2,True); c.save(); c.clip(); c.rectangle(740,1200,200,320); fill(c,dots(al(C3,1.),14,.36)); c.restore(); poly(c,[(540,1250),(860,1250),(815,1500),(585,1500)]); stroke(c,G0,10); c.save(); c.translate(700,1250); c.scale(1,.18); circ(c,0,0,162,G0,G0,12); c.restore()
    for s in (0,):
        p=ph(t,T3b+.35,T3b+.8)
        if 0<p<1:
            y=1030+210*p*p
            c.new_path(); c.move_to(700,y-34); c.curve_to(730,y+10,722,y+34,700,y+34); c.curve_to(678,y+34,670,y+10,700,y-34); fill(c,C1,True); stroke(c,G0,6)
    c.restore(); big(c,'SU YOK',560,820,C1,t,T3b+.08,430)
# ---- 4 pencil marks on the wall
T13=WD('b2','on üç')+.05; T5=S('b3')-.18; F0=1560; AS=lambda a:lerp(.50,.90,(a-5)/8)
[sfx(lerp(T4+.15,T13,i/8),'tick' if i<8 else 'thunk',.7+.03*i,-.3) for i in range(9)]; sfx(T13+.02,'ding',.6)
def v4(c,t):
    bg(c,L2)
    for i in range(7): c.rectangle(i*165-10,0,165,1920); fill(c,mix(L2,L1,.22*(i%3)),True); stroke(c,L0,7); [(c.move_to(i*165+30+40*k,0),c.curve_to(i*165+50+40*k,600,i*165+10+40*k,1200,i*165+34+40*k,1920),stroke(c,al(L1,.55),4)) for k in range(3)]
    c.rectangle(0,F0+30,1080,400); fill(c,G0); p=ph(t,T4+.15,T13)*8; a=5+p; hot=t>=T13
    for i in range(9):
        if p>=i-.02:
            y=F0-994*AS(5+i); big_=i==8; q=out3(ph(t,lerp(T4+.15,T13,i/8)-.02,lerp(T4+.15,T13,i/8)+.12)); c.move_to(300,y); c.line_to(300+q*(190 if not big_ else 560),y); stroke(c,C1 if not big_ else A1,8 if not big_ else 14); 
            if not big_: text(c,LG,str(5+i),276,y+26,76,C1,1.) if i%2==0 else None
            else:
                with at(c,190,y-50,1+.5*(1-q)): text(c,LG,'13',0,LG.cap*230/2,230,A1,.5)
    n=min(8,int(p+.02)); sc=lerp(AS(4+n) if n else AS(5),AS(5+n),back(cl((p-n)*2.5+.35*(n>0) if n<8 else 1),1.3)); kid(c,680,F0-620*sc,sc,'',.10+.03*math.sin(t*5),-.10,col=C1,trim=G2)
    for s in (-1,1): rr(c,680+s*76*sc-56*sc,F0-24*sc,112*sc,60*sc,18*sc); fill(c,L0,True); stroke(c,K,5)
    big(c,'GERÇEĞİ ANLADI' if hot else 'KÜÇÜK DIEGO',430,900,C1,t,T13-.02 if hot else T4,300)
# ---- 5 nine plates, food for eight
TYT=WD('b3','Yemek')-.05; T6=S('c1')-.22; GR=[(230+310*(i%3),700+285*(i//3)) for i in range(9)]; FT=[lerp(T5+.18,TYT-.45,i/7) for i in range(8)]
[sfx(f,'pop',.6,-.3+.3*(i%3)) for i,f in enumerate(FT)]; sfx(TYT+.05,'boom',.8); sfx(TYT-.28,'slide',.5)
def v5(c,t):
    dark=t>=TYT; bg(c,G0 if dark else A2)
    if not dark: c.rectangle(0,0,1080,1920); fill(c,dots(al(L2,.6),30,.30))
    for i,(x,y) in enumerate(GR):
        f=out3(ph(t,FT[i]-.02,FT[i]+.14)) if i<8 else 0; r=128*(1+.10*math.sin(math.pi*ph(t,FT[i],FT[i]+.2))) if i<8 else 128*(1+.16*back(ph(t,TYT,TYT+.25),1.5)); 
        c.push_group(); dish(c,x,y,r,f,i*.8); c.pop_group_to_source(); c.paint_with_alpha(.42 if dark and i<8 else 1)
    if dark: x,y=GR[8]; c.new_path(); c.arc(x,y,172+6*math.sin(t*8),0,7); stroke(c,A1,13,0,dash=[34,24]); burst(c,x,y,t,TYT,170,260,14,A1,11,.3)
    pts=GR; tm=FT+[TYT-.12]; j=max([i for i,f in enumerate(tm) if t>=f-.01],default=-1)
    if not dark:
        a=pts[j] if j>=0 else (300,300); b=pts[min(j+1,8)]; t0=tm[j] if j>=0 else T5-.1; t1=tm[min(j+1,8)]; q=io(ph(t,t0+.05,t1)); x,y=lerp(a[0],b[0],q),lerp(a[1],b[1],q)-60
        c.move_to(x,y); c.line_to(x+620,y-560); stroke(c,G0,44,keep=True); stroke(c,C3,28); circ(c,x,y,78,C3,G0,10); circ(c,x,y,58,L2 if j<7 else G0); [circ(c,x+18*math.cos(k*2),y+18*math.sin(k*2),12,A1) for k in range(3)] if j<7 else None
    if not dark: big(c,'KARNI AĞRIMIYORDU',430,920,G0,t,WD('b3','hiç')-.15,260)
    else: big(c,'YETMİYORDU',430,920,A1,t,TYT,300); fade(c,J8,'8 TABAK DOLU, 1 TABAK BOŞ',CX,1540,58,C1,t,TYT+.25,.5,.02)
# ---- 6 the debut: number 16, shorts too big
TSH=WD('c1','Şortu')-.12; T7=S('c2')-.15
sfx(T6,'crowd2',.7); sfx(T6+.1,'whistle',.6); sfx(TSH,'whoosh',.6); sfx(TSH+.35,'slide',.6); sfx(WD('c1','boldu')-.02,'zip',.9)
_r=random.Random(41); CRW=[(x*36+(18 if y%2 else 0)-10,470+y*40,_r.choice([G3,G2,C3,L2,G2,L1,C2]),_r.uniform(0,6)) for y in range(15) for x in range(32)]
def stand(q):
    bg(q,G0); q.rectangle(0,440,1080,640); fill(q,mix(G0,G1,.5))
    for x,y,col,_ in CRW: circ(q,x,y,13,col); rr(q,x-16,y+11,32,30,10); fill(q,col)
    q.rectangle(0,1050,1080,110); fill(q,C2); q.move_to(0,1050); q.line_to(1080,1050); stroke(q,K,9,0); q.rectangle(0,1160,1080,800); fill(q,G2)
    for k in range(6): q.rectangle(k*200-20,1160,100,800); fill(q,mix(G2,G1,.45))
    q.move_to(0,1520); q.line_to(1080,1520); stroke(q,C1,14,0)
def feet(c,x,y,sc):
    for s in (-1,1): c.move_to(x+s*76*sc,y+560*sc); c.line_to(x+s*76*sc,y+640*sc); stroke(c,C1,82*sc,0); rr(c,x+s*76*sc-52*sc,y+630*sc,104*sc,60*sc,18*sc); fill(c,K)
def v6(c,t):
    F.cached(c,'stand3',stand); z=1+.10*io(ph(t,T6,TSH)); b=10*math.sin(t*3)
    with at(c,CX,1200,z):
        c.translate(-CX,-1200)
        for x,n,a in ((165,'4',0),(925,'2',1)): fig(c,x,985+b*.4*(1 if a else -1),.98,n,.16,-.16,hair=L0 if a else K,col=C1,trim=G3); feet(c,x,985,.98)
        p=back(ph(t,T6+.05,T6+.45),1.2); y=1180+(1-p)*900; kid(c,CX,y,.72,'16',.22+.06*math.sin(t*5),-.22,col=A1,trim=C1); feet(c,CX,y,.72)
    big(c,'15 YAŞINDA',405,900,C1,t,T6+.02,330)
def v6b(c,t):
    u=t-TSH; bg(c,A1); rays(c,CX,900,1700,18,.05*t,al(A2,.5)); TB_=WD('c1','boldu'); up=io5(ph(t,TB_-.05,TB_+.25)); dy=70*io(ph(t,TSH+.15,TB_-.1))*(1-up)-40*up; w=lerp(1.,.62,up); 
    for s in (-1,1): c.move_to(CX+s*150,1000); c.line_to(CX+s*158,1330); stroke(c,G0,142,0,keep=True); stroke(c,SK,124,0); c.move_to(CX+s*158,1310); c.line_to(CX+s*158,1980); stroke(c,G0,150,0,keep=True); stroke(c,C1,132,0); c.move_to(CX+s*92,1360); c.line_to(CX+s*224,1360); stroke(c,L1,26,0)
    c.new_path(); c.move_to(CX-250,-20); c.line_to(CX+250,-20); c.line_to(CX+262,760); c.line_to(CX-262,760); c.close_path(); fill(c,L2,True); stroke(c,G0,11); text(c,LG,'16',CX,620,500,C1,.5)
    q=lambda:(c.new_path(),c.move_to(CX-300*w,720+dy),c.line_to(CX+300*w,720+dy),c.curve_to(CX+400,900+dy,CX+450,1050+dy,CX+455,1190+dy),c.line_to(CX+30,1210+dy),c.line_to(CX,1060+dy),c.line_to(CX-30,1210+dy),c.line_to(CX-455,1190+dy),c.curve_to(CX-450,1050+dy,CX-400,900+dy,CX-300*w,720+dy),c.close_path())
    q(); fill(c,G1,True); c.save(); c.clip(); c.rectangle(CX+140,600,500,800); fill(c,dots(al(G0,.9),20,.34)); [(c.move_to(CX+s*k*w,730+dy),c.line_to(CX+s*(k+60),1000+dy),stroke(c,G0,7)) for s in (-1,1) for k in (60,140,220)]; c.restore(); q(); stroke(c,K,12)
    c.move_to(CX-300*w,742+dy); c.line_to(CX+300*w,742+dy); stroke(c,C1,44,0)
    lace(c,spline([(CX-8,745+dy),(CX-70,800+dy),(CX-120,745+dy),(CX-8,745+dy),(CX-40,870+dy+20*math.sin(t*8))]),1,w=17); lace(c,spline([(CX+8,745+dy),(CX+70,800+dy),(CX+120,745+dy),(CX+8,745+dy),(CX+44,880+dy+20*math.cos(t*8))]),1,w=17)
    c.rectangle(0,1400,1080,240); fill(c,G0); c.move_to(0,1400); c.line_to(1080,1400); stroke(c,C1,9,0); c.move_to(0,1640); c.line_to(1080,1640); stroke(c,C1,9,0); big(c,'ŞORTU BOL GELDİ',1595,920,A1,t,TSH+.08,210)
# ---- 7 through the legs
TNM=WD('c2','bacak')+.10; T8=S('d1')-.25
sfx(S('c2')+.05,'kick',.7); [sfx(S('c2')+.35+.28*i,'step',.6,-.4+.3*i) for i in range(3)]; sfx(TNM-.1,'whoosh',1.); sfx(TNM+.05,'crowd2',1.); sfx(T8-.14,'boom',.6)
def frontleg(c,x,s,lift=0.):
    c.move_to(x-s*30,380); c.line_to(x,880-lift); stroke(c,K,250,0,keep=True); stroke(c,SK,228,0); c.move_to(x,820-lift); c.line_to(x,1360-lift); stroke(c,K,236,0,keep=True); stroke(c,C1,214,0)
    for y in (880,950): c.move_to(x-107,y-lift); c.line_to(x+107,y-lift); stroke(c,G2,34,0)
    c.rectangle(x+30,840-lift,77,520); fill(c,dots(al(C3,1.),16,.34))
    with at(c,x+s*22,1490-lift,1,s*.10):
        for k in range(4): rr(c,-112+k*62,70,38,46,6); fill(c,K)
        def b(): c.new_path(); c.move_to(-112,-190); c.curve_to(-170,-80,-172,30,-140,84); c.line_to(140,84); c.curve_to(172,30,170,-80,112,-190); c.close_path()
        b(); fill(c,L1,True); c.save(); c.clip(); c.rectangle(40,-200,200,320); fill(c,dots(al(L0,.95),17,.34)); c.restore(); b(); stroke(c,K,11); c.new_path(); c.move_to(-148,20); c.curve_to(-70,-24,70,-24,148,20); c.line_to(140,84); c.line_to(-140,84); c.close_path(); fill(c,L0,True); stroke(c,K,8)
        rr(c,-56,-196,112,170,20); fill(c,L2,True); stroke(c,L0,6)
        for k in range(4): c.move_to(-62,-176+k*40); c.line_to(62,-160+k*40); stroke(c,C3,24,keep=True); stroke(c,C1,16)
def v7(c,t):
    bg(c,G2); hy=1010; c.rectangle(0,0,1080,hy); fill(c,G0); c.rectangle(0,700,1080,310); fill(c,mix(G0,G1,.6))
    for x,y,col,_ in CRW:
        if y<760: circ(c,x,y+250,12,mix(col,G0,.35))
    for k in range(8): a=hy+920*(k/8)**1.8; b=hy+920*((k+.5)/8)**1.8; c.rectangle(0,a,1080,b-a); fill(c,mix(G2,G1,.5))
    late_=io(ph(t,TNM+.08,TNM+.32)); g=0.; xL=250+150*late_; xR=830-150*late_; sway=16*math.sin(t*7)*(t<TNM)
    p=ph(t,S('c2')+.05,TNM); r=lerp(16,150,p**2.4); x=CX+lerp(210,0,io(p))*math.cos(p*9); y=lerp(1040,1440,p**2.2); front=t>=TNM
    if not front: ballq(c,x,y-abs(math.sin(t*12))*14*p,r,-p*16)
    frontleg(c,xL+sway,-1,20*late_); frontleg(c,xR+sway,1)
    c.new_path(); poly(c,[(-10,-10),(1090,-10),(1090,720),(CX+80,720),(CX,640),(CX-80,720),(-10,720)]); fill(c,G1,True); stroke(c,K,12)
    for x0,x1 in ((-10,CX-92),(CX+92,1090)): c.move_to(x0,686); c.line_to(x1,686); stroke(c,A1,22,0)
    if t<TNM: fade(c,J8,'20 EKİM 1976',CX,330,72,A1,t,T7,.5,.05); fade(c,LG,'ARGENTINOS JUNIORS',CX,470,130,C1,t,T7+.1,.5,.01)
    else: big(c,'BACAK',345,900,C1,t,TNM-.04,220); big(c,'ARASINDAN!',560,900,A1,t,TNM+.05,250)
    if front:
        burst(c,CX,1440,t,TNM,170,430,16,C1,16,.3); q=ph(t,TNM,TNM+.55); out=in3(ph(t,T8-.32,T8)); r=lerp(150,230,out3(q))+1500*out; ball(c,CX,1440-80*math.sin(math.pi*q)-300*out,r,-16-t*5)
# ---- 8 the first pay
TPZ=WD('d1','Annesini')-.12; T8c=S('d2')-.12; T9=WD('d2','Ve bu')-.12
sfx(T8+.02,'paper',.9); sfx(WD('d1','ilk maaş')+.1,'slide',.6); sfx(TPZ,'whoosh',.8); sfx(TPZ+.3,'thunk',.8)
def note(c,x,y,sc,rot,col=G3):
    with at(c,x,y,sc,rot): rr(c,-150,-76,300,152,10); fill(c,col,True); stroke(c,G0,8); rr(c,-130,-57,260,114,6); stroke(c,C1,5); circ(c,0,0,38,C1,G0,6); text(c,LG,'$',0,24,66,G1,.5)
def v8(c,t):
    bg(c,C1); c.rectangle(0,0,1080,1920); fill(c,dots(al(C2,.9),30,.3)); circ(c,CX,1080,470,A1); p=back(ph(t,T8-.05,T8+.35),1.2); y=lerp(2300,1180,p); m=ph(t,WD('d1','ilk maaş')-.05,WD('d1','ne yaptı')+.1)
    with at(c,CX,y,1,.03*math.sin(t*3)):
        poly(c,[(-410,-240),(0,-520),(410,-240)]); fill(c,L1,True); stroke(c,G0,10)
        for i,(dx,r) in enumerate(((-210,-.22),(210,.22),(0,.0))): q=back(ph(m,.12*i,.5+.12*i),1.2); note(c,dx*q,-100-330*q,1.25,r*q+math.pi/2*0,[G3,G2,G3][i])
        poly(c,[(-410,-240),(0,40),(410,-240),(410,290),(-410,290)]); fill(c,L3,True); stroke(c,G0,10); c.move_to(-410,290); c.line_to(-60,-2); stroke(c,L1,7); c.move_to(410,290); c.line_to(60,-2); stroke(c,L1,7)
        with at(c,0,150,1,-.05): rr(c,-300,-92,600,184,18); fill(c,PAP,True); stroke(c,G0,8); text(c,LG,'İLK MAAŞ',0,60,176,L1,.5,.01)
    big(c,'NE YAPTI?',450,860,G1,t,WD('d1','ne yaptı')-.05,340)
def slice_(c,x,y,sc,rot):
    with at(c,x,y,sc,rot):
        poly(c,[(0,170),(-100,-130),(100,-130)]); fill(c,A1,True); stroke(c,L1,8); rr(c,-116,-168,232,52,26); fill(c,L3,True); stroke(c,L0,8); [circ(c,a,b,24,L1,L0,5) for a,b in ((-34,-66),(34,-40),(-4,34))]; circ(c,34,-94,9,G2); circ(c,-6,-20,9,G2)
def pizza(c,x,y,r,rot,miss=0):
    with at(c,x,y,r/400,rot):
        circ(c,10,14,400,al(K,.35)); circ(c,0,0,400,L3,L0,12); circ(c,0,0,342,A1,A2,10)
        c.new_path(); c.arc(0,0,340,0,7); c.save(); c.clip(); c.rectangle(-400,60,800,400); fill(c,dots(al(A2,.8),20,.3)); c.restore(); c.new_path()
        _p=random.Random(5)
        for i in range(8): a=i*math.pi/4+.39; circ(c,215*math.cos(a),215*math.sin(a),50,L1,L0,7); circ(c,110*math.cos(a+.35),110*math.sin(a+.35),26,L2,L1,5)
        for i in range(16): a=_p.uniform(0,6.28); q=_p.uniform(60,310); c.save(); c.translate(q*math.cos(a),q*math.sin(a)); c.rotate(a*3); c.scale(1,.5); circ(c,0,0,20,G2); c.restore()
        for i in range(8): a=i*math.pi/4; c.move_to(0,0); c.line_to(398*math.cos(a),398*math.sin(a)); stroke(c,L0,7,0)
TH=WD('d2','harcadı')-.05; NB=[T8c+.05+.09*i for i in range(12)]
[sfx(b+.1,'paper',.35,-.5+.09*i) for i,b in enumerate(NB[::2])]; sfx(TH+.05,'zip',.9); sfx(TH+.22,'ding',.7)
def v8b(c,t):
    bg(c,G1); rays(c,CX,1040,1700,20,-.10*(t-TPZ),al(G2,.6)); 
    for i,b in enumerate(NB):
        a=i*2*math.pi/12+.12; q=out3(ph(t,b-.05,b+.25)); r=lerp(1400,470,q)*(1-in3(ph(t,TH,TH+.25))); 
        if q>0 and r>60: note(c,CX+r*math.cos(a),1040+r*math.sin(a),.72,a,[G3,C3][i%2])
    p=ph(t,TPZ,TPZ+.38); e=1+.10*math.sin(math.pi*ph(t,TH+.15,TH+.4)); pizza(c,CX,lerp(2300,1040,back(p,1.)),400*lerp(.5,.93,out3(p))*e,-3.2*(1-out3(p))-.05*(t-TPZ))
    if t<T8c: big(c,'PİZZACIYA!',430,900,C1,t,TPZ+.05,320)
    elif t<TH: big(c,'BÜTÜN MAAŞ',430,900,A1,t,T8c,300)
    else: big(c,'HARCANDI',430,900,C1,t,TH,320)
# ---- 9 two at the counter
TAN=WD('d2','annesi')-.05; T10=S('e1')-.25
sfx(T9,'whoosh',.4); sfx(TAN+.05,'pop',.7,-.3); sfx(TAN+.1,'ding',.5)
def v9(c,t):
    bg(c,L0); z=1+.05*ph(t,T9,T10)
    with at(c,CX,900,z):
        c.translate(-CX,-900)
        for k in range(-1,9): c.rectangle(k*140,0,6,1920); fill(c,K)
        rr(c,90,560,900,560,30); fill(c,A1,True); stroke(c,K,16); c.save(); rr(c,90,560,900,560,30); c.clip(); circ(c,CX,1010,330,C1); c.rectangle(0,900,1080,300); fill(c,dots(al(A2,.8),22,.3)); c.restore(); c.new_path()
        for s in (0,1): x=330+420*s; c.move_to(x,0 if 0 else 560); c.line_to(x,620); stroke(c,K,9); poly(c,[(x-92,700),(x+92,700),(x+44,612),(x-44,612)]); fill(c,L2,True); stroke(c,K,8); c.save(); c.translate(x,700); c.scale(1,.2); circ(c,0,0,88,C1); c.restore()
        c.rectangle(-60,1060,1200,70); fill(c,L3,True); stroke(c,K,10); c.save(); c.translate(CX,1046); c.scale(1,.30); pizza(c,0,0,170,.3); c.restore()
        for i in range(3): u=(t*.5+i/3)%1; X=CX-60+60*i; c.new_path(); c.move_to(X,1000-150*u); c.curve_to(X+24,980-150*u,X-24,950-150*u,X,925-150*u); stroke(c,al(L1,.6*math.sin(math.pi*u)),11)
        # the mother, seen from behind
        a=back(ph(t,TAN-.05,TAN+.3),1.2); mx,my=285,1190; ex,ey=mx-128,my+20
        c.move_to(mx-110,my-60); c.line_to(mx-168,my+lerp(90,-40,a)); c.line_to(mx-130,my+lerp(150,-190,a)); stroke(c,K,66,keep=True); stroke(c,SK,52)
        if a>.1: slice_(c,mx-126,my-250,.62*a,.25)
        c.new_path(); c.move_to(mx-62,my-150); c.curve_to(mx-170,my-140,mx-176,my-40,mx-150,my+340); c.line_to(mx+150,my+340); c.curve_to(mx+176,my-40,mx+170,my-140,mx+62,my-150); c.close_path(); fill(c,G3,True); c.save(); c.clip(); [circ(c,mx-190+k%7*62+(31 if k//7%2 else 0),my-130+k//7*56,9,C1) for k in range(63)]; c.rectangle(mx+60,my-200,200,600); fill(c,dots(al(G1,.8),13,.33)); c.restore(); c.new_path()
        c.move_to(mx,my-130); c.line_to(mx,my-185); stroke(c,K,72,keep=True); stroke(c,SK,58); c.save(); c.translate(mx,my-262); c.scale(1,1.1); circ(c,0,0,86,L0,K,8); c.restore(); circ(c,mx,my-352,46,L0,K,8); c.move_to(mx-40,my-318); c.line_to(mx+40,my-318); stroke(c,A1,14)
        bx,by=770,1230; fig(c,bx,by,.86,'',2.2,-.2,col=C1,trim=A1,seat=True,rot=.02*math.sin(t*4)); curls(c,bx,by,.86,.02*math.sin(t*4))
    c.rectangle(0,1395,1080,560); fill(c,G0); c.move_to(0,1395); c.line_to(1080,1395); stroke(c,A1,10,0); big(c,'ANNESİ DE SOFRADA',1580,930,A1,t,TAN,240)
    rr(c,170,250,740,220,40); fill(c,G0,True); stroke(c,C1,9); text(c,LG,'PIZZERIA',CX,427,185,A1 if math.sin(t*23)>-.93 else A2,.5,.04)
# ---- 10 1986
TK10=WD('e1','kaldırdı')-.10; TMA=WD('e1','Maradona')-.08; T11=S('f1')-.28
sfx(T10,'crowd2',.8); [sfx(WD('e1','bin')+.12*i,'flip',.8,-.3+.2*i) for i in range(4)]; sfx(TK10,'whoosh',.8); sfx(TK10+.15,'boom',.9); sfx(TK10+.12,'crowd',1.)
_r=random.Random(86); RING=[(k,a+_r.uniform(-.012,.012),_r.choice([G3,C1,A2,L2,C2,G2,L3]),_r.uniform(0,6)) for k in range(9) for a in np.linspace(0,2*math.pi,58+k*9,endpoint=False)]
def bowl(q):
    bg(q,G0)
    for k in range(9,-1,-1): q.save(); q.translate(CX,1000); q.scale(1,.86); circ(q,0,0,470+k*88,mix(G1,G0,.12*(k%2)+.05*k),G0,5); q.restore()
    for k,a,col,_ in RING: r=514+k*88; circ(q,CX+r*math.cos(a),1000+.86*r*math.sin(a),15,col); 
    q.save(); q.translate(CX,1000); q.scale(1,.86); circ(q,0,0,470,A1,C1,16); q.restore()
def cup(c,x,y,sc,rot=0.):
    with at(c,x,y,sc,rot):
        for s in (-1,1): c.new_path(); c.move_to(s*92,-300); c.curve_to(s*220,-310,s*200,-150,s*60,-140); stroke(c,G0,40,keep=True); stroke(c,A2,24)
        def b(): c.new_path(); c.move_to(-120,-340); c.line_to(120,-340); c.curve_to(120,-210,80,-130,22,-112); c.line_to(22,-56); c.line_to(-22,-56); c.line_to(-22,-112); c.curve_to(-80,-130,-120,-210,-120,-340); c.close_path()
        b(); fill(c,A1,True); c.save(); c.clip(); c.rectangle(30,-350,120,320); fill(c,dots(al(L2,.9),13,.34)); c.restore(); b(); stroke(c,G0,8)
        rr(c,-134,-362,268,34,14); fill(c,A1,True); stroke(c,G0,8); rr(c,-84,-60,168,60,10); fill(c,L1,True); stroke(c,G0,8); c.move_to(-76,-300); c.curve_to(-74,-230,-60,-190,-40,-160); stroke(c,C1,14)
def v10(c,t):
    u=t-T10; F.cached(c,'bowl',bowl); p=back(ph(t,TK10-.05,TK10+.3),1.3); c.save(); c.translate(CX,1000); c.scale(1,.86); c.arc(0,0,462,0,7); c.restore(); c.save(); c.clip(); rays(c,CX,1000,700,18,.25*u,al(C1,.45)); c.restore(); c.new_path()
    for i,(k,a,col,f) in enumerate(RING):
        if i%5==int(t*7)%5 and t>TK10: r=514+k*88; circ(c,CX+r*math.cos(a),1000+.86*r*math.sin(a),19,C1)
    q=out3(ph(t,TK10-.12,TK10+.3)); y=lerp(2700,1400,back(q,1.1))+10*math.sin(t*7); cy=y-190; sg=back(ph(t,T10+.25,T10+.55),1.3)*(1-in3(ph(t,TK10-.12,TK10+.12)))
    if sg>.01: shirt(c,CX,1010,1.55*sg*(1+.12*math.sin(math.pi*ph(t,TMA,TMA+.3))),'10',col=C1,trim=G2,ink=G0,rot=.05*math.sin(t*4))
    cup(c,CX,cy+95,1.55,.03*math.sin(t*5))
    for s in (-1,1):
        hx_,hy=CX+s*165,cy-60; sx,sy=CX+s*330,cy+760; ex,ey=CX+s*380,cy+270; c.move_to(sx,sy); c.line_to(ex,ey); c.line_to(hx_,hy); stroke(c,G0,118,keep=True); stroke(c,SK,100); circ(c,hx_,hy,62,SK,G0,9); [(c.move_to(hx_-s*52,hy-26+26*j),c.line_to(hx_-s*8,hy-30+26*j),stroke(c,G0,6)) for j in range(3)]
        c.move_to(sx,sy+10); c.line_to(ex-s*12,ey+190); stroke(c,G0,190,0,keep=True); stroke(c,C1,172,0); c.move_to(ex-s*12-s*0,ey+190); c.line_to(ex-s*8,ey+225); stroke(c,G3,172,0)
    if t>TK10: confetti(c,t,TK10-.9); burst(c,CX,cy-200,t,TK10+.15,260,520,18,C1,15,.35)
    c.rectangle(0,0,1080,470); fill(c,al(G0,.92)); c.move_to(0,470); c.line_to(1080,470); stroke(c,A1,10,0)
    for i,d in enumerate('1986'):
        n_,f=flip(t,WD('e1','bin')+.12*i,.24); plate(c,86+i*230,222,214,220,d if n_ else '76'[0] if i<0 else '–',f,mix(G0,G1,.9),A1 if n_ else C1,size=215)
    if t>=TK10: yb=lerp(2000,1420,out5(ph(t,TK10,TK10+.3))); c.rectangle(0,yb,1080,600); fill(c,G0); c.move_to(0,yb); c.line_to(1080,yb); stroke(c,A1,10,0); big(c,'DÜNYA ŞAMPİYONU',1595,920,C1,t,TK10+.1,220,.012)
# ---- 11 the plate as a medal
T12=S('q')-.25; TU=WD('f1','hiç')-.08
sfx(T11,'thunk',.5); sfx(T11+.25,'slide',.6); sfx(TU,'ding',.8)
def v11(c,t):
    u=t-T11; bg(c,G1); p=back(ph(t,T11-.05,T11+.45),1.05); rays(c,CX,960,1500,16,.05*u,al(G2,.55)); sw=.16*math.exp(-.8*u)*math.cos(3.4*u); 
    c.rectangle(0,1330,1080,46); fill(c,L2,True); stroke(c,G0,9); c.rectangle(0,1376,1080,600); fill(c,G0)
    cup(c,150,1330,.60); cup(c,930,1330,.60)
    with at(c,CX,-200,1,sw):
        for s in (-1,1): lace(c,spline([(s*150,-60),(s*110,400),(s*14,lerp(-300,880,p)-0)]),1,w=34,col=C1,tips=False)
        y=lerp(-500,1180,p); k=1+.06*math.exp(-5*max(0,t-TU))*math.sin(18*max(0,t-TU)); circ(c,0,y-322,30,A1,G0,8); circ(c,0,y,300*k,A1,G0,12); dish(c,0,y,262*k,0.,0.); 
        if t>TU: q=out3(ph(t,TU,TU+.25)); c.new_path(); h=78*q; c.move_to(0,y+h); c.curve_to(-h*1.9,y-h*.1,-h*.95,y-h*1.25,0,y-h*.45); c.curve_to(h*.95,y-h*1.25,h*1.9,y-h*.1,0,y+h); fill(c,L2,True); stroke(c,L0,7)
    big(c,'HİÇ UNUTMADI',1600,900,A1,t,TU,250) if t>=TU else big(c,'O YALANI',1600,760,C1,t,WD('f1','o yalan')-.05,250)
# ---- 12 the question, and tomorrow
TNE=WD('q','ne aldın')-.08; TJ=WD('q','Yorumlara')-.1; TZ=S('z')-.12; TMO=WD('z','Metin')-.05
sfx(T12,'whoosh',.6); [sfx(T12+.15+.13*i,'ding',.35+.05*i,-.3+.3*i) for i in range(3)]; [sfx(TNE+.10*i,'pop',.7,-.4+.4*i) for i in range(3)]; sfx(TJ,'pop',.6); sfx(TZ+.05,'flip',.9); sfx(TMO,'flip',.8); sfx(TMO+.1,'thunk',.7)
def coin(c,x,y,r,f):
    with at(c,x,y,1): c.save(); c.scale(max(.06,abs(math.cos(f))),1); circ(c,0,0,r,A1,G0,9); c.new_path(); c.arc(0,0,r*.74,0,7); stroke(c,A2,6); text(c,LG,'1',0,LG.cap*r*.55,r*1.1,L1,.5); c.restore()
def v12(c,t):
    u=t-T12; bg(c,C2); c.rectangle(0,0,1080,1920); fill(c,dots(al(C3,.55),32,.30)); big(c,'İLK PARANLA',400,900,G1,t,T12+.05,280); big(c,'NE ALDIN?',668,900,L1,t,TNE,330)
    for i in range(3):
        a=back(ph(t,T12+.1+.13*i,T12+.35+.13*i),1.4)*(1-in3(ph(t,TJ-.12+.03*i,TJ+.08+.03*i)))
        if a>0: coin(c,CX+(i-1)*250,1290-26*abs(math.sin(t*5-i*.8)),104*a,t*5+i*.9)
    for i,x in enumerate((205,540,875)):
        a=back(ph(t,TNE-.05+.10*i,TNE+.2+.10*i),1.5)
        if a>0:
            with at(c,x,885,a,(-.05,.03,.05)[i]+.02*math.sin(t*4+i)):
                rr(c,-148,-150,296,300,30); fill(c,[G2,A1,G3][i],True); stroke(c,G0,9)
                if i==0: boot(c,-122,92,.25)
                elif i==1: slice_(c,0,6,.74,.12)
                else: ballq(c,0,0,100,t*1.5)
    g=ph(t,TJ,TJ+.2)
    if g>0:
        with at(c,CX,1158,back(g,1.4)): rr(c,-400,-78,800,156,40); fill(c,G1,True); stroke(c,G0,9); text(c,LG,'YORUMLARA YAZ',0,LG.cap*122/2,122,C1,.5,.01)
    o=out5(ph(t,TZ-.05,TZ+.28))
    if o>0:
        with at(c,(1-o)*1200,0): 
            rr(c,60,1268,960,250,28); fill(c,L1,True); stroke(c,L0,10); n_,f=flip(t,TMO,.24); plate(c,84,1292,250,202,'YARIN',1.,A1,G0,size=112); plate(c,350,1292,646,202,'METİN OKTAY' if n_ else '?',f,G0,A1 if n_ else C1,size=min(185,fit(LG,'METİN OKTAY',600)))
    F.abone(c,t,T12+.35,y=1604)
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T3b,v3b),(T4,v4),(T5,v5),(T6,v6),(TSH,v6b),(T7,v7),(T8,v8),(TPZ,v8b),(T9,v9),(T10,v10),(T11,v11),(T12,v12)]; _S=None
def frame(t):
    global _S
    if _S is None: _S=surf(W,H)
    s,c=_S; f=[f for a,f in SHOTS if t>=a-1e-6][-1]; c.save(); c.new_path(); f(c,t); c.restore(); s.flush(); return finish(s)
if __name__=='__main__':
    import sys; json.dump(TL,open(f'{EP}/timeline.json','w'),ensure_ascii=False)
    print('END',END,[(round(a,1),f.__name__) for a,f in SHOTS]); I=[]
    ts=list(map(float,sys.argv[1].split(','))) if len(sys.argv)>1 else [x for a,b in zip([s for s,_ in SHOTS],[s for s,_ in SHOTS[1:]]+[END]) for x in (a+.35*(b-a),b-.12)]
    for t in ts:
        im=cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.2f}',(6,18),0,.5,(255,255,255),2); I.append(im)
    while len(I)%6: I.append(I[0]*0)
    cv2.imwrite('stills.png',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
