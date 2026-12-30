import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,SFX
EP=os.path.join(HERE,'s007'); tl.GAP.update({'a1':0.,'a2':.04,'a3':.06,'a4':.06,'a5':.1,'b1':.1,'b2':.1,'c1':.1,'c2':.06,'d1':.1,'d2':.1,'q':.1,'z':.1})
TL=tl.build(EP); _z=TL['lines']['z']; _d=_z['t1']-_z['t0']; END=round(math.ceil((_z['t0']+_d+.06)/.6-1e-6)*.6,3); _z['t0']=round(END-_d-.06,3); _z['t1']=round(END-.06,3); TL['end']=END   # the last word ends where the first begins
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2'); SK=hx('D9975B'); HR=hx('2F170C')
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.012,x=CX): z=min(mx,fit(LG,s,w)); rise(c,LG,s,x,y,z,col,t,t0,.5,st=st,d=.3); return z
def out(c,s,x,y,z,col,edge=K,w=24): c.new_path(); LG.path(c,s,x,y,z,0,.5); stroke(c,edge,w,keep=True); fill(c,col)
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def ell(c,x,y,a,b): c.save(); c.translate(x,y); c.scale(max(a,.01),max(b,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def rect(c,x,y,w,h,col,edge=None,lw=8,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); fill(c,col,True); stroke(c,edge,lw,0) if edge else c.new_path()
def tone_(c,x,y,w,h,col,p=26,r=.30): c.new_path(); c.rectangle(x,y,w,h); fill(c,dots(col,p,r))
def line(c,a,b,col,w,cap=1): c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c,col,w,cap)
def path(c,pts,col,w,dash=None,cap=1): c.new_path(); poly(c,pts,False); stroke(c,col,w,cap,dash)
def pill(c,s,x,y,z,face=K,ink=C1,edge=None): w=J8.w(s,z,.04)+z*1.1; rect(c,x-w/2,y-z*1.02,w,z*1.5,face,edge,6,z*.4); text(c,J8,s,x,y+.02*z,z,ink,.5,.04)
_r=random.Random(707)
# ------------------------------------------------ number ten, from behind, with his little ponytail
def mix3(a,b,d,k): return tuple(lerp(b[i],a[i],-k) if k<0 else lerp(b[i],d[i],k) for i in range(2))
def roby(c,x,y,sc,k=None,aL=.32,aR=.32,bL=0.,bR=0.,num='10',col=G2,trim=C1,ink=C1,rot=0.,sway=0.,bow=0.,tail=True,hair=HR,dark=0.):
    """k: kicking leg, -1 drawn back, 0 on the ball, 1 swung through; None = both feet on the ground"""
    D=lambda q:mix(q,G0,dark)
    with at(c,x,y,sc,rot):
        L=[((-70,300),(-76,470),(-82,622),None)]
        if k is None: L.append(((70,300),(76,470),(82,622),None))
        else: L.append(((70,300),mix3((128,440),(92,468),(34,420),k),mix3((214,452),(112,622),(-46,330),k),k))
        for hp,kn,ft,kk in L:
            line(c,hp,kn,K,98); line(c,hp,kn,D(SK),82)
            line(c,kn,ft,K,88); line(c,kn,ft,D(col),72); line(c,kn,(lerp(kn[0],ft[0],.12),lerp(kn[1],ft[1],.12)),D(trim),74,0)
            if kk is not None and kk<-.25:
                with at(c,ft[0],ft[1],1,-.5): rr(c,-44,-34,88,150,42); fill(c,D(L1),True); stroke(c,K,8); [circ(c,sx,sy,9,D(C2),K,3) for sx in (-20,20) for sy in (0,40,82)]
            else: rect(c,ft[0]-46,ft[1]-26,92,62,D(L0),K,8,20)
        rr(c,-136,176,272,190,30); fill(c,D(C1),True); stroke(c,K,8); line(c,(0,260),(0,362),K,7); tone_c=D(C3)
        line(c,(0,-180),(0,-250),K,78); line(c,(0,-180),(0,-250),D(SK),64)
        for s,a,b in ((-1,aL,bL),(1,aR,bR)):
            sx,sy=s*116,-142; ex,ey=sx+s*math.sin(a)*124,sy+math.cos(a)*124; hx_,hy=ex+s*math.sin(a+b)*140,ey+math.cos(a+b)*140
            line(c,(ex,ey),(hx_,hy),K,62); line(c,(ex,ey),(hx_,hy),D(SK),48); circ(c,hx_,hy,31,D(SK),K,6)
            line(c,(sx,sy),(ex,ey),K,108,0); line(c,(sx,sy),(ex,ey),D(col),92,0); ux,uy=(ex-sx)/124,(ey-sy)/124; line(c,(ex-ux*22,ey-uy*22),(ex,ey),D(trim),92,0)
        c.new_path(); c.move_to(-66,-206); c.curve_to(-120,-200,-160,-176,-164,-130); c.curve_to(-140,-40,-138,100,-140,214); c.line_to(140,214); c.curve_to(138,100,140,-40,164,-130); c.curve_to(160,-176,120,-200,66,-206); c.close_path(); fill(c,D(col),True); stroke(c,K,8,keep=True); c.save(); c.clip(); c.rectangle(60,-220,200,460); fill(c,dots(al(G0,.55),13,.31)); c.restore(); c.new_path()
        rr(c,-70,-222,140,32,14); fill(c,D(trim),True); stroke(c,K,6); text(c,LG,num,0,132,262,D(ink),.5)
        hy=-304+34*bow
        for s in (-1,1): circ(c,s*63,hy+8,15,D(SK),K,6)
        ell(c,0,hy,64,72-8*bow); fill(c,D(hair),True); stroke(c,K,7)
        if tail:
            with at(c,0,hy+46,1,sway):
                q=spline([(-13,0),(-24,44),(-15,96),(3,132),(17,92),(23,42),(13,0)],8); c.new_path(); poly(c,q); fill(c,D(hair),True); stroke(c,K,6); [line(c,(-15,28+i*26),(14,38+i*26),al(L2,.9*(1-dark)),4) for i in range(3)]; rect(c,-20,-8,40,17,D(A1),K,5,6)
# ------------------------------------------------ the dream: the same penalty, again and again
SPOT=(486,1566); GX0,GX1,GY0,GY1=430,1000,806,1046
def fly(p,to,peak=0.,r1=17): 
    q=p; return lerp(SPOT[0],to[0],q)+peak*math.sin(math.pi*q),lerp(SPOT[1],to[1],1-(1-q)**1.75),lerp(80,r1,1-(1-q)**1.6)
def dream(c,t,k,ballp,trails=(),hits=(),year='',sub='',subc=C1,spin=0.,sway=0.,subz=None,arms=(.55,.75)):
    bg(c,A1); rays(c,715,930,1700,20,spin,al(A2,.55)); circ(c,715,930,360,al(PAP,.55))
    c.new_path(); c.rectangle(-60,1046,1240,1000); fill(c,C1)
    for i in range(-9,10):
        if i%2==0: c.new_path(); poly(c,[(715+i*62,1046),(715+(i+1)*62,1046),(715+(i+1)*330,1980),(715+i*330,1980)]); fill(c,C2)
    line(c,(-20,1046),(1100,1046),K,11,0); path(c,[(330,1046),(120,1330),(1250,1330)],PAP,11,cap=0)
    if year: text(c,LG,year,(GX0+GX1)/2,1022,232,G0,.5,.02)
    c.save(); c.rectangle(GX0,GY0,GX1-GX0,GY1-GY0); c.clip(); net(c,GX0,GY0,GX1,GY1,30,list(hits),al(K,.62),3); c.restore()
    c.new_path(); c.move_to(GX0,GY1+6); c.line_to(GX0,GY0); c.line_to(GX1,GY0); c.line_to(GX1,GY1+6); stroke(c,K,34,0,keep=True); stroke(c,PAP,19,0)
    ell(c,SPOT[0],SPOT[1]+78,70,17); fill(c,al(K,.30))
    for tr,a in trails:
        path(c,[fly(i/20,tr,-30)[:2] for i in range(1,21)],al(K,.75*a),8,[20,15]); x,y,r=fly(1,tr); ballq(c,x,y,r,1,a)
    def put():
        if ballp is not None: ballq(c,ballp[0],ballp[1],ballp[2],ballp[3])
    if ballp is not None and ballp[2]<62: put()
    roby(c,262,1006,.98,k,arms[0],arms[1],sway=sway,rot=.05*(k or 0))
    if ballp is not None and ballp[2]>=62: put()
    out(c,'BAGGIO',CX,430,fit(LG,'BAGGIO',760),C1,K,30)
    if sub: out(c,sub,CX,592+(subz is not None)*44,subz or min(150,fit(LG,sub,800)),subc,K,24)
def leg(u,per):
    """u = seconds since the ball was struck: swing through, then draw back for the next one"""
    if u<0: return lerp(-1,0,in3(1+u/.16)) if u>-.16 else -1.
    if u<.16: return out3(u/.16)
    return lerp(1,-1,io(ph(u,.22,per-.18)))
T2=S('a2')-.05; PER=.72; KT=[.14+PER*i for i in range(4) if .14+PER*i<T2-.1]; TO=[(700,664),(850,650),(610,672),(930,690)]
for i,h in enumerate(KT): sfx(h,'kick',1.05-.1*i); sfx(h+.02,'whoosh',.7)
SPN=lambda t:2*math.pi*2/20*round(END*.35)/END*t      # the rays turn so that they stand the same at the end and at the start
def v1(c,t):
    i=max([j for j,h in enumerate(KT) if t>=h-PER+.36],default=0); h=KT[i]; k=leg(t-h if t>=h-.16 or i==0 else t-KT[i-1],PER)
    tr=[(TO[j],.85) for j,q in enumerate(KT) if t>=q+.46]; b=None; m=max([j for j,q in enumerate(KT) if t>=q],default=-1)
    if m>=0 and t<KT[m]+.46: x,y,r=fly((t-KT[m])/.46,TO[m],-30); b=(x,y,r,t*14)
    elif t<h: q=out3(ph(t,h-.34,h-.08)) if i else 1.; b=(SPOT[0],lerp(2080,SPOT[1],q),80,(1-q)*-6)
    yr=1994+round(32*ph(t,.10,T2-.35)); dream(c,t,k,b,tr,(),str(yr),'AYNI PENALTI',A1,SPN(t),.22*math.sin(t*9)); 
    for j,q in enumerate(KT): burst(c,SPOT[0]-10,SPOT[1]+20,t,q,60,170,9,K,12,.18)
# ------------------------------------------------ 2 in bed, seen from the ceiling
TU2=WD('a2','Hâlâ')-.06; T3=S('a3')-.08; sfx(T2,'puff',.8); sfx(TU2,'pop',.9); sfx(TU2+.05,'cloth',.9); [sfx(TU2+.1+.3*i,'tick',.8) for i in range(4)]
def bed(c,t,toss,wake,dy=0.):
    rect(c,150,900+dy,780,120,L1,K,12,26); rect(c,176,990+dy,728,1100,C2,K,11,30)
    with at(c,CX+30*toss,1120+dy,1,.10*toss): rect(c,-230,-86,460,220,PAP,K,10,56); path(c,[(-190,90),(-60,70),(90,96),(190,80)],C3,6)
    with at(c,CX+46*toss,1180+dy,1,.55*toss):
        line(c,(0,60),(0,150),K,150); line(c,(0,60),(0,150),SK,134); rr(c,-170,120,340,300,90); fill(c,C1,True); stroke(c,K,10)
        for s in (-1,1): circ(c,s*94,14,20,SK,K,7)
        ell(c,0,0,98,108); fill(c,HR,True); stroke(c,K,10); [path(c,spline([(-60+i*30,-80),(-40+i*22,-20),(-12+i*7,52)],8),al(L2,.85),5) for i in range(5)]
        with at(c,0,64,1.5,.5+.5*toss): q=spline([(-13,0),(-24,44),(-15,96),(3,132),(17,92),(23,42),(13,0)],8); c.new_path(); poly(c,q); fill(c,HR,True); stroke(c,K,6); rect(c,-20,-8,40,17,A1,K,5,6)
    # the blanket is a penalty area
    y=1330+dy; wob=[(150+i*78,y+16*math.sin(i*1.3+toss*5)) for i in range(11)]; c.new_path(); poly(c,wob+[(930,2200),(150,2200)]); fill(c,G2,True); stroke(c,K,12)
    c.save(); poly(c,wob+[(930,2200),(150,2200)]); c.clip(); c.new_path(); [rect(c,150+i*156,1300+dy,78,900,al(G3,.65)) for i in range(5)]
    path(c,[(270,1300+dy),(270,1640+dy),(810,1640+dy),(810,1300+dy)],C1,10); path(c,[(400,1300+dy),(400,1450+dy),(680,1450+dy),(680,1300+dy)],C1,10); circ(c,CX,1552+dy,10,C1); c.new_path(); c.arc(CX,1552+dy,150,.62,math.pi-.62); stroke(c,C1,10); path(c,[(x,yy+34) for x,yy in wob],al(G0,.6),12); c.restore(); c.new_path()
def cloud(c,x,y,z): c.new_path(); [(c.new_sub_path(),c.arc(x+a*z,y+b*z,r*z,0,7)) for a,b,r in ((0,0,300),(-250,30,190),(250,20,200),(-130,-140,200),(130,-150,210),(-120,150,190),(130,150,200),(0,170,190))]
def v2(c,t):
    bg(c,G0); tone_(c,0,0,1080,1920,al(G1,1.),34,.33); [line(c,(x,0),(x,1920),al(K,.35),6,0) for x in range(90,1080,180)]
    w=t>=TU2; ts=(math.sin((t-TU2)*7.5)*math.exp(-.5*(t-TU2)) if w else .10*math.sin(t*3)); bed(c,t,ts,w)
    p=io(ph(t,T2,T2+.3)); z=lerp(3.4,1.0,p) if not w else 1-back(ph(t,TU2-.02,TU2+.12),1.)
    if z>.02 and not (w and t>TU2+.12):
        for a,b,r in ((560,880,34),(600,960,22)): circ(c,a,b,r*min(1,z),A1,K,9) if p>.8 else None
        cloud(c,CX,520,z); stroke(c,K,34); cloud(c,CX,520,z); fill(c,A1); c.save(); cloud(c,CX,520,z); c.clip(); c.new_path(); c.translate(CX,520); c.scale(.62*z**.35,.62*z**.35); c.translate(-560,-1060)
        u=(t-T2+.1)%.72; x,y,r=fly(min(1,u/.5),(720,640),-30); dream(c,t,leg(u,.72),(x,y,r,t*14),[((850,650),.9),((610,672),.9)],(),'','',C1,SPN(t),0); c.restore(); c.new_path()
        out(c,'RÜYASINDA',CX,880,190,C1,K,24) if t>T2+.12 else None
    elif w:
        big(c,'UYKUSU KAÇIYOR',470,920,C1,t,TU2,250,st=.006); rect(c,350,560,380,170,K,L1,12,26); text(c,LG,'03:1'+str(2+int((t-TU2)*2.5)),CX,694,140,A1 if (t*3)%1<.75 else A2,.5,.05)
# ------------------------------------------------ 3 the cup on the plank
TKC=WD('a3','kaçırırsa')-.03; TBR=WD('a3','Brez')-.05; T4=S('a4')-.08; sfx(T3,'thunk',.8); sfx(TKC,'creak',.8); sfx(TKC+.15,'slide',1.); sfx(TBR+.1,'thunk',1.); sfx(TBR+.1,'boom',.5)
def cup(c,x,y,sc,rot=0.):
    with at(c,x,y,sc,rot):
        for s in (-1,1): c.new_path(); c.move_to(s*120,-400); c.curve_to(s*250,-430,s*250,-250,s*92,-228); stroke(c,K,50,keep=True); stroke(c,A2,30)
        c.new_path(); c.move_to(-34,-190); c.line_to(34,-190); c.line_to(52,-60); c.line_to(-52,-60); c.close_path(); fill(c,A2,True); stroke(c,K,11)
        c.new_path(); c.move_to(-150,-450); c.curve_to(-150,-270,-90,-180,0,-176); c.curve_to(90,-180,150,-270,150,-450); c.close_path(); fill(c,A1,True); stroke(c,K,12,keep=True); c.save(); c.clip(); tone_(c,30,-460,150,320,al(L1,.6),17,.32); c.new_path(); c.move_to(-104,-430); c.curve_to(-104,-320,-80,-260,-52,-236); stroke(c,PAP,18); c.restore(); c.new_path()
        rect(c,-170,-476,340,44,A1,K,11,20); rect(c,-96,-74,192,74,L0,K,11,10); circ(c,0,-338,40,PAP,K,8)
def v3(c,t):
    p=io(ph(t,TKC,TBR+.10)); a=lerp(-.025,.17,back(p,1.2))+shake(t,TBR+.1,.03,5,5); bg(c,L2); tone_(c,0,0,1080,1920,al(L1,.75),32,.30); circ(c,CX,1010,470,al(L3,.55))
    rect(c,0,1590,1080,400,L0); line(c,(0,1590),(1080,1590),K,12,0); c.new_path(); poly(c,[(CX,1330),(CX+150,1590),(CX-150,1590)]); fill(c,G1,True); stroke(c,K,12)
    with at(c,CX,1320,1,a):
        rect(c,-480,-24,960,48,C1,K,12,12); cup(c,lerp(0,205,p**1.6),-24,1.12,-.04*math.sin(t*13)*(1-p)-.12*math.sin(p*math.pi))
        for s,nm,f in ((-1,'İTALYA',G2),(1,'BREZİLYA',A1)): rect(c,s*320-150,46,300,104,f,K,11,16); text(c,LG,nm,s*320,128,84,C1 if s<0 else K,.5,.02)
    pill(c,'1994  ·  DÜNYA KUPASI FİNALİ',CX,262,42)
    if t<TBR: big(c,'KAÇIRIRSA…',500,820,C1,t,T3+.05,250)
    else: big(c,'KUPA BREZİLYA’NIN',500,930,A1,t,TBR,260,st=.006)
# ------------------------------------------------ 4 never over the bar
THC=WD('a4','hiçbir')-.04; TAT=WD('a4','atmamıştı')-.05; T5=S('a5')-.1; HT4=[T4+.18+.27*i for i in range(int((TAT-T4)/.27))]; HP4=[(230,1010),(820,960),(480,1130),(900,1210),(330,1240),(660,900),(170,1180),(560,1010),(780,1120),(420,930)]
sfx(T4,'whoosh',.6); [(sfx(h,'net',.9),sfx(h-.05,'kick',.55)) for h in HT4]; sfx(TAT,'stamp',1.2); sfx(TAT+.02,'boom',.6)
def v4(c,t):
    k=shake(t,TAT,18,13,8); bg(c,C1); tone_(c,0,820,1080,700,al(C2,1.),30,.33); rect(c,-20,1500,1120,500,G3); [rect(c,i*216-40,1500,108,460,G2) for i in range(6)]; line(c,(0,1500),(1080,1500),K,12,0)
    c.save(); c.translate(0,k); hits=[(HP4[i][0],HP4[i][1],-1.3*math.exp(-3.4*(t-h))*math.cos(11*(t-h)),110) for i,h in enumerate(HT4) if 0<t-h<1.3]
    c.save(); c.rectangle(80,830,920,670); c.clip(); net(c,80,830,1000,1500,54,hits,al(G0,.75),4); c.restore()
    for i,h in enumerate(HT4):
        u=t-h; x,y=HP4[i]
        if u>-.16: q=ph(u,-.16,0); yy=lerp(2100,y,q) if u<0 else min(1452-8*(i%3),y+1500*max(0,u-.12)**2); ballq(c,lerp(CX,x,q),yy,lerp(150,50,q),t*8 if u<.6 else i)
    c.new_path(); c.move_to(80,1510); c.line_to(80,830); c.line_to(1000,830); c.line_to(1000,1510); stroke(c,K,56,0,keep=True); stroke(c,PAP,36,0); c.restore()
    big(c,'ÜSTTEN ATTIĞI PENALTI',330,900,G0,t,T4+.08,230,st=.006)
    z=1+.55*(1-out3(ph(t,TAT,TAT+.18))) if t>=TAT else 1.
    with at(c,CX,560+k,z,-.03*(t>=TAT)): rect(c,-190,-170,380,340,L1 if t>=TAT else G0,K,14,30); text(c,LG,'0',0,LG.cap*160,320,C1 if t<TAT else A1,.5)
# ------------------------------------------------ 5 a child's drawing
TBZ=WD('a5','Brezilya')-.05; TCO=WD('a5','çocukluk')-.05; T6=S('b1')-.1; sfx(T5,'paper',1.); sfx(T5+.24,'thunk',.7); [sfx(TBZ+.24*i,'cloth',.55) for i in range(8)]; sfx(TCO,'ding',.8)
def wob(pts,s=5,n=7):
    q=spline(pts,n); r=random.Random(int(abs(pts[0][0]*7+pts[0][1]))); return np.array([(x+r.uniform(-s,s),y+r.uniform(-s,s)) for x,y in q])
sq=lambda *p:[(lerp(a[0],b[0],i/3),lerp(a[1],b[1],i/3)) for a,b in zip(p,p[1:]) for i in range(3)]+[p[-1]]
DRW=[(sq((-300,-40),(-300,-300),(300,-300),(300,-40)),K,22),(sq((-200,-290),(-200,-50)),G3,8),(sq((-100,-290),(-100,-50)),G3,8),(sq((0,-290),(0,-50)),G3,8),(sq((100,-290),(100,-50)),G3,8),(sq((200,-290),(200,-50)),G3,8),(sq((-290,-210),(290,-210)),G3,8),(sq((-290,-120),(290,-120)),G3,8),
 ([(-160,130),(-110,96),(-70,130),(-90,178),(-140,178),(-160,130)],HR,26),(sq((-190,210),(-40,210),(-50,390),(-180,390),(-190,210)),G2,24),(sq((-160,390),(-190,540)),HR,20),(sq((-75,390),(-20,520)),HR,20),(sq((-190,230),(-280,130)),L2,18),(sq((-45,230),(60,130)),L2,18),
 ([(40,500),(140,300),(170,60),(150,-150)],A2,12),([(150,-196),(192,-160),(160,-112),(112,-140),(122,-186),(150,-196)],L1,20),([(330,330),(270,300),(240,350),(290,400),(340,370),(330,330)],A1,30)]
_L=[len(d[0]) for d in DRW]; _C=np.r_[0,np.cumsum(_L)]/sum(_L); DRW=[(wob(p),col,w) for p,col,w in DRW]
def v5(c,t):
    bg(c,L2); [(rect(c,-20,i*240,1120,234,L2 if i%2 else mix(L2,L1,.35)),line(c,(0,i*240),(1080,i*240),L0,8,0)) for i in range(9)]; tone_(c,0,0,1080,1920,al(L1,.5),30,.26)
    q=back(ph(t,T5,T5+.26),1.1); z=1+.05*ph(t,TBZ,T6); d=ph(t,T5+.28,TCO+.7)
    for x,y,a,col in ((120,1700,.5,A1),(930,1690,-.7,G2),(990,560,1.2,L0)):
        with at(c,x,y,1,a): rect(c,-26,-120,52,240,col,K,8,8); c.new_path(); poly(c,[(-24,-120),(24,-120),(8,-168),(-8,-168)]); fill(c,col,True); stroke(c,K,8); rect(c,-26,-60,52,130,PAP,K,6)
    with at(c,CX,lerp(2700,1090,q),z,-.045-.25*(1-q)):
        rect(c,-404,-544,840,1120,al(K,.35)); rect(c,-420,-560,840,1120,PAP,K,9); [line(c,(-420,y),(420,y),al(C2,.8),4,0) for y in (-190,190)]; line(c,(0,-560),(0,560),al(C2,.8),4,0)
        tip=None
        for i,(p,col,w) in enumerate(DRW):
            v=ph(d,_C[i],_C[i+1])
            if v>0:
                g=cut(p,0,v)
                if len(g)>1: path(c,g,al(col,.92),w); path(c,g+np.array([3,-3]),al(PAP,.22),max(2,w*.25),[7,9])
                if v<1: tip=g[-1]
        if d>_C[9]: text(c,LG,'10',-115,358,120,G2,.5)
        for s,x,y,t0,col in (('İTALYA',-290,-420,TBZ+.55,G2),('BREZİLYA',60,-420,TBZ,A2)):
            if t>t0: text(c,J8,s,x,y,64,col,0,.02,per=lambda i,n:(3*math.sin(i*5+x),9*math.sin(i*2.3+x),1+.10*math.sin(i*3.1))) if ph(t,t0,t0+.05) else None
        text(c,J8,'–',-24,-420,64,K,0) if t>TBZ+.55 else None
        if tip is not None:
            x,y=tip; line(c,(x+120,y+190),(x+560,y+900),K,150); line(c,(x+120,y+190),(x+560,y+900),SK,128); line(c,(x+240,y+385),(x+560,y+900),K,190); line(c,(x+240,y+385),(x+560,y+900),G2,168)
            line(c,(x,y),(x+110,y+130),K,48); line(c,(x+6,y+8),(x+110,y+130),A1,32); circ(c,x+112,y+158,74,SK,K,10); [line(c,(x+58+j*30,y+118-j*12),(x+80+j*30,y+160-j*8),K,30) for j in range(3)]; [line(c,(x+58+j*30,y+118-j*12),(x+80+j*30,y+160-j*8),SK,18) for j in range(3)]
    if t<TCO: big(c,'AMA ACI OLAN…',430,860,C1,t,T5+.06,230) if t<TBZ+.35 else big(c,'BREZİLYA’YLA FİNAL',430,920,C1,t,TBZ+.3,230,st=.006)
    else: out(c,'ÇOCUKLUK HAYALİ',CX,430,fit(LG,'ÇOCUKLUK HAYALİ',900)*(1+.25*(1-out3(ph(t,TCO,TCO+.18)))),A1,K,26)
# ------------------------------------------------ 6 the knee
TPR=WD('b1','parçalandı')-.03; TDK=WD('b1','Tam')-.05; TDN=WD('b1','Ama')-.06; T7=S('b2')-.1; sfx(T6,'click',1.); sfx(T6+.03,'thunk',.5); sfx(TPR,'snap',1.2); sfx(TPR+.02,'boom',.9); [sfx(TDK+.085*i,'tick',.35) for i in range(int((TDN-TDK)/.085))]; sfx(TDN,'whoosh',.9); sfx(TDN+.08,'crowd2',1.1)
def bone(c,top,crk):
    s=-1 if top else 1
    c.new_path()
    if top: c.move_to(-74,-560); c.curve_to(-60,-300,-70,-210,-150,-120); c.curve_to(-196,-60,-150,-8,-80,-14); c.curve_to(-40,-18,-30,-44,0,-44); c.curve_to(30,-44,40,-18,80,-14); c.curve_to(150,-8,196,-60,150,-120); c.curve_to(70,-210,60,-300,74,-560)
    else: c.move_to(-150,24); c.curve_to(-60,10,60,10,150,24); c.curve_to(176,90,104,150,78,240); c.curve_to(66,360,62,460,64,600); c.line_to(-60,600); c.curve_to(-62,460,-68,360,-84,240); c.curve_to(-110,150,-176,90,-150,24)
    c.close_path(); fill(c,C1,True); stroke(c,K,12,keep=True); c.save(); c.clip(); tone_(c,14,-600,220,1300,al(C3,.95),18,.33); c.restore(); c.new_path()
def v6(c,t):
    if t<TDN:
        k=shake(t,TPR,30,15,6); on=1 if t>T6+.05 and not T6+.10<t<T6+.15 else .25; bg(c,G0); c.save(); c.translate(k,k*.4)
        rect(c,110,520,860,1130,K,L1,16,34); rect(c,140,550,800,1070,mix(G0,G3,.85*on)); tone_(c,140,550,800,1070,al(G1,.9),28,.33); circ(c,CX,1080,330,al(PAP,.16*on)); c.save(); c.rectangle(140,550,800,1070); c.clip(); c.new_path()
        b=out3(ph(t,TPR,TPR+.14)); r=io(ph(t,TDK,TDN)); g=b*(1-.75*r)
        with at(c,CX-20*g,1075-34*g,1.02,-.10*g): bone(c,True,b)
        with at(c,CX+22*g,1095+30*g,1.02,.09*g): bone(c,False,b)
        with at(c,CX+150*g,1050-40*g,1,.7*g): circ(c,0,0,80,PAP,K,11); tone_(c,0,0,0,0,al(C3,1))
        if b>0:
            for q in ([(0,-190),(-34,-120),(20,-70),(-16,-10),(26,40),(-22,96),(18,160)],[(20,-70),(96,-96),(130,-150)],[(26,40),(104,66),(150,40)],[(-16,-10),(-110,-30),(-160,-84)],[(-22,96),(-96,120),(-120,176)]): path(c,[(CX+x*1.25,1080+y*1.25) for x,y in q],al(L0,b),17,cap=0)
            burst(c,CX,1080,t,TPR,150,400,18,A1,18,.25)
        n=int(24*r+.01)
        for i in range(n): y=760+i*27; x=CX+110*math.sin((y-760)/650*math.pi)-20; line(c,(x-56,y-10),(x+56,y+16),K,19); line(c,(x-56,y-10),(x+56,y+16),A1,11)
        c.restore(); c.restore()
        if t<TPR: big(c,'18 YAŞINDA',420,820,C1,t,T6+.05,290)
        elif t<TDK: big(c,'DİZİ PARÇALANDI',420,920,A1,t,TPR,280,st=.0)
        else: v=min(220,int(220*ph(t,TDK,TDN-.35))); text(c,LG,f'{v} DİKİŞ',CX,430,300,A1 if v==220 else C1,.5,.01)
    else:
        u=t-TDN; bg(c,A1); rays(c,CX,900,1900,18,t*.25,al(A2,.6)); p=back(ph(t,TDN,TDN+.24),1.2); rect(c,-20,1560,1120,500,G2); line(c,(0,1560),(1080,1560),K,12,0); roby(c,CX,lerp(1900,980,p)-40*abs(math.sin(u*7)),1.02,None,2.5,2.5,.1,.1,sway=.4*math.sin(u*9)); out(c,'DÖNDÜ!',CX,450,300,C1,K,28)
# ------------------------------------------------ 7 three number tens
TTT=WD('b2','Totti')-.05; TDP=WD('b2','Del')-.05; TBB=WD('b2','büyüktü')-.05; T8=S('c1')-.1; sfx(T7,'whoosh',.6); sfx(T7+.08,'thunk',.9); sfx(TTT,'thunk',.9,-.3); sfx(TDP,'thunk',.9,.3); sfx(TBB,'stamp',1.1); sfx(TBB+.02,'boom',.8)
def v7(c,t):
    k=shake(t,TBB+.06,18,13,8); bg(c,C1); rays(c,CX,1000,1900,22,t*.10,al(C2,.9)); c.save(); c.translate(0,k); g=back(ph(t,TBB-.06,TBB+.2),1.3)
    for x,t0,nm,h,col,tr,ink,f in ((190,TTT,'TOTTİ',430,L1,A1,C1,L1),(890,TDP,'DEL PIERO',430,K,C1,C1,G1),(CX,T7+.04,'BAGGIO',lerp(470,640,g),G2,C1,C1,A1)):
        q=back(ph(t,t0,t0+.24),1.2)
        if q<=0: continue
        w=300 if x!=CX else 360; y=1720-h*q; sc=.80 if x!=CX else lerp(1.0,1.2,g); shirt(c,x,y-205*sc+10,sc,'10',col,tr,ink if col!=K else C1); 
        if col==K: text(c,LG,'10',x,y-205*sc+10+118*sc,250*sc,C1,.5)
        rect(c,x-w/2,y,w,1200,f,K,12); tone_(c,x+20,y+8,w/2-28,900,al(K,.35),18,.3); z=min(130,fit(LG,nm,w-50)); text(c,LG,nm,x,y+60+z*.62,z,C1 if f!=A1 else K,.5)
    c.restore(); rect(c,0,1720,1080,300,L0,K,12)
    with at(c,CX,226,back(ph(t,T7+.02,T7+.2),1.5),-.03): rect(c,-180,-70,360,130,G1,K,10,24); text(c,LG,'BENCE',0,38,112,C1,.5,.05)
    if g>0:
        with at(c,CX,520+k,g,-.03): out(c,'DAHA BÜYÜKTÜ',0,0,fit(LG,'DAHA BÜYÜKTÜ',860),A1,K,28)
# ------------------------------------------------ 8 two minutes left
TIK=WD('c1','elenmesine')-.05; T2D=WD('c1','iki')-.05; TAG=WD('c1','attı')-.34; TAG=max(TAG,WD('c1','Baco')-.02); T9=S('c2')-.08; sfx(T8,'thunk',.7); [sfx(T8+.2+.25*i,'tick',1.) for i in range(int((TAG-T8-.2)/.25))]; sfx(TAG-.14,'whoosh',.8); sfx(TAG,'snap',1.); sfx(TAG,'goal',1.2); sfx(TAG+.03,'crowd',1.2)
def v8(c,t):
    bg(c,G1); tone_(c,0,0,1080,1920,al(G0,.8),34,.32); u=t-TAG; k=shake(t,TAG,26,14,7); m=lerp(20,88,io5(ph(t,T8,T2D)))+(.5*ph(t,T2D,TAG)); c.save(); c.translate(k,0)
    z=1+.05*ph(t,T8,T9); 
    with at(c,CX,1160,z):
        rect(c,-52,-528,104,90,L1,K,12,14); rect(c,-90,-580,180,66,A1,K,12,18); circ(c,0,0,452,L1,K,14); circ(c,0,0,398,PAP,K,12)
        if t>T2D: a=-math.pi/2; c.new_path(); c.move_to(0,0); c.arc(0,0,376,a-2*math.pi*(90-m)/90*(1),a); c.close_path(); fill(c,A1 if (t*5)%1<.7 else L2)
        for i in range(90): a=i/90*2*math.pi-math.pi/2; r0=330 if i%15==0 else 360; line(c,(r0*math.cos(a),r0*math.sin(a)),(382*math.cos(a),382*math.sin(a)),K,13 if i%15==0 else 5,0)
        for v in (15,30,45,60,75,90): a=v/90*2*math.pi-math.pi/2; text(c,LG,str(v),276*math.cos(a),276*math.sin(a)+32,92,G0,.5)
        a=m/90*2*math.pi-math.pi/2; line(c,(-70*math.cos(a),-70*math.sin(a)),(336*math.cos(a),336*math.sin(a)),K,24); circ(c,0,0,30,A1,K,10)
        if t>T2D and u<0: rect(c,-150,80,300,130,K,A1,10,20); text(c,LG,'2 DAKİKA',0,176,92,A1,.5)
        if u>-.14:
            q=ph(u,-.14,.05); 
            if u>0:
                for i in range(13): a=i*.483+.2; r1=390*out3(u/.12)*(.7+.3*((i*7)%4)/3); path(c,[(0,0),(r1*.5*math.cos(a+.10),r1*.5*math.sin(a+.10)),(r1*math.cos(a),r1*math.sin(a))],K,11,cap=0)
            ballq(c,0,0,lerp(20,190,back(q,1.4)),t*6 if u<.1 else 1+u); burst(c,0,0,t,TAG,220,470,18,A1,20,.3)
    c.restore(); n,f=flip(t,TAG+.05,.22)
    for x,s,s0,s1 in ((290,'NİJERYA','1','1'),(790,'İTALYA','0','1')):
        pill(c,s,x,262,46,K,C1); plate(c,x-130,300,260,220,s1 if n else s0,f if x>540 else 1.,A1 if (n and x>540) else G0,K if (n and x>540) else C1,size=236)
    text(c,LG,'–',CX,450,180,C1,.5)
# ------------------------------------------------ 9 five goals, one tower
T10=S('d1')-.1; TFN=WD('c2','finale')-.05; ROW=[('NİJERYA',2,G2,T9),('İSPANYA',1,L1,T9+(TFN-T9)*.36),('BULGARİSTAN',2,G1,T9+(TFN-T9)*.7)]; [(sfx(r[3]+.12,'thunk',1.),sfx(r[3]+.22,'goal',.6)) for r in ROW]; sfx(TFN,'ding',.9); sfx(TFN,'boom',.7); sfx(TFN,'crowd2',1.)
def v9(c,t):
    bg(c,A1); rays(c,CX,560,1900,20,t*.2,al(A2,.6)); rect(c,-20,1640,1120,400,L0,K,12)
    for i,(nm,n,col,t0) in enumerate(ROW):
        q=back(ph(t,t0,t0+.2),1.1)
        if q<=0: continue
        y=1640-(i+1)*262; x=lerp(-1100 if i%2==0 else 1200,0,q); rect(c,x+90+i*20,y,900-i*40,262,col,K,14,10); tone_(c,x+100+i*20,y+170,880-i*40,84,al(K,.4),20,.3); z=min(150,fit(LG,nm,500 if n==1 else 400)); text(c,LG,nm,x+140+i*20,y+131+LG.cap*z/2,z,C1)
        for j in range(n):
            a=back(ph(t,t0+.16+.09*j,t0+.34+.09*j),2.); ballq(c,x+(870-i*20)-j*150 if n>1 else x+800-i*20,y+128,64*a+.1,j+t) if a>0 else None
    p=back(ph(t,TFN,TFN+.2),1.4)
    if p>0:
        line(c,(CX,854),(CX,854-330*p),K,30); line(c,(CX,854),(CX,854-330*p),C1,14); w=24*math.sin(t*9); c.new_path(); c.move_to(CX+8,520); c.curve_to(CX+130,500+w,CX+230,560-w,CX+400*p,530+w); c.line_to(CX+400*p,730+w); c.curve_to(CX+230,760-w,CX+130,700+w,CX+8,720); c.close_path(); fill(c,G2,True); stroke(c,K,12); text(c,LG,'FİNAL',CX+205*p,690,170*p+1,C1,.5,.02)
    out(c,'5 GOL',CX-(0 if p<=0 else 0),440,280,C1,K,28)
# ------------------------------------------------ 10 the moment, seen from the side
TVU=WD('d1','Vurdu')+.06; TTP=WD('d1','Top')-.05; TUS=WD('d1','üstten')-.05; T11=S('d2')-.1; sfx(T10,'whistle',.5); sfx(TVU,'kick',1.5); sfx(TVU+.02,'boom',.6); sfx(TVU+.1,'whoosh',1.); sfx(TUS,'puff',.8)
def v10(c,t):
    u=t-TVU; p=ph(t,TVU,T11+.25); q=1-(1-p)**1.7; bx,by=(400+1.0*560*q,1438-1650*q) if u>0 else (400,1438); cam=max(0,900-by)*.82 if u>0 else 0; z=1+.10*io(ph(t,T10,TVU))*(1-ph(t,TVU,TVU+.2)); bg(c,C1); 
    c.save(); c.translate(lerp(0,60,ph(t,T10,TVU))*(1-ph(t,TVU,TVU+.2)),0); c.translate(400,1438); c.scale(z,z); c.translate(-400,-1438); c.translate(0,cam)
    circ(c,820,-120,330,A1); c.save(); c.arc(820,-120,330,0,7); c.clip(); tone_(c,480,-80,700,400,al(A2,.95),30,.34); c.restore(); c.new_path()
    for x,y,s in ((180,300,1.),(900,470,.7),(240,-420,1.2)): c.new_path(); [(c.new_sub_path(),c.arc(x+a*s,y+b*s,r*s,0,7)) for a,b,r in ((0,0,70),(-90,24,50),(90,20,56))]; fill(c,PAP)
    rect(c,-20,1040,1120,490,G3); [rect(c,-60+i*200,1040,100,490,al(G2,.6)) for i in range(7)]; line(c,(-20,1040),(1100,1040),K,10,0)
    for r_ in range(4): [circ(c,j*52+(26 if r_%2 else 0),880+r_*46-6*abs(math.sin(t*5+j+r_)),19,(C2,L3,G1,PAP,A2)[(j*3+r_)%5],K,3) for j in range(22)]
    rect(c,-20,1050,1120,40,L1,K,8); rect(c,-20,1512,1120,700,G2); line(c,(-20,1512),(1100,1512),PAP,14,0); tone_(c,0,1530,1080,500,al(G1,.8),28,.32)
    # the goal from the side
    c.new_path(); poly(c,[(800,1512),(800,1000),(880,1000),(1090,1512)],False); [None for _ in ()]; c.close_path(); fill(c,al(PAP,.35)); c.save(); poly(c,[(800,1512),(800,1000),(880,1000),(1090,1512)]); c.clip(); c.new_path(); [line(c,(800+i*38,1000),(700+i*38,1512) if 0 else (800+i*38,1512),al(K,.5),4) for i in range(9)]; [line(c,(790,1000+i*42),(1100,1000+i*42),al(K,.5),4) for i in range(13)]; c.restore(); line(c,(800,1512),(800,1000),K,38,0); line(c,(800,1506),(800,1000),PAP,22,0); line(c,(784,1000),(892,1000),K,36); line(c,(790,1000),(886,1000),PAP,20)
    if u>0: path(c,[(400+560*(1-(1-i/24*p)**1.7),1438-1650*(1-(1-i/24*p)**1.7)) for i in range(25)],al(K,.7),9,[24,18])
    # his boot
    th=lerp(.05,.62,io(ph(t,T10,TVU-.12))) if u<-.12 else lerp(.62,-.28,in3(ph(t,TVU-.12,TVU))) if u<0 else lerp(-.28,-.80,out3(ph(t,TVU,TVU+.22)))
    with at(c,40,820,1,th): boot(c,-60,672,.36,sock=(G2,C1))
    ballq(c,bx,by,lerp(74,40,q),t*12*(u>0)); burst(c,350,1440,t,TVU,70,210,11,A1,16,.22); c.restore()
    if u<0: big(c,'VE O AN GELDİ',430,880,G0,t,T10+.05,260)
    elif t>=TUS: out(c,'ÜSTTEN!',CX,1460,300*(1+.3*(1-out3(ph(t,TUS,TUS+.16)))),A1,K,30)
# ------------------------------------------------ 11 three missed, one remembered
TAK=WD('d2','Ama')-.05; TOK=WD('d2','hep')-.08; T12=S('q')-.1; [sfx(T11+.02+.12*i,'click',1.) for i in range(3)]; sfx(TAK,'click',1.); sfx(TAK+.14,'click',1.); sfx(TOK,'thunk',.8); sfx(TOK,'boom',.6)
def v11(c,t):
    bg(c,K); rect(c,0,1500,1080,500,G0); line(c,(0,1500),(1080,1500),mix(G0,G2,.5),8,0); m=io(ph(t,TAK,TOK+.3)); z=1+.42*m; c.save(); c.translate(CX,1230); c.scale(z,z); c.translate(-CX,-1230)
    for x,nm,num,ton,toff in ((205,'BARESİ','6',T11+.02,TAK),(875,'MASSARO','19',T11+.14,TAK+.14),(CX,'BAGGIO','10',T11+.26,1e9)):
        on=(t>=ton)*(1-ph(t,toff,toff+.06)); mid=x==CX
        if on>0: c.new_path(); poly(c,[(x-34,560),(x+34,560),(x+190,1560),(x-190,1560)]); fill(c,al(C1,.20*on)); c.new_path(); poly(c,[(x-20,560),(x+20,560),(x+130,1560),(x-130,1560)]); fill(c,al(C1,.16*on)); c.new_path(); ell(c,x,1560,188,42); fill(c,al(C1,.34*on))
        rect(c,x-52,500,104,64,L1 if on else G1,mix(K,G2,.4),8,10); d=1-on if not mid else 1-(t>=ton)
        roby(c,x,1185 if mid else 1200,.62 if mid else .55,None,.75,.75,-1.55,-1.55,num,rot=.012*math.sin(t*3+x),bow=1.,tail=mid,hair=HR if mid else L1 if num=='19' else K,dark=.9*d,sway=.05*math.sin(t*4))
        if not mid: text(c,LG,nm,x,1690,92,al(C1,.25+.75*on),.5,.02)
    c.restore()
    if t<TAK: big(c,'3 İTALYAN KAÇIRDI',420,930,C1,t,T11+.1,250,st=.006)
    else: big(c,'AKILLARDA O KALDI',420,930,A1,t,TOK,250,st=.006)
# ------------------------------------------------ 12 the question: a tactics board with three name strips
TYR=WD('q','yarın')-.08; TYO=WD('q','Yorum')-.08; T13=S('z')-.12; sfx(T12,'slide',.7); [sfx(TYR+.02+.22*i,'click',1.2) for i in range(3)]; [sfx(TYR+.04+.22*i,'thunk',.6) for i in range(3)]; sfx(TYO,'pop',1.); [sfx(TYO+.08*i,'tick',.5) for i in range(7)]
def v12(c,t):
    bg(c,L1); rect(c,50,200,980,1260,G2,K,18,30); tone_(c,60,210,960,1240,al(G1,.55),30,.28); rect(c,66,216,948,1228,(0,0,0,0),C2,10,22); L_=al(C1,.55); path(c,[(90,830),(990,830)],L_,8); c.new_path(); c.arc(CX,830,170,0,7); stroke(c,L_,8); path(c,[(300,220),(300,400),(780,400),(780,220)],L_,8); path(c,[(300,1440),(300,1280),(780,1280),(780,1440)],L_,8)
    if t<TYR+.5:
        a_=ph(t,T12+.08,TYR)
        for j,(x,y) in enumerate(((300,620),(760,560),(420,980),(800,1020))):
            v=back(ph(t,T12+.06*j,T12+.2+.06*j),1.6)
            if v>0:
                if j%2: [line(c,(x-38*v,y-38*v*q_),(x+38*v,y+38*v*q_),C1,15) for q_ in (-1,1)]
                else: c.new_path(); c.arc(x,y,42*v,0,7); stroke(c,A1,15)
        q_=spline([(420,1100),(620,900),(360,760),(560,640),(540,500)],14); g_=cut(q_,0,a_); path(c,g_,C1,13,[34,20]) if len(g_)>1 else None; x,y=pt(q_,a_); ballq(c,x,y,46,a_*9)
    s_='YARIN KİM?' if t>=TYR else 'SONU GELİYOR…'; out(c,s_,CX,400,min(200,fit(LG,s_,800)),A1 if t>=TYR else C1,K,24)
    for i,(nm,col,ink,a) in enumerate((('RONALDINHO',A1,G0,-.03),('PELÉ',C1,G0,.025),('?',G0,A1,-.015))):
        t0=TYR+.02+.22*i; q=back(ph(t,t0,t0+.2),1.3)
        if q<=0: continue
        with at(c,lerp(CX+(1100 if i%2 else -1100),CX,min(1,q*1.0)) if q<1 else CX,585+i*285,1+.02*math.sin(t*4+i),a+.012*math.sin(t*3+i*2)):
            rect(c,-396,-104,820,232,al(K,.4),None,0,20); rect(c,-410,-118,820,232,col,K,12,20)
            if i==2: rect(c,-386,-94,772,184,(0,0,0,0),al(A1,.6+.4*math.sin(t*8)),7,14)
            text(c,LG,nm,0,LG.cap*92,184 if i<2 else 200,ink,.5,.02); [circ(c,s*372,-80,17,L2,K,6) for s in (-1,1)]
    q=back(ph(t,TYO-.03,TYO+.17),1.4)
    if q>0:
        with at(c,CX,1378,q,-.02): rect(c,-350,-74,700,148,PAP,K,12,44); c.new_path(); poly(c,[(-230,68),(-150,68),(-236,128)]); fill(c,PAP); path(c,[(-236,68),(-236,128),(-146,70)],K,12); text(c,J8,'Yorumlara yaz',0,28,82,G0,.5)
    F.abone(c,t,T12+.3,y=1590)
# ------------------------------------------------ 13 eyes shut: this time it goes in, and rolls back to the first frame
_zp=[S('z')+b for a,b in TL['lines']['z']['pauses'][-3:]]; TGZ=S('z')+1.0; TKP=S('z')+1.6; TVR=_zp[0]+.16; TBK=_zp[1]-.05; TGL=_zp[2]-.14;   # the three pauses heard in the recording
TOP=TVR-.36; TBA=END-.24; GP=(900,872)
sfx(T13,'cloth',.7); sfx(TKP,'whoosh',.6); sfx(TOP,'puff',.6); sfx(TVR,'kick',1.3); sfx(TVR+.05,'whoosh',.7); sfx(TGL,'net',1.6); sfx(TGL,'goal',1.2); sfx(TGL+.02,'crowd2',.8)
def lids(c,o,col=K):
    """o 1 open .. 0 shut"""
    h=lerp(0,1500,o)
    for s in (-1,1): c.new_path(); c.move_to(-60,960-s*40*0); c.curve_to(240,960+s*h*.62,840,960+s*h*.62,1140,960); c.line_to(1140,960+s*1400); c.line_to(-60,960+s*1400); c.close_path(); fill(c,col); c.new_path(); c.move_to(-60,960); c.curve_to(240,960+s*h*.62,840,960+s*h*.62,1140,960); stroke(c,L1,16)
def v13(c,t):
    if t<TOP:
        z=1+.35*io(ph(t,T13,TOP)); bg(c,G0); c.save(); c.translate(CX,1180); c.scale(z,z); c.translate(-CX,-1180); tone_(c,-100,-100,1280,2120,al(G1,1.),34,.33); [line(c,(x,-200),(x,2100),al(K,.35),6,0) for x in range(90,1080,180)]; bed(c,t,.35*math.sin((t-T13)*4)*(1-ph(t,TGZ,TKP)),True); c.restore()
        big(c,'UYKUSU KAÇINCA',470,900,C1,t,T13+.05,240,st=.006); lids(c,1-io(ph(t,TGZ+.1,TOP-.04))) if t>TGZ+.1 else None; return
    u=t-TVR; tr=[]; hits=[]
    if u<0: b=(SPOT[0],SPOT[1],80,0.); k=leg(u,9)
    elif t<TGL: p=u/(TGL-TVR); p=1-(1-p)**1.25; x,y=lerp(SPOT[0],GP[0],p)-60*math.sin(math.pi*p),lerp(SPOT[1],GP[1],1-(1-p)**1.7); b=(x,y,lerp(80,24,p**.8),t*9); k=out3(u/.2)
    else:
        w=t-TGL; hits=[(GP[0],GP[1],-1.8*math.exp(-3.5*w)*math.cos(10*w)*(1-ph(t,END-.12,END)),70)]; q=ph(t,TBA,END); q=q*q*(3-2*q) if 0 else q**1.3
        b=(lerp(GP[0],SPOT[0],q),lerp(GP[1]+(120*ph(t,TGL+.05,TBA)**2),SPOT[1],q),lerp(24,80,q),-q*6.283*2); k=lerp(1,-1,io(ph(t,TGL,END)))
    e=ph(t,END-.08,END-.03); up=ph(t,TGL,TGL+.12)*(1-ph(t,TGL+.2,END)); a0,a1=lerp(.55,2.5,up),lerp(.75,2.5,up)
    sub,col,zz=('',C1,None) if u<0 else ('VE BU KEZ…',C1,None) if t>=TBK and t<TGL else ('GOL!',A1,205*(1+.3*(1-out3(ph(t,TGL,TGL+.14))))) if TGL<=t<END-.08 else ('AYNI PENALTI',A1,None) if t>=END-.08 else ('',C1,None)
    sh=shake(t,TGL,14,14,9); zq=1+.13*math.sin(math.pi*ph(t,TVR-.2,END)); c.save(); c.translate(sh,0); c.translate(700,470); c.scale(zq,zq); c.translate(-700,-470); dream(c,t,k,b,tr,hits,'1994' if e>0 else '',sub,col,SPN(t),.22*math.sin((t-END)*9),zz,(a0,a1)); burst(c,GP[0],GP[1],t,TGL,40,190,14,PAP,14,.24); c.restore()
    if t<TOP+.3: lids(c,io(ph(t,TOP,TOP+.3)))
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T4,v4),(T5,v5),(T6,v6),(T7,v7),(T8,v8),(T9,v9),(T10,v10),(T11,v11),(T12,v12),(T13,v13)]; _S=None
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
