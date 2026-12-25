import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,fig,hung,row,board,SK,SFX
EP=os.path.join(HERE,'s002'); tl.GAP.update({'a1':.3,'a2':.45,'b1':.55,'b2':.3,'c1':.45,'c2':.35,'d1':.5,'d2':.3,'e1':.5,'e2':.4,'e3':.6,'f1':.5,'q':.45})
TL=tl.build(EP); TL['end']=round(TL['lines']['q']['t1']+.55,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.022): z=min(mx,fit(LG,s,w)); rise(c,LG,s,CX,y,z,col,t,t0,.5,st=st); return z
_r=random.Random(21); CONF=[(_r.uniform(-60,1140),_r.uniform(-2000,-40),_r.uniform(480,860),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,A1,G3,L2,C1]),_r.uniform(16,30)) for _ in range(150)]
def confetti(c,t,t0):
    u=t-t0
    for x,y,v,a,w,col,s in CONF:
        yy=y+v*u+200
        if -40<yy<1960:
            with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
def cup(c,x,y,sc,rot=0.):
    """a plain two-handled cup, foot at (x,y)"""
    with at(c,x,y,sc,rot):
        for s in (-1,1): c.new_path(); c.move_to(s*92,-300); c.curve_to(s*220,-310,s*200,-150,s*60,-140); stroke(c,G0,40,keep=True); stroke(c,A2,24)
        def b(): c.new_path(); c.move_to(-120,-340); c.line_to(120,-340); c.curve_to(120,-210,80,-130,22,-112); c.line_to(22,-56); c.line_to(-22,-56); c.line_to(-22,-112); c.curve_to(-80,-130,-120,-210,-120,-340); c.close_path()
        b(); fill(c,A1,True); c.save(); c.clip(); c.rectangle(30,-350,120,320); fill(c,dots(al(L2,.9),13,.34)); c.restore(); b(); stroke(c,G0,8)
        rr(c,-134,-362,268,34,14); fill(c,A1,True); stroke(c,G0,8); rr(c,-84,-60,168,60,10); fill(c,L1,True); stroke(c,G0,8)
        c.move_to(-76,-300); c.curve_to(-74,-230,-60,-190,-40,-160); stroke(c,C1,14)
def mic(c,x,y,a,sc,col=A1):
    """microphone, its head at (x,y), handle pointing along angle a"""
    with at(c,x,y,sc,a):
        c.move_to(400,0); c.curve_to(560,30,700,-20,1300,60); stroke(c,K,16); rr(c,70,-34,360,68,26); fill(c,G0,True); stroke(c,K,6); rr(c,96,-54,92,108,14); fill(c,col,True); stroke(c,K,6)
        c.new_path(); c.arc(0,0,76,0,7); fill(c,G3,True); c.save(); c.clip(); c.rectangle(-90,-90,180,180); fill(c,dots(al(G0,.95),17,.34)); c.restore(); c.new_path(); c.arc(0,0,76,0,7); stroke(c,K,7)
def bubble(c,x,y,s,p,z=96,col=C1,ink=G0,tail=1,font=LG):
    if p<=0: return
    w=font.w(s,z)+70; h=z*1.45
    with at(c,x,y,back(p,1.7),0): poly(c,[(tail*20,h/2-14),(tail*64,h/2-14),(tail*76,h/2+48)]); fill(c,col,True); stroke(c,ink,7); rr(c,-w/2,-h/2,w,h,30); fill(c,col,True); stroke(c,ink,7); poly(c,[(tail*25,h/2-16),(tail*60,h/2-16),(tail*62,h/2+2),(tail*27,h/2+2)]); fill(c,col); text(c,font,s,0,font.cap*z/2,z,ink,.5)
# ---- 1 the watch: back on the pitch, six minutes
TY=WD('a1','yığıldı')+.05; T6=WD('a1','Altı')+.25; MN=[.12+(T6-.12)*(i/5) for i in range(6)]; T2=S('a2')-.2
for i,m in enumerate(MN): sfx(m,'tick',.8+.1*i)
sfx(T6,'ding',.5); sfx(TY,'snap',.9); sfx(TY+.02,'boom',1.)
_r=random.Random(4); CR=[]; IX,IY=205,-215
for i in range(10):
    a=i*2*math.pi/10+_r.uniform(-.2,.2); x,y=IX,IY; q=[(x,y)]
    for _ in range(9):
        l=_r.uniform(50,95); a+=_r.uniform(-.3,.3); x+=l*math.cos(a); y+=l*math.sin(a); q.append((x,y))
        if math.hypot(x,y)>400 or len(q)>(5 if 1.6<(a%6.283)<3.0 else 9): break
    CR.append(q)
def watch(c,x,y,sc,rot,mins,hand,crack=0.,hot=None):
    with at(c,x,y,sc,rot):
        rr(c,-52,-560,104,120,16); fill(c,A2,True); stroke(c,G0,9); rr(c,-84,-600,168,64,18); fill(c,L2,True); stroke(c,G0,9)
        with at(c,0,0,1,.7): rr(c,-34,-520,68,90,12); fill(c,L2,True); stroke(c,G0,9)
        c.new_path(); c.arc(0,0,448,0,7); fill(c,L1,True); stroke(c,G0,12); c.new_path(); c.arc(0,0,396,0,7); fill(c,C1,True); stroke(c,G0,8)
        if hot: c.new_path(); c.move_to(0,0); c.arc(0,0,392,-math.pi/2,-math.pi/2+max(.001,hand)%(2*math.pi)); c.close_path(); fill(c,al(A1,.55))
        for i in range(60): a=i*math.pi/30; r=338 if i%5==0 else 362; c.move_to(r*math.sin(a),-r*math.cos(a)); c.line_to(382*math.sin(a),-382*math.cos(a)); stroke(c,G0,12 if i%5==0 else 5,0)
        z=470; w=LG.w(mins,z); text(c,LG,mins,0,LG.cap*z/2-14,z,L1 if crack else G1,.5); text(c,J8,'DAKİKA',0,268,58,G0,.5,.06)
        c.move_to(-60*math.sin(hand),60*math.cos(hand)); c.line_to(340*math.sin(hand),-340*math.cos(hand)); stroke(c,K,13); c.arc(0,0,22,0,7); fill(c,K)
        if crack>0:
            c.save(); c.new_path(); c.arc(0,0,392,0,7); c.clip()
            for i,q in enumerate(CR): p=cut(np.array(q,float),0,crack); c.new_path(); poly(c,p,False); stroke(c,K,9 if i%2 else 6)
            c.new_path(); poly(c,[(IX+44*crack*math.cos(k*.9)*(1+.3*(k%2)),IY+44*crack*math.sin(k*.9)) for k in range(7)]); fill(c,K); c.restore()
def v1(c,t):
    dn=t>=TY; bg(c,G0 if dn else A1); 
    if not dn: rays(c,CX,1180,1700,20,.05*t,al(A2,.55))
    k=shake(t,TY,30,13,6); c.save(); c.translate(k,k*.6); u=max(0,t-TY); n=max(1,sum(t>=m for m in MN)); m=ph(t,0,T6)
    fade(c,J8,'BREZİLYALI EFSANE',CX,270,60,A1 if dn else G0,t,-.4,.5,.05); z=fit(LG,'RONALDO',940); text(c,LG,'RONALDO',CX,300+LG.cap*z,z,C1 if dn else G0,.5)
    pop=1+.10*(1-out3(ph(t,MN[n-1],MN[n-1]+.16))); rot=.20*spring(t,TY,1.8,4) if dn else .015*math.sin(t*9)
    watch(c,CX,1180+110*spring(t,TY,1.8,5)+5*math.sin(t*31)*(t>T6)*(not dn),.82*pop if not dn else .82,rot,str(n),2*math.pi*6*m if t<T6 else 2*math.pi*6,out3(ph(t,TY,TY+.16)),hot=t<T6)
    if dn: burst(c,CX,1180,t,TY,360,600,18,A1,16,.35)
    c.restore()
# ---- 2 Rome: the run
def pitch(q):
    bg(q,G1)
    for i in range(0,12,2): q.rectangle(0,i*170-60,1080,170); fill(q,mix(G1,G2,.45))
    q.rectangle(70,560,940,1700); stroke(q,C1,9,0); q.rectangle(260,560,560,330); stroke(q,C1,9,0); q.rectangle(400,560,280,130); stroke(q,C1,9,0); q.arc(540,790,150,.73,2.41); stroke(q,C1,9,0); q.arc(540,790,10,0,7); fill(q,C1)
TB=WD('a2','bir anda')-.12; TP=WD('a2','boşaldı')+.1; T3=S('b1')-.25
RUN=spline([(180,1960),(330,1640),(700,1560),(760,1300),(360,1210),(330,990),(600,900)],16); RT=S('a2')+.3
sfx(T2,'whoosh',.7); sfx(TP,'snap',1.); sfx(TP+.02,'boom',.9); sfx(TP+.35,'thunk',.7)
for i in range(6): sfx(RT+.35*i,'step',.45,-.2+.08*i)
def v2(c,t):
    F.cached(c,'pitch2',pitch); p=ph(t,RT-.6,TB+.35)*.97
    q=cut(RUN,0,p); 
    if len(q)>2: c.new_path(); poly(c,q,False); stroke(c,A1,13,0,dash=[34,24])
    for i,(x,y,pt_) in enumerate(((520,1480,.30),(560,1230,.55),(170,1050,.80))):
        g=ph(t,RT+.45*i,RT+.45*i+.5); shirt(c,x+60*io(g)*(-1)**i,y,.40,'',rot=.10*math.sin(t*6+i)-.25*g*(-1)**i)
    x,y=pt(RUN,p); a=pt(RUN,min(1,p+.02)); shirt(c,x,y-20*abs(math.sin(t*11)),.60,'9',col=A1,trim=C1,rot=cl((a[0]-x)*.012,-.3,.3)); b=pt(RUN,min(1,p+.045)); ballq(c,b[0]+20,b[1]-70,34,t*9)
    c.rectangle(0,0,1080,540); fill(c,G0); c.move_to(0,540); c.line_to(1080,540); stroke(c,C1,9,0); rise(c,LG,'ROMA',CX,430,300,A1,t,T2+.05,.5); fade(c,J8,'NİSAN 2000',CX,505,58,C1,t,WD('a2','iki bin')-.05,.5,.08)
def limb(c,a,b,w,col): c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c,G0,w+14,keep=True); stroke(c,col,w)
def knee(h,a,l1,l2):
    dx,dy=a[0]-h[0],a[1]-h[1]; d=min(math.hypot(dx,dy),l1+l2-1); x=(l1*l1-l2*l2+d*d)/(2*d); y=math.sqrt(max(0,l1*l1-x*x)); ux,uy=dx/d,dy/d; return h[0]+ux*x+uy*y,h[1]+uy*x-ux*y
def v2b(c,t):
    u=t-TP; dn=u>=0; bg(c,G0 if dn else C1); c.arc(CX,790,470,0,7); fill(c,A1 if not dn else L1); c.rectangle(0,1330,1080,600); fill(c,G1); c.move_to(0,1330); c.line_to(1080,1330); stroke(c,K,10,0); k=shake(t,TP,26,13,6)
    f=in3(ph(t,TP+.05,TP+.45)); hop=0 if dn else 26*abs(math.sin((t-TB)*13)); A=(470+k,1050-hop*.4); Hh=(500+k-120*f,420-hop+430*f); B=knee(Hh,A,335,335); B=(B[0],B[1])
    limb(c,Hh,B,170,SK); limb(c,B,A,132,C1); 
    m=((B[0]*.35+A[0]*.65),(B[1]*.35+A[1]*.65)); c.new_path(); th=math.atan2(A[1]-B[1],A[0]-B[0])
    with at(c,Hh[0],Hh[1],1,math.atan2(B[1]-Hh[1],B[0]-Hh[0])-math.pi/2): rr(c,-150,-420,300,560,40); fill(c,G2,True); stroke(c,G0,9)
    boot(c,A[0]-105,A[1]+285,.52,bow=False)
    c.new_path(); c.arc(B[0],B[1],104,0,7); fill(c,C1 if not dn else A1,True); stroke(c,G0,12); c.new_path(); c.arc(B[0],B[1],60,0,7); stroke(c,G0,7,0,dash=[18,12])
    if not dn:
        c.arc(B[0],B[1],34,0,7); fill(c,L1,True); stroke(c,G0,7); c.move_to(B[0]-20,B[1]); c.line_to(B[0]+20,B[1]); stroke(c,G0,8)
    else:
        for j in range(6): a=j*1.05+.3; c.move_to(B[0]+18*math.cos(a),B[1]+18*math.sin(a)); c.line_to(B[0]+92*math.cos(a+.2),B[1]+92*math.sin(a+.2)); stroke(c,G0,9)
        x,y=B[0]+520*u,760-820*u+1900*u*u
        with at(c,x,y,1,u*14): c.arc(0,0,34,0,7); fill(c,L2,True); stroke(c,K,7); c.move_to(-20,0); c.line_to(20,0); stroke(c,K,8)
        burst(c,Hh[0]+90,740,t,TP,120,420,16,C1,16,.32)
    big(c,'SAĞ DİZİ',1590,700,A1 if dn else C1,t,TB-.02,270)
# ---- 3 Rio, the hill and the bus
_r=random.Random(31); HS=[]
for ry in range(6):
    n=5+ry%2
    for i in range(n): w=_r.uniform(165,215); h=_r.uniform(135,185); HS.append((90+(i+(0 if ry%2 else .5))*188+_r.uniform(-18,18)-60,930+ry*150+_r.uniform(-14,14),w,h,_r.choice([C1,C2,L2,A1,L3,C1,G3]),_r.randint(0,2)))
TR=WD('b2','Flamengo')-.35; TQ=WD('b2','çünkü')-.05; TO=WD('b2','otobüs')-.05; T4=S('c1')-.2
sfx(T3,'whoosh',.5); sfx(TR+.1,'slide',.6,-.4); sfx(TQ+.1,'puff',.8); sfx(TQ+.3,'slide',.7,.5); sfx(TO+.05,'thunk',.6)
for i in range(8): sfx(T3+.1+.09*i,'pop',.35,-.6+.16*i)
def bus(c,x,y,rock):
    with at(c,x,y,1.,rock):
        rr(c,-380,-330,760,300,46); fill(c,A1,True); stroke(c,G0,10); c.save(); rr(c,-380,-330,760,300,46); c.clip(); c.rectangle(-380,-150,760,44); fill(c,C1); c.rectangle(-380,-100,760,90); fill(c,dots(al(A2,.95),20,.34)); c.restore(); c.new_path()
        for i in range(5): rr(c,-345+i*118,-290,96,110,14); fill(c,G1,True); stroke(c,G0,7)
        rr(c,258,-290,92,190,14); fill(c,G1,True); stroke(c,G0,7); rr(c,-150,-404,380,74,14); fill(c,G0,True); stroke(c,K,6); text(c,J8,'FLAMENGO',40,-349,50,A1,.5,.06)
        for s in (-230,210): c.arc(s,-30,66,0,7); fill(c,K,True); c.new_path(); c.arc(s,-30,30,0,7); fill(c,C2)
def v3(c,t):
    bg(c,C1); o=-70*ph(t,T3,S('b2'))-550*io5(ph(t,S('b2')-.15,S('b2')+.75)); c.save(); c.translate(0,o); c.arc(790,560,190,0,7); fill(c,A1); rays(c,790,560,900,18,.04*t,al(A1,.16))
    c.move_to(-50,1100); c.curve_to(120,960,180,560,330,560); c.curve_to(480,560,500,900,640,980); c.curve_to(800,1020,900,860,1130,900); c.line_to(1130,2600); c.line_to(-50,2600); c.close_path(); fill(c,G3); c.move_to(-50,1300); c.curve_to(200,900,700,1100,1130,860); c.line_to(1130,2600); c.line_to(-50,2600); c.close_path(); fill(c,G2)
    for i,(x,y,w,h,col,k) in enumerate(HS):
        a=back(ph(t,T3-.1+.022*i,T3+.12+.022*i),1.4)
        if a<=0: continue
        with at(c,x+w/2,y+h,1,0,a):
            c.rectangle(-w/2,-h,w,h); fill(c,col,True); stroke(c,G0,7); c.rectangle(w*.18,-h,w*.32,h); fill(c,dots(al(L1,.5),14,.3)); c.rectangle(-w/2-10,-h-16,w+20,22); fill(c,L1,True); stroke(c,G0,6)
            for j in range(2): c.rectangle(-w*.34+j*w*.36,-h*.72,w*.2,h*.3); fill(c,G0 if (i+j)%3 else A1,True); stroke(c,G0,5)
    c.rectangle(-10,1880,1100,900); fill(c,G1); c.rectangle(-10,1965,1100,235); fill(c,G0); c.move_to(-10,1880); c.line_to(1090,1880); stroke(c,K,10,0)
    c.move_to(0,2085); c.line_to(1080,2085); stroke(c,C2,10,0,dash=[80,60])
    if t>TR-.1:
        x=lerp(-700,640,out3(ph(t,TR,TQ-.1)))+1300*in3(ph(t,TQ+.1,TQ+1.)); bus(c,x,2110,.006*math.sin(t*34))
        for j in range(4):
            q=ph(t,TQ+.1+.1*j,TQ+.7+.1*j)
            if 0<q<1: c.arc(x-420-60*j,2080-50*q,20+46*q,0,7); fill(c,al(C2,.7*(1-q)))
    p=back(ph(t,S('b2')-.1,S('b2')+.3),1.2); d=ph(t,TO,TO+.5); fig(c,230,2030+(1-p)*400,.50,'',.12+.0*d,-.12,col=C1,trim=A1); ballq(c,385,2318+(1-p)*400,46,.4)
    c.restore()
    a=1-ph(t,S('b2')-.1,S('b2')+.1)
    if a>0: c.push_group(); big(c,'RİO',470,700,G0,t,T3-.05,400); c.pop_group_to_source(); c.paint_with_alpha(a)
    if t>=TO-.1:
        g=back(ph(t,TO-.1,TO+.2),1.2)
        with at(c,CX,390,g,-.03): rr(c,-430,-170,860,330,30); fill(c,G0,True); stroke(c,A1,10); text(c,J8,'OTOBÜS PARASI',0,-50,82,C1,.5,.02); 
        zz=ph(t,WD('b2','yoktu')-.05,WD('b2','yoktu')+.12)
        if zz>0:
            with at(c,CX,505,1+.6*(1-out3(zz)),-.03): text(c,LG,'YOK',0,0,190,al(A1,zz),.5)
# ---- 4 the X-ray, the crutches
TD=WD('c1','Bir doktor')-.12; TW=WD('c1','yürüyemezsin')-.08; T5=S('c2')-.2
sfx(T4,'click',.9); sfx(T4+.14,'click',.6); sfx(TD,'whoosh',.5); sfx(TD+.3,'thunk',.7,-.3); sfx(TD+.5,'thunk',.6,.3); sfx(TW+.05,'boom',.6)
def v4(c,t):
    u=t-T4; on=1. if u>.24 or .04<u<.1 or .14<u<.18 else .25; bg(c,G0); c.arc(CX,980,760,0,7); fill(c,al(G2,.35*on)); rr(c,120,470,840,1070,34); fill(c,mix(G2,C1,on),True); stroke(c,K,14); z=1+.05*ph(t,T4,TD)
    c.save(); rr(c,170,520,740,970,16); c.clip(); c.rectangle(0,0,1080,1920); fill(c,hx('0E2F2A')); 
    with at(c,CX,1000,z):
        B=mix(G2,C1,.25+.68*on)
        c.move_to(-95,-560); c.line_to(70,-560); c.line_to(80,-200); c.curve_to(170,-150,180,-40,110,-20); c.curve_to(60,-10,30,-40,0,-40); c.curve_to(-30,-40,-70,-10,-120,-25); c.curve_to(-185,-50,-165,-160,-95,-200); c.close_path(); fill(c,B,True); stroke(c,G3,7)
        c.move_to(-150,40); c.curve_to(-60,20,60,20,150,40); c.curve_to(150,120,90,160,80,240); c.line_to(66,560); c.line_to(-76,560); c.line_to(-86,240); c.curve_to(-96,160,-150,120,-150,40); c.close_path(); fill(c,B,True); stroke(c,G3,7)
        c.rectangle(10,-560,70,1130); c.save(); c.clip(); c.rectangle(-200,-560,420,1130); fill(c,dots(al(hx('0E2F2A'),.55),16,.28)); c.restore(); c.new_path()
        y=-120-90*io(ph(t,T4+.5,T4+1.5)); c.save(); c.translate(0,y); c.scale(1,1.15); c.arc(0,0,74,0,7); c.restore(); fill(c,A1,True); stroke(c,L1,8)
        for s in (-1,0,1): c.move_to(s*26,y+80); c.curve_to(s*30+8,y+110,s*40-10,y+120,s*44,y+142); stroke(c,A1,12); c.move_to(s*30,160); c.curve_to(s*34-8,130,s*24+8,112,s*38,92); stroke(c,A1,12)
        c.new_path(); c.arc(0,40,210,0,7); stroke(c,al(A1,.5+.5*math.cos(t*6)),10,0,dash=[34,26])
    c.restore(); yy=520+970*((u*.45)%1); c.rectangle(170,yy,740,7); fill(c,al(C1,.5*on)); rr(c,300,440,90,70,10); fill(c,A2,True); stroke(c,K,7); rr(c,690,440,90,70,10); fill(c,A2,True); stroke(c,K,7)
    big(c,'PEKİ YA ŞİMDİ?',385,860,C1,t,T4+.1,260); fade(c,J6,'Ronaldo anlatıyor',CX,1612,58,A1,t,WD('c1','Kendisi')-.05,.5)
def crutch(c,x,y,rot):
    with at(c,x,y,1,rot):
        for s in (-1,1): c.move_to(s*62,-900); c.curve_to(s*62,-560,s*20,-420,s*12,-260); stroke(c,G0,40,keep=True); stroke(c,L3,26)
        c.move_to(0,-330); c.line_to(0,-10); stroke(c,G0,44,keep=True); stroke(c,L3,30); c.move_to(-62,-610); c.line_to(62,-610); stroke(c,G0,44,keep=True); stroke(c,L1,30); rr(c,-104,-950,208,70,34); fill(c,L1,True); stroke(c,G0,8); rr(c,-30,-34,60,44,10); fill(c,K)
def v4b(c,t):
    bg(c,mix(G1,G0,.25)); 
    for x in range(-40,1100,160): c.move_to(x,0); c.line_to(x,1480); stroke(c,mix(G1,G0,.7),5,0)
    c.arc(CX,900,440,0,7); fill(c,G2); c.rectangle(0,1480,1080,440); fill(c,G0); u=t-TD
    a=out3(ph(t,TD-.05,TD+.3)); b=out3(ph(t,TD+.15,TD+.5)); hung(c,CX,640,.62,.16*math.exp(-.6*u)*math.cos(3*u),300); crutch(c,150+(1-a)*-300,1560,.16*a+shake(t,TD+.3,.03,5,6)); crutch(c,930+(1-b)*300,1560,-.16*b+shake(t,TD+.5,.03,5,6))
    if t>=TW: big(c,'YÜRÜYEBİLİR Mİ?',470,900,A1,t,TW,330)
# ---- 5 a whole season
MO=['EYLÜL','EKİM','KASIM','ARALIK','OCAK','ŞUBAT','MART','NİSAN','MAYIS','HAZİRAN']; TX=S('c2')+.05; TS0=WD('c2','tek maç'); TC=WD('c2','Ama')-.12; T6m=S('d1')-.25
for i in range(10): sfx(TX+.1*i,'tick',.6,-.5+.1*i)
sfx(TS0+.1,'stamp',1.); sfx(TS0+.12,'boom',.5)
def v5(c,t):
    bg(c,C1); c.rectangle(0,0,1080,1920); fill(c,dots(al(C2,.9),30,.3)); big(c,'2000-01 SEZONU',395,900,G0,t,T5,300,.012)
    for i,m in enumerate(MO):
        x=80+(i%2)*470; y=470+(i//2)*222; a=back(ph(t,T5-.1+.02*i,T5+.15+.02*i),1.2); 
        with at(c,x+225,y+100,max(.01,a)):
            rr(c,-225,-100,450,200,18); fill(c,hx('FBF4E2'),True); stroke(c,G0,8); c.save(); rr(c,-225,-100,450,200,18); c.clip(); c.rectangle(-225,-100,450,50); fill(c,L1); c.restore(); c.new_path(); text(c,LG,m,0,72,130,G1,.5)
            for j,(x0,y0,x1,y1) in enumerate(((-190,-36,190,84),(190,-36,-190,84))):
                p=out3(ph(t,TX+.1*i+.05*j,TX+.1*i+.1+.05*j))
                if p>0: c.move_to(x0,y0); c.line_to(lerp(x0,x1,p),lerp(y0,y1,p)); stroke(c,G0,34,keep=True); stroke(c,A1,22)
    a=ph(t,TS0+.06,TS0+.12)
    if a>0:
        with at(c,CX,1010+shake(t,TS0+.1,14,12,8),1,-.12): rr(c,-445,-200,890,400,40); fill(c,al(C1,.93*a),True); stroke(c,al(G0,a),9)
    stamp(c,CX,1010+shake(t,TS0+.1,14,12,8),'0 MAÇ',-.12,L1,ph(t,TS0,TS0+.14),2.25)
STP=[TC+.12+.34*i for i in range(4)]
for i,s in enumerate(STP): sfx(s,'step',.8,-.4+.25*i)
def v5b(c,t):
    bg(c,A1); rays(c,1080,300,2200,18,.06*t,al(A2,.6)); 
    for i in range(6): c.rectangle(-60+i*200,1340-i*170,1400,1500); fill(c,mix(G1,G0,.12*(5-i)),True); stroke(c,G0,9)
    k=0; f=0.
    for i,s in enumerate(STP):
        if t>=s-.26: k=i; f=io(ph(t,s-.26,s))
    x=lerp(-230+(k-1)*200,-230+k*200,f); y=lerp(1170-(k-1)*170,1170-k*170,f)-120*math.sin(math.pi*f)*(f<1)
    boot(c,x+60,y+148,.55,rot=-.18*math.sin(math.pi*f),sock=(C1,G1)); c.rectangle(0,1380,1080,250); fill(c,G0); big(c,'PES ETMEDİ',1595,900,A1,t,WD('c2','pes')-.05,250)
# ---- 6 2002: the map, then the microphones
TM=WD('d1','Herkes')-.1; T7=S('d2')-.15; M=Map(135.6,37.4,560,1140,52)
sfx(T6m,'whoosh',.7); sfx(WD('d1','iki bin')+.1,'ding',.5); [sfx(T6m+.35+.07*i,'pop',.45,-.5+.12*i) for i in range(8)]
PIN=[(126.9,37.5),(129.0,35.2),(126.5,33.5),(139.6,35.5),(135.5,34.7),(141.3,43.0),(140.9,38.3),(131.6,33.2)]
def v6(c,t):
    bg(c,G1); z=1.10-.08*io(ph(t,T6m,TM))
    with at(c,CX,1050,z):
        c.translate(-CX,-1050); M.draw(c,'South Korea',G3,G0,6); M.draw(c,'North Korea',mix(G1,G2,.35)); M.draw(c,'Japan',A1,G0,6)
        for i,(lo,la) in enumerate(PIN):
            h=T6m+.35+.07*i; x,y=M(lo,la)
            if t>=h-.2: p=ph(t,h-.2,h); ballq(c,x,lerp(y-500,y,p*p),24,i); burst(c,x,y,t,h,28,60,8,C1,6,.22)
        fade(c,J8,'GÜNEY',70,1420,46,C1,t,T6m+.4); fade(c,J8,'KORE',70,1470,46,C1,t,T6m+.4); fade(c,J8,'JAPONYA',760,1310,50,A1,t,T6m+.5)
    big(c,'2002',560,800,C1,t,WD('d1','iki bin')-.15,460,.05); fade(c,J8,'DÜNYA KUPASI',CX,650,76,A1,t,WD('d1','Dünya')-.05,.5,.05)
MIC=[(-.1,330,1010,math.pi*.86,A1),(.0,760,900,-.35,L2),(.12,790,1180,.12,A1),(.2,300,1290,math.pi*1.0-.12,G3)]
for i,m in enumerate(MIC): sfx(TM+.15+m[0],'whoosh',.4,-.4+.3*i); sfx(TM+.5+.22*i,'pop',.6,-.4+.3*i)
def v6b(c,t):
    bg(c,C1); c.arc(CX,960,470,0,7); fill(c,C2); c.rectangle(0,1500,1080,420); fill(c,G1); c.move_to(0,1500); c.line_to(1080,1500); stroke(c,G0,10,0); boot(c,390,1474,.60,sock=(A1,G1))
    for i,(d,x,y,a,col) in enumerate(MIC):
        p=back(ph(t,TM+d,TM+d+.38),1.1); r=(1-p)*700; mic(c,x+r*math.cos(a)+6*math.sin(t*5+i),y+r*math.sin(a)+6*math.cos(t*4+i),a,.62,col)
    for i,(x,y,s,tl_) in enumerate(((290,560,'BACAĞIN?',1),(800,470,'DİZİN?',-1),(300,300,'İYİ Mİ?',1))): bubble(c,x,y,s,ph(t,TM+.45+.25*i,TM+.65+.25*i),118,G0,C1,tl_)
# ---- 7 the haircut, seen from above
TK=WD('d2','İşte')-.1; T8=S('e1')-.25; NC=6
for i in range(NC): sfx(T7+.1+(TK-T7-.15)*i/NC,'slide',.55,-.3+.12*i)
for i in range(4): sfx(TK+.12+.1*i,'whoosh',.4,-.4+.3*i); sfx(TK+.3+.14*i,'pop',.6,-.4+.3*i)
_r=random.Random(9); TUFT=[(_r.uniform(260,820),_r.uniform(560,1000),_r.uniform(-1,1),_r.uniform(0,6),_r.uniform(0,1)) for _ in range(40)]
def v7(c,t):
    hot=t>=TK; bg(c,A1 if hot else G2); 
    if hot: rays(c,CX,820,1900,18,.12*(t-TK),al(A2,.6)); 
    k=1+.05*math.exp(-6*max(0,t-TK))*math.sin(20*max(0,t-TK))*hot
    with at(c,CX,820,k):
        c.translate(-CX,-820); c.save(); c.translate(CX,790); c.scale(1,.42); c.arc(0,0,520,0,7); c.restore(); fill(c,C1,True); stroke(c,G0,10)
        for s in (-1,1): c.save(); c.translate(CX+s*286,850); c.scale(.55,1); c.arc(0,0,82,0,7); c.restore(); fill(c,SK,True); stroke(c,G0,10)
        def head(): c.new_path(); c.save(); c.translate(CX,820); c.scale(1,1.2); c.arc(0,0,285,0,7); c.restore()
        head(); fill(c,SK,True); c.save(); c.clip()
        c.save(); c.translate(CX,770); c.scale(1,1.13); c.arc(0,0,282,0,7); c.restore(); fill(c,dots(al(L0,.85),13,.27))
        w=580/NC; q=ph(t,T7+.1,TK-.1)*NC; c.save()
        for i in range(NC):
            d=cl(q-i); y0=440+720*d if i%2==0 else 440; y1=1200 if i%2==0 else 1200-760*d
            if y1>y0: c.rectangle(CX-290+i*w,y0,w+1,y1-y0)
        c.clip(); c.save(); c.translate(CX,770); c.scale(1,1.13); c.arc(0,0,282,0,7); c.restore(); fill(c,K,True); c.save(); c.clip(); c.rectangle(0,0,1080,1920); fill(c,dots(al(G2,.7),24,.25)); c.restore(); c.restore()
        c.new_path(); c.move_to(CX-128,1068); c.curve_to(CX-120,900,CX+120,900,CX+128,1068); c.curve_to(CX+60,1100,CX-60,1100,CX-128,1068); c.close_path(); fill(c,K); c.restore(); head(); stroke(c,G0,12)
        for x,y,vx,a,s in TUFT:
            h=T7+.1+(TK-T7-.2)*cl((x-250)/580); u=t-h
            if 0<u<1.2:
                with at(c,x+vx*160*u,y-120*u+1300*u*u,1,a+u*6): c.move_to(-16,0); c.curve_to(-6,-14,8,-12,18,4); stroke(c,K,11)
        if not hot and q<NC:
            i=int(q); f=q-i; x=CX-290+(i+.5)*w; y=440+720*f if i%2==0 else 1200-760*f
            with at(c,x+3*math.sin(t*90),y,1,.5): rr(c,-52,20,104,330,30); fill(c,A1,True); stroke(c,G0,9); rr(c,-60,-20,120,56,8); fill(c,C1,True); stroke(c,G0,8); [(c.move_to(-46+18*j,-20),c.line_to(-46+18*j,-40),stroke(c,G0,8,0)) for j in range(6)]; rr(c,-16,120,32,90,14); fill(c,G0)
    if hot:
        for i,(x,a) in enumerate(((180,2.0),(420,1.7),(680,1.42),(910,1.12))): p=back(ph(t,TK+.1*i,TK+.3+.1*i),1.2); r=(1-p)*800; mic(c,x+r*math.cos(a),1300-30*(i%3)+r*math.sin(a)+7*math.sin(t*5+i),a,.62,[A1,L2,G3,C1][i])
        for i,(x,y,s,tl_) in enumerate(((235,430,'SAÇIN?',1),(845,390,'SAÇIN!',-1),(540,280,'SAÇIN?!',1))): bubble(c,x,y,s,ph(t,TK+.25+.14*i,TK+.45+.14*i),112,G0,C1,tl_)
        c.rectangle(0,1400,1080,530); fill(c,G0); c.move_to(0,1400); c.line_to(1080,1400); stroke(c,C1,9,0); big(c,'KONU DEĞİŞTİ',1612,900,A1,t,WD('d2','konu')-.08,220,.014)
# ---- 8 the final
G1T=WD('e2','attı')+.08; G2T=WD('e2','daha attı')+.36; T9=S('e3')-.2
sfx(T8,'flip',.7); sfx(T8+.2,'whistle',.8)
for g in (G1T,G2T): sfx(g-.42,'kick',.9); sfx(g,'net',1.); sfx(g+.02,'goal',.9); sfx(g+.06,'flip',.8)
sfx(G1T-.2,'thunk',.7); sfx(G2T+.05,'crowd',1.)
def gloves(c,x,y,rot,op):
    with at(c,x,y,1.,rot):
        for s in (-1,1):
            with at(c,s*(78+op),0,1,s*(.22+op*.002)):
                for j in range(4): rr(c,-62+j*31,-150-[0,22,18,-4][j],28,110,14); fill(c,C1,True); stroke(c,G0,7)
                with at(c,-s*62,-20,1,-s*.75): rr(c,-17,-86,34,100,16); fill(c,C1,True); stroke(c,G0,7)
                rr(c,-66,-70,132,130,30); fill(c,C1,True); stroke(c,G0,8); rr(c,-40,-48,80,66,16); fill(c,L2); rr(c,-56,52,112,52,10); fill(c,G3,True); stroke(c,G0,7); rr(c,-50,100,100,170,20); fill(c,G0)
def v8(c,t):
    bg(c,G0); c.rectangle(0,700,1080,760); fill(c,mix(G0,G1,.8)); hits=[(x,y,1.2*math.exp(-5*(t-g))*math.cos(11*(t-g)),210) for x,y,g in ((250,1180,G1T),(860,1330,G2T)) if 0<=t-g<.9]; k=shake(t,G1T,14,13,8)+shake(t,G2T,20,13,7); c.save(); c.translate(k*.5,k)
    c.save(); c.rectangle(90,770,900,690); c.clip(); net(c,60,740,1040,1480,66,hits,al(C1,.38),3.6); c.restore(); c.rectangle(-60,1450,1200,520); fill(c,G1); c.move_to(-60,1450); c.line_to(1140,1450); stroke(c,C1,10,0)
    c.move_to(90,1450); c.line_to(90,770); c.line_to(990,770); c.line_to(990,1450); stroke(c,K,40,0,keep=True); stroke(c,C1,28,0)
    # the first: spilled by the keeper, then put away; the second: low into the corner
    s1=G1T-.42; s2=G2T-.42
    def gpos():
        if t<G1T+.35: return CX+30*math.sin(t*3),1190+20*io(ph(t,s1,G1T)),0,18*ph(t,G1T-.24,G1T-.1)
        p=io5(ph(t,s2+.08,G2T+.1)); return CX-10+120*p,1190+80*p,.75*p,18*(1-p)
    x,y,r,op=gpos(); gloves(c,x,y,r,op)
    if t<s1: ballq(c,CX,1700,70,.3)
    elif t<G1T-.2: p=ph(t,s1,G1T-.2); ballq(c,CX,lerp(1700,1130,p),lerp(70,56,p),p*8)
    elif t<G1T-.08: p=ph(t,G1T-.2,G1T-.08); ballq(c,lerp(CX,430,p),lerp(1130,1330,p),60,8-p*4)
    elif t<G1T: p=ph(t,G1T-.08,G1T); ballq(c,lerp(430,250,p),lerp(1330,1180,p),54,p*5)
    elif t<G1T+.42: u=t-G1T; ballq(c,250,min(1402,1180+1500*u*u),50,u*3)
    if G1T+.42<=t<s2: ballq(c,CX+150,1700,70,.3)
    elif s2<=t<G2T: p=ph(t,s2,G2T); ballq(c,lerp(CX+150,860,p),lerp(1700,1330,p),lerp(70,52,p),p*11)
    elif t>=G2T: u=t-G2T; ballq(c,860-40*u,min(1400,1330+900*u*u),50,u*3)
    if t>=T8+.5:
        p=back(ph(t,T8+.5,T8+.95),1.1); jj=ph(t,s1-.2,s1)*(1-ph(t,s1,s1+.35))+ph(t,s2-.15,s2)*(1-ph(t,s2,s2+.35)); xx=lerp(300,440,io5(ph(t,G1T+.1,s2)) if s2>G1T+.1 else 0); shirt(c,xx+60*jj,lerp(2300,1690,p)-60*jj-10*abs(math.sin(t*6)),.86,'9',col=A1,trim=C1,rot=.03*math.sin(t*3)+.22*jj)
    burst(c,250,1180,t,G1T,60,200,12,A1,14,.28); burst(c,860,1330,t,G2T,60,220,14,A1,16,.3); c.restore()
    n1,f1=flip(t,G1T+.04,.24); n2,f2=flip(t,G2T+.04,.24); sc='2' if n2 else '1' if n1 else '0'; o=out5(ph(t,T8-.1,T8+.35)); 
    with at(c,0,-560*(1-o)): board(c,86,226,908,420,'FİNAL  ·  30 HAZİRAN 2002',''); row(c,112,308,856,150,'BREZİLYA',sc,1.,f1 if t<G2T else f2,A1); row(c,112,474,856,150,'ALMANYA','0')
# ---- 9 champions, eight goals
T9b=WD('e3','Sekiz')-.12; TKR=WD('e3','gol kral')-.05; T10=S('f1')-.25
sfx(T9,'crowd2',1.); sfx(T9+.05,'boom',.6); [sfx(T9b+.07*i,'goal',.5+.04*i,-.5+.14*i) for i in range(8)]; sfx(TKR,'ding',.7)
def v9(c,t):
    bg(c,G1); rays(c,CX,700,1900,18,.14*(t-T9),al(G2,.75)); y=1140+14*math.sin((t-T9)*7)+500*(1-back(ph(t,T9-.1,T9+.35),1.1)); confetti(c,t,T9-.6); cup(c,CX,y-440,.98,.03*math.sin(t*5)); fig(c,CX,y,1.12,'9',3.22,3.22,hair=hx('5A3018'),col=A1,trim=C1)
    c.rectangle(0,1390,1080,270); fill(c,G0); c.move_to(0,1390); c.line_to(1080,1390); stroke(c,A1,10,0); c.move_to(0,1660); c.line_to(1080,1660); stroke(c,A1,10,0); big(c,'DÜNYA ŞAMPİYONU',1600,920,C1,t,WD('e3','dünya')-.08,260,.014)
def v9b(c,t):
    bg(c,A1); u=t-T9b; rays(c,CX,860,1900,16,-.12*u,al(A2,.5)); c.arc(CX,860,330,0,7); fill(c,G1,True); stroke(c,G0,12); p=back(ph(t,T9b-.05,T9b+.2),1.3)
    with at(c,CX,860,max(.01,p)): text(c,LG,'8',0,LG.cap*300,600,C1,.5)
    for i in range(8):
        h=T9b+.07*i; a=i*math.pi/4-math.pi/2+.5*u
        if t>=h-.15: q=out3(ph(t,h-.15,h+.05)); r=lerp(1300,432,q); ballq(c,CX+r*math.cos(a),860+r*math.sin(a),62,a*2+u*2); burst(c,CX+432*math.cos(a),860+432*math.sin(a),t,h+.03,60,110,8,C1,8,.22)
    if t>=TKR: big(c,'GOL KRALI',1612,840,G0,t,TKR,310)
    fade(c,J8,'TURNUVADA GOL',CX,300,72,G0,t,T9b+.1,.5,.04)
# ---- 10 from the broken watch to the top
TI=WD('f1','iki yıl')-.15; TZ=WD('f1','zirve'); T11=S('q')-.2
sfx(T10,'thunk',.5); sfx(TI,'zip',.7); sfx(TI+.1,'whoosh',.8); sfx(TZ+.05,'boom',.7); sfx(TZ+.05,'crowd2',.8)
PATH=spline([(CX,900),(300,620),(760,330),(330,20),(700,-280),(420,-560),(600,-800),(CX,-1010)],18)
def v10(c,t):
    m=io5(ph(t,TI,TZ+.25)); bg(c,mix(G0,A1,m)); c.save(); c.translate(0,1900*m-46*ph(t,T10,TI)*(1-m))
    if m>0: rays(c,CX,-1240,1500,20,.08*(t-T10),al(A2,.5*m))
    poly(c,[(-500,1300),(-260,500),(-60,420),(60,-60),(210,-140),(330,-660),(440,-760),(CX-70,-1010),(CX+80,-1010),(650,-740),(760,-600),(860,-60),(1010,60),(1150,520),(1500,1300)]); fill(c,G1,True); stroke(c,G0,12)
    poly(c,[(CX+80,-1010),(650,-740),(760,-600),(860,-60),(1010,60),(1150,520),(1500,1300),(700,1300),(760,500),(640,-60),(620,-560)]); fill(c,dots(al(G0,.9),26,.33)); poly(c,[(330,-660),(440,-760),(CX-70,-1010),(CX+80,-1010),(650,-740),(760,-600),(660,-690),(590,-600),(500,-720),(430,-610)]); fill(c,C1,True); stroke(c,G0,9)
    c.rectangle(-60,1240,1200,900); fill(c,K); 
    p=io(ph(t,TI-.05,TZ+.15)); 
    if p>0: lace(c,PATH,p,w=20,edge=G0)
    watch(c,CX,1000+shake(t,T10,16,9,6),.62,.20,'6',0,1.)
    y=-1340; q=ph(t,TI,TZ); fig(c,CX,y+8*math.sin(t*7),.55,'9',3.22,3.22,hair=hx('5A3018'),col=C1,trim=G1); cup(c,CX,y-216+8*math.sin(t*7),.50); c.restore()
    if m<.5: big(c,'2000',500,700,al(C1,1-ph(t,TI,TI+.25)),t,T10+.05,420,.04)
    if t>=TZ-.05: 
        yb=lerp(2000,1290,out5(ph(t,TZ-.12,TZ+.25))); c.rectangle(-20,yb,1120,900); fill(c,G0); c.move_to(-20,yb); c.line_to(1100,yb); stroke(c,C1,9,0); z=290; rise(c,LG,'2002',CX,1540,z,C1,t,TZ-.05,.5,st=.04); fade(c,J8,'DÜNYANIN ZİRVESİ',CX,1620,64,A1,t,TZ+.1,.5,.04); confetti(c,t,TZ-.9)
# ---- 11 the question
TJ=WD('q','Yorumlara')-.1; sfx(T11,'zip',.7); sfx(TJ,'pop',.8); [sfx(TJ+.25+.13*i,'tick',.7) for i in range(3)]
UT=spline([(190,1330),(500,1330),(800,1310),(890,1170),(800,1030),(560,1010),(330,1010)],18)
def v11(c,t):
    bg(c,C1); c.arc(CX,1130,520,0,7); fill(c,C2); u=t-T11
    big(c,'EN BÜYÜK',385,560,G1,t,T11,230); big(c,'GERİ DÖNÜŞ',672,900,L1,t,WD('q','geri')-.12,400); big(c,'KİMİNDİ?',900,520,G1,t,WD('q','kimindi')-.08,195)
    p=io5(ph(t,T11-.15,WD('q','geri')+.5)); lace(c,UT,p,w=46,col=A1,edge=G0,weave=False,tips=False); x,y=pt(UT,p)
    if p>.98: poly(c,[(350,930),(230,1010),(350,1090)]); fill(c,A1,True); stroke(c,G0,8)
    ballq(c,x-(0 if p<.98 else 190*out3(ph(t,WD('q','geri')+.5,WD('q','geri')+.9))),y,64,-p*14)
    g=ph(t,TJ,TJ+.2)
    if g>0:
        with at(c,CX,1510,back(g,1.5)): poly(c,[(-150,80),(-60,80),(-170,170)]); fill(c,G1,True); stroke(c,G0,9); rr(c,-430,-110,860,200,46); fill(c,G1,True); stroke(c,G0,9); poly(c,[(-146,76),(-66,76),(-70,88),(-146,88)]); fill(c,G1); text(c,LG,'YORUMLARA YAZ',-380,46,140,C1)
        for i in range(3):
            a=ph(t,TJ+.25+.13*i,TJ+.35+.13*i)
            if a>0: c.new_path(); c.arc(CX+300+44*i,1512-22*abs(math.sin(t*6-i*.7)),15,0,7); fill(c,al(A1,a))
SHOTS=[(0,v1),(T2,v2),(TB,v2b),(T3,v3),(T4,v4),(TD,v4b),(T5,v5),(TC,v5b),(T6m,v6),(TM,v6b),(T7,v7),(T8,v8),(T9,v9),(T9b,v9b),(T10,v10),(T11,v11)]; _S=None
def frame(t):
    global _S
    if _S is None: _S=surf(W,H)
    s,c=_S; f=[f for a,f in SHOTS if t>=a-1e-6][-1]; c.save(); c.new_path(); f(c,t); c.restore(); s.flush(); return finish(s)
if __name__=='__main__':
    import sys; json.dump(TL,open(f'{EP}/timeline.json','w'),ensure_ascii=False)
    print('END',END,[(round(a,1),f.__name__) for a,f in SHOTS]); I=[]
    for t in map(float,sys.argv[1].split(',')): 
        im=cv2.resize(frame(t),(324,576),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.2f}',(6,18),0,.5,(255,255,255),2); I.append(im)
    while len(I)%6: I.append(I[0]*0)
    cv2.imwrite('stills.png',np.vstack([np.hstack(I[i:i+6]) for i in range(0,len(I),6)]))
