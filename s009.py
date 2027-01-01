import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,SFX
EP=os.path.join(HERE,'s009'); tl.GAP.update({'a1':0.,'a2':.08,'a3':.06,'a4':.10,'a5':.12,'b':.08,'o':.08,'k':.04,'c1':.08,'c2':.08,'c3':.10,'q':.10,'z':.12})
TL=tl.build(EP); _z=TL['lines']['z']; _d=_z['t1']-_z['t0']; END=round(math.ceil((_z['t0']+_d+.06)/.6-1e-6)*.6,3); _z['t0']=round(END-_d-.06,3); _z['t1']=round(END-.06,3); TL['end']=END
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2'); SK=hx('8A5630'); HR=hx('1B0E08')
def fit(f,s,w): return w/f.w(s,1)
def out(c,s,x,y,z,col,edge=K,w=24): c.new_path(); LG.path(c,s,x,y,z,0,.5); stroke(c,edge,w,keep=True); fill(c,col)
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def ell(c,x,y,a,b): c.save(); c.translate(x,y); c.scale(max(a,.01),max(b,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def oval(c,x,y,a,b,col,edge=None,w=8): c.new_path(); ell(c,x,y,a,b); fill(c,col,True) if col else None; stroke(c,edge,w) if edge else c.new_path()
def rect(c,x,y,w,h,col,edge=None,lw=8,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); fill(c,col,True); stroke(c,edge,lw,0) if edge else c.new_path()
def pg(c,pts,col,edge=None,w=8): c.new_path(); poly(c,pts); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def tone_(c,x,y,w,h,col,p=26,r=.30): c.new_path(); c.rectangle(x,y,w,h); fill(c,dots(col,p,r))
def line(c,a,b,col,w,cap=1): c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c,col,w,cap)
def path(c,pts,col,w,dash=None,cap=1): c.new_path(); poly(c,pts,False); stroke(c,col,w,cap,dash)
def pill(c,s,x,y,z,face=K,ink=C1,edge=None): w=J8.w(s,z,.04)+z*1.1; rect(c,x-w/2,y-z*1.02,w,z*1.5,face,edge,6,z*.4); text(c,J8,s,x,y+.02*z,z,ink,.5,.04)
def strip(c,s,y,w,t,t0,face=K,ink=C1,rot=-.035,mx=250,x=CX):
    """the day's caption: a strip of tape pulled across the picture, letters cut out of it"""
    p=out3(ph(t,t0,t0+.16))
    if t<t0: return
    z=min(mx,w/(LG.w(s,1)+.5)); ww=LG.w(s,z)+z*.5; h=LG.cap*z+z*.36; k=1+.10*(1-out3(ph(t,t0+.08,t0+.26)))
    with at(c,x,y,k,rot):
        c.save(); c.new_path(); c.rectangle(-ww/2-40,-h,(ww+80)*p,h*2); c.clip(); n=7
        L_=[(-ww/2+(16 if i%2 else -8),-h/2+h*i/n) for i in range(n+1)]; R_=[(ww/2+(-16 if i%2 else 8),-h/2+h*i/n) for i in range(n,-1,-1)]
        pg(c,[(a+12,b+14) for a,b in L_+R_],al(K,.38)); pg(c,L_+R_,face); tone_(c,-ww/2+14,h*.12,ww-28,h*.34,al(mix(face,K,.55) if face!=K else G1,.55),15,.3); text(c,LG,s,0,LG.cap*z/2,z,ink,.5); c.restore(); c.new_path()
# ------------------------------------------------ people
STAND=((-76,470,-84,622),(76,470,84,622))
def man(c,x,y,sc,legs=STAND,aL=.3,aR=.3,bL=0.,bR=0.,num='10',col=A1,trim=L0,ink=L0,sh=L0,sock=C1,rot=0.,hair='long',wide=1.,hd=1.,t=0.,trousers=None,tone=None):
    """from behind; hair: 'long' = curls down to the shoulders under a headband, 'kid' = short and curly, 'short'"""
    with at(c,x,y,sc,rot):
        c.scale(wide,1)
        for i,(kx,ky,fx,fy) in enumerate(legs):
            hp=((-66,66)[i],300); kn=(kx,ky); ft=(fx,fy); a=trousers or SK; b=trousers or sock
            line(c,hp,kn,K,98); line(c,hp,kn,a,82); line(c,kn,ft,K,88); line(c,kn,ft,b,72)
            up=math.hypot(ft[0]-kn[0],ft[1]-kn[1])<100
            if up:
                with at(c,ft[0],ft[1],1,.4*(-1 if i==0 else 1)): rr(c,-44,-38,88,138,40); fill(c,L1,True); stroke(c,K,8); [circ(c,sx,sy,9,C2,K,3) for sx in (-20,20) for sy in (0,40,76)]
            else: rect(c,ft[0]-46,ft[1]-24,92,60,L1,K,8,20)
        rr(c,-132,176,264,180,30); fill(c,trousers or sh,True); stroke(c,K,8); line(c,(0,262),(0,352),K,7)
        line(c,(0,-180),(0,-250),K,80); line(c,(0,-180),(0,-250),SK,64)
        for s,a,b in ((-1,aL,bL),(1,aR,bR)):
            sx,sy=s*112,-142; ex,ey=sx+s*math.sin(a)*122,sy+math.cos(a)*122; hx_,hy=ex+s*math.sin(a+b)*132,ey+math.cos(a+b)*132
            line(c,(ex,ey),(hx_,hy),K,62); line(c,(ex,ey),(hx_,hy),SK,48); circ(c,hx_,hy,31,SK,K,6)
            line(c,(sx,sy),(ex,ey),K,108,0); line(c,(sx,sy),(ex,ey),col,92,0); ux,uy=(ex-sx)/122,(ey-sy)/122; line(c,(ex-ux*22,ey-uy*22),(ex,ey),trim,92,0)
        c.new_path(); c.move_to(-66,-206); c.curve_to(-120,-200,-160,-176,-164,-130); c.curve_to(-142,-40,-138,100,-140,214); c.line_to(140,214); c.curve_to(138,100,142,-40,164,-130); c.curve_to(160,-176,120,-200,66,-206); c.close_path(); fill(c,col,True); stroke(c,K,8,keep=True); c.save(); c.clip(); c.rectangle(60,-220,200,460); fill(c,dots(al(tone or K,.34),13,.31)); c.restore(); c.new_path()
        if num: rr(c,-70,-222,140,32,14); fill(c,trim,True); stroke(c,K,6); text(c,LG,num,0,132,262,ink,.5)
        hy=-300-(hd-1)*70
        for s in (-1,1): circ(c,s*62*hd,hy+14,15,SK,K,6)
        if hair=='long':
            sw=[7*math.sin(t*9+i) for i in range(9)]
            P=[(-60,40),(-34,58),(0,64),(34,58),(60,40),(-44,92),(-14,104),(18,104),(46,90)]
            for q,k_ in ((34,K),(26,HR)): [circ(c,a+sw[i]*(b/90),hy+b,q,k_) for i,(a,b) in enumerate(P)]
            P2=[(66*math.cos(i*.7),66*math.sin(i*.7)-6) for i in range(9)]; [circ(c,a,hy+b,30,K) for a,b in P2]; [circ(c,a,hy+b,23,HR) for a,b in P2]; circ(c,0,hy-4,66,HR)
            [path(c,[(a+sw[i]*(b/90)+10*math.cos(q),hy+b+10*math.sin(q)) for q in np.linspace(i,i+4.,8)],al(L2,.8),5) for i,(a,b) in enumerate(P)]
            path(c,spline([(-88,hy-16),(-40,hy+6),(40,hy+6),(88,hy-16)],6),K,34,cap=0); path(c,spline([(-90,hy-16),(-40,hy+6),(40,hy+6),(90,hy-16)],6),C1,20,cap=0)
        elif hair=='kid':
            r=70*hd; P2=[(r*math.cos(i*.571),r*math.sin(i*.571)-6) for i in range(11)]; [circ(c,a,hy+b,30,K) for a,b in P2]; [circ(c,a,hy+b,23,HR) for a,b in P2]; circ(c,0,hy-4,r,HR); [path(c,[(a*.62+9*math.cos(q),hy+b*.62+9*math.sin(q)) for q in np.linspace(i,i+4.2,8)],al(L2,.75),5) for i,(a,b) in enumerate(P2)]
        else: oval(c,0,hy,62*hd,72*hd,HR,K,7)
def kid(c,x,y,sc,**k): man(c,x,y,sc,**{**dict(num='',col=A1,trim=C1,sh=G1,sock=C1,hair='kid',hd=1.32,wide=.92),**k})
def smile(c,x,y,w,col=PAP,edge=K,lw=14,p=1.,teeth=True):
    """a crescent, the sign of this story"""
    w=w*max(p,.01); a=spline([(x-w,y-w*.18),(x-w*.55,y+w*.16),(x,y+w*.27),(x+w*.55,y+w*.16),(x+w,y-w*.18)],10).tolist(); b=spline([(x+w,y-w*.18),(x+w*.62,y+w*.44),(x,y+w*.72),(x-w*.62,y+w*.44),(x-w,y-w*.18)],10).tolist()
    pg(c,a+b,col,edge,lw)
    if teeth: [line(c,(x+w*q,y+w*(.27-.30*q*q)),(x+w*q*.92,y+w*(.70-.62*q*q)),al(edge or K,.55),lw*.5) for q in (-.6,-.36,-.12,.12,.36,.6)]
# ------------------------------------------------ the photograph and the water
PW,PH=640,780
def pic(c,u,sm=0.,dev=1.,cut_=False):
    """what the picture shows: a yard, his father, the boy and the ball. u runs the little game; 560x560, origin in the middle"""
    c.save(); c.new_path(); c.rectangle(-280,-280,560,560); c.clip(); c.new_path(); rect(c,-280,-280,560,560,A1); rays(c,110,-120,620,18,u*.12,al(C2,.55)); circ(c,110,-130,74,PAP)
    pg(c,[(-290,20),(-150,-60),(-20,10),(130,-50),(290,30),(290,300),(-290,300)],A2); rect(c,-290,90,580,220,L2); tone_(c,-290,90,580,220,al(L1,.7),16,.3); [line(c,(x,90),(x,10),L1,10) for x in range(-270,290,54)]; line(c,(-290,36),(290,36),L1,12)
    p=(u*1.15)%2.; go=p if p<1 else 2-p; k0=max(0,1-abs(go)/.25); k1=max(0,1-abs(go-1)/.25)
    for s_ in ((-128,246,54),(132,262,40)): oval(c,s_[0],s_[1],s_[2],9,al(L0,.6))
    # father: tall, hands on his hips, one foot to the ball
    dad(c,-134,246,1.,k0); boy(c,140,262,1.,k1,sm,u)
    ballq(c,lerp(-76,92,go),236-120*4*go*(1-go)*.5,21,go*9); c.restore(); c.new_path()
    if dev<1: rect(c,-280,-280,560,560,al(C2,1-dev))
def dad(c,x,y,s,kick):
    with at(c,x,y,s): 
        for q in (0,1):
            col=(K,SK)[q]; w=(46,34)[q]; line(c,(-14,-150),(-22,-6),col,w); line(c,(14,-150),(30+34*kick,-10-10*kick),col,w)
            pg(c,[(-44,-270),(44,-270),(36,-130),(-36,-130)],col,K,(12,1)[q]); path(c,[(-40,-262),(-76,-204),(-34,-168)],col,(34,22)[q]); path(c,[(40,-262),(76,-204),(34,-168)],col,(34,22)[q]); circ(c,0,-312,38,col,K,(12,1)[q])
        pg(c,spline([(-46,-264),(0,-274),(46,-264),(38,-130),(-38,-130)],5,True),C1,K,7); [path(c,[(s*42,-256),(s*68,-214)],C1,24,cap=0) for s in (-1,1)]; circ(c,0,-312,33,HR)
def boy(c,x,y,s,kick,sm,u):
    with at(c,x,y,s,.05*math.sin(u*5)):
        for q in (0,1):
            col=(K,SK)[q]; w=(34,22)[q]; line(c,(-10,-80),(-16-34*kick,-6-14*kick),col,w); line(c,(12,-80),(18,-4),col,w); path(c,[(-26,-140),(-62,-176-14*sm)],col,(26,15)[q]); path(c,[(26,-140),(64,-178-14*sm)],col,(26,15)[q])
        pg(c,spline([(-32,-150),(0,-156),(32,-150),(28,-72),(-28,-72)],5,True),G2,K,7); [circ(c,0+38*math.cos(i),-190+36*math.sin(i),15,HR,K,4) for i in range(7)]; circ(c,0,-190,40,HR)
        smile(c,0,-186,32*sm,PAP,None,3,1.,False) if sm>.05 else None
def photo(c,x,y,sc,rot,side,u=0.,sm=0.,dev=1.,q=1.,shadow=.35):
    """side 1 = face, -1 = back, in between = turning"""
    with at(c,x,y,sc,rot):
        c.scale(max(.02,abs(side)),1); rect(c,-PW/2+22,-PH/2+30,PW,PH,al(K,shadow),None,0,14); rect(c,-PW/2,-PH/2,PW,PH,PAP if side>0 else C2,K,13,14)
        if side>0: 
            with at(c,0,-50): pic(c,u,sm,dev)
            c.new_path(); c.rectangle(-280,-330,560,560); stroke(c,K,9)
        else:
            tone_(c,-PW/2+14,80,PW-28,PH/2-96,al(C3,.8),22,.3); [with_tape(c,a,b,r) for a,b,r in ((-250,-320,-.7),(250,-320,.7))]; [line(c,(-230,250+i*52),(230-(i==1)*120,250+i*52),al(C3,.95),7) for i in range(2)]
            with at(c,0,-60,q): text(c,LG,'?',0,LG.cap*250,500,L1,.5)
def with_tape(c,x,y,r):
    with at(c,x,y,1,r): rect(c,-80,-26,160,52,al(A1,.85),al(K,.5),4)
_w=random.Random(99); CAU=[(_w.uniform(-80,1160),_w.uniform(-60,1980),_w.uniform(70,170),_w.uniform(0,6.3),_w.uniform(.6,1.)) for _ in range(46)]
def water(c,t,rip=(),col=G2,lite=G3):
    """a pool seen from straight above"""
    bg(c,col); tone_(c,0,0,1080,1920,al(G1,.8),34,.31)
    for x,y,r,f,k in CAU:
        q=[(x+r*(1+.28*math.sin(3*a+f+t*2.2*k))*math.cos(a)+18*math.sin(t*1.3+f),y+r*.7*(1+.28*math.sin(2*a-f+t*1.8*k))*math.sin(a)) for a in np.linspace(0,2*math.pi,9)[:-1]]; c.new_path(); poly(c,spline(q,5,True)); stroke(c,al(lite,.75),9)
    for x,y,r,f,k in CAU[::3]: path(c,spline([(x-r*.5,y+8*math.sin(t*3+f)),(x,y-10+8*math.sin(t*3+f+1)),(x+r*.5,y+8*math.sin(t*3+f+2))],6),al(C1,.55),8)
    for x,y,t0,a in rip:
        for j in range(4):
            p=ph(t,t0+.12*j,t0+.12*j+1.3)
            if 0<p<1: oval(c,x,y,60+a*out3(p),(60+a*out3(p))*.92,None,al(C1,.75*(1-p)),12*(1-p)+3)
def edge_(c):
    for i in range(-1,10): rect(c,i*124-20,-20,118,104,C2,K,7); rect(c,i*124+30,1830,118,104,C2,K,7)
def stage(c,t):
    """the wall where the picture hangs; the same at the end as at the start"""
    bg(c,G0); rays(c,CX,900,1900,22,.1+t*.16,al(G1,.95)); tone_(c,0,1000,1080,920,al(K,.45),34,.31); circ(c,CX,930,560+14*math.sin(t*2.6),al(G2,.45))
def hang_(t): return CX+6*math.sin(t*1.9),985+10*math.sin(t*2.6),1.2,.03+.035*math.sin(t*2.1)
def him(c,t,p=1.): man(c,CX+5*math.sin(t*1.7),1660+(1-p)*900+6*math.sin(t*3.1),1.06,aL=.22,aR=.22,rot=.018*math.sin(t*2.3),t=t,num='10',col=A1,trim=G1,ink=G0,sh=G1)
def ask(c,t,q=1.,a=1.): x,y,_,_=hang_(t); out(c,'?',x,y-80+LG.cap*210*q,420*q,al(C1,a),al(K,a),30) if a>0 else None
# ------------------------------------------------ 1
TFO=WD('a1','fotoğraf')-.05; T2=S('a2')-.06; sfx(0.,'thunk',.9); sfx(.02,'cloth',.8); sfx(TFO,'paper',1.); sfx(TFO+.02,'pop',.8)
def v1(c,t):
    p=math.sin(math.pi*ph(t,TFO,TFO+.34)); z=1+.045*ph(t,0,T2); c.save(); c.translate(CX,960); c.scale(z,z); c.translate(-CX,-960); stage(c,t); x,y,q,r=hang_(t); photo(c,x,y-24*p,q*(1+.07*p),r-.05*p,1,0.,0.,.13); ask(c,t,1+.28*p); him(c,t); c.restore(); out(c,'RONALDINHO',CX,372,fit(LG,'RONALDINHO',930),A1,K,30); strip(c,'BABASINDAN KALDI',492,640,t,-.3,K,C1,-.03,150)
# ------------------------------------------------ 2 the surface of the pool beats like a heart, then lies flat
THV=WD('a2','havuzunda')-.06; TKK=WD('a2','kalp')-.04; T3=S('a3')-.08; sfx(T2,'whoosh',.8); [sfx(T2+.18+.42*i+j,'kick',g) for i in range(4) for j,g in ((0,.9),(.14,.6)) if T2+.18+.42*i<TKK-.05]; sfx(TKK,'boom',1.1); sfx(TKK+.02,'snap',.5); [sfx(TKK+.45+.15*i,'pop',.25,.2) for i in range(4)]
def heart(c,x,y,s,col,edge=K,w=14,crack=0.):
    with at(c,x,y,s):
        c.new_path(); c.move_to(0,150); c.curve_to(-230,-10,-170,-190,-70,-170); c.curve_to(-20,-160,0,-120,0,-100); c.curve_to(0,-120,20,-160,70,-170); c.curve_to(170,-190,230,-10,0,150); c.close_path(); fill(c,col,True); stroke(c,edge,w,keep=True); c.save(); c.clip(); tone_(c,20,-200,200,380,al(K,.35),16,.31); c.restore(); c.new_path()
        if crack>0: path(c,cut(np.array([(0,-104),(-34,-50),(26,-6),(-20,50),(14,90),(0,150)],float),0,crack),edge,16)
def v2(c,t):
    u=t-T2; dead=t>=TKK; y0=1120; bg(c,G0); tone_(c,0,0,1080,y0,al(G1,1.),34,.33); circ(c,850,300,92,C1); circ(c,815,280,80,G0)
    for i,(x,y) in enumerate(((120,250),(300,180),(520,310),(700,170),(980,520),(90,560))): circ(c,x,y,6+3*math.sin(t*5+i),C2)
    # the house at the edge, one lit window
    rect(c,-20,560,330,560,L0,K,12); pg(c,[(-60,570),(150,400),(360,570)],L1,K,12); rect(c,90,680,140,170,A1 if not dead or (t*9)%1>.3 or t>TKK+.3 else L1,K,10); line(c,(160,680),(160,850),K,8); 
    shk=shake(t,TKK,22,15,7); c.save(); c.translate(0,shk)
    X=np.arange(-40,1125,9); s_=(t-T2)*640; Y=[]
    for x in X:
        v=6*math.sin(x*.018+t*4)*(0 if dead else 1)
        if not dead:
            q=((x-s_)%380)/380; g=lambda m,w,a: a*math.exp(-((q-m)/w)**2); v+=g(.30,.03,-46)+g(.42,.022,70)+g(.48,.022,-300)+g(.55,.022,120)+g(.72,.05,-40)
        else: v+=3*math.exp(-3*(t-TKK))*math.sin(x*.05+t*30)*10
        Y.append(y0+v)
    pts=list(zip(X.tolist(),Y)); pg(c,pts+[(1140,2000),(-60,2000)],G2); tone_(c,-40,y0+120,1160,800,al(G1,.85),32,.32)
    for i in range(6): x=150+i*190+30*math.sin(t+i); pg(c,[(x,y0+30),(x+70,y0+30),(x-90,1940),(x-220,1940)],al(G3,.25))
    [line(c,(x,1700+(x*3)%60),(x+90,1700+(x*3)%60),al(C1,.25),8) for x in range(0,1080,180)]
    path(c,pts,K,30); path(c,pts,PAP if not dead else C3,16)
    if not dead: b=(u/.42)%1; hz=1.45*(1+.17*max(0,1-b/.16)+.10*max(0,1-abs(b-.34)/.1)); heart(c,660,760,hz*back(ph(t,T2,T2+.2),1.4),L2)
    else: w=t-TKK; yy=760+in3(ph(t,TKK+.18,TKK+1.05))*740; heart(c,660+20*math.sin(w*5),yy,1.42,mix(L2,C3,ph(t,TKK,TKK+.3)),K,14,ph(t,TKK,TKK+.16)); [circ(c,620+i*30+14*math.sin(t*7+i),yy-180-260*((w*1.3+i*.27)%1),9+i*3,al(C1,0),al(C1,.7),6) for i in range(4) if yy>1180]
    c.restore()
    strip(c,'EVİN HAVUZUNDA' if not dead else 'KALP KRİZİ',1560,880,t,T2+.05 if not dead else TKK,K if not dead else L1,C1,-.03 if not dead else .03,300)
# ------------------------------------------------ 3 the house was a gift: ribbon and key
TKU=WD('a3','futbol')-.05; TVE=WD('a3','vermişti')-.05; T4=S('a4')-.08; sfx(T3,'whoosh',.8); sfx(T3+.24,'thunk',1.2); sfx(T3+.25,'kick',.9); sfx(T3+.55,'cloth',.9); sfx(TKU,'slide',.8); sfx(TKU+.14,'ding',.9); sfx(TVE+.03,'stamp',1.3)
def bow(c,x,y,s,col=A1,d=A2):
    with at(c,x,y,s):
        for k in (-1,1): pg(c,spline([(0,0),(k*90,-120),(k*230,-130),(k*250,-20),(k*200,70),(k*80,50)],8,True),col,K,12); pg(c,spline([(k*50,-20),(k*130,-70),(k*190,-50),(k*170,10),(k*100,20)],8,True),d,K,7); pg(c,[(k*10,20),(k*90,20),(k*170,220),(k*110,200),(k*80,250)],col,K,11)
        rect(c,-46,-44,92,96,d,K,12,20)
def v3(c,t):
    u=t-T3; bg(c,A1); rays(c,CX,900,1900,22,t*.2,al(A2,.55)); q=1-in3(1-ph(t,T3-.05,T3+.24)); y=lerp(-1100,0,ph(t,T3-.05,T3+.24)**2); sq=1-.07*math.exp(-9*max(0,u-.24))*math.cos(28*max(0,u-.24)) if u>.24 else 1
    rect(c,-20,1380,1120,600,L2,K,12); tone_(c,-20,1380,1120,600,al(L1,.8),30,.31); c.save(); c.translate(CX,1400+y); c.scale(2-sq,sq); c.translate(-CX,-1400)
    rect(c,170,820,740,580,C1,K,14); tone_(c,620,820,290,580,al(C3,.8),20,.31); pg(c,[(110,830),(330,600),(750,600),(970,830)],L1,K,14); tone_(c,330,620,420,200,al(L0,.8),20,.31); rect(c,700,560,90,140,L0,K,11)
    for a in (230,720): rect(c,a,930,140,170,G2,K,11); line(c,(a+70,930),(a+70,1100),K,8); line(c,(a,1015),(a+140,1015),K,8)
    rect(c,460,1100,160,300,L0,K,12); circ(c,590,1260,10,A1)
    p=ph(t,T3+.42,T3+.62); rect(c,500,600,80,800*p,L2 if 0 else G2,K,10) if p>0 else None; rect(c,170,1150,740*ph(t,T3+.5,T3+.7),70,G2,K,10) if t>T3+.5 else None
    bow(c,CX,620,1.15*back(ph(t,T3+.6,T3+.8),1.7),G2,G3) if t>T3+.6 else None; c.restore()
    # the pool in front
    oval(c,CX,1660,470,150,C2,K,13); oval(c,CX,1660,410,118,G2,K,10); [path(c,spline([(CX-300+i*150+20*math.sin(t*3+i),1620+(i%2)*60),(CX-240+i*150,1606+(i%2)*60+8*math.sin(t*4+i)),(CX-180+i*150,1620+(i%2)*60)],6),C1,9) for i in range(5)]
    k=back(ph(t,TKU,TKU+.24),1.3)
    if k>0:
        with at(c,lerp(1400,800,k),1330,1.25,.18*math.sin((t-TKU)*9)*math.exp(-2*(t-TKU))-.12):
            circ(c,0,-210,80,(0,0,0,0),K,30); circ(c,0,-210,80,(0,0,0,0),C3,14); ballq(c,0,-40,104,.4); circ(c,0,-40,104,(0,0,0,0),K,10); rect(c,-170,60,56,260,A1,K,10,20); rect(c,-120,260,60,36,A1,K,9,6); rect(c,-120,200,46,36,A1,K,9,6); circ(c,-142,60,62,A1,K,11); circ(c,-142,60,24,L2,K,8); line(c,(-60,-170),(-142,10),K,16)
    strip(c,'KULÜP VERDİ' if t>=TKU else 'HAVUZLU EV',400,900,t,TKU+.04 if t>=TKU else T3+.05,K,A1 if t>=TKU else C1,-.03,300)
    if t>TVE: pill(c,'Ağabeyi takımda kalsın diye',CX,585,50,G1,C1,K)
# ------------------------------------------------ 4 home from playing; the door
TEV=WD('a4','eve')-.05; TAN=WD('a4','Annesi')-.06; TAG=WD('a4','ağlıyordu')-.04; T5=S('a5')-.08; [sfx(T4+.05+.24*i,'kick',.55,-.3+.1*i) for i in range(8) if T4+.05+.24*i<TAN-.1]; sfx(TAN,'creak',.9); sfx(TAN,'boom',.5); sfx(TAG+.1,'thunk',.5); [sfx(TAG+.25+.2*i,'pop',.3) for i in range(4)]
def run(u,f=2.1):
    o=[]
    for s in (-1,1):
        a=math.sin(u*2*math.pi*f+(0 if s<0 else math.pi)); k=max(0,a); o.append((s*70,470-34*k,s*(74+14*k),622-170*k))
    return tuple(o)
def v4(c,t):
    if t<TAN:
        u=t-T4; bg(c,A1); circ(c,820,560,150,PAP); tone_(c,0,0,1080,1100,al(A2,.6),30,.3); off=u*360
        for i in range(-1,7):   # crooked little houses slide past
            x=i*300-off%300-60; j=i+int(off//300); h=(300,390,340,430)[j%4]; rect(c,x,1180-h,262,h+20,(L2,C2,G3,L3)[j%4],K,12); pg(c,[(x-24,1186-h),(x+131,1060-h),(x+286,1186-h)],(L1,G1,L0,G2)[j%4],K,12); rect(c,x+44,1260-h,70,90,A1 if j%3==0 else K,K,9); rect(c,x+160,1300-h,72,h-110,L0,K,9)
        rect(c,-20,1180,1120,800,L2,K,12); tone_(c,0,1190,1080,740,al(L1,.8),30,.31); [oval(c,(i*330-u*900)%1500-200,1560+(i%3)*110,80,16,L1) for i in range(5)]
        b=(u*2.1*2)%1; y=-26*abs(math.sin(u*2*math.pi*2.1)); oval(c,CX-40,1560,170,24,al(K,.4)); kid(c,CX-60,1050+y,.84,legs=run(u),aL=.7+.5*math.sin(u*13),aR=.7-.5*math.sin(u*13),bL=.7,bR=.7,rot=.05,t=t); ballq(c,CX+190+40*math.sin(u*13),1500-150*abs(math.sin(u*2*math.pi*1.05)),62,t*9)
        strip(c,'TOP OYNADI' if t<TEV else 'EVE DÖNDÜ',400,880,t,T4+.05 if t<TEV else TEV,K,C1,-.035,300); return
    u=t-TAN; z=1+.10*ph(t,TAN,T5); bg(c,K); tone_(c,0,0,1080,1920,al(G0,1.),30,.33); c.save(); c.translate(CX,1000); c.scale(z,z); c.translate(-CX,-1000)
    op=out3(ph(t,TAN-.02,TAN+.3)); rect(c,250,560,580,960,A1,K,16); rays(c,CX,1000,10,2,0,A1); pg(c,[(250,1520),(830,1520),(1180,1960),(-100,1960)],al(A1,.35)); circ(c,CX,900,270,al(PAP,.45))
    pg(c,[(250,560),(lerp(830,120,op),lerp(560,500,op)),(lerp(830,120,op),lerp(1520,1620,op)),(250,1520)],L1,K,14)
    # the mother: a dark figure, head bowed into a handkerchief
    b=7*math.sin(t*9); c.save(); c.translate(CX+20,1500+b*.4)
    pg(c,spline([(-150,10),(-120,-260),(-96,-420),(-70,-520),(0,-560),(76,-520),(104,-410),(128,-240),(160,10)],8).tolist(),G0,K,13); tone_(c,20,-500,110,500,al(G2,.8),18,.31); circ(c,26,-612+b,84,HR,K,12); circ(c,-34,-668+b,46,HR,K,11); path(c,spline([(-82,-470),(-150,-360),(-60,-430),(70,-560+b)],8),K,58); path(c,spline([(-82,-470),(-150,-360),(-60,-430),(66,-556+b)],8),G1,42); pg(c,spline([(50,-640+b),(120,-650+b),(150,-570+b),(110,-500+b),(50,-540+b)],6,True),PAP,K,9); c.restore()
    c.restore()
    for i in range(5):
        w=(u-.18*i-.35)*1.1
        if w>0: w%=1.; x=640+(i%2)*60; y=960+560*w*w; c.new_path(); c.move_to(x,y-40); c.curve_to(x+34,y+6,x+24,y+34,x,y+34); c.curve_to(x-24,y+34,x-34,y+6,x,y-40); fill(c,C1,True); stroke(c,K,7)
    p=ph(t,TAN+.1,TAN+.9); ballq(c,lerp(-80,250,out3(p)),1700-abs(math.sin(p*9))*120*(1-p),78,out3(p)*6); strip(c,'ANNESİ AĞLIYORDU',390,920,t,TAG-.25,K,C1,.02,260)
# ------------------------------------------------ 5 eight; and the smile that stays
TSE=WD('a5','sekiz')-.06; TAM=WD('a5','Ama')-.06; TGU=WD('a5','gülmeyi')-.06; T6=S('b')-.08; sfx(T5,'puff',.7); sfx(TSE,'thunk',1.1); sfx(TSE+.02,'boom',.5); sfx(TAM,'whoosh',.9); sfx(TGU,'ding',1.); sfx(TGU+.02,'crowd2',.35)
def v5(c,t):
    if t<TAM:
        k=back(ph(t,TSE,TSE+.2),1.3); bg(c,G0); tone_(c,0,0,1080,1920,al(G1,1.),34,.33); z=1+.05*ph(t,T5,TAM)
        if k>0: out(c,'8',CX,1330,1250*k*z,G2,K,30); out(c,'8',CX,1330,1250*k*z,G2,K,1)
        rect(c,-20,1600,1120,400,K); oval(c,CX,1604,240,26,K); kid(c,CX,1210,.62,aL=.16,aR=.16,rot=.015*math.sin(t*4),t=t); ballq(c,CX+170,1562,46,.3); strip(c,'SEKİZ YAŞINDA',400,880,t,T5+.08,K,C1,-.03,260); return
    u=t-TAM; bg(c,A1); rays(c,CX,980,1900,24,t*.35,al(C2,.55)); p=back(ph(t,TGU-.06,TGU+.22),1.4)
    (smile(c,CX,850+10*math.sin(t*6),370*max(.02,p),PAP,K,20),[ballq(c,CX+s*190,690+10*math.sin(t*6),84*min(1.1,max(.02,p)),t*2) for s in (-1,1)]) if t>TGU-.06 else None
    rect(c,-20,1640,1120,400,L2,K,12); y=-46*abs(math.sin(u*7)); oval(c,CX,1644,200,24,al(K,.45)); kid(c,CX,1360+y,.45,legs=((-90,440,-130,560),(90,440,130,560)) if y<-16 else STAND,aL=2.5+.2*math.sin(t*14),aR=2.5-.2*math.sin(t*14),bL=.2,bR=.2,rot=.05*math.sin(t*7),t=t); ballq(c,CX+230*math.sin(t*3.4),1250+230*abs(math.sin(t*6.8)),46,t*7)
    strip(c,'HEP GÜLDÜ',400,860,t,TAM+.04,K,A1,-.035,300)
# ------------------------------------------------ 6 the darkroom: the picture starts to appear
TFB=WD('b','fotoğrafta')-.05; T7=S('o')-.08; sfx(T6,'slide',.8); sfx(T6+.15,'puff',.5); sfx(TFB,'paper',1.); sfx(TFB+.05,'ding',.5)
def v6(c,t):
    u=t-T6; bg(c,L0); tone_(c,0,0,1080,1920,al(K,.55),32,.33); circ(c,CX,180,520,al(L2,.35)); circ(c,CX,180,340,al(A2,.45)); rect(c,CX-110,-20,220,150,K); circ(c,CX,150,92,A1,K,12)
    line(c,(-20,500),(1100,520),C3,10); q=out3(ph(t,T6-.02,T6+.34)); y=lerp(1500,1080,q); 
    photo(c,CX,y,1.14,.04*math.sin(u*5)*math.exp(-.5*u),1,t,0.,.10+.24*ph(t,T6+.25,T7),1.,.5)
    rect(c,CX-34,y-500,68,130,A2,K,10,10); line(c,(CX-30,y-440),(CX+30,y-440),K,8)
    for i in range(5): w=(u*1.5+i*.23)%1; circ(c,CX-260+i*130,y+470+w*w*420,13*(1-.4*w),C2,K,5)
    pg(c,[(-20,1700),(1100,1700),(1100,1960),(-20,1960)],G1,K,14); path(c,[(x,1735+9*math.sin(x*.02+t*6)) for x in range(-20,1110,20)],G3,12)
    s=1+.25*math.sin(math.pi*ph(t,TFB,TFB+.3)); out(c,'?',CX,1230,420*s,C1,K,28); strip(c,'SEBEBİ BURADA MI?',400,920,t,T6+.06,K,C1,-.03,260)
# ------------------------------------------------ 7 the opinion, and the button
TMS=WD('o','Messi')-.06; TYT=WD('o','daha')-.05; TKA=S('k')-.04; TAB=WD('k','abone'); T8=S('c1')-.08; sfx(T7,'thunk',.9); sfx(TMS,'thunk',.9,.3); sfx(TYT,'slide',.9); sfx(TYT+.2,'stamp',1.1); sfx(TKA,'whoosh',.5); sfx(TAB+.08,'click',1.6); sfx(TAB+.10,'pop',.9)
def v7(c,t):
    p=back(ph(t,TYT,TYT+.3),1.2); bg(c,G2); rays(c,300,760,1900,22,t*.25,al(G3,.45)); hL=lerp(1160,1095,p); hR=lerp(1160,1195,p); qL=back(ph(t,T7,T7+.22),1.2); qR=back(ph(t,TMS,TMS+.22),1.2)
    for x,h,q,col,nm,f in ((290,hL,qL,A1,'RONALDINHO',L0),(790,hR,qR,C2,'MESSİ',L0)):
        if q<=0: continue
        y=lerp(2000,h,q); rect(c,x-230,y,460,900,col,K,14); tone_(c,x+40,y+10,180,800,al(K,.3),20,.31); z=min(118,fit(LG,nm,410)); text(c,LG,nm,x,y+40+LG.cap*z,z,f,.5); 
    u=t-T7; a=math.sin(t*8.4)
    if qR>0: man(c,790,lerp(2000,hR,qR)-.56*654,.56,num='10',col=G0,trim=C1,ink=C1,sh=G0,hair='short',aL=.35+.05*a,aR=.35-.05*a,t=t); ballq(c,790,lerp(2000,hR,qR)-640-70*abs(math.sin(t*6)),36,t*5)
    if qL>0:
        k=max(0,a); y=lerp(2000,hL,qL); man(c,290,y-.56*654-8*k,.56,legs=(STAND[0],(lerp(76,140,k),lerp(470,420,k),lerp(84,200,k),lerp(622,500,k))),num='10',col=C1,trim=A1,ink=L0,sh=L1,aL=1.5+.2*a,aR=1.5-.2*a,bL=.5,bR=.5,rot=.03*a,t=t)
        n=1+int(2.99*ph(t,TYT,TYT+.5))+(1 if t>TAB else 0)
        for i in range(n): w=t*3.1+i*2*math.pi/n; ballq(c,290+215*math.cos(w),y-400-190*math.sin(w),40,t*6+i)
    with at(c,CX,226,back(ph(t,T7+.02,T7+.2),1.5),-.03): rect(c,-160,-62,320,116,A1,K,10,24); text(c,LG,'BENCE',0,35,100,K,.5,.05)
    strip(c,'DAHA YETENEKLİ',372,900,t,TYT+.1,K,A1,-.03,210) if t>TYT else None
    F.abone_orta(c,t,TKA,TAB,T8-.02)
# ------------------------------------------------ 8 twenty-three
TTK=WD('c1','tek')-.05; TYI=WD('c1','yirmi')-.06; T9=S('c2')-.08; TLG=T9-.14; N23=23; GT=[T8+.10+(TLG-T8-.22)*(i/(N23-1))**.92 for i in range(N23)]; [sfx(g,'goal' if i%4==0 else 'net',.5 if i%2==0 else .35,-.5+(i*.37)%1) for i,g in enumerate(GT)]; sfx(TLG,'stamp',1.1); sfx(TLG,'crowd2',.5)
_g=random.Random(23); GP=[(_g.uniform(190,890),_g.uniform(760,1180),_g.uniform(-1,1)) for _ in range(23)]
def v8(c,t):
    n=sum(t>=g for g in GT); bg(c,G3); tone_(c,0,0,1080,1240,al(G2,.8),32,.31); rect(c,-20,1240,1120,720,G1,K,12); tone_(c,0,1250,1080,700,al(G0,.7),30,.31); [pg(c,[(CX+(x-CX)*1.,1240),(CX+(x+90-CX)*1.,1240),(CX+(x+90-CX)*2.1,1960),(CX+(x-CX)*2.1,1960)],al(G2,.6)) for x in range(0,1080,216)]
    hits=[(x,y,-.95*math.exp(-6*(t-g))*math.cos(14*(t-g)),80) for (x,y,_),g in zip(GP,GT) if 0<=t-g<.6]; rect(c,110,690,860,560,al(K,.35)); net(c,110,690,970,1225,46,hits,al(PAP,.9),4); path(c,[(110,1250),(110,690),(970,690),(970,1250)],K,44,cap=0); path(c,[(110,1250),(110,690),(970,690),(970,1250)],PAP,26,cap=0)
    for i,((x,y,s),g) in enumerate(zip(GP,GT)):      # every ball stays in the goal
        w=t-g
        if -.20<w<0: q=1+w/.20; ballq(c,lerp(CX,x,q),lerp(1560,y,q)-120*math.sin(math.pi*q),lerp(74,44,q),t*14)
        elif w>=0: yy=min(1215-34*(i%3),y+1500*w*w); ballq(c,x+s*30*min(1,w*3),yy,42,x+w*4*(yy<1140))
    k=max(0,math.sin(t*26)); oval(c,CX,1772,190,24,al(K,.45)); kid(c,CX,1420,.56,legs=(STAND[0],(lerp(76,150,k),lerp(470,400,k),lerp(84,230,k),lerp(622,440,k))),aL=1.1+.5*k,aR=1.1+.3*k,bL=.3,bR=.3,rot=-.06*k,t=t)
    z=1+.16*max(0,1-(t-GT[max(0,n-1)])/.07) if n else 1; out(c,str(n),CX,620,420*z,A1,K,34)
    rect(c,CX-330,130,660,96,K,C1,7,16); text(c,J8,'13 YAŞINDA · TEK MAÇ',CX,196,49,C1,.5,.02)
    if t>TLG: 
        with at(c,CX,770,back(ph(t,TLG,TLG+.12),1.5),-.05): rect(c,-330,-110,660,220,A1,K,15,18); text(c,LG,'23 - 0',0,LG.cap*95,190,K,.5,.04)
# ------------------------------------------------ 9 two goals; then the other side's fans stand up
_p=TL['lines']['c2']['pauses']; TIK=WD('c2','iki')-.06; TRA=WD('c2','Rakip')-.06; TAY=WD('c2','ayakta')-.06; TAL=WD('c2','alkışladı')-.05; T10=S('c3')-.08; sfx(T9,'whoosh',.8); sfx(T9+.32,'goal',1.1); sfx(TIK+.10,'goal',1.2); sfx(TIK+.12,'net',1.1); sfx(TRA,'cloth',.9); [sfx(TAY-.25+.12*i,'step',.6) for i in range(6)]; [sfx(TAL-.3+.085*i,'click',.5,-.7+(i*.53)%1.4) for i in range(18) if TAL-.3+.085*i<T10-.05]; sfx(TAY-.1,'crowd',1.3)
_f=random.Random(7); FAN=[(x*128+(64 if r%2 else 0)+_f.uniform(-10,10),r,_f.choice([SK,hx('C98A50'),hx('D9A06C'),L1]),_f.choice([PAP,PAP,C1,C2]),_f.uniform(0,6),_f.choice([HR,L0,K,L2,C3])) for r in range(6) for x in range(-1,10)]
def v9(c,t):
    if t<TRA:
        g1=T9+.32; g2=TIK+.10; n=(t>=g1)+(t>=g2); g=g2 if t>=g2-.18 else g1; side=1 if g==g2 else -1; bg(c,G0); [pg(c,[(a,-20),(a+40,-20),(a+b+260,1100),(a+b-260,1100)],al(C1,.13)) for a,b in ((90,160),(930,-160))]; tone_(c,0,0,1080,900,al(G1,1.),30,.33); rect(c,-20,1160,1120,820,G2,K,12); tone_(c,0,1170,1080,760,al(G1,.8),30,.31)
        tx=CX+side*250; hits=[(tx,820,-1.2*math.exp(-5*(t-g))*math.cos(12*(t-g)),100)] if t>=g else []; rect(c,130,640,820,530,al(K,.4)); net(c,130,640,950,1130,46,hits,al(PAP,.85),4); path(c,[(130,1170),(130,640),(950,640),(950,1170)],K,42,cap=0); path(c,[(130,1170),(130,640),(950,640),(950,1170)],PAP,24,cap=0)
        q=ph(t,g-.18,g); ballq(c,lerp(CX+side*60,tx,q),lerp(1500,820,q),lerp(80,52,q),t*13) if t<g+.05 or g==g2 or 1 else None; burst(c,tx,820,t,g,70,300,16,PAP,16,.3)
        k=1-ph(t,g-.18,g+.14) if t>g-.18 else .6; man(c,CX-side*90,1390,.66,legs=((-76,470,-84,622),(lerp(150,80,k),lerp(410,470,k),lerp(250,84,k),lerp(470,640,k))) if side>0 else ((lerp(-150,-80,k),lerp(410,470,k),lerp(-250,-84,k),lerp(470,640,k)),(76,470,84,622)),col=L1,trim=G1,ink=A1,sh=G1,sock=G1,aL=1.3,aR=1.1,bL=.4,bR=.4,rot=-.08*side,t=t)
        pill(c,'REAL MADRID – BARCELONA · 2005',CX,214,42,K,C1,C1); [ (out(c,'GOL!',CX+(-235 if i==0 else 235),520-(0 if i==0 else 0),300*(1+.3*(1-out3(ph(t,gg,gg+.16)))),A1,K,30) if t>=gg else None) for i,gg in enumerate((g1,g2))]; return
    u=t-TRA; bg(c,G1); tone_(c,0,0,1080,1920,al(G0,.8),32,.32); z=1+.06*ph(t,TRA,T10); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100)
    for r in range(6):
        y=800+r*178; rect(c,-60,y+90,1200,300,mix(G2,G0,.25+.1*(r%2)),K,10); up0=TAY-.34+.085*r
        for x,rr_,sk,sh_,f,hr in FAN:
            if rr_!=r: continue
            up=back(ph(t,up0+.02*math.sin(f*7),up0+.2+.02*math.sin(f*7)),1.3); yy=y+lerp(70,-22,up)+5*math.sin(t*9+f); cl_=(t*6.2+f)%1; g=(26*abs(math.sin(math.pi*cl_)))*up
            pg(c,spline([(x-52,yy+120),(x-50,yy+10),(x-26,yy-14),(x+26,yy-14),(x+50,yy+10),(x+52,yy+120)],5).tolist(),sh_,K,7); circ(c,x,yy-46,35,sk,K,7); c.new_path(); c.arc(x,yy-50,35,math.pi,2*math.pi); c.close_path(); fill(c,hr)
            if up>.5: [ (line(c,(x+s*46,yy+20),(x+s*(8+g),yy-92),K,27),line(c,(x+s*46,yy+20),(x+s*(8+g),yy-92),sh_,16),circ(c,x+s*(8+g),yy-98,15,sk,K,5)) for s in (-1,1)]
            else: smile_(c,x,yy-38)
    c.restore(); strip(c,'RAKİP TARAFTAR' if t<TAY else 'AYAKTA!',410,880,t,TRA+.03 if t<TAY else TAY,K if t<TAY else L1,C1 if t<TAY else A1,-.03,270 if t<TAY else 380)
def smile_(c,x,y): path(c,[(x-10,y),(x+10,y)],K,5)
# ------------------------------------------------ 10 eleven years on a nail; forty-six
TVK=WD('c3','geçen')-.18; TKR=WD('c3','kırk')-.06; TYN=WD('c3','yine')-.05; T11=S('q')-.08; sfx(T10,'creak',.8); [sfx(T10+.12+.085*i,'tick',.8) for i in range(11)]; sfx(TVK,'snap',.9); sfx(TVK+.02,'cloth',.9); sfx(TVK+.25,'crowd',1.); sfx(TKR,'stamp',1.2); [sfx(TVK+.3+.3*i,'step',.9) for i in range(7) if TVK+.3+.3*i<T11]; sfx(TYN,'crowd2',.8)
def v10(c,t):
    if t<TVK:
        u=t-T10; bg(c,C2); tone_(c,0,0,1080,1920,al(C3,.8),32,.31); [line(c,(x,0),(x,1920),al(C3,.9),6) for x in range(60,1080,160)]; n=min(11,int((u-.10)/.085)+1) if u>.1 else 0; sw=.05*math.sin(t*3)
        c.save(); c.translate(0,250); F.hung(c,CX,420,1.0,sw,430); c.restore()
        # a spider has moved in
        for r in (90,150,215): path(c,spline([(860+r*math.cos(a),1040+r*math.sin(a)) for a in np.linspace(1.3,4.1,7)],5),PAP,5)
        [line(c,(860,1040),(860+240*math.cos(a),1040+240*math.sin(a)),PAP,5) for a in np.linspace(1.3,4.1,5)]; y=1150+120*math.sin(u*1.6); line(c,(900,1000),(900,y),PAP,5); circ(c,900,y,24,K); circ(c,900,y+30,15,K); [line(c,(900,y),(900+s*52,y-26+i*24),K,6) for s in (-1,1) for i in range(3)]
        out(c,f'{n} YIL',CX,560,330,A1,K,30); pill(c,'RESMÎ MAÇ YOK',CX,668,52,K,C1); return
    u=t-TVK; bg(c,K); z=out3(ph(t,TVK,TVK+.5)); tone_(c,0,0,1080,1920,al(G1,.8),32,.32)
    pg(c,[(-20,300),(250,560),(250,1380),(-20,1960)],L0,K,12); pg(c,[(1100,300),(830,560),(830,1380),(1100,1960)],L0,K,12); tone_(c,-20,300,270,1660,al(K,.5),24,.31); pg(c,[(-20,1960),(250,1380),(830,1380),(1100,1960)],G1,K,12)
    c.save(); c.new_path(); c.rectangle(250,560,580,820); c.clip(); c.new_path(); rect(c,250,560,580,820,A1); rays(c,CX,900,900,20,t*.5,al(PAP,.6)); rect(c,250,1180,580,200,G3); q_=random.Random(3)
    for i in range(70): x,y=q_.uniform(250,830),q_.uniform(700,1170); circ(c,x,y+10*abs(math.sin(t*8+i)),17,q_.choice([L2,L1,C1,G2,C2]),K,4)
    c.restore(); c.new_path(); c.rectangle(250,560,580,820); stroke(c,K,16); pg(c,[(250,1380),(830,1380),(1010,1960),(70,1960)],al(A1,.30))
    w=u*3.3; k=math.sin(w*math.pi); s=lerp(1.02,.80,ph(t,TVK,T11)); y=lerp(1130,1040,ph(t,TVK,T11)); hL,hR=max(0,k),max(0,-k); wav=ph(t,TYN,TYN+.25)
    man(c,CX+8*k,y-10*abs(k),s,legs=((-72,470-20*hL,-78,622-110*hL),(72,470-20*hR,78,622-110*hR)),col=A2,trim=K,ink=PAP,sh=K,sock=A2,aL=lerp(.3+.2*k,2.6+.2*math.sin(t*15),wav),aR=.3-.2*k,bL=.15,bR=.2,rot=.02*k,t=t,tone=L0)
    strip(c,'46 YAŞINDA' if t>=TKR else 'GERİ DÖNDÜ',400,880,t,TKR if t>=TKR else TVK+.06,K,A1 if t>=TKR else C1,-.03,300); pill(c,'RAVENNA · 15 KASIM 2026',CX,560,44,G0,C1,K) if t>TKR+.1 else None
# ------------------------------------------------ 11 the question: three photographs on a line
TYR=WD('q','yarın')-.08; TYO=WD('q','Yorum')-.08; T12=S('z')-.12; sfx(T11,'slide',.7); [(sfx(TYR+.04+.22*i,'click',1.2),sfx(TYR+.06+.22*i,'paper',.8)) for i in range(3)]; sfx(TYO,'pop',1.)
def crown(c,s):
    with at(c,0,0,s): pg(c,[(-120,70),(-140,-60),(-66,4),(0,-100),(66,4),(140,-60),(120,70)],A1,K,12); [circ(c,a,b,17,PAP,K,7) for a,b in ((-140,-68),(0,-110),(140,-68))]; rect(c,-122,60,244,40,A2,K,10,8)
def bike(c,t,s):
    with at(c,0,0,s):
        for x in (-110,110): circ(c,x,50,72,(0,0,0,0),K,16); [line(c,(x,50),(x+66*math.cos(t*4+i*math.pi/3),50+66*math.sin(t*4+i*math.pi/3)),K,4) for i in range(6)]
        path(c,[(-110,50),(-50,-40),(66,-40),(-6,50),(-110,50)],L1,17); path(c,[(-6,50),(-58,-66)],L1,17); path(c,[(110,50),(58,-76),(96,-92)],L1,17); line(c,(-92,-70),(-30,-70),K,20)
def v11(c,t):
    bg(c,G1); tone_(c,0,0,1080,1920,al(G0,.8),34,.31); s_='YARIN KİM?' if t>=TYR else 'SONU BİRAZDAN'; out(c,s_,CX,372,min(250,fit(LG,s_,880)),A1 if t>=TYR else C1,K,28)
    path(c,spline([(-20,480),(CX,560),(1100,470)],14),C3,13); path(c,spline([(-20,1010),(CX,1070),(1100,1000)],14),C3,13)
    for i,(nm,x,y,r) in enumerate((('PELÉ',290,780,-.05),('İBRAHİMOVİÇ',790,780,.05),('?',CX,1320,-.02))):
        q=back(ph(t,T11+.02+.07*i,T11+.26+.07*i),1.2); on=t>TYR+.04+.22*i; z=1+.10*math.sin(math.pi*ph(t,TYR+.04+.22*i,TYR+.3+.22*i)); sw=.035*math.sin(t*3.4+i*1.7)
        with at(c,x,y-280+(1-q)*-900,z,r+sw):
            rect(c,-205+14,18,410,500,al(K,.4),None,0,10); rect(c,-205,0,410,500,PAP,K,12,10); rect(c,-172,34,344,330,(L2,G3,A2)[i] if on else C3,K,9)
            with at(c,0,200): (crown(c,.9) if i==0 else bike(c,t,.9) if i==1 else text(c,LG,'?',0,LG.cap*145*(1+.08*math.sin(t*9)),290*(1+.08*math.sin(t*9)),PAP,.5)) if on else None
            z2=min(100,fit(LG,nm,350)); text(c,LG,nm if i<2 else 'SEN SÖYLE',0,436+LG.cap*z2/2 if i<2 else 436+35,z2 if i<2 else fit(LG,'SEN SÖYLE',320),K,.5) if on else None
            rect(c,-26,-44,52,100,A1,K,9,8)
    p=ph(t,TYO,TYO+.2)
    if p>0: pill(c,'En çok istenen yarın burada',CX,1660,54,K,A1)
# ------------------------------------------------ 12 what the picture shows; back onto the water
_z2=TL['lines']['z']['pauses']; TBA=WD('z','babasıyla')-.06; TSM=S('z')+(_z2[-1][0]-.02 if _z2 else 2.3); TFL=END-.50; sfx(T12,'whoosh',.8); sfx(T12+.1,'paper',1.); [sfx(TBA+.02+.87*i,'kick',.6,-.2+.4*(i%2)) for i in range(3) if TBA+.02+.87*i<TSM]; sfx(TSM+.05,'ding',1.); sfx(TFL,'whoosh',.9); sfx(TFL+.3,'cloth',.9)
def v12(c,t):
    t_=t-END; stage(c,t_); a=out3(ph(t,T12-.02,T12+.28)); sm=back(ph(t,TSM,TSM+.2),1.6); f=io(ph(t,TFL,TFL+.34)); zo=io(ph(t,TSM-.06,TSM+.34))*(1-f)
    hx0,hy0,hs,hr=hang_(t_); u=max(0,t-TBA+.05); sc=lerp(1.45,hs,f)+1.75*zo; rot=lerp(.02*math.sin(t*3),hr,f); x=lerp(CX,hx0,f); y=lerp(1000,hy0,f)
    x=lerp(x,CX-140*sc,zo); y=lerp(y,900-26*sc,zo); photo(c,x,y,sc,rot,-math.cos(math.pi*a),u*(1-f),max(0,sm)*(1-f),lerp(1.,.13,f),1.); ask(c,t_,1.,io(ph(t,TFL+.18,TFL+.36)))
    if t>=TFL+.06: him(c,t_,out3(ph(t,TFL+.06,END-.04)))
    if t<TSM and a>=.99: strip(c,'BABASIYLA',1650,760,t,TBA,K,C1,-.03,230)
    if t>=TSM and t<TFL+.06: strip(c,'GÜLÜYOR',1610,700,t,TSM+.08,K,A1,.02,280)
    if t>=TFL+.10: out(c,'RONALDINHO',CX,lerp(-60,372,out3(ph(t,TFL+.10,END-.05))),fit(LG,'RONALDINHO',930),A1,K,30); strip(c,'BABASINDAN KALDI',492,640,t,TFL+.14,K,C1,-.03,150)
SHOTS=[(0,v1),(T2,v2),(TKK,v2),(T3,v3),(TKU,v3),(T4,v4),(TAN,v4),(T5,v5),(TAM,v5),(T6,v6),(T7,v7),(TYT,v7),(TKA,v7),(T8,v8),(T9,v9),(TRA,v9),(T10,v10),(TVK,v10),(T11,v11),(T12,v12),(TSM,v12),(TFL,v12)]; _S=None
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
