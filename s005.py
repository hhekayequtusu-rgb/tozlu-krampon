import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,fig,SK,SFX
EP=os.path.join(HERE,'s005'); tl.GAP.update({'a1':.10,'a2':.2,'b1':.35,'b2':.2,'b3':.25,'c1':.35,'d1':.25,'d2':.25,'e1':.3,'e2':.25,'f1':.35,'q':.45,'z':.15})
TL=tl.build(EP); TL['end']=round(TL['lines']['z']['t1']+.5,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2')
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.018,x=CX): z=min(mx,fit(LG,s,w)); rise(c,LG,s,x,y,z,col,t,t0,.5,st=st); return z
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def ell(c,x,y,a,b,a0=0.,a1=2*math.pi): c.save(); c.translate(x,y); c.scale(a,b); c.arc(0,0,1,a0,a1); c.restore()
def rect(c,x,y,w,h,col,edge=None,lw=8,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); fill(c,col,True); stroke(c,edge,lw,0) if edge else c.new_path()
def tone_(c,x,y,w,h,col,p=26,r=.30): c.new_path(); c.rectangle(x,y,w,h); fill(c,dots(col,p,r))
_r=random.Random(505); SN=[(_r.uniform(-100,1180),_r.uniform(0,2000),_r.uniform(260,620),_r.uniform(0,6),_r.uniform(5,13)) for _ in range(120)]
def snow(c,t,col=C1,wind=120,n=120,box=None):
    for x,y,v,a,r in SN[:n]:
        yy=(y+v*t)%2000-40; xx=(x+wind*t*v/500+18*math.sin(a+t*2))%1280-100
        if box is None or (box[0]<xx<box[2] and box[1]<yy<box[3]): c.new_path(); c.arc(xx,yy,r,0,7); fill(c,col)
CONF=[(_r.uniform(-60,1140),_r.uniform(-1900,-40),_r.uniform(420,800),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,L2,A1,C1]),_r.uniform(16,28)) for _ in range(110)]
def conf(c,u):
    for x,y,v,a,w,col,s in CONF:
        yy=(y+v*u+1900)%2100-60
        with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
STARS=[(_r.uniform(20,1060),_r.uniform(40,900),_r.uniform(2.5,6),_r.uniform(0,6)) for _ in range(46)]
def stars(c,t,ymax=900,gap=(0,0)):
    for x,y,r,a in STARS:
        if y<ymax and not gap[0]<y<gap[1]: circ(c,x,y,r*(.75+.35*math.sin(t*2.4+a)),C2)
# ================= 1 the party on television, and an empty chair
TI=WD('a1','izlemedi')-.05; TB=WD('a1','Ama')-.1; T2=S('a2')-.15
sfx(.02,'crowd2',1.5); sfx(.05,'whoosh',.6); sfx(TI,'click',1.2); sfx(TI+.04,'zip',.8); sfx(TI+.22,'thunk',.8)
def tvset(c,x,y,sc,scr,off=0.):
    """scr(c) paints a 640x480 picture centred on 0,0; off 0..1 closes the tube"""
    with at(c,x,y,sc):
        for s in (-1,1): c.move_to(s*30,-300); c.line_to(s*190,-470); stroke(c,K,16); circ(c,s*190,-470,16,A1,K,6)
        rect(c,-420,-310,840,650,L2,K,12,46); c.save(); rr(c,-420,-310,840,650,46); c.clip(); tone_(c,-420,200,840,160,al(L0,.8),16,.32); c.restore()
        rect(c,-360,-262,640,500,K,K,10,54); c.save(); rr(c,-352,-254,624,484,48); c.clip(); c.new_path()
        if off<1:
            c.save(); c.translate(-40,-12); q=ph(off,0,.45); w=1-ph(off,.45,1.); c.scale(max(.004,w if off>.45 else 1),max(.012,1-q)); c.rectangle(-330,-260,660,520); c.clip(); c.new_path(); scr(c); fill(c,al(C1,1)) if False else None
            if off>0: c.new_path(); c.rectangle(-330,-260,660,520); fill(c,al(PAP,min(1,off*2.4)))
            c.restore()
        else: tone_(c,-360,-262,640,500,al(G1,.55),30,.28)
        c.new_path(); c.move_to(-330,-150); c.curve_to(-325,-215,-300,-236,-230,-240); stroke(c,al(C1,.45),12); c.restore()
        for i,yy in enumerate((-200,-90)): circ(c,350,yy,38,C2,K,8); c.move_to(350,yy); c.line_to(350+26*math.cos(1+i*2),yy+26*math.sin(1+i*2)); stroke(c,K,8)
        for i in range(6): c.move_to(318,20+i*30); c.line_to(384,20+i*30); stroke(c,K,9)
        for s in (-1,1): poly(c,[(s*250-30,340),(s*250+30,340),(s*300+18,420),(s*300-18,420)]); fill(c,K)
def cup(c,x,y,s):
    """a plain two-handled cup, nobody's real trophy"""
    with at(c,x,y,s):
        for k in (-1,1): c.new_path(); c.move_to(k*52,-70); c.curve_to(k*120,-80,k*110,0,k*30,10); stroke(c,K,22,keep=True); stroke(c,A1,12)
        c.new_path(); c.move_to(-64,-96); c.line_to(64,-96); c.curve_to(64,0,40,30,12,44); c.line_to(12,74); c.line_to(44,92); c.line_to(-44,92); c.line_to(-12,74); c.line_to(-12,44); c.curve_to(-40,30,-64,0,-64,-96); c.close_path(); fill(c,A1,True); stroke(c,K,8); c.move_to(-36,-74); c.curve_to(-36,-20,-24,6,-10,18); stroke(c,PAP,9)
def party(c,t):
    bg_=G2; c.rectangle(-400,-300,800,600); fill(c,bg_); rays(c,0,-40,700,16,t*.5,al(G3,.7))
    b=14*abs(math.sin(t*7)); fig(c,0,250-b,.60,'10',2.62+.1*math.sin(t*7),2.62-.1*math.sin(t*7),hair=K,col=G0,trim=C1); 
    with at(c,0,250-b,.60): text(c,LG,'10',0,130,262,C1,.5)
    cup(c,0,-126-b,.62); c.save(); c.scale(.6,.6); c.translate(-540,-900); conf(c,t+2); c.restore()
def armchair(c,x,y,sc):
    with at(c,x,y,sc):
        for s in (-1,1): rect(c,s*350-95,-60,190,520,G1,K,12,70); c.save(); rr(c,s*350-95,-60,190,520,70); c.clip(); tone_(c,s*350-95,150,190,320,al(G0,.9),18,.32); c.restore()
        c.new_path(); c.move_to(-300,460); c.line_to(-320,-190); c.curve_to(-320,-330,-230,-350,0,-350); c.curve_to(230,-350,320,-330,320,-190); c.line_to(300,460); c.close_path(); fill(c,G2,True); c.save(); c.clip(); tone_(c,-330,120,660,360,al(G0,.8),20,.32); c.rectangle(-330,-350,120,900); fill(c,dots(al(G0,.8),20,.25)); c.restore()
        c.new_path(); c.move_to(-300,460); c.line_to(-320,-190); c.curve_to(-320,-330,-230,-350,0,-350); c.curve_to(230,-350,320,-330,320,-190); c.line_to(300,460); stroke(c,K,12)
        for i in range(3): circ(c,-150+150*i,-150,15,G0); 
        poly(c,[(-210,-356),(210,-356),(196,-200),(120,-226),(40,-196),(-40,-226),(-120,-196),(-196,-226)]); fill(c,C1,True); stroke(c,K,8)
def v1(c,t):
    p=io5(ph(t,.45,1.25)); off=ph(t,TI,TI+.24); lit=1-off; z=lerp(1.72,1.,p)
    c.save(); c.translate(CX,900); c.scale(z,z); c.translate(-CX+40*(1-p),-880)
    rect(c,-600,-600,2300,3200,mix(K,L1,.35+.65*lit)); 
    for i in range(16): c.rectangle(-560+i*150,-600,70,2100); fill(c,al(L0,.35))
    rect(c,-600,1330,2300,1300,L0); c.move_to(-600,1330); c.line_to(1700,1330); stroke(c,K,12,0)
    if lit>0: poly(c,[(170,1160),(850,1160),(1500,2100),(-420,2100)]); fill(c,al(A1,.20*lit*(.85+.15*math.sin(t*23))))
    rect(c,90,1208,900,170,L1,K,12,12); circ(c,540,1290,16,A1,K,5); tvset(c,540,830,.92,lambda q:party(q,t),off); c.restore()
    armchair(c,540,lerp(2700,1660,back(ph(t,.5,1.3),.8)),.86)
    rect(c,0,0,1080,508 if False else 1,L0); s1='ZIDANE'; zz=fit(LG,s1,760)
    c.save(); z1=1+.06*(1-out3(ph(t,0,.3))); c.translate(CX,330); c.scale(z1,z1); c.new_path(); w=LG.path(c,s1,0,LG.cap*150,300,0,.5); stroke(c,K,26,keep=True); fill(c,C1); c.restore()
    if t>TB:
        a=back(ph(t,TI-.02,TI+.2),1.5)
        if t<TI: 
            q=back(ph(t,TB,TB+.22),1.5)
            with at(c,CX,1530,q): rect(c,-300,-92,600,184,C1,K,10,26); text(c,LG,'BABASI?',0,LG.cap*75,150,L1,.5,.02)
        else:
            with at(c,CX,1530,lerp(.8,1,a),-.03): rect(c,-430,-120,860,240,A1,K,12,26); text(c,LG,'BABASI İZLEMEDİ',0,LG.cap*fit(LG,'BABASI İZLEMEDİ',780)/2,fit(LG,'BABASI İZLEMEDİ',780),G0,.5)
# ================= 2 down through the years
T3=S('b1')-.2; YL=T3-.18; sfx(T2,'whoosh',.8); [sfx(T2+.2+.13*i,'tick',.6) for i in range(12)]; sfx(YL,'boom',.7); sfx(YL,'thunk',.7)
FL=460
def v2(c,t):
    p=io(ph(t,T2+.02,YL)); p=p**1.15; y=11*FL*p-470; bg(c,A1); tone_(c,0,0,1080,1920,al(A2,.6),34,.28); k=shake(t,YL,16,12,8)
    c.save(); c.translate(0,k-y+260)
    for i in range(13):
        yy=i*FL
        if yy-y+260<-FL or yy-y+260>1960: continue
        yr=1998-4*i; f=i/11; wall=mix(C1,L2,min(1,f)); 
        if yr>=1954: rect(c,150,yy,780,FL,wall,K,10); tone_(c,700,yy,230,FL,al(mix(C3,L0,f),.7),20,.30); rect(c,130,yy+FL-34,820,34,mix(C3,L0,f),K,8); z=300; text(c,LG,str(yr),CX,yy+330,z,G0 if f<.55 else C1,.5)
        else: pass
    gy=12*FL; rect(c,-50,gy,1180,1500,PAP); c.move_to(-50,gy); c.line_to(1130,gy); stroke(c,K,12,0); tone_(c,-50,gy+60,1180,1400,al(C3,.6),30,.26); c.restore()
    # the pointer that never moves, a lift running down the wall
    for x in (96,984): c.move_to(x,0); c.line_to(x,1920); stroke(c,K,10)
    for s,x in ((1,96),(-1,984)): poly(c,[(x-34*s,900),(x+70*s,960),(x-34*s,1020)]); fill(c,L1,True); stroke(c,K,8)
    rect(c,0,0,1080,470,G0); c.move_to(0,470); c.line_to(1080,470); stroke(c,C1,12,0); big(c,'44 YIL GERİYE',425,900,C1,t,T2+.06,260)
# ================= 3 Paris, minus ten
TE_=WD('b1','Eksi')-.05; T4=S('b2')-.15; sfx(T3,'whoosh',.6); [sfx(TE_-.15+.06*i,'tick',.5) for i in range(10)]; sfx(TE_+.5,'ding',.6)
def eiffel(c,x,y,h,col):
    w=h*.36; c.new_path(); c.move_to(x-w/2,y); c.curve_to(x-w*.18,y-h*.28,x-w*.07,y-h*.55,x-6,y-h); c.line_to(x+6,y-h); c.curve_to(x+w*.07,y-h*.55,x+w*.18,y-h*.28,x+w/2,y); c.line_to(x+w*.30,y); c.curve_to(x+w*.22,y-h*.13,x-w*.22,y-h*.13,x-w*.30,y); c.close_path(); fill(c,col)
    for q,b in ((.22,.36),(.46,.22)): c.rectangle(x-w*b*.62,y-h*q,w*b*1.24,h*.022); fill(c,col)
def site(c,x,y,sc,win=None,col=L2):
    """a half-built block: floors, columns, scaffold"""
    with at(c,x,y,sc):
        for f in range(4):
            yy=-f*150; n_=4 if f<3 else 2
            for i in range(4 if f<2 else 3 if f==2 else 2): rect(c,-300+i*150,yy-150,150,150,col if (i+f)%3 else mix(col,L0,.25),K,8); rect(c,-262+i*150,yy-116,74,92,(A1 if win==(f,i) else G0),K,7)
            if f>1: [(c.move_to(-300+i*150,yy-150),c.line_to(-300+i*150,yy-236),stroke(c,K,12)) for i in range(3 if f==2 else 2)]
        for i in range(5): c.move_to(-330+i*165,0); c.line_to(-330+i*165,-640); stroke(c,L3,11)
        for i in range(5): c.move_to(-345,-i*150-20); c.line_to(345,-i*150-20); stroke(c,L3,9)
        for i in range(4): c.move_to(-330+i*165,-20-i*0); c.line_to(-165+i*165,-170); stroke(c,L3,6)
def v3(c,t):
    u=t-T3; bg(c,G0); circ(c,860,640,120,C1); circ(c,815,612,110,G0); tone_(c,0,900,1080,700,al(G1,1.),30,.33); eiffel(c,700,1420,640,G3)
    _q=random.Random(4)
    for i in range(9):
        x=-60+i*135; h=_q.uniform(170,300); rect(c,x,1440-h,140,h+40,G1,K,8); poly(c,[(x-6,1440-h),(x+22,1440-h-70),(x+118,1440-h-70),(x+146,1440-h)]); fill(c,mix(G1,K,.5),True); stroke(c,K,8); rect(c,x+80,1440-h-120,26,56,L1,K,6)
        for j in range(2): rect(c,x+28+j*48,1440-h+40,30,46,A1 if (i*3+j)%4==0 else G0)
        poly(c,[(x+18,1440-h-64),(x+22,1440-h-84),(x+118,1440-h-84),(x+122,1440-h-64)]); fill(c,PAP)
    c.new_path(); c.move_to(-20,1450); c.curve_to(300,1400,700,1470,1100,1420); c.line_to(1100,1960); c.line_to(-20,1960); c.close_path(); fill(c,PAP,True); stroke(c,K,10); tone_(c,0,1560,1080,400,al(C3,.6),28,.27)
    snow(c,u+3,wind=260)
    # thermometer
    q=io(ph(t,TE_-.2,TE_+.55)); v=lerp(4,-10,q); y0=700; sc_=44; yv=lambda d:y0+(4-d)*sc_
    with at(c,230,30,1,.03*math.sin(u*3)):
        rect(c,-92,560,300,900,C1,K,12,40); rect(c,-34,620,68,740,PAP,K,9,34); circ(c,0,1370,66,L2,K,10); c.rectangle(-16,yv(v),32,1370-yv(v)); fill(c,L2)
        for d in range(4,-13,-2): c.move_to(48,yv(d)); c.line_to(48+(46 if d%10==0 else 26),yv(d)); stroke(c,K,7); text(c,J8,str(d).replace('-','−'),100,yv(d)+14,38,K) if d%10==0 else None
    if t<TE_: big(c,'PARİS',430,560,C1,t,T3-.05,260,x=CX)
    else: c.save(); c.translate(shake(t,TE_+.5,10,14,8),0); text(c,LG,f'{round(v):d}°'.replace('-','−'),CX+30,480,360,A1,.5); c.restore()
# ================= 4 Smail
TOT=WD('b2','Oteller')-.12; TPA=WD('b2','pahalı')-.02; TIN=WD('b2','O da')-.12; T5=S('b3')-.15
sfx(T4,'whoosh',.5); [sfx(T4+.25+.36*i,'step',.7,-.2+.1*i) for i in range(int((TOT-T4-.2)/.36))]; sfx(TOT,'whoosh',.6); sfx(TOT+.15,'click',.6); sfx(TPA,'stamp',.9); sfx(TIN,'whoosh',.6); sfx(TIN+.3,'cloth',.9); sfx(TIN+.6,'puff',.6)
def smail(c,x,y,sc,u,walk=1):
    b=-12*abs(math.sin(u*8.7))*walk; w=.22*math.sin(u*8.7)*walk
    with at(c,x,y+b,sc,.02*math.sin(u*8.7)):
        for s in (-1,1): c.move_to(s*60,300); c.line_to(s*66,600+36*math.sin(u*8.7)*s*walk); stroke(c,K,104,keep=True); stroke(c,G1,88); rect(c,s*66-50,590+36*math.sin(u*8.7)*s*walk,100,56,L0,K,7,16)
    fig(c,x,y+b,sc,'',.12+w,-.12+w,hair=K,col=L2,trim=L1,rot=.02*math.sin(u*8.7))
    with at(c,x,y+b,sc,.02*math.sin(u*8.7)):
        for s in (-1,1): c.move_to(s*62,340); c.line_to(s*66,596+36*math.sin(u*8.7)*s*walk); stroke(c,K,104,0,keep=True); stroke(c,G1,88,0); rect(c,s*66-54,586+36*math.sin(u*8.7)*s*walk,112,104,L0,K,8,24)
        for s,a in ((-1,.12+w),(1,-.12+w)): x0,y0=s*116+s*math.sin(a)*60,-142+math.cos(a)*60; x1,y1=s*116+s*math.sin(a)*232,-142+math.cos(a)*232; c.move_to(x0,y0); c.line_to(x1,y1); stroke(c,G0,98,0,keep=True); stroke(c,L2,84,0); c.move_to(lerp(x0,x1,.88),lerp(y0,y1,.88)); c.line_to(x1,y1); stroke(c,L1,84,0)
        c.new_path(); c.move_to(-140,150); c.line_to(140,150); c.line_to(162,352); c.line_to(-162,352); c.close_path(); fill(c,L2,True); c.save(); c.clip(); tone_(c,40,150,140,210,al(L0,.8),12,.31); c.restore(); c.new_path(); c.move_to(-140,205); c.line_to(-162,352); c.line_to(162,352); c.line_to(140,205); stroke(c,G0,7)
        rect(c,-150,150,300,40,L0,K,6,8)
        ell(c,0,-346,86,52); fill(c,G2,True); stroke(c,K,8); rect(c,-80,-334,160,30,G1,K,7,12)
        a=.12+w; hx_,hy=-116-math.sin(a)*268,-142+math.cos(a)*268
        with at(c,hx_,hy,1,-w*.6): c.new_path(); c.arc(0,14,34,math.pi,0); stroke(c,K,14); rect(c,-120,24,240,172,L3,K,10,14); rect(c,-120,70,240,16,L1); rect(c,-74,24,18,172,L1); rect(c,56,24,18,172,L1); circ(c,hx_*0-0,24,1,K)
def v4(c,t):
    u=t-T4; bg(c,G2); tone_(c,0,0,1080,1920,al(G1,.9),34,.32); circ(c,CX,1000,430,al(G3,.8))
    c.new_path(); c.rectangle(0,1560,1080,400); fill(c,PAP); c.move_to(0,1560); c.line_to(1080,1560); stroke(c,K,10,0); tone_(c,0,1640,1080,300,al(C3,.6),28,.27)
    for i in range(7): y=1580+((i*70+u*150)%430); ell(c,470 if i%2 else 610,y,26*(y/1700),12*(y/1700)); fill(c,al(C3,.9))
    smail(c,CX,1010,lerp(1.0,.92,io(ph(t,T4,TOT))),u); snow(c,u,wind=200,n=90,box=(-100,560,1200,2000))
    big(c,'SMAİL ZIDANE',400,920,C1,t,T4+.05,250); tb=WD('b2','on sekiz')-.05
    a=back(ph(t,tb,tb+.22),1.5)
    if a>0:
        with at(c,CX,490,a): rect(c,-330,-58,660,116,A1,K,9,24); text(c,J8,'18 YAŞINDA İŞÇİ',0,22,64,G0,.5)
def v4b(c,t):
    u=t-TOT; z=1+.05*u; bg(c,G0); snow(c,u,al(C1,.5),n=50); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100)
    rect(c,130,560,820,1100,L1,K,12)
    for j in range(20):
        for i in range(8): c.new_path(); c.rectangle(130+i*110+(55 if j%2 else 0)-20,560+j*55,104,49); c.save(); c.clip(); c.restore(); c.new_path()
    tone_(c,560,560,390,1100,al(L0,.7),22,.31)
    for i,(x,y) in enumerate(((210,800),(450,800),(690,800),(210,1080),(690,1080))): rect(c,x,y,180,200,A1,K,10,8); c.move_to(x+90,y); c.line_to(x+90,y+200); stroke(c,K,8); rect(c,x-12,y+200,204,22,C2,K,7)
    rect(c,430,1240,220,420,G1,K,12,10); circ(c,610,1460,14,A1,K,5); poly(c,[(380,1240),(700,1240),(740,1180),(340,1180)]); fill(c,C1,True); stroke(c,K,9)
    on=1 if t<TPA else (1 if int(u*20)%3 else .4); rect(c,210,600,660,170,K,A1 if on==1 else A2,12,24); text(c,LG,'OTEL',CX,740,160,mix(L0,A1,on),.5,.10); c.restore()
    rect(c,-10,1655,1100,300,PAP,K,10)
    if t>TPA-.08: stamp(c,CX,1130,'PAHALI',-.14,L1,1.,.01) if False else None; q=ph(t,TPA-.08,TPA+.08)
    if t>TPA-.08:
        zz=1+1.1*(1-out3(q))
        with at(c,CX,1090,zz,-.13): rect(c,-430,-150,860,300,PAP,L1,20,26); text(c,LG,'ÇOK PAHALI',0,LG.cap*fit(LG,'ÇOK PAHALI',760)/2,fit(LG,'ÇOK PAHALI',760),L1,.5)
def v4c(c,t):
    u=t-TIN; z=1.0+.035*u; bg(c,G0); c.save(); c.translate(CX,1200); c.scale(z,z); c.translate(-CX,-1200)
    # the bare brick wall with an empty window
    rect(c,-60,560,1200,900,L1)
    for j in range(17):
        for i in range(-1,9): rect(c,i*150+(75 if j%2 else 0)-30,560+j*54,142,46,mix(L2,L1,((i*7+j*5)%5)/6),None,0,5)
    tone_(c,-60,560,340,900,al(L0,.9),24,.34)
    rect(c,560,640,400,480,G0,K,16); c.save(); c.rectangle(566,646,388,468); c.clip(); circ(c,840,760,56,C1); circ(c,818,746,50,G0); snow(c,u+1,wind=-160); c.restore(); rect(c,536,1112,448,34,C2,K,9); c.new_path(); c.move_to(560,1112); c.curve_to(640,1066,860,1066,960,1112); c.close_path(); fill(c,PAP,True); stroke(c,K,7)
    snow(c,u*1.2,al(C1,.9),wind=-330,n=60,box=(-100,900,1000,1500))
    rect(c,-60,1450,1200,600,C3,K,12); tone_(c,-60,1500,1200,500,al(L1,.6),30,.30)
    for x in (70,960): rect(c,x-22,560,44,900,L3,K,9)
    # the sleeper under his coat, cap on
    br=6*math.sin(u*2.6); rect(c,150,1400,800,64,L3,K,10,8)
    c.new_path(); c.move_to(330,1402); c.curve_to(340,1290-br,430,1230-br,560,1262-br); c.curve_to(700,1230-br,800,1290,930,1330); c.line_to(940,1402); c.close_path(); fill(c,G2,True); c.save(); c.clip(); tone_(c,330,1310,640,120,al(G0,.9),18,.34); [(c.new_path(),c.move_to(470+i*120,1230),c.curve_to(500+i*120,1310,460+i*120,1360,490+i*120,1410),stroke(c,al(G0,.7),7)) for i in range(4)]; c.restore(); c.new_path(); c.move_to(330,1402); c.curve_to(340,1290-br,430,1230-br,560,1262-br); c.curve_to(700,1230-br,800,1290,930,1330); c.line_to(940,1402); stroke(c,K,11)
    rect(c,180,1326,190,78,L3,K,9,14); circ(c,300,1322,66,SK,K,9); c.new_path(); c.arc(300,1322,70,math.pi*.75,math.pi*1.95); c.close_path(); fill(c,G1,True); stroke(c,K,9)
    for i in range(3):
        p=(u*.55+i/3)%1.; circ(c,390+90*p,1290-190*p,12+30*p,al(C1,.6*(1-p)))
    c.restore(); rect(c,0,0,1080,540,G0); c.move_to(0,540); c.line_to(1080,540); stroke(c,C1,12,0); big(c,'İNŞAATTA UYUDU',470,940,A1,t,TIN+.1,300); 
# ================= 5 supper
TC1=WD('b3','İki')-.05; TC2=WD('b3','biraz')-.03; TC3=WD('b3','bir muz')-.03; T6=S('c1')-.2
sfx(T5,'whoosh',.5); sfx(TC1,'pop',.8,-.3); sfx(TC1+.16,'pop',.8,-.1); sfx(TC2,'thunk',.7,.2); sfx(TC3,'pop',.9)
def v5(c,t):
    u=t-T5; bg(c,L2)
    for i in range(6): rect(c,i*190-30,0,184,1920,mix(L2,L1,.25*(i%3)),L0,7); [(c.new_path(),c.move_to(i*190+30+k*50,0),c.curve_to(i*190+60+k*50,600,i*190+k*50,1200,i*190+40+k*50,1920),stroke(c,al(L0,.35),4)) for k in range(3)]
    with at(c,CX,1040,1+.03*u,-.06):
        rect(c,-450,-420,900,860,al(K,.4)); rect(c,-470,-440,900,860,PAP,K,8); text(c,LG,'1954',400,-300,120,G0,1.); c.rectangle(-420,-280,800,8); fill(c,G0)
        for k in range(3):
            for i in range(14): c.rectangle(-420+k*280,-250+i*46,(240,250,226,248)[(i+k)%4] if i%7!=6 else 130,13); fill(c,al(C3,.75))
    def item(t0,x,y,rot,draw):
        a=back(ph(t,t0,t0+.24),1.7)
        if a>0:
            with at(c,x,y,a,rot): draw()
    def cheese():
        poly(c,[(-150,90),(150,90),(20,-150)]); fill(c,al(K,.35)); poly(c,[(-160,76),(140,76),(-10,-164)]); fill(c,PAP,True); stroke(c,K,12); poly(c,[(-160,76),(140,76),(124,50),(-144,50)]); fill(c,C3,True); stroke(c,K,7); poly(c,[(-70,20),(52,20),(-10,-92)]); fill(c,A1,True); stroke(c,K,7)
    def bread():
        rr(c,-196,-96,420,220,90); fill(c,al(K,.35)); c.new_path(); c.move_to(-210,20); c.curve_to(-220,-120,-60,-130,60,-120); c.curve_to(200,-110,230,-50,216,30); c.curve_to(200,110,60,104,-60,104); c.curve_to(-160,104,-206,90,-210,20); c.close_path(); fill(c,L3,True); stroke(c,K,12)
        for i in range(3): c.move_to(-110+i*100,-78); c.curve_to(-70+i*100,-40,-60+i*100,10,-90+i*100,60); stroke(c,C1,18)
        ell(c,196,-6,34,84); fill(c,C1,True); stroke(c,K,10)
    def muz():
        P=lambda dx,dy:(c.new_path(),c.move_to(-250+dx,-60+dy),c.curve_to(-150+dx,90+dy,130+dx,110+dy,250+dx,-70+dy),c.line_to(282+dx,-50+dy),c.curve_to(220+dx,200+dy,-200+dx,210+dy,-290+dx,-30+dy),c.close_path())
        P(12,18); fill(c,al(K,.35)); P(0,0); fill(c,A1,True); stroke(c,K,12); c.new_path(); c.move_to(-240,10); c.curve_to(-130,140,130,150,246,-10); stroke(c,A2,12); poly(c,[(236,-72),(262,-120),(296,-106),(284,-46)]); fill(c,L1,True); stroke(c,K,9); circ(c,-272,-40,20,L0)
    item(TC1,250,880,-.18,cheese); item(TC1+.16,460,985,.22,cheese); item(TC2,760,860,.12,bread); item(TC3,520,1290,-.04,muz)
    rect(c,0,0,1080,470,L0); c.move_to(0,470); c.line_to(1080,470); stroke(c,C1,12,0)
    if t<TC1: big(c,'AKŞAM YEMEĞİ',415,900,C1,t,T5+.04,250)
    else: s_,t0=[(a,b) for a,b in (('2 PARÇA PEYNİR',TC1),('BİRAZ EKMEK',TC2),('1 MUZ',TC3)) if t>=b][-1]; big(c,s_,415,900,A1,t,t0,250,st=.008)
# ================= 6 a stadium grows next door
TR0=WD('c1','yakın')-.25; TSF=WD('c1','Stad dö')-.05; T7=S('d1')-.2
sfx(T6,'whoosh',.5); [sfx(T6+.1+.1*i,'tick',.4) for i in range(int((TR0-T6)/.1))]; sfx(TR0,'creak',.9); sfx(TR0+.1,'slide',.8); sfx(TSF,'boom',.8); sfx(TSF+.03,'stamp',.6); sfx(TSF+.1,'crowd2',.6)
def stadium(c,x,y,sc,p,t):
    """an invented bowl with a floating ring roof; p 0..1 it comes out of the ground"""
    with at(c,x,y,sc):
        c.save(); c.rectangle(-700,-900,1400,900+150); c.clip(); c.translate(0,520*(1-p))
        ell(c,0,0,520,140); fill(c,G1,True); stroke(c,K,12)
        c.new_path(); c.move_to(-520,0); c.line_to(-470,-190); c.line_to(470,-190); c.line_to(520,0); c.curve_to(420,186,-420,186,-520,0); c.close_path(); fill(c,C2,True); c.save(); c.clip(); tone_(c,120,-200,420,400,al(C3,1),20,.33); [(rect(c,-500+i*78,-160+0,40,330,G0,None,0)) for i in range(13)]; c.restore(); c.new_path(); c.move_to(-520,0); c.line_to(-470,-190); c.line_to(470,-190); c.line_to(520,0); c.curve_to(420,186,-420,186,-520,0); c.close_path(); stroke(c,K,12)
        ell(c,0,-190,470,112); fill(c,L1,True); stroke(c,K,10); ell(c,0,-176,300,58); fill(c,G3,True); stroke(c,C1,7)
        r=ph(p,.55,1.); lift=-150*back(r,1.3) if r>0 else 0
        if r>0:
            for i in range(14):
                a=i*2*math.pi/14+.2; X,Y=520*math.cos(a),130*math.sin(a); c.move_to(X*.92,Y*.92-180); c.line_to(X,Y-190+lift-70*r); stroke(c,K,12,keep=True); stroke(c,C1,5)
            c.new_path(); ell(c,0,-190+lift,560,142); c.new_sub_path(); ell(c,0,-190+lift,300,66,0,2*math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); fill(c,C1,True); c.set_fill_rule(cairo.FILL_RULE_WINDING); stroke(c,K,12)
        c.restore()
def v6(c,t):
    u=t-T6; yp=io(ph(t,T6+.1,TR0+.7)); p=io(ph(t,TR0,TSF)); day=yp; k=shake(t,TSF,18,12,7)+(4*math.sin(t*70) if TR0<t<TSF else 0)
    sky=mix(G0,A1,day); bg(c,sky); c.save(); c.translate(k,k*.5); circ(c,lerp(200,860,yp),lerp(760,620,yp),110,mix(C1,PAP,day)); 
    for i in range(5): x=(i*300+u*50)%1400-200; c.new_path(); ell(c,x,760+60*(i%3),110,30); fill(c,al(C1,.5*day))
    rect(c,-40,1240,1160,800,mix(G1,G2,day)); c.move_to(-40,1240); c.line_to(1120,1240); stroke(c,K,12,0); tone_(c,-40,1330,1160,700,al(G0,.5),30,.30)
    stadium(c,650,1180,.74,p,t); 
    if 0<p<1:
        for i in range(9): q=(u*1.6+i/9)%1.; circ(c,300+i*90,1290-60*q,20+50*q,al(C2,.8*(1-q)))
    rect(c,-40,1290 if p<1 else 1290,1160,800,mix(G1,G2,day)); tone_(c,-40,1330,1160,700,al(G0,.5),30,.30); site(c,235,1540,.60,(0,2)); 
    c.restore()
    yr=round(lerp(1954,1998,yp)); w=300; rect(c,CX-250,1330+0,500,210,K,C1,9,18) if False else None
    if t<TSF: rect(c,0,0,1080,1,K); text(c,LG,str(yr),CX,500,400,C1 if day<.5 else G0,.5)
    else: big(c,'STADE DE FRANCE',470,940,G0,t,TSF,300,st=.006)
    a=back(ph(t,WD('c1','inşaat')-.05,WD('c1','inşaat')+.2),1.5)
    if a>0:
        with at(c,745,1480,a): rect(c,-250,-62,480,124,C1,K,8,20); text(c,J8,'O İNŞAAT',0,22,62,L1,.5); poly(c,[(-250,-26),(-306,0),(-250,26)]); fill(c,C1,True); c.new_path(); c.move_to(-250,-26); c.line_to(-306,0); c.line_to(-250,26); stroke(c,K,8)
# ================= 7 the ticket
TFI=WD('d1','Final')-.05; TRK=WD('d1','Rakip')-.08; TBR=WD('d1','Brezilya')-.03; T8=S('d2')-.18
sfx(T7,'paper',1.); sfx(TFI,'stamp',.8); sfx(TRK,'crowd2',.8); sfx(TBR,'flip',.8); sfx(T8-.18,'rip',.9)
def v7(c,t):
    u=t-T7; bg(c,G2); rays(c,CX,1000,1800,18,.05*u,al(G1,.6)); p=back(ph(t,T7-.05,T7+.35),1.); tear=in3(ph(t,T8-.22,T8+.05))
    def face():
        rect(c,-440,-620,880,1240,PAP,K,12,30); rect(c,-440,-620,880,250,L2,K,10,30); text(c,LG,'FİNAL',0,-425,220,C1,.5,.08)
        text(c,LG,'1998',0,-60,400,G0,.5); rect(c,-370,-20,740,8,L2); 
        rect(c,-370,40,740,170,G0,K,8,16); text(c,LG,'FRANSA',0,40+85+LG.cap*70,140,C1,.5,.03)
        n_,f=flip(t,TBR,.26); plate(c,-370,240,740,170,'BREZİLYA' if n_ else 'RAKİP ?',f,A1 if n_ else C2,G0,size=140); 
        for i in range(24): x=-380+i*13+(i%3)*4; c.rectangle(-330+i*28,470,(9,16,6,20)[i%4],100); fill(c,K)
    for s in (-1,1):
        with at(c,CX+s*260*tear,lerp(2700,1030,p)+tear*220,1,-.05+s*.28*tear):
            c.save(); c.new_path(); Z=[((8 if i%2 else -8),-640+i*32) for i in range(41)]; poly(c,Z+[(s*700,640),(s*700,-640)]); c.clip(); face(); c.restore()
    if t>TFI:
        q=ph(t,TFI,TFI+.16)
        with at(c,CX,1530,1): big(c,'İŞTE O STATTA!',330-1530,620,A1,t,WD('d1','işte')-.05,190,x=0)
# ================= 8 the header
TAM=WD('d2','Ama')-.12; TG1=WD('d2','iki golü')+.02; TG2=WD('d2','kafayla')+.10; TMID=(TG1+TG2)/2+.12; T9=S('e1')-.3
TZY=WD('d2','zayıf')-.03
sfx(T8,'whoosh',.5); sfx(TZY,'stamp',1.); sfx(TAM,'whoosh',.8); sfx(TG1-.02,'kick',1.1); sfx(TG1+.20,'net',1.); sfx(TG1+.2,'crowd',.8); sfx(TG2-.02,'kick',1.2); sfx(TG2+.20,'net',1.1); sfx(TG2+.22,'boom',.8); sfx(TG2+.24,'crowd',1.2)
def v8(c,t):
    u=t-T8; bg(c,C2); tone_(c,0,0,1080,1920,al(C3,.8),36,.28); p=back(ph(t,T8-.05,T8+.25),1.2)
    with at(c,CX,lerp(2600,1010,p),1,.03):
        rect(c,-410,-590,850,1190,al(K,.35),None,0,16); rect(c,-430,-610,850,1190,PAP,G0,14,16); rect(c,-390,-570,770,170,G1,K,8,10); text(c,LG,'ZIDANE KARNESİ',0,-485+LG.cap*fit(LG,'ZIDANE KARNESİ',680)/2,fit(LG,'ZIDANE KARNESİ',680),C1,.5)
        # a ball drops on a head and rolls off
        k=0; c.save(); c.rectangle(-430,-400,850,700); c.clip(); fig(c,0,260,.92,'10',.35,-.35,hair=K,col=G1,trim=C1); 
        with at(c,0,260,.92): text(c,LG,'10',0,130,262,C1,.5)
        c.restore(); rect(c,-390,300,770,250,C1,K,9,12); text(c,J8,'KAFA VURUŞU',0,372,62,G0,.5,.02); c.rectangle(-330,398,650,6); fill(c,C3)
        if t<TZY: [circ(c,-120+120*i,470,34,C2,K,7) for i in range(3)]
        else: z=1+1.2*(1-out3(ph(t,TZY,TZY+.14))); text(c,LG,'ZAYIF',0,470+LG.cap*70*z,150*z,L1,.5,.05)
        q=ph(u,.12,.42); 
        if u>.12:
            v=u-.42
            if v<0: x,y=lerp(330,30,q),lerp(-330,-150,q**2)
            else: x,y=30-330*v,-150-260*v+900*v*v
            if y<250: ballq(c,x,y,54,u*6)
def v8b(c,t):
    one=t<TMID; tg=TG1 if one else TG2; sd=1 if one else -1; u=t-tg; bg(c,G0); k=shake(t,tg+.2,16,13,7); slow=ph(t,tg-.45,tg)
    c.save(); c.translate(CX+k,1000+k*.6); z=1.0+.05*slow+.04*math.exp(-6*max(0,u))*(u>0); c.scale(z*sd,z); c.translate(-CX,-1000)
    for i,(x,y,r,a) in enumerate([(a_%1180-50,620+(i_*53)%260,15,i_) for i_,a_ in enumerate(range(0,9000,83))]):
        yy=y-(16*abs(math.sin(t*9+a)) if u>.2 else 3*math.sin(t*3+a)); circ(c,x,yy,r,mix((C2,L2,G3,A1)[i%4],G0,.45 if u<.2 else .1))
    rect(c,-200,890,1500,90,L1,K,9); rect(c,-200,980,1500,1300,G2); [(c.new_path(),poly(c,[(CX+(i*2-9)*70,980),(CX+(i*2-8)*70,980),(CX+(i*2-8)*260,2200),(CX+(i*2-9)*260,2200)]),fill(c,G3)) for i in range(9)]
    # goal
    gx0,gx1,gy0,gy1=170,910,680,1120; hit=(300,1010); c.save(); c.rectangle(gx0,gy0,gx1-gx0,gy1-gy0); c.clip(); net(c,gx0,gy0,gx1,gy1,44,[(hit[0],hit[1],-1.0*math.exp(-3.5*max(0,u-.2))*math.cos(12*(u-.2)),90)] if u>.2 else [],C1,4); c.restore()
    c.new_path(); c.move_to(gx0,gy1); c.line_to(gx0,gy0); c.line_to(gx1,gy0); c.line_to(gx1,gy1); stroke(c,K,34,keep=True); stroke(c,C1,22)
    # leap: seen from behind
    j=math.sin(math.pi*cl(ph(t,tg-.5,tg+.55))) ; sc=1.02; y=1560-300*j; nod=.10*ph(t,tg-.2,tg-.03)-.30*ph(t,tg-.03,tg+.06)*(1-ph(t,tg+.2,tg+.5)); hx_,hy=CX+10,y-304*sc
    c.new_path(); ell(c,CX,1840,230-70*j,34); fill(c,al(K,.45))
    bh=(hx_+30,hy-104)
    if u<0: q=ph(t,tg-.62,tg); bx,by,br=lerp(1300,bh[0],q),bh[1]-420*(1-q)*1.0-190*math.sin(math.pi*q)*(1-q)+0,lerp(60,56,q)
    elif u<.2: q=u/.2; bx,by,br=lerp(bh[0],hit[0],q),lerp(bh[1],hit[1],q**1.1),lerp(56,30,q)
    else: v=min(u-.2,.45); bx,by,br=hit[0]+30*v,min(hit[1]+500*v*v,gy1-26),30
    back_=u>=.0
    if back_: ballq(c,bx,by,br,t*14)
    if 0<=u<.3: [(c.new_path(),c.move_to(lerp(bh[0],bx,.25)+i*16,lerp(bh[1],by,.25)+i*10),c.line_to(bx+i*8,by+i*6),stroke(c,al(C1,.8*(1-u/.3)),8)) for i in (-1,0,1)]
    # Zidane, the number is painted un-mirrored
    with at(c,CX,y,sc,nod): pass
    fig(c,CX,y,sc,'',.9+.5*j,-.9-.5*j if False else .9+.5*j,hair=K,col=G1,trim=C1,rot=nod)
    with at(c,CX,y,sc,nod): c.scale(sd,1); text(c,LG,'10',0,130,262,C1,.5)
    if not back_: ballq(c,bx,by,br,t*10)
    burst(c,bh[0],bh[1]+30,t,tg,60,220,14,A1,12,.25); c.restore()
    rect(c,0,0,1080,1,K); n_='1' if one else '2'
    if u>.2:
        zz=1+.5*(1-out3(ph(u,.2,.36))); s_='1. KAFA GOLÜ' if one else '2. KAFA GOLÜ'; z0=fit(LG,s_,900)
        with at(c,CX,400,zz): c.new_path(); LG.path(c,s_,0,LG.cap*z0/2,z0,0,.5); stroke(c,K,24,keep=True); fill(c,A1 if one else C1)
    elif one: big(c,'AMA O GECE…',480,820,C1,t,TAM+.05,260)
    if not one and u>.25: conf(c,u-.25+2.6) if False else [None]
# ================= 9 the garden
TKU=WD('e1','Kucağında')-.1; T10=S('e2')-.15
sfx(T9,'whoosh',.4); sfx(TKU,'cloth',.7); sfx(TKU+.1,'ding',.3)
def house(c,x,y,w,h,wall,roof,t,seed,lit=True):
    rect(c,x,y-h,w,h,wall,K,9); poly(c,[(x-30,y-h),(x+w/2,y-h-w*.42),(x+w+30,y-h)]); fill(c,roof,True); stroke(c,K,9)
    for i in range(2):
        f=.55+.45*math.sin(t*(7+i*3)+seed)*math.sin(t*11.3+seed*2); rect(c,x+w*.16+i*w*.40,y-h*.72,w*.27,h*.34,mix(A2,PAP,f) if lit else G0,K,8); c.move_to(x+w*.295+i*w*.40,y-h*.72); c.line_to(x+w*.295+i*w*.40,y-h*.38); stroke(c,K,6)
def tree(c,x,y,sc,t):
    with at(c,x,y,sc,.012*math.sin(t*1.3)):
        c.new_path(); c.move_to(-44,0); c.curve_to(-20,-160,-30,-300,-24,-420); c.line_to(30,-420); c.curve_to(26,-280,24,-140,56,0); c.close_path(); fill(c,L0,True); stroke(c,K,9)
        for a,b,r in ((-130,-450,130),(120,-460,140),(0,-590,170),(-20,-430,130)): circ(c,a,b,r,G1,K,9)
        for a,b,r in ((-130,-450,124),(120,-460,134),(0,-590,164),(-20,-430,134)): circ(c,a,b,r,G1)
        for a,b,r in ((-110,-430,90),(140,-430,96),(20,-560,120)): c.new_path(); c.arc(a,b,r,0,7); fill(c,dots(al(G2,.95),24,.33))
def babyq(c,x,y,sc,t,rot=0.,big_=False):
    """wrapped baby, face turned away into the blanket"""
    with at(c,x,y,sc,rot):
        c.new_path(); c.move_to(-60,-92); c.curve_to(60,-120,250,-70,300,10); c.curve_to(310,80,200,112,60,108); c.curve_to(-60,106,-120,60,-124,0); c.curve_to(-120,-56,-100,-84,-60,-92); c.close_path(); fill(c,PAP,True); c.save(); c.clip(); tone_(c,-140,20,480,100,al(C3,.9),16,.33); c.restore(); c.new_path(); c.move_to(-60,-92); c.curve_to(60,-120,250,-70,300,10); c.curve_to(310,80,200,112,60,108); c.curve_to(-60,106,-120,60,-124,0); c.curve_to(-120,-56,-100,-84,-60,-92); c.close_path(); stroke(c,K,9)
        for i in range(3): c.new_path(); c.move_to(60+i*70,-98+i*14); c.curve_to(30+i*70,-30,40+i*70,40,80+i*66,104-i*10); stroke(c,al(C3,1),6)
        circ(c,-96,-12,78,SK,K,9)
        c.new_path(); c.arc(-96,-12,82,math.pi*.60,math.pi*1.46); c.close_path(); fill(c,A1,True); stroke(c,K,9); c.new_path(); c.move_to(-96+82*math.cos(math.pi*.60),-12+82*math.sin(math.pi*.60)); c.line_to(-96+82*math.cos(math.pi*1.46),-12+82*math.sin(math.pi*1.46)); stroke(c,K,40,keep=True); stroke(c,C1,26); circ(c,-190,-14,24,C1,K,7)
        c.new_path(); c.arc(-66,-34,17,.35,math.pi-.1); stroke(c,K,7); circ(c,-52,14,13,al(L2,.55)); circ(c,-34,-88,13,SK,K,7)
        c.new_path(); c.move_to(-34,-86); c.curve_to(-8,-40,-14,50,-52,96); c.curve_to(10,116,60,110,70,104); c.curve_to(96,20,70,-70,40,-104); c.close_path(); fill(c,PAP,True); stroke(c,K,8)
def grandpa(c,x,y,sc,t,rot=0.):
    """from behind on a garden chair, the child asleep over his shoulder"""
    with at(c,x,y,sc,rot):
        for s in (-1,1): c.move_to(s*150,190); c.line_to(s*176,390); stroke(c,K,30)
        fig(c,0,0,1.,'',.38,.38,hair=C2,col=L3,trim=L1,seat=True)
        b=3*math.sin(t*2.6); q=lambda:(c.new_path(),c.move_to(-176,-150),c.curve_to(-150,-196,-60,-200,-34,-150),c.curve_to(-20,-90,-24,-30,-40,20),c.line_to(-168,20),c.curve_to(-180,-40,-186,-100,-176,-150),c.close_path())
        q(); fill(c,G1,True); c.save(); c.clip(); [rect(c,-200,-136+i*52,200,20,C1) for i in range(4)]; c.restore(); q(); stroke(c,K,9)
        for s in (-1,1): circ(c,-106+s*58,-206+b,15,SK,K,6)
        circ(c,-106,-216+b,60,A1,K,9); c.save(); c.arc(-106,-216+b,56,0,7); c.clip(); tone_(c,-100,-290+b,70,160,al(A2,.9),12,.33); [(c.new_path(),c.arc(-106,-216+b-0,r_,0,7),stroke(c,al(A2,.9),5)) for r_ in (20,38)]; c.restore(); c.new_path(); circ(c,-106,-276+b,20,C1,K,7)
        rect(c,-190,60,380,210,C1,K,12,20); [(c.move_to(-130+i*65,68),c.line_to(-130+i*65,262),stroke(c,K,11)) for i in range(5)]; rect(c,-210,262,420,42,C1,K,11,12)
def v9(c,t):
    u=t-T9; z=lerp(1.0,1.16,io(ph(t,TKU-.2,T10))); bg(c,G0); stars(c,t,900,(170,580)); circ(c,830,700,90,C1); circ(c,800,680,82,G0)
    c.save(); c.translate(CX,1300); c.scale(z,z); c.translate(-CX,-1300)
    house(c,-60,1240,330,280,L1,G1,t,1); house(c,360,1240,300,240,C3,L1,t,4); house(c,770,1240,360,300,L2,G1,t,7); 
    rect(c,-200,1235,1500,900,G2); tone_(c,-200,1300,1500,800,al(G1,.9),30,.33)
    for i in range(15): rect(c,-180+i*100,1150,62,140,C2,K,7,8)
    rect(c,-200,1190,1500,24,C2,K,7); tree(c,150,1500,.92,t)
    # the grandfather on a garden chair, from behind; the child's cap looks past his elbow
    grandpa(c,600,1490,.98,t,.012*math.sin(u*2.1))
    c.restore(); 
    if t<TKU: big(c,'BABASI NEREDE?' if t<WD('e1','O, evinin')-.05 else 'EVİNİN BAHÇESİNDE',420,940,C1,t,T9+.1 if t<WD('e1','O, evinin')-.05 else WD('e1','O, evinin')-.05,240)
    else: big(c,'KUCAĞINDA',360,760,C1,t,TKU,190); big(c,'ZIDANE’IN OĞLU',540,860,A1,t,WD('e1','iki aylık')-.3,220)
# ================= 10 three times the door flies open
T11=S('f1')-.2; TU=WD('e2','üç')-.1; _sp=(T11-.45-TU)/3; TD=[TU+_sp*i for i in range(3)]
sfx(T10,'whoosh',.4); [(sfx(x,'thunk',.8,.3),sfx(x+.04,'crowd2',.6+.15*i,.3),sfx(x+.1,'pop',.8)) for i,x in enumerate(TD)]
def v10(c,t):
    n=sum(t>=x for x in TD); u=t-TD[n-1] if n else -1; op=back(ph(u,0,.14),1.3)*(1-.75*ph(u,_sp-.16,_sp)*(n<3)) if n else 0; bg(c,G1); stars(c,t,520)
    rect(c,250,600,900,1000,L1,K,14); [(c.new_path(),c.move_to(250,640+i*62),c.line_to(1150,640+i*62),stroke(c,al(L0,.6),6)) for i in range(16)]; poly(c,[(180,620),(1150,430),(1150,620)]) if False else None; rect(c,200,560,960,70,G0,K,10)
    dx,dy,dw,dh=520,780,380,790; rect(c,dx-26,dy-26,dw+52,dh+30,C2,K,10); rect(c,dx,dy,dw,dh,mix(G0,A1,min(1,op)),K,9)
    rect(c,-40,1590,1180,500,G2); c.move_to(-40,1590); c.line_to(1140,1590); stroke(c,K,10,0); tone_(c,-40,1590,1180,400,al(G0,.7),30,.32)
    if op>0.02:
        poly(c,[(dx,1590),(dx+dw,1590),(dx+dw+60,1990),(dx-420,1990)]); fill(c,al(A1,.55*min(1,op))); b=-26*abs(math.sin(u*12)); c.save(); c.rectangle(dx-10,dy,dw+400,dh+300); 
        c.clip(); s_=.80; fig(c,dx+dw/2+(1-min(1,op))*260,1140+b,s_,'',2.5+.2*math.sin(u*14),2.5-.2*math.sin(u*14),hair=K,col=G0,trim=G0) ; c.restore()
        w=dw*(1-.82*min(1,op)); poly(c,[(dx+dw,dy),(dx+dw+(dw-w)*.45,dy-40),(dx+dw+(dw-w)*.45,dy+dh+50),(dx+dw,dy+dh)]); fill(c,L2,True); stroke(c,K,10)
    else: rect(c,dx,dy,dw,dh,L2,K,9); [rect(c,dx+50,dy+60+i*370,dw-100,290,L1,K,7) for i in range(2)]; circ(c,dx+46,dy+410,18,A1,K,6)
    grandpa(c,225,1440,.66,t,.012*math.sin(t*2))
    if n:
        q=back(ph(u,.04,.22),1.8)
        for i in range(3):
            on=i<n; circ(c,270+i*270,330,104,mix(G0,G1,.3),C1 if on else G3,8)
            if on: ballq(c,270+i*270,330,92*(back(ph(t,TD[i]+.04,TD[i]+.24),1.8)),t*2)
        with at(c,330,890,q,-.09): rect(c,-240,-130,480,260,C1,K,12,60); poly(c,[(150,122),(280,190),(210,60)]); fill(c,C1,True); c.new_path(); c.move_to(150,128); c.line_to(280,190); c.line_to(234,70); stroke(c,K,12); text(c,LG,'GOL!',0,LG.cap*110,220,L2,.5)
    else: [circ(c,270+i*270,330,104,mix(G0,G1,.3),G3,8) for i in range(3)]
# ================= 11 the whisper
TAH=WD('f1','Ah')-.08; TS2=WD('f1','baban, senin')+.30; T12=S('q')-.25
sfx(T11,'cloth',.5); sfx(TAH,'ding',.35)
def v11(c,t):
    u=t-T11; bg(c,L0); circ(c,CX,1130,620,L1); c.new_path(); c.arc(CX,1130,620,0,7); fill(c,dots(al(L2,.65),30,.30)); r=.035*math.sin(u*1.9); z=1.02+.03*u
    for x,y,s,a in STARS[:16]:
        if y<520 : circ(c,x,y*.35+30,s,A1)
    with at(c,CX,1240,z,r):
        # chest and arms in a wool cardigan
        c.new_path(); c.move_to(-620,800); c.curve_to(-600,100,-420,-170,-150,-250); c.line_to(190,-250); c.curve_to(450,-170,600,100,620,800); c.close_path(); fill(c,G2,True); stroke(c,K,14); [(c.new_path(),c.move_to(-420+i*95,-150-(40 if 1<i<8 else -60)),c.line_to(-440+i*98,800),stroke(c,al(G1,1),13)) for i in range(10)]; poly(c,[(-120,-250),(160,-250),(20,-30)]); fill(c,C1,True); stroke(c,K,11)
        with at(c,-30,40,1.75,-.10): babyq(c,-20,0,1.,t)
        # forearm under, hand on the blanket
        c.new_path(); c.move_to(-470,150); c.curve_to(-300,330,120,330,400,170); stroke(c,K,196,keep=True); stroke(c,G3,172); 
        for i in range(9): p=i/8; X=lerp(-440,360,p); c.move_to(X,190+110*math.sin(math.pi*p)-50); c.line_to(X+14,190+110*math.sin(math.pi*p)+60); stroke(c,al(G2,.9),10)
        c.new_path(); c.move_to(400,170); c.line_to(436,146); stroke(c,K,150,keep=True); stroke(c,C1,128)
        with at(c,440,70+4*math.sin(u*3.8),1,-.5):
            for k in range(4): rr(c,-190+k*4,-74+k*42,210,46,23); fill(c,SK,True); stroke(c,K,9)
            rr(c,-60,-86,170,196,60); fill(c,SK,True); stroke(c,K,10); c.rectangle(-50,-60,40,150); fill(c,SK)
    # the line itself
    if t<TAH: big(c,'VE FISILDADI…',430,820,C1,t,WD('f1','fısıldadı')-.1,230)
    rect(c,0,0,1080,1,L0)
    if t>=TAH: big(c,'“AH, SENİN BABAN…',430,920,C1,t,TAH,250,st=.03)
    if t>=TS2: big(c,'SENİN BABAN…”',640,760,A1,t,TS2,230,st=.03)
# ================= 12 question on a scale, then tomorrow
TM_=WD('q','maçı mı')-.08; TBB=WD('q','bebeğe')-.08; TJ=WD('q','Yorumlara')-.1; TZ=S('z')-.1; TDR=WD('z','Drogba')-.05
sfx(T12,'whoosh',.6); sfx(TM_,'thunk',.7,-.3); sfx(TBB,'thunk',.7,.3); sfx(TJ,'pop',.7); sfx(TZ,'cloth',.8); sfx(TDR,'thunk',.9); sfx(TDR+.03,'boom',.5)
def v12(c,t):
    u=t-T12; bg(c,C1); tone_(c,0,0,1080,1920,al(C2,1.),34,.33); circ(c,CX,960,400,A1); a=-.17*back(ph(t,TM_,TM_+.35),2.)+.34*back(ph(t,TBB,TBB+.4),2.)
    if t>TBB+.4: a=.17*math.cos((t-TBB-.4)*2.6)
    c.new_path(); poly(c,[(CX-26,860),(CX+26,860),(CX+40,1290),(CX-40,1290)]); fill(c,G1,True); stroke(c,K,11); rect(c,CX-170,1270,340,46,G0,K,10,16)
    R=315; ends=[(CX+s*R*math.cos(a),850+s*R*math.sin(a)) for s in (-1,1)]; c.new_path(); c.move_to(*ends[0]); c.line_to(*ends[1]); stroke(c,K,44,keep=True); stroke(c,L2,24); circ(c,CX,850,42,A2,K,10)
    for i,(x,y) in enumerate(ends):
        for s in (-1,1): c.move_to(x,y); c.line_to(x+s*160,y+300); stroke(c,K,8)
        q=back(ph(t,(TM_,TBB)[i]-.05,(TM_,TBB)[i]+.18),1.6)
        if q>0:
            if i==0: tvset(c,x,y+185-0,.30*q,lambda k:(k.rectangle(-400,-300,800,600),fill(k,G2),ballq(k,60*math.sin(t*5),40-120*abs(math.sin(t*6)),130,t*4)))
            else: babyq(c,x-36,y+226,.62*q,t)
        c.new_path(); c.move_to(x-190,y+300); c.curve_to(x-150,y+386,x+150,y+386,x+190,y+300); c.close_path(); fill(c,G1,True); stroke(c,K,11)
    if t<TBB: big(c,'MAÇ MI?',470,860,G0,t,TM_,320)
    else: z=fit(LG,'MAÇ MI, BEBEK Mİ?',930); text(c,LG,'MAÇ MI,',75,440,z,G0); rise(c,LG,'BEBEK Mİ?',1005,440,z,L1,t,TBB,1.,st=.01)
    if t<TM_: big(c,'SEN OLSAN?',470,860,G0,t,T12+.05,300)
    g=back(ph(t,TJ,TJ+.2),1.4)
    if g>0 and t<TZ+.15:
        with at(c,CX,1440,g): rect(c,-390,-74,780,148,L1,K,9,40); text(c,LG,'YORUMLARA YAZ',0,LG.cap*58,116,C1,.5,.01)
    o=back(ph(t,TZ-.04,TZ+.24),1.1)
    if o>0:
        with at(c,CX,1345,1,.012*math.sin(t*5)):            # a pennant dropped across the picture
            c.scale(o,1); poly(c,[(-480,0),(480,0),(430,94),(480,188),(-480,188),(-430,94)]); fill(c,G1,True); stroke(c,K,11); text(c,LG,'YARIN',-400,94+LG.cap*52,104,C1); n_,f=flip(t,TDR,.2)
            c.save(); c.translate(130,94); c.scale(1,max(.02,f)); text(c,LG,'DROGBA' if n_ else '?',0,LG.cap*82,164,A1,.5,.02); c.restore()
    F.abone(c,t,T12+.35,y=1604)
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T4,v4),(TOT,v4b),(TIN,v4c),(T5,v5),(T6,v6),(T7,v7),(T8,v8),(TAM,v8b),(T9,v9),(T10,v10),(T11,v11),(T12,v12)]; _S=None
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
