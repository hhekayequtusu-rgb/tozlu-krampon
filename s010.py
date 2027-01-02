import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,SFX
EP=os.path.join(HERE,'s010'); tl.GAP.update({'a1':0.,'a2':.08,'a3':.08,'a4':.10,'a5':.12,'b':.08,'b2':.08,'k':.10,'c1':.08,'c2':.08,'c3':.10,'q':.10,'z':.12})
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
STAND=((-76,470,-84,622),(76,470,84,622))
def man(c,x,y,sc,legs=STAND,aL=.3,aR=.3,bL=0.,bR=0.,num='10',col=A1,trim=L0,ink=L0,sh=L0,sock=C1,rot=0.,hair='long',wide=1.,hd=1.,t=0.,trousers=None,tone=None,stripes=None,bow_=0.,skin=None,hc=None):
    """from behind; hair: 'long' = curls down to the shoulders under a headband, 'kid' = short and curly, 'short'"""
    SK=skin or globals()['SK']; HR=hc or globals()['HR']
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
        c.new_path(); c.move_to(-66,-206); c.curve_to(-120,-200,-160,-176,-164,-130); c.curve_to(-142,-40,-138,100,-140,214); c.line_to(140,214); c.curve_to(138,100,142,-40,164,-130); c.curve_to(160,-176,120,-200,66,-206); c.close_path(); fill(c,col,True); stroke(c,K,8,keep=True); c.save(); c.clip(); [(c.new_path(),c.rectangle(x_-26,-230,52,470),fill(c,stripes)) for x_ in ((-104,0,104) if stripes else ())]; c.new_path(); c.rectangle(60,-220,200,460); fill(c,dots(al(tone or K,.34),13,.31)); c.restore(); c.new_path()
        if num: rr(c,-70,-222,140,32,14); fill(c,trim,True); stroke(c,K,6); text(c,LG,num,0,132,262,ink,.5)
        hy=-300-(hd-1)*70+bow_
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
def kid(c,x,y,sc,**k): man(c,x,y,sc,**{**dict(num='',col=C1,trim=G2,sh=G2,sock=C2,hair='kid',hd=1.32,wide=.92),**k})
def pele(c,x,y,sc,**k): man(c,x,y,sc,**{**dict(num='10',col=A1,trim=G1,ink=G0,sh=G2,sock=C1,hair='short'),**k})
def final(c,x,y,sc,**k): pele(c,x,y,sc,**{**dict(col=G1,trim=C1,ink=C1,sh=C1,sock=G1),**k})      # the other shirt, worn in the final
def dad_(c,x,y,sc,**k): man(c,x,y,sc,**{**dict(num='',col=G3,trim=G3,sh=L0,trousers=L0,hair='short',wide=1.08),**k})
def typed(c,s,y,w,t,t0,face=PAP,ink=K,rot=-.02,mx=230,x=CX,d=.24):
    """the day's caption: an index card, typed letter by letter"""
    if t<t0: return
    z=min(mx,w/(LG.w(s,1)+.55)); ww=LG.w(s,z)+z*.6; h=LG.cap*z+z*.42; k=1+.12*(1-out3(ph(t,t0,t0+.14))); n=max(1,int(math.ceil(len(s)*ph(t,t0-.04,t0+d))))
    with at(c,x,y,k,rot):
        rect(c,-ww/2+14,-h/2+16,ww,h,al(K,.4),None,0,12); rect(c,-ww/2,-h/2,ww,h,face,K,10,12); line(c,(-ww/2+22,h/2-16),(ww/2-22,h/2-16),al(L2 if face!=K else A1,.9),6,0)
        text(c,LG,s[:n],-LG.w(s,z)/2,LG.cap*z/2-4,z,ink)
        if t<t0+d: xx=-LG.w(s,z)/2+LG.w(s[:n],z); rect(c,xx+8,-LG.cap*z/2,14,LG.cap*z,ink)
def cup(c,x,y,s,col=A1,rot=0.):
    """a plain two-handled cup"""
    with at(c,x,y,s,rot):
        for k in (-1,1): path(c,spline([(k*92,-120),(k*190,-130),(k*180,-10),(k*60,30)],8),K,42); path(c,spline([(k*92,-120),(k*190,-130),(k*180,-10),(k*60,30)],8),col,22)
        pg(c,spline([(-112,-170),(-100,-40),(-50,50),(-18,80),(18,80),(50,50),(100,-40),(112,-170)],8).tolist(),col,K,12); c.save(); c.new_path(); poly(c,spline([(-112,-170),(-100,-40),(-50,50),(-18,80),(18,80),(50,50),(100,-40),(112,-170)],8).tolist()); c.clip(); tone_(c,20,-180,120,280,al(L1,.7),15,.32); c.restore(); c.new_path()
        oval(c,0,-170,112,22,A2,K,10); rect(c,-20,76,40,54,col,K,10); rect(c,-74,126,148,44,L0,K,10,8); line(c,(-70,-120),(-52,-30),PAP,14)
def drop(c,x,y,s=1.,col=C1):
    with at(c,x,y,s): c.new_path(); c.move_to(0,-40); c.curve_to(34,6,24,34,0,34); c.curve_to(-24,34,-34,6,0,-40); fill(c,col,True); stroke(c,K,7)
# ------------------------------------------------ the report on the desk: first and last picture
PWD,PHT=880,1200
def check(c,x,y,s,on,p=1.):
    rect(c,x,y-58,62,62,PAP,K,8,6); text(c,LG,s,x+88,y,82,K)
    if on==1: path(c,cut(np.array([(x+6,y-34),(x+28,y-6),(x+86,y-86)],float),0,p),L2,17)
    if on==2: path(c,cut(np.array([(x+2,y-62),(x+60,y+6)],float),0,p*2),L2,15); path(c,cut(np.array([(x+60,y-62),(x+2,y+6)],float),0,p*2-1),L2,15) if p>.5 else None
def report(c,t,face=0.,imp=True,tick=(1.,1.),turn=1.):
    """face 0 = the player in the file photo, 1 = the boy, 2 = the boy with the cup beside his father"""
    w,h=PWD,PHT; rect(c,-w/2+24,-h/2+30,w,h,al(K,.4),None,0,16); rect(c,-w/2,-h/2,w,h,PAP,K,13,16); tone_(c,w/2-120,-h/2+16,104,h-32,al(C3,.6),22,.28)
    rect(c,-190,-h/2-46,380,104,C3,K,11,18); rect(c,-150,-h/2-90,300,70,C2,K,10,20); circ(c,0,-h/2-56,17,K)
    text(c,LG,'RAPOR',-390,-430,120,K); text(c,J8,'DÜNYA KUPASI 1958',390,-446,35,L1,1.,.03); line(c,(-390,-400),(390,-400),K,9,0)
    c.save(); c.translate(-205,-130); c.scale(max(.03,abs(turn)),1); rect(c,-185,-225,370,450,C1,K,10,8); c.new_path(); c.rectangle(-160,-200,320,400); c.clip(); c.new_path(); rect(c,-160,-200,320,400,(A2,G3,L3)[int(face)]); rays(c,0,-20,420,16,t*.3,al((A1,G2,A1)[int(face)],.8))
    if face<1: pele(c,0,40,.56,aL=.25,aR=.25,t=t)
    elif face<2: kid(c,0,30,.50,t=t,rot=.03*math.sin(t*8))
    else: dad_(c,-70,20,.52,aR=.95,bR=.2,aL=.2); kid(c,74,92,.37,aL=2.7,aR=2.7,bL=.1,bR=.1,t=t); cup(c,74,-96,.44)
    c.restore(); c.new_path(); path(c,[(-345,-380),(-345,-290),(-307,-290),(-307,-400),(-363,-400),(-363,-270)],C3,11)
    for i,(a,b) in enumerate((('AD','PELÉ'),('YAŞ','17'),('NO','10'))): y=-270+i*135; text(c,J8,a,30,y-53,27,L1,0,.04); text(c,LG,b,30,y+38,112,K); line(c,(30,y+52),(390,y+52),C3,6,0)
    check(c,-390,205,'ÇOCUK',1 if tick[0]>0 else 0,tick[0]); check(c,-40,205,'SAVAŞ RUHU',2 if tick[1]>0 else 0,tick[1])
    for i in range(3): line(c,(-390,520-i*0+0),(-390,520),C3,1)
    if imp: stamp(c,0,390,'OYNAMASIN!',-.09,L1,1.,1.62)
def tool(c,x,y):
    """the rubber stamp itself"""
    with at(c,x,y,1,-.06):
        rect(c,-64,-560,128,330,L2,K,14,50); circ(c,0,-600,104,L1,K,14); circ(c,-34,-632,26,L3); rect(c,-120,-262,240,90,L0,K,13,16); rect(c,-400,-180,800,130,L1,K,14,14); tone_(c,-380,-112,760,52,al(K,.5),18,.3); rect(c,-400,-54,800,46,K)
TH=-.10
def desk(c,tt,face=0.,imp=None,z=1.,cx=CX,cy=1085,name=1.,tick=(1.,1.),turn=1.):
    bg(c,G1); rays(c,CX,1000,1900,22,.1+tt*.12,al(G2,.55)); rect(c,-20,1500,1120,440,L0,K,14); tone_(c,-20,1510,1120,430,al(K,.5),30,.31)
    imp=(tt>=TH) if imp is None else imp; q=shake(tt,TH,26,13,8) if tt>=TH else 0
    c.save(); c.translate(CX,960); c.scale(z,z); c.translate(-cx,-cy+125)
    with at(c,CX+q*.5,1085+q,1.,-.035+.012*math.sin(tt*2.2)+q*.0006): report(c,tt,face,imp,tick,turn)
    c.restore()
    if name>0: out(c,'PELÉ',CX,lerp(-60,388,name),330,A1,K,32)
    if tt>=TH and imp: burst(c,CX,1470,tt,TH,300,760,18,A1,20,.36)
    y=lerp(-500,1540,in3(ph(tt,TH-.26,TH))) if tt<TH else 1540-420*((tt-TH)/.1)**1.25
    if TH-.26<tt<.45: tool(c,CX+ (0 if tt<TH else 700*(tt-TH)),y-40)
# ------------------------------------------------ 1
T2=S('a2')-.06; TOY=WD('a1','oynamasın')-.04; sfx(0.,'stamp',1.2); sfx(.02,'boom',.6); sfx(.08,'whoosh',.5); sfx(TOY,'stamp',1.); sfx(TOY+.02,'thunk',.7)
def v1(c,t):
    z=1+.05*ph(t,0,TOY)+.30*out3(ph(t,TOY,TOY+.2)); k=out3(ph(t,TOY,TOY+.2)); desk(c,t,z=z,cy=lerp(1085,1240,k),name=1-k)
    if t>TOY: burst(c,CX,1300,t,TOY,260,820,20,C1,22,.34)
# ------------------------------------------------ 2 the team stands in line; the light finds the man with the clipboard
TPS=WD('a2','psikolo')-.08; T3=S('a3')-.08; sfx(T2,'whoosh',.8); [sfx(T2+.0+.10*i,'step',.6,-.5+.25*i) for i in range(5)]; sfx(TPS,'snap',.9); sfx(TPS+.02,'boom',.5); [sfx(TPS+.3+.13*i,'paper',.5) for i in range(3)]
def v2(c,t):
    dk=ph(t,TPS,TPS+.08); z=1+.06*ph(t,T2,T3); bg(c,G3); rays(c,CX,700,1900,20,t*.15,al(C2,.35)); rect(c,-20,1560,1120,400,G2,K,12); tone_(c,0,1570,1080,360,al(G1,.9),30,.31); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100)
    for i,nm in enumerate(('3','8','','7','11')):
        q=back(ph(t,T2-.12+.10*i,T2+.08+.10*i),1.2)
        if nm and q>0: pele(c,120+i*210,1230+(1-q)*900+5*math.sin(t*4+i),.62,num=nm,aL=.2,aR=.2,hair='short')
    q=back(ph(t,T2+.08,T2+.28),1.2)
    if t<TPS: pele(c,CX,1230+(1-q)*900,.62,num='10',t=t)
    c.restore()
    if dk>0:
        c.new_path(); c.rectangle(0,0,1080,1920); fill(c,al(K,.72*dk)); pg(c,[(440,-20),(640,-20),(930,1660),(150,1660)],al(A1,.5)); oval(c,CX,1650,390,70,al(A1,.55))
        p=back(ph(t,TPS,TPS+.2),1.3); yy=1240+(1-p)*700
        man(c,CX,yy,1.02*z,num='',col=L0,trim=L0,sh=K,trousers=K,hair='short',aL=.22,aR=1.15,bR=1.5,t=t); w=t-TPS
        with at(c,CX+205,yy-205,1.2,.10): rect(c,-105,-140,210,280,L2,K,10,10); rect(c,-86,-112,172,236,PAP,K,6); [line(c,(-66,-76+i*42),(-66+132*cl((w*3.2-i*.8)),-76+i*42),K,10) for i in range(5) if w*3.2-i*.8>0]; rect(c,-46,-160,92,38,C3,K,7,8)
        i=min(4,int(w*3.2/.8)); pr=cl(w*3.2-i*.8); px=CX+205+1.2*(-66+132*pr); py=yy-205+1.2*(-76+i*42); line(c,(px,py),(px+92,py-120),K,34); line(c,(px+6,py-8),(px+88,py-114),A1,18)
    typed(c,'KENDİ TAKIMI!' if t<TPS else 'PSİKOLOG',420,900,t,WD('a2','kendi')-.05 if t<TPS else TPS+.05,PAP if t<TPS else A1)
# ------------------------------------------------ 3 he shrinks against the ruler; then the flame goes out
TCO=WD('a3','çocuk')-.06; TRU=WD('a3','savaş')-.08; TYK=WD('a3','yok')-.05; T4=S('a4')-.08; sfx(T3,'slide',.8); sfx(TCO,'zip',1.); sfx(TCO+.16,'pop',1.); sfx(TRU,'whoosh',.8); sfx(TYK,'puff',1.4); sfx(TYK+.02,'snap',.5)
def flame(c,x,y,s,t,col=A1,inn=PAP):
    if s<.03: return
    with at(c,x,y,s):
        f=lambda k,a: [(k*(-150),0),(k*(-170),-150),(k*(-110+14*math.sin(t*13)),-290),(k*(-60),-230),(k*(10+34*math.sin(t*11+a)),-520-26*math.sin(t*17)),(k*(70),-260),(k*(116+12*math.sin(t*15)),-330),(k*170,-150),(k*150,0),(0,50)]
        pg(c,spline(f(1,0),8,True).tolist(),col,K,14); c.save(); c.scale(.55,.55); pg(c,spline(f(1,2),8,True).tolist(),inn); c.restore()
def v3(c,t):
    if t<TRU:
        bg(c,C1); tone_(c,620,0,460,1920,al(C3,.7),30,.31); rect(c,150,250,150,1400,A1,K,12); [line(c,(150,1640-i*46),(150+(92 if i%5==0 else 52),1640-i*46),K,9 if i%5==0 else 6,0) for i in range(30)]; [text(c,LG,str(100+i*20),262,1660-i*230,62,K,.5) for i in range(6)]
        p=back(ph(t,TCO,TCO+.24),1.6); s=lerp(1.72,.98,p); foot=1650; rect(c,-20,1650,1120,300,L2,K,12); oval(c,640,1654,240*s*.7,24,al(K,.5)); (pele if p<.5 else kid)(c,640,foot-650*s*(1 if p<.5 else 1),s,**(dict(num='10',col=A1,trim=G1,ink=G0,sh=G2,sock=C1) if p>=.5 else {}),t=t,rot=.012*math.sin(t*5))
        yb=foot-650*s-(385 if p<.5 else 420)*s; line(c,(150,yb),(960,yb),K,26,0); line(c,(150,yb),(960,yb),L2,12,0); typed(c,'"ÇOCUK"',340,760,t,TCO+.03,K,A1,-.03,300); return
    u=t-TRU; out_=ph(t,TYK,TYK+.14); bg(c,G0); circ(c,CX,1000,620,al(G2,.6*(1-out_))); circ(c,CX,1000,420,al(A2,.45*(1-out_))); tone_(c,0,0,1080,1920,al(K,.4),30,.31)
    s=1.45*back(ph(t,TRU-.02,TRU+.16),1.3)*(1-.35*ph(t,TRU+.2,TYK))*(1-out_); flame(c,CX,1290,s,t)
    if t>TYK: [circ(c,CX+40*math.sin(t*6+i*1.3)*(1+i*.3),1240-(t-TYK)*700*(.4+i*.2),34+i*11,al(C3,.75*(1-ph(t,TYK,T4+.3))),al(K,.6),7) for i in range(5)]
    rect(c,CX-150,1290,300,90,L1,K,13,16); pg(c,[(CX-110,1380),(CX+110,1380),(CX+70,1640),(CX-70,1640)],L2,K,13); tone_(c,CX+10,1390,80,240,al(K,.4),16,.3)
    typed(c,'SAVAŞÇI RUH',400,880,t,TRU+.02); typed(c,'YOK',668,420,t,TYK,K,A1,.03,230,d=.1) if t>=TYK else None
# ------------------------------------------------ 4 the knee; then two matches from the bench
_p4=TL['lines']['a4']['pauses']; TIL=S('a4')+_p4[-1][1]-.05; TOM=WD('a4','oynayama')-.06; T5=S('a5')-.08; sfx(T4,'thunk',1.); [sfx(T4+.05+.33*i,'kick',.8) for i in range(4) if T4+.05+.33*i<TIL-.1]; sfx(WD('a4','sakat'),'snap',.7); sfx(TIL,'whoosh',.8); sfx(TIL+.12,'paper',.9,-.3); sfx(TIL+.32,'paper',.9,.3); sfx(TOM,'stamp',1.,-.3); sfx(TOM+.24,'stamp',1.1,.3)
def v4(c,t):
    if t<TIL:
        u=t-T4; bg(c,A1); rays(c,470,980,1900,24,t*.2,al(A2,.6)); z=1+.10*ph(t,T4,TIL); c.save(); c.translate(470,980); c.scale(z,z); c.translate(-470,-980); b=(u/.33)%1
        rect(c,-60,1230,420,120,L1,K,14,20); rect(c,30,1350,80,420,L0,K,13)
        line(c,(-120,1090),(480,990),K,310); line(c,(-120,1090),(480,990),SK,284); line(c,(-120,1090),(160,1044),K,350,0); line(c,(-140,1094),(140,1048),G2,322,0); line(c,(480,990),(640,1560),K,250); line(c,(480,990),(640,1560),SK,226); line(c,(585,1370),(660,1640),K,262,0); line(c,(588,1380),(656,1626),C1,236,0); [line(c,(498+i*36,1440+i*60),(752,1372+i*60+i*8),A2,26,0) for i in range(2)]
        rr(c,520,1640,400,150,60); fill(c,L1,True); stroke(c,K,13)
        c.save(); c.translate(490,985); c.rotate(.15); [rect(c,-190,-176+i*66,380,70,PAP if i%2==0 else C1,K,10,26) for i in range(6)]; c.restore()
        for k in range(3): w=(b+k/3)%1; circ(c,490,985,215+190*w,(0,0,0,0),al(L1,1-w),22*(1-w)+3)
        [path(c,spline([(400+i*90+20*math.sin(t*5+i+j),720-j*60-((u*120)%60)) for j in range(4)],6),al(PAP,.9),15) for i in range(3)]
        c.restore(); typed(c,'DİZİ SAKAT',400,880,t,WD('a4','sakat')-.10); return
    u=t-TIL; bg(c,G2); [rect(c,i*216,0,108,1200,al(G3,.5)) for i in range(5)]; tone_(c,0,800,1080,420,al(G1,.8),30,.31); rect(c,-20,1560,1120,400,G0,K,12)
    for i,(nm,x,r) in enumerate((('AVUSTURYA',290,-.05),('İNGİLTERE',790,.05))):
        q=back(ph(t,TIL+.04+.2*i,TIL+.24+.2*i),1.3)
        with at(c,x,720+(1-q)*-900,1,r+.02*math.sin(t*3+i)):
            rect(c,-214,-220,452,470,al(K,.4),None,0,18); rect(c,-226,-236,452,470,PAP,K,12,18); text(c,J8,f'{i+1}. MAÇ',0,-150,52,L1,.5,.04); z=min(150,fit(LG,nm,390)); text(c,LG,nm,0,20,z,K,.5); line(c,(-190,70),(190,70),C3,8,0); ballq(c,0,150,52,t*.5)
            stamp(c,0,140,'YOK',-.14,L1,ph(t,TOM+.24*i,TOM+.24*i+.14),1.35) if t>TOM+.24*i else None
    man(c,CX,1290,.78,num='10',col=A1,trim=G1,ink=G0,sh=G2,hair='short',aL=.35,aR=.35,bL=-.5,bR=-.5,t=t,bow_=26*ph(t,TOM,TOM+.3)); rect(c,60,1470,960,84,L2,K,13,12); rect(c,60,1570,960,84,L2,K,13,12); [rect(c,x,1440,60,330,L0,K,12) for x in (150,870)]
    typed(c,'KENARDA KALDI',330,900,t,TIL+.1)
# ------------------------------------------------ 5 the magnifier runs down the page and finds a hole
TSO=S('a5')+(TL['lines']['a5']['pauses'][-1][1] if TL['lines']['a5']['pauses'] else 2.2)-.06; TYZ=WD('a5','yazmayan')-.06; T6=S('b')-.08; sfx(T5,'paper',1.); [sfx(T5+.15+.2*i,'tick',.8) for i in range(10) if T5+.15+.2*i<TSO-.3]; sfx(TSO-.12,'ding',.8)
_l=random.Random(4); LN=[[(_l.uniform(.10,.34)) for _ in range(6)] for _ in range(26)]
def page(c,off):
    rect(c,0,0,1080,1920,PAP); tone_(c,860,0,220,1920,al(C3,.55),26,.3)
    for r in range(26):
        y=-500+r*105+off; x=90
        if -60<y<2000 and r not in (13,14,15):
            for w in LN[r]:
                if x+w*900>1000: break
                rect(c,x,y,w*900,40,K,None,0,8); x+=w*900+34
    y=-500+14*105+off+20; rect(c,110,y-130,860,260,C1); c.new_path(); c.rectangle(110,y-130,860,260); stroke(c,L2,10,0,dash=[34,22]); return y
def v5(c,t):
    off=lerp(560,-70,io(ph(t,T5-.05,TYZ+.75))); y=page(c,off); k=ph(t,TYZ+.35,TYZ+.75); lx=lerp(CX+230*math.sin((t-T5)*5.2),CX,io(k)); ly=lerp(900+90*math.sin((t-T5)*8),y,io(k)); R_=lerp(250,330,io(k)); p=back(ph(t,TSO,TSO+.2),1.5)
    if t<TSO:
        line(c,(lx+R_*.72,ly+R_*.72),(lx+R_*1.9,ly+R_*1.9),K,110); line(c,(lx+R_*.78,ly+R_*.78),(lx+R_*1.9,ly+R_*1.9),L2,82); c.save(); c.new_path(); c.arc(lx,ly,R_,0,7); c.clip(); c.translate(lx,ly); c.scale(1.5,1.5); c.translate(-lx,-ly); page(c,off); q=abs(math.sin(t*8)); text(c,LG,'?',CX,y+LG.cap*100,200,L2,.5) if k>.4 else None; c.restore(); circ(c,lx,ly,R_,al(A1,.14)); circ(c,lx,ly,R_,(0,0,0,0),K,54); circ(c,lx,ly,R_,(0,0,0,0),C3,30); path(c,[(lx+(R_-62)*math.cos(a),ly+(R_-62)*math.sin(a)) for a in np.linspace(3.5,4.4,10)],PAP,20)
    else:
        c.new_path(); c.rectangle(0,0,1080,1920); fill(c,al(K,.55)); rays(c,CX,y,1900,24,t*.5,al(A1,.5)); z=1+.08*ph(t,TSO+.1,T6)
        with at(c,CX,y,p*z,-.04): rect(c,-470,-200,940,400,A1,K,18,20); text(c,LG,'BİR SÖZ',0,LG.cap*165,330,K,.5)
        burst(c,CX,y,t,TSO,460,900,20,PAP,22,.34)
    if t<TSO: typed(c,'RAPORDA YOK',330,820,t,TYZ,K,A1)
# ------------------------------------------------ 6 1950: a boy, a radio, a chair
_pb=TL['lines']['b']['pauses']; TBR=S('b')+(_pb[0][1] if _pb else 1.5)-.06; TKY=WD('b','kaybet')-.05; TBB=WD('b','babası')-.06; T7=S('b2')-.08; sfx(T6,'whoosh',.7); sfx(T6+.1,'pop',.6); sfx(TBR,'click',1.); sfx(TKY,'boom',1.1); sfx(TKY,'snap',.6); sfx(TBB,'creak',.5); [sfx(TBB+.4+.3*i,'pop',.25) for i in range(3)]
def radio(c,x,y,s,t,dead=0.,msg=None):
    with at(c,x,y,s):
        pg(c,spline([(-300,280),(-310,-60),(-200,-300),(0,-350),(200,-300),(310,-60),(300,280)],10).tolist(),L2,K,16); tone_(c,120,-240,160,500,al(L0,.7),20,.31)
        c.new_path(); c.arc(0,-90,175,0,7); fill(c,A1 if dead<.5 else C3,True); stroke(c,K,13); [line(c,(-170+i*42,-90-math.sqrt(max(0,175**2-(-170+i*42)**2))),(-170+i*42,-90+math.sqrt(max(0,175**2-(-170+i*42)**2))),L0,11) for i in range(1,8)]
        rect(c,-210,130,420,76,PAP if dead<.5 else C3,K,9,10); a=-150+300*(.5+.5*math.sin(t*2.)) if dead<.5 else 40; line(c,(a,136),(a,200),L2,12); [circ(c,k*252,200,28,K) for k in (-1,1)]
def v6(c,t):
    if t<TBB:
        d=ph(t,TKY,TKY+.06); sh_=shake(t,TKY,20,14,6); bg(c,L1 if d<.5 else L0); tone_(c,0,0,1080,1920,al(L0 if d<.5 else K,.6),34,.33); z=1+.06*ph(t,T6,TBB); c.save(); c.translate(CX+sh_,1000); c.scale(z,z); c.translate(-CX,-1000)
        rect(c,-60,1560,1200,500,G0,K,13); rect(c,160,1380,760,60,L3,K,13); [rect(c,x,1440,56,220,L3,K,12) for x in (200,824)]
        if d<.5: [circ(c,CX,900,420+k*150+((t*300)%150),(0,0,0,0),al(A1,max(0,.9-k*.3)),14) for k in range(3)]
        radio(c,CX,1110,1.25,t,d); oval(c,CX,1740,170,24,al(K,.5)); kid(c,CX,1440+4*math.sin(t*4),.47,t=t,aL=.2,aR=.2); c.restore()
        if t<TBR: typed(c,'9 YAŞINDA',360,800,t,T6+.08)
        else:
            q=back(ph(t,TBR,TBR+.18),1.2)
            with at(c,CX,360,q,-.015):
                rect(c,-470,-160,940,310,K,C1,9,20); text(c,J8,'DÜNYA KUPASI 1950',0,-88,46,A1,.5,.05)
                for i,(a,b,cl2) in enumerate((('BREZİLYA','1',C1),('URUGUAY','2',A1))): text(c,LG,a,-410,12+i*106,98,cl2); text(c,LG,b if d>0 else '–',410,12+i*106,98,cl2,1.)
        return
    u=t-TBB; bg(c,L0); z=1+.07*ph(t,TBB,T7); room(c,t,0.,z); typed(c,'İLK KEZ AĞLIYORDU',390,930,t,TBB+.12,K,A1)
def room(c,t,lit,z=1.,shadow=None):
    """one lamp, a table, the father on his chair seen from the side"""
    c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100); bg(c,mix(L0,A2,lit)); tone_(c,-60,-60,1200,2040,al(K,.5*(1-lit)+.12),32,.32); sw=.05*math.sin(t*1.8); lx=CX+120*math.sin(sw)*6*.2
    if lit<.5: pg(c,[(470,560),(650,560),(1010,1700),(90,1700)],al(A1,.34))
    else: circ(c,CX,900,760,al(A1,.9))
    if shadow: shadow()
    if not shadow:
     with at(c,CX,-20,1,sw): line(c,(0,0),(0,500),K,11); pg(c,[(-60,500),(60,500),(150,600),(-150,600)],G2,K,12); circ(c,0,606,42,PAP,K,8)
    rect(c,-60,1690,1200,400,L0 if lit<.5 else L1,K,13); c.restore()
    c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100); father(c,t); c.restore()
def father(c,t,x=640,y=1690):
    b=8*math.sin(t*8.5); c.save(); c.translate(x,y)
    rect(c,-470,-330,360,40,L3,K,12); [line(c,(a,-290),(a,0),K,40,0) for a in (-440,-140)]; [line(c,(a,-290),(a,-6),L3,20,0) for a in (-440,-140)]   # table
    [line(c,(a,-250),(a+d,0),K,38,0) for a,d in ((70,-14),(270,24))]; line(c,(290,-250),(330,-640),K,38,0); rect(c,40,-280,270,44,L2,K,12,8)          # chair
    for q in (0,1):
        w=(118,92)[q]; col=(K,G0)[q]; path(c,[(200,-320),(-50,-330),(-70,-40)],col,w); line(c,(-74,-34),(-140,-30),(K,L1)[q],(74,50)[q])
    pg(c,spline([(140,-270),(250,-280),(290,-420),(250,-600),(130,-690),(20,-680),(0,-600),(70,-480),(90,-360)],8,True).tolist(),G3,K,13); c.save(); c.new_path(); poly(c,spline([(140,-270),(250,-280),(290,-420),(250,-600),(130,-690),(20,-680),(0,-600),(70,-480),(90,-360)],8,True).tolist()); c.clip(); tone_(c,150,-720,200,480,al(G0,.8),18,.32); c.restore(); c.new_path()
    circ(c,-70,-690+b,96,SK,K,13); c.new_path(); c.arc(-56,-706+b,90,2.9,7.0); c.close_path(); fill(c,HR)
    for q in (0,1): w=(78,56)[q]; path(c,[(70,-600),(-60,-360),(-130,-610+b)],(K,G3)[q],w); line(c,(-104,-500+b*.6),(-132,-612+b),(K,SK)[q],(66,44)[q])
    circ(c,-136,-640+b,46,SK,K,11)
    for i in range(3):
        w=((t*1.15+i*.36)%1.); drop(c,-205-20*(i%2),-610+w*w*270,.9*(1-.3*w)) if w*w*270<262 else None
    c.restore()
# ------------------------------------------------ 7 the promise: the lamp throws his future on the wall
TOK=S('b2')+(TL['lines']['b2']['pauses'][-1][1] if TL['lines']['b2']['pauses'] else 1.4)-.06; TKZ=WD('b2','kazan')-.06; T8=S('k')-.08; sfx(T7,'step',.7,-.4); sfx(T7+.22,'step',.7,-.3); sfx(TOK,'whoosh',1.); sfx(TOK+.15,'ding',.9); sfx(TKZ,'boom',.5); sfx(TKZ,'crowd2',.7)
def sil(c,col,fn): c.push_group(); fn(); g=c.pop_group(); c.set_source_rgba(*col); c.mask(g)
def v7(c,t):
    if t<TOK:
        room(c,t,0.,1.07); q=out3(ph(t,T7,T7+.5)); k=math.sin((t-T7)*16)*(1-q); kid(c,lerp(-160,300,q),1400-12*abs(k),.44,aR=lerp(.3,1.35,ph(t,T7+.4,T7+.65)),bR=.1,rot=.03*k,t=t)
        typed(c,'AĞLAMA BABA',390,900,t,T7+.15,A1,K); return
    p=back(ph(t,TOK,TOK+.5),1.1); g=ph(t,TKZ,TKZ+.25)
    def sh(): sil(c,al(L0,.92),lambda:(pele(c,CX-200,1180+(1-p)*700,.9*max(.05,p),aL=2.75,aR=2.75,bL=.12,bR=.12,t=t),cup(c,CX-200,1180+(1-p)*700-500*p,.95*max(.05,p))))
    room(c,t,1.,1.07+.05*ph(t,TOK,T8),sh); kid(c,250,1420,.42,aL=lerp(.3,2.5,g),aR=1.2,bL=.2,t=t,rot=-.03*g)
    typed(c,'KUPAYI KAZANACAĞIM',1790-1420,940,t,TKZ,K,A1)
# ------------------------------------------------ 8 the choice, and the button
TMA=WD('k','Maradona mı')-.06; TPD=WD('k','Pele diyorsan')-.05; TAB=WD('k','abone'); TMD=WD('k','Maradona diyorsan')-.05; TYY=WD('k','yaz')-.05; T9=S('c1')-.08; sfx(T8,'thunk',1.,-.4); sfx(TMA,'thunk',1.,.4); sfx(TPD,'whoosh',.6); sfx(TAB+.08,'click',1.6); sfx(TAB+.10,'pop',.9); sfx(TMD,'slide',.8); sfx(TYY,'tick',1.3); [sfx(T8+.25+.45*i,'kick',.4,(-.4,.4)[i%2]) for i in range(9) if T8+.25+.45*i<T9-.1]
def v8(c,t):
    dv=CX+120*io(ph(t,TPD,TPD+.25))-230*io(ph(t,TMD,TMD+.25)); qL=back(ph(t,T8,T8+.2),1.2); qR=back(ph(t,TMA,TMA+.2),1.2); bg(c,G2); rays(c,810,800,1900,20,-t*.2,al(G3,.6))
    c.save(); c.new_path(); poly(c,[(-20,-20),(dv+70,-20),(dv-70,1940),(-20,1940)]); c.clip(); bg(c,L2); rays(c,270,800,1900,20,t*.2,al(L1,.8)); c.restore(); c.new_path(); line(c,(dv+70,-20),(dv-70,1940),K,34,0); line(c,(dv+70,-20),(dv-70,1940),PAP,16,0)
    u=(t-T8-.25)/.45; i=math.floor(u); f=u-i; a,b=(270,810) if i%2==0 else (810,270); hL=max(0,1-abs(u-2*round(u/2))/.28); hR=max(0,1-abs(u-1-2*round((u-1)/2))/.28); pl=1+.10*(ph(t,TPD,TPD+.2)-ph(t,TMD,TMD+.2)); pr_=1+.10*ph(t,TMD,TMD+.2)
    pele(c,270,lerp(2100,1010,qL)-34*hL,.72*pl,aL=1.1,aR=1.1,bL=.4,bR=.4,t=t)
    if qR>0: pele(c,810,lerp(2100,1030,qR)-34*hR,.68*pr_,col=C1,trim=K,ink=K,sh=K,sock=C1,stripes=al(G3,.85),hair='kid',aL=1.1,aR=1.1,bL=.4,bR=.4,t=t)
    if qR>0 and t>TMA: ballq(c,lerp(a,b,f),690-4*130*f*(1-f),46,t*8)
    out(c,'PELÉ',lerp(270,300,ph(t,TPD,TPD+.2)),lerp(-100,400,qL),215*pl,A1,K,26); out(c,'MARADONA',795,lerp(-100,400,qR),142*pr_,C1,K,22) if qR>0 else None
    if t<TPD: out(c,'Mİ?',270,540,120,PAP,K,18) if qL>.9 else None; out(c,'MI?',800,540,120,PAP,K,18) if qR>.9 else None
    F.abone_orta(c,t,TPD-.05,TAB,T9-.02,top='Pelé diyorsan')
    if t>TMD: 
        with at(c,790,560,back(ph(t,TMD+.05,TMD+.25),1.4),.04): rect(c,-235,-76,470,140,PAP,K,11,30); pg(c,[(-40,60),(40,60),(-10,120)],PAP,K,10); rect(c,-60,40,120,26,PAP); text(c,LG,'YORUMA YAZ'[:max(1,int(10*ph(t,TMD+.1,TYY+.25)))],-190,36,104,K)
# ------------------------------------------------ 9 the coach does not listen: the paper tears, he runs through
TDI=WD('c1','dinle')-.06; TSU=WD('c1','sahaya')-.06; T10=S('c2')-.08; sfx(T9,'paper',1.); sfx(TDI,'rip',1.5); sfx(TDI+.05,'whoosh',.8); sfx(TDI+.2,'crowd',1.); [sfx(TDI+.3+.16*i,'step',.7) for i in range(9) if TDI+.3+.16*i<T10]
_z9=random.Random(8); ZZ=[(CX+_z9.uniform(-46,46),y) for y in range(-60,2000,80)]
def run(u,f=2.6):
    o=[]
    for s in (-1,1):
        a=math.sin(u*2*math.pi*f+(0 if s<0 else math.pi)); k=max(0,a); o.append((s*70,470-34*k,s*(74+14*k),622-190*k))
    return tuple(o)
def v9(c,t):
    p=in3(ph(t,TDI,TDI+.55)); u=t-TDI
    if t>=TDI:
        bg(c,A1); rays(c,CX,760,1900,24,t*.25,al(PAP,.5)); q_=random.Random(3); rect(c,-20,560,1120,330,G0,K,12); [circ(c,q_.uniform(0,1080),q_.uniform(590,870)+9*abs(math.sin(t*9+i)),19,q_.choice([L2,C1,A1,G3,PAP]),K,4) for i in range(110)]
        rect(c,-20,880,1120,1060,G2,K,12); [pg(c,[(CX+(a-CX)*.5,886),(CX+(a+150-CX)*.5,886),(CX+(a+150-CX)*2.6,1940),(CX+(a-CX)*2.6,1940)],al(G3,.55)) for a in range(-600,1700,300)]; path(c,[(CX-300,886),(CX-760,1940)],PAP,14); path(c,[(CX+300,886),(CX+760,1940)],PAP,14); oval(c,CX,1130,230,44,None,PAP,11)
        s=lerp(1.5,.86,out3(ph(t,TDI,T10))); y=lerp(1300,1110,out3(ph(t,TDI,T10)))-22*abs(math.sin(u*2*math.pi*2.6)); oval(c,CX,y+660*s,190*s,24*s,al(K,.45)); k=math.sin(u*2*math.pi*2.6); pele(c,CX,y,s,legs=run(u),aL=.6+.5*k,aR=.6-.5*k,bL=.8,bR=.8,rot=.03*k,t=t)
    if p<1:
        for sd in (-1,1):
            c.save(); c.translate(sd*p*1000,p*p*500); c.rotate(sd*p*.5); c.new_path(); poly(c,ZZ+([(-80,1960),(-80,-80)] if sd<0 else [(1160,1960),(1160,-80)])); c.clip(); z=1.16+.05*ph(t,T9,TDI); c.translate(CX,960); c.scale(z,z); c.rotate(-.03); rect(c,-700,-1100,1400,2200,PAP); tone_(c,300,-1100,300,2200,al(C3,.6),26,.3); [rect(c,-420,-780+i*100,(700,820,560,780,640)[i%5],36,K,None,0,8) for i in range(16) if i not in (6,7,8,9)]; stamp(c,0,0,'OYNAMASIN!',-.10,L1,1.,1.75); c.restore(); c.new_path()
            if p>0: c.save(); c.translate(sd*p*1000,p*p*500); c.rotate(sd*p*.5); path(c,ZZ,C3,22); path(c,ZZ,PAP,10); c.restore()
    if t>=TSU: typed(c,'SAHADA!',380,760,t,TSU,K,A1,-.03,300)
    elif t<TDI: typed(c,'HOCA NE DEDİ?',330,860,t,T9+.05)
# ------------------------------------------------ 10 three from above; then over the defender's head
_p10=TL['lines']['c2']['pauses']; TFI=S('c2')+(_p10[-1][1] if _p10 else 1.4)-.08; TUC=WD('c2','üç')-.05; TIK=WD('c2','iki')-.02; T11=S('c3')-.08; GG=[T10+.34,TUC,TUC+.30]; [sfx(g,'goal',1.,-.3+.3*i) for i,g in enumerate(GG)]; [sfx(g+.01,'net',.8) for g in GG]; sfx(GG[-1],'crowd2',.9); sfx(TFI,'whoosh',.7); sfx(TFI+.12,'kick',.9); sfx(TIK,'goal',1.2); sfx(TIK+.34,'goal',1.3); sfx(TIK+.34,'crowd',1.2)
PTH=[spline([(230,1500),(330,1180),(240,900),(430,560)],14),spline([(860,1420),(700,1150),(840,860),(560,545)],14),spline([(540,1620),(430,1330),(700,1050),(660,565)],14)]
def board(c,a,b,x,y,top,q=1.):
    with at(c,x,y,q):
        rect(c,-480,-120,960,240,K,C1,9,18); text(c,J8,top,0,-58,42,A1,.5,.06); text(c,LG,a[0],-440,74,min(112,fit(LG,a[0],300)),C1); text(c,LG,b[0],440,74,min(112,fit(LG,b[0],240)),C1,1.); text(c,LG,f'{a[1]} - {b[1]}',0,78,136,A1,.5)
def v10(c,t):
    if t<TFI:
        bg(c,G2); [rect(c,0,i*260-60,1080,130,al(G3,.45)) for i in range(8)]; tone_(c,0,1000,1080,920,al(G1,.55),30,.3); path(c,[(120,620),(120,1180),(960,1180),(960,620)],PAP,13); path(c,[(320,620),(320,800),(760,800),(760,620)],PAP,13); line(c,(-20,620),(1100,620),PAP,15); oval(c,CX,1180,150,90,None,PAP,11); 
        hits=[(x_,y_,-1.*math.exp(-6*(t-g))*math.cos(14*(t-g)),80) for (x_,y_),g in zip(((430,540),(560,530),(660,545)),GG) if 0<=t-g<.6]; rect(c,300,470,480,150,al(K,.5)); net(c,300,470,780,620,38,hits,PAP,4); path(c,[(300,624),(300,466),(780,466),(780,624)],K,34,cap=0); path(c,[(300,624),(300,466),(780,466),(780,624)],PAP,20,cap=0)
        n=0
        for i,(P,g) in enumerate(zip(PTH,GG)):
            a=g-.34; p=ph(t,a,g)
            if p>0: lace(c,P,p,w=20,col=(A1,C1,A1)[i],tips=False,weave=True,shadow=(10,14,al(K,.4))); circ(c,P[0][0],P[0][1],52,A1,K,10); text(c,LG,'10',P[0][0],P[0][1]+25,70,G0,.5); x,y=pt(P,p); ballq(c,x,y,40,t*14)
            if t>=g: n+=1; burst(c,P[-1][0],P[-1][1],t,g,60,260,14,A1,16,.3)
        for i,(x,y) in enumerate(((430,1000),(640,900),(330,760),(770,1040))): circ(c,x+26*math.sin(t*3+i),y+16*math.cos(t*4+i),46,C1,K,10); line(c,(x+26*math.sin(t*3+i)-26,y+16*math.cos(t*4+i)),(x+26*math.sin(t*3+i)+26,y+16*math.cos(t*4+i)),G1,14)
        board(c,('BREZİLYA','5'),('FRANSA','2'),CX,320,'YARI FİNAL',back(ph(t,T10,T10+.18),1.2))
        if n: g=GG[n-1]; out(c,str(n),CX,1560,620*(1+.25*(1-out3(ph(t,g,g+.14)))),A1,K,38)
        return
    u=t-TFI; bg(c,C2); rays(c,CX,900,1900,22,t*.2,al(PAP,.7)); rect(c,-20,1500,1120,460,G2,K,13); tone_(c,0,1510,1080,420,al(G1,.8),30,.31)
    q=ph(t,TFI+.10,TIK-.02); bx=lerp(250,800,q); by=1440-4*820*q*(1-q) if q<1 else 1440; arc=[(lerp(250,800,a),1440-4*820*a*(1-a)) for a in np.linspace(0,max(.01,q),30)]; path(c,arc,al(K,.55),12,[8,26])
    pele(c,530,1085,.82,num='',col=A1,trim=G2,sh=G2,sock=A1,hair='short',skin=hx('D9A06C'),hc=L3,aL=2.3+.2*math.sin(t*14),aR=2.3,bL=.3,bR=.3,t=t,rot=.04*math.sin(t*9)); px=lerp(150,820,io(ph(t,TFI+.05,TIK-.05))); k=max(0,math.sin(math.pi*ph(t,TIK-.1,TIK+.2))); final(c,px,1190,.68,legs=((-76,470,-84,622),(lerp(76,150,k),lerp(470,400,k),lerp(84,240,k),lerp(622,440,k))) if t>TIK-.1 else run(u),aL=.9,aR=.9,bL=.6,bR=.6,rot=-.05,t=t)
    if t<TIK: ballq(c,bx,by,50,t*12)
    else: w=t-TIK; ballq(c,800+w*2400,1440-w*2600,50+w*120,t*14); burst(c,800,1440,t,TIK,60,320,16,L2,18,.3)
    board(c,('BREZİLYA','5'),('İSVEÇ','2'),CX,320,'FİNAL',back(ph(t,TFI,TFI+.18),1.2))
    for i,g in enumerate((TIK,TIK+.34)):
        if t>=g: out(c,'GOL!',(330,750)[i],(680,900)[i],280*(1+.3*(1-out3(ph(t,g,g+.14)))),A1,K,32)
# ------------------------------------------------ 11 champion; tears; no telephone
_p11=TL['lines']['c3']['pauses']; TAM=S('c3')+(_p11[0][1] if _p11 else 1.5)-.06; TSY=S('c3')+(_p11[1][1] if len(_p11)>1 else 2.6)-.06; T12=S('q')-.08; sfx(T11,'crowd',1.3); sfx(T11+.02,'ding',1.); sfx(TAM,'puff',.8); [sfx(TAM+.2+.22*i,'pop',.3) for i in range(4)]; sfx(TSY,'slide',.9); [sfx(TSY+.1+.16*i,'tick',.9) for i in range(5)]; sfx(TSY+.95,'snap',.8)
_mp=None
def wmap(c):
    global _mp
    if _mp is None:
        _mp,d=surf(W,H); M=Map(-16,20,CX,1000,11.5); 
        for g in {g['properties']['name'] for g in kit_topo()['objects']['countries']['geometries']}:
            if g in ('Antarctica','Russia','Fiji'): continue
            try: R=country(g)
            except Exception: continue
            if max(r[:,0].max() for r in R)>-90 and min(r[:,0].min() for r in R)<40: M.draw(d,g,A1 if g in ('Brazil','Sweden') else G3,G1,4,12)
    c.set_source_surface(_mp,0,0); c.paint()
import kit as _k
def kit_topo(): return _k._topo()
def v11(c,t):
    if t<TAM:
        u=t-T11; bg(c,A1); rays(c,CX,980,1900,24,t*.4,al(PAP,.6)); q=back(ph(t,T11,T11+.26),1.4); circ(c,CX,1000,430,al(L2,.9),K,14); cup(c,CX,1010+(1-q)*900,2.45+.05*math.sin(t*7),A1,.05*math.sin(t*5)); confetti9(c,t,T11-.4)
        typed(c,'DÜNYA ŞAMPİYONU',380,930,t,T11+.06,K,A1); pill(c,'BREZİLYA’NIN İLK KUPASI',CX,1590,52,G0,C1,K); return
    if t<TSY:
        u=t-TAM; bg(c,G3); tone_(c,0,0,1080,1920,al(G2,.9),34,.33); circ(c,CX,1000,520,al(C2,.5)); confetti9(c,t,T11-.4); rect(c,-20,1700,1120,300,G1,K,12); b=7*math.sin(t*15); z=1+.07*ph(t,TAM,TSY); c.save(); c.translate(CX,1000); c.scale(z,z); c.translate(-CX,-1000)
        final(c,140,1130,.92,num='6',aL=.3,aR=.2,t=t); final(c,940,1130,.92,num='8',aL=.2,aR=.3,t=t); final(c,CX,1180+b*.4,.88,aL=1.0,aR=1.0,bL=2.0,bR=2.0,bow_=58+b*.5,t=t)
        for a,bx,s in (((215,985),(470,1085),1),((865,985),(610,1085),-1)): line(c,a,bx,K,74); line(c,a,bx,SK,54); line(c,a,(lerp(a[0],bx[0],.35),lerp(a[1],bx[1],.35)),K,92,0); line(c,a,(lerp(a[0],bx[0],.33),lerp(a[1],bx[1],.33)),G1,74,0); circ(c,bx[0],bx[1],38,SK,K,9)
        for i in range(6): w=(t*1.3+i*.19)%1.; drop(c,CX+(-1 if i%2 else 1)*(80+50*w),900+w*w*760,1.)
        c.restore(); typed(c,'AMA AĞLIYORDU',380,900,t,TAM+.02); return
    u=t-TSY; z=1+.05*ph(t,TSY,T12); bg(c,G0); tone_(c,0,0,1080,1920,al(G1,1.),30,.32); c.save(); c.translate(CX,1000); c.scale(z,z); c.translate(-CX,-1000); wmap(c); M=Map(-16,20,CX,1000,11.5); a=M(16,61); b=M(-49,-22.3); a=(float(a[0]),float(a[1])); b=(float(b[0]),float(b[1])); P=spline([a,(a[0]-240,a[1]+60),(b[0]+150,b[1]-560),b],20); p=.66*out3(ph(t,TSY+.05,TSY+.95)); lace(c,P,p,w=22,tips=False,shadow=(10,14,al(K,.5)))
    path(c,P,al(C1,.5),8,[10,26]); circ(c,a[0],a[1],26,L2,K,9); circ(c,b[0],b[1],26+10*abs(math.sin(t*7)),L2,K,9); pill(c,'PELÉ',a[0],a[1]+118,54,A1,K,K); pill(c,'BABASI',b[0]+30,b[1]+110,54,PAP,K,K)
    if t>TSY+.95: x,y=pt(P,.68); k=back(ph(t,TSY+.95,TSY+1.1),1.5); [line(c,(x-50*k,y-50*k*s),(x+50*k,y+50*k*s),K,40) for s in (-1,1)]; [line(c,(x-50*k,y-50*k*s),(x+50*k,y+50*k*s),L3,22) for s in (-1,1)]
    c.restore(); typed(c,'BABAMA SÖYLEMEM LAZIM!',330,960,t,TSY+.02,A1,K,d=.5); pill(c,'TELEFON YOK',CX+130,1250,58,K,A1,C1) if t>TSY+.95 else None
def confetti9(c,t,t0): F.confetti(c,t,t0); c.save(); c.translate(0,820); F.confetti(c,t,t0); c.restore()
# ------------------------------------------------ 12 the question: three papers and a ballot box
TYR=WD('q','yarın')-.08; TYO=WD('q','Yorum')-.08; T13=S('z')-.14; sfx(T12,'slide',.7); [(sfx(TYR+.02+.2*i,'click',1.1),sfx(TYR+.04+.2*i,'paper',.9)) for i in range(3)]; sfx(TYO+.28,'thunk',1.); sfx(TYO,'whoosh',.5)
def glove(c,s,col):
    with at(c,0,0,s): 
        for q in (0,1): [line(c,(-60+i*40,0),(-78+i*52,-118+abs(i-1.5)*18),(K,col)[q],(56,36)[q]) for i in range(4)]; line(c,(-60,40),(-130,-10),(K,col)[q],(56,36)[q])
        rect(c,-84,-24,168,130,col,K,10,30); rect(c,-76,96,152,50,K,K,8,8); circ(c,0,30,34,PAP,K,7)
def statue(c,s):
    with at(c,0,0,s): man(c,0,-62,.27,num='10',col=C3,trim=C3,ink=K,sh=C3,sock=C3,aL=.3,aR=2.7,hair='short'); rect(c,-90,112,180,52,L0,K,9,4)
def v12(c,t):
    bg(c,L1); rays(c,CX,1300,1900,22,t*.12,al(L0,.5)); tone_(c,0,1300,1080,620,al(K,.35),32,.31); s_='YARIN KİM?' if t>=TYR else 'SONU BİRAZDAN'; out(c,s_,CX,372,min(250,fit(LG,s_,880)),A1 if t>=TYR else C1,K,28)
    dp=in3(ph(t,TYO,TYO+.28))
    rect(c,230,1176,620,60,K,None,0,10)
    for i,(nm,x,y,r) in enumerate((('ALEX',230,760,-.07),('RÜŞTÜ',850,760,.07),('SEN YAZ',CX,820,.0))):
        q=back(ph(t,T12+.02+.07*i,T12+.26+.07*i),1.2); on=t>TYR+.02+.2*i; z=(1,1,1.02)[i]*(1+.10*math.sin(math.pi*ph(t,TYR+.02+.2*i,TYR+.28+.2*i))); yy=y+(1-q)*1300+6*math.sin(t*4+i*2)+(620*dp if i==2 else 0)
        c.save()
        if i==2: c.new_path(); c.rectangle(0,0,1080,1200); c.clip()
        with at(c,x,yy,z,r*(1+.3*math.sin(t*3+i))):
            rect(c,-165+12,-240+16,330,480,al(K,.4),None,0,8); rect(c,-165,-240,330,480,PAP,K,11,8); rect(c,-138,-212,276,290,(G3,A2,L2)[i] if on else C3,K,8)
            if on:
                with at(c,0,-66): (statue(c,.95) if i==0 else glove(c,.95,C1) if i==1 else text(c,LG,'?',0,LG.cap*120*(1+.08*math.sin(t*9)),240*(1+.08*math.sin(t*9)),PAP,.5))
                z2=min(112,fit(LG,nm,285)); text(c,LG,nm,0,160+LG.cap*z2/2,z2,K,.5)
        c.restore()
    sq=1+.03*math.sin(math.pi*ph(t,TYO+.26,TYO+.5)); 
    with at(c,CX,1560,1,0,sq): rect(c,-400,-360,800,370,G1,K,14,14); rect(c,-430,-376,860,64,G2,K,13,10); rect(c,-250,-358,500,24,K); tone_(c,120,-300,270,300,al(K,.45),20,.31); circ(c,0,-155,0.01,K); text(c,LG,'OY SANDIĞI',0,-118,150,A1,.5)
    if t>TYO: pill(c,'En çok istenen yarın burada',CX,1525,47,K,A1)
# ------------------------------------------------ 13 the report was right; and the stamp comes down again
_z2=TL['lines']['z']['pauses']; TCK=WD('z','çocuktu')-.10; TAS=S('z')+(_z2[0][1] if _z2 else 2.2)-.05; TST=WD('z','sözünü')-.10; TFL=END-.62; sfx(T13,'paper',1.); sfx(T13+.04,'whoosh',.6); sfx(TCK-.05,'tick',1.2); sfx(TCK+.02,'slide',.6); sfx(TST,'flip',1.); sfx(TST+.14,'ding',1.2); sfx(TFL,'whoosh',.9); sfx(TFL+.18,'flip',.6); sfx(END+TH-.01,'stamp',1.2)
def v13(c,t):
    tt=t-END; f=io(ph(t,TFL,TFL+.36)); g=io(ph(t,TST-.14,TST+.14)); tick=(ph(t,TCK-.06,TCK+.16) if t<TFL else 1.,1.)
    z=lerp(lerp(1.62,2.05,g),1.,f); cx=lerp(lerp(390,338,g),CX,f); cy=lerp(lerp(1215,1035,g),1085,f)
    a=ph(t,TST-.02,TST+.22); b=ph(t,TFL+.16,TFL+.34); tu=abs(math.cos(math.pi*a)) if a<1 else abs(math.cos(math.pi*b)); face=0 if b>=.5 else 2 if a>=.5 else (1 if t>=TCK else 0)
    desk(c,tt,face,tt>=TH,z,cx,cy,out3(ph(t,TFL+.10,END-.08)),tick,tu)
    if t<TAS-.1: typed(c,'RAPOR HAKLIYDI',1500,900,t,T13+.10,K,A1)
    if TST<=t<TFL+.05: typed(c,'SÖZÜNÜ TUTTU',342,930,t,TST+.06,K,A1)
SHOTS=[(0,v1),(TOY,v1),(T2,v2),(TPS,v2),(T3,v3),(TRU,v3),(T4,v4),(TIL,v4),(T5,v5),(TSO,v5),(T6,v6),(TBB,v6),(T7,v7),(TOK,v7),(T8,v8),(TPD,v8),(T9,v9),(T10,v10),(TFI,v10),(T11,v11),(TAM,v11),(TSY,v11),(T12,v12),(T13,v13),(TST,v13),(TFL,v13)]; _S=None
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
