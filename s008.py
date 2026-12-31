import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,SFX
EP=os.path.join(HERE,'s008'); tl.GAP.update({'a1':0.,'a2':.04,'a3':.06,'a4':.08,'a5':.06,'b1':.1,'b2':.08,'o':.1,'c1':.1,'c2':.06,'d1':.14,'q':.1,'z':.1})
TL=tl.build(EP); _z=TL['lines']['z']; _d=_z['t1']-_z['t0']; END=round(math.ceil((_z['t0']+_d+.06)/.6-1e-6)*.6,3); _z['t0']=round(END-_d-.06,3); _z['t1']=round(END-.06,3); TL['end']=END   # the last word ends where the first begins
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2'); SK=hx('C98A50'); HR=hx('1B0E08'); MUD=hx('5E3219')
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.012,x=CX): z=min(mx,fit(LG,s,w)); rise(c,LG,s,x,y,z,col,t,t0,.5,st=st,d=.3); return z
def out(c,s,x,y,z,col,edge=K,w=24): c.new_path(); LG.path(c,s,x,y,z,0,.5); stroke(c,edge,w,keep=True); fill(c,col)
def bigo(c,s,y,w,col,t,t0,mx=300,x=CX):
    if t>=t0: z=min(mx,fit(LG,s,w))*(1+.28*(1-out3(ph(t,t0,t0+.16)))); out(c,s,x,y,z,col,K,26)
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def ell(c,x,y,a,b): c.save(); c.translate(x,y); c.scale(max(a,.01),max(b,.01)); c.new_sub_path(); c.arc(0,0,1,0,2*math.pi); c.restore()
def oval(c,x,y,a,b,col,edge=None,w=8): c.new_path(); ell(c,x,y,a,b); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def rect(c,x,y,w,h,col,edge=None,lw=8,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); fill(c,col,True); stroke(c,edge,lw,0) if edge else c.new_path()
def pg(c,pts,col,edge=None,w=8): c.new_path(); poly(c,pts); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def tone_(c,x,y,w,h,col,p=26,r=.30): c.new_path(); c.rectangle(x,y,w,h); fill(c,dots(col,p,r))
def line(c,a,b,col,w,cap=1): c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c,col,w,cap)
def path(c,pts,col,w,dash=None,cap=1): c.new_path(); poly(c,pts,False); stroke(c,col,w,cap,dash)
def pill(c,s,x,y,z,face=K,ink=C1,edge=None): w=J8.w(s,z,.04)+z*1.1; rect(c,x-w/2,y-z*1.02,w,z*1.5,face,edge,6,z*.4); text(c,J8,s,x,y+.02*z,z,ink,.5,.04)
_r=random.Random(808)
RAIN=[(_r.uniform(-200,1100),_r.uniform(0,1920),_r.uniform(50,120),_r.choice([1,1,2])) for _ in range(85)]
def rain(c,t,a=.42,col=C1):
    """falls 1920 px in .6 s or 1.2 s, so that it stands the same at the end as at the start"""
    c.new_path()
    for x,y,l,k in RAIN: yy=(y+3840*t/k)%2100-120; xx=x+.16*yy; c.move_to(xx,yy); c.line_to(xx+.16*l,yy+l)
    stroke(c,al(col,a),4)
def splat(c,x,y,r,col=MUD,seed=1,edge=None):
    q=random.Random(seed); n=11; c.new_path(); poly(c,spline([(x+r*q.uniform(.62,1.25)*math.cos(i*2*math.pi/n),y+r*q.uniform(.62,1.25)*math.sin(i*2*math.pi/n)) for i in range(n)],6,True)); fill(c,col,True); stroke(c,edge,6) if edge else c.new_path()
def spray(c,x,y,t,t0,amp=1.,seed=1,col=L1,n=16,up=1.,d=.7):
    """clods of mud thrown up from (x,y)"""
    u=t-t0
    if not 0<=u<d: return
    q=random.Random(seed)
    for i in range(n):
        a=q.uniform(-2.7,-.44); v=q.uniform(500,1250)*amp; r=q.uniform(9,30)*amp**.5*(1-.5*u/d); X=x+math.cos(a)*v*u; Y=y+math.sin(a)*v*u*up+1700*u*u
        if Y<y+60: circ(c,X,Y,r,col,K,5)
# ------------------------------------------------ number ten, from behind: curls, broad shoulders, mud up to the knees
STAND=((-76,470,-84,622),(76,470,84,622))
def diego(c,x,y,sc,legs=STAND,aL=.32,aR=.32,bL=0.,bR=0.,num='10',col=C1,trim=G2,ink=G0,rot=0.,mud=1.,hair=HR,curls=True,dark=0.,sh=G2,wide=1.08,bow=0.,sock=C1,trousers=None,boots=True):
    D=lambda q:mix(q,G0,dark)
    with at(c,x,y,sc,rot):
        c.scale(wide,1)
        for i,(kx,ky,fx,fy) in enumerate(legs):
            hp=((-70,70)[i],300); kn=(kx,ky); ft=(fx,fy); a=D(trousers) if trousers else D(SK); b=D(trousers) if trousers else D(sock)
            line(c,hp,kn,K,102); line(c,hp,kn,a,86); line(c,kn,ft,K,92); line(c,kn,ft,b,76)
            if mud and not trousers: m=(lerp(kn[0],ft[0],.45),lerp(kn[1],ft[1],.45)); line(c,m,ft,D(L1),76); [circ(c,lerp(kn[0],ft[0],v)+dx,lerp(kn[1],ft[1],v),r,D(L1)) for v,dx,r in ((.16,-20,13),(.30,16,17),(.05,22,9))]
            up=math.hypot(ft[0]-kn[0],ft[1]-kn[1])<96
            if up:
                with at(c,ft[0],ft[1],1,.4*(-1 if i==0 else 1)): rr(c,-46,-40,92,146,42); fill(c,D(L1),True); stroke(c,K,8); [circ(c,sx,sy,9,D(C2),K,3) for sx in (-20,20) for sy in (0,40,80)]
            else: rect(c,ft[0]-48,ft[1]-26,96,64,D(L0),K,8,20)
        rr(c,-138,176,276,186,30); fill(c,D(trousers or sh),True); stroke(c,K,8); line(c,(0,262),(0,358),K,7)
        line(c,(0,-180),(0,-250),K,84); line(c,(0,-180),(0,-250),D(SK),68)
        for s,a,b in ((-1,aL,bL),(1,aR,bR)):
            sx,sy=s*116,-142; ex,ey=sx+s*math.sin(a)*122,sy+math.cos(a)*122; hx_,hy=ex+s*math.sin(a+b)*132,ey+math.cos(a+b)*132; long=trousers is not None
            line(c,(ex,ey),(hx_,hy),K,66); line(c,(ex,ey),(hx_,hy),D(col) if long else D(SK),52); circ(c,hx_,hy,33,D(SK),K,6)
            line(c,(sx,sy),(ex,ey),K,112,0 if not long else 1); line(c,(sx,sy),(ex,ey),D(col),96,0 if not long else 1); ux,uy=(ex-sx)/122,(ey-sy)/122
            if not long: line(c,(ex-ux*22,ey-uy*22),(ex,ey),D(trim),96,0)
        c.new_path(); c.move_to(-66,-206); c.curve_to(-120,-200,-164,-176,-168,-130); c.curve_to(-146,-40,-142,100,-144,214); c.line_to(144,214); c.curve_to(142,100,146,-40,168,-130); c.curve_to(164,-176,120,-200,66,-206); c.close_path(); fill(c,D(col),True); stroke(c,K,8,keep=True); c.save(); c.clip(); c.rectangle(60,-220,200,460); fill(c,dots(al(G0 if col!=C1 else C3,.6*(1-dark)),13,.31))
        if mud and not trousers: [splat(c,a,b,r,D(L1),q) for a,b,r,q in ((-108,190,46,1),(98,206,54,2),(-20,222,34,3),(118,40,22,4),(-122,30,17,5),(-60,150,14,6),(60,-160,13,7))]
        c.restore(); c.new_path()
        if num: rr(c,-70,-222,140,32,14); fill(c,D(trim),True); stroke(c,K,6); text(c,LG,num,0,132,262,D(ink),.5)
        hy=-300+34*bow
        for s in (-1,1): circ(c,s*62,hy+14,15,D(SK),K,6)
        if curls:
            P=[(70*math.cos(i*2*math.pi/11+.2),70*math.sin(i*2*math.pi/11+.2)-6) for i in range(11)]
            [circ(c,a,hy+b,31,K) for a,b in P]; [circ(c,a,hy+b,24,D(hair)) for a,b in P]; circ(c,0,hy-4,68,D(hair)); [path(c,[(a*.62+9*math.cos(q),hy+b*.62+9*math.sin(q)) for q in np.linspace(i,i+4.2,9)],al(L2,.75*(1-dark)),5) for i,(a,b) in enumerate(P)]
        else: oval(c,0,hy,62,72,D(hair),K,7)
def carf(c,x,y,sc,col,plate_='',lights=0.,drk=0.,rot=0.):
    """a boxy little car of the eighties, seen from the front; (x,y) = ground under its middle"""
    D=lambda q:mix(q,G0,drk)
    with at(c,x,y,sc,rot):
        for s in (-1,1): rect(c,s*215-46,-110,92,112,K,None,0,18)
        pg(c,[(-190,-300),(-150,-478),(150,-478),(190,-300)],D(col),K,12); pg(c,[(-160,-306),(-128,-450),(128,-450),(160,-306)],D(G1),K,8); pg(c,[(-90,-306),(-40,-450),(20,-450),(-30,-306)],al(C1,.22)); [line(c,(-90+s*120,-308),(-10+s*120,-380),K,9) for s in (0,1)]
        rect(c,-280,-316,560,220,D(col),K,12,34); tone_(c,-262,-190,524,84,al(K,.45),17,.32); rect(c,-140,-276,280,84,K,None,0,12); [line(c,(-122,-262+i*19),(122,-262+i*19),D(C3),5,0) for i in range(4)]
        for s in (-1,1): rect(c,s*208-52,-284,104,100,mix(D(C2),PAP,lights),K,10,16); [line(c,(s*208-30+j*30,-276),(s*208-30+j*30,-192),al(C3,.8),4,0) for j in range(3)]; rect(c,s*212-40,-178,80,24,D(A2),K,6,6)
        rect(c,-292,-142,584,48,D(C3),K,10,20)
        if plate_ is not None: rect(c,-104,-170,208,62,PAP,K,8,8); text(c,LG,plate_,0,-124,52,K,.5,.04) if plate_ else None
def glow(c,x,y,r,a,col=PAP): [circ(c,x,y,r*q,al(col,a*w)) for q,w in ((1.,.18),(.66,.25),(.4,.4))]
def cartop(c,x,y,rot,sc,col):
    with at(c,x,y,sc,rot):
        rect(c,-96+14,-190+16,192,380,al(K,.4),None,0,44); rect(c,-96,-190,192,380,col,K,10,44); pg(c,[(-76,-96),(76,-96),(62,-40),(-62,-40)],G1,K,7); pg(c,[(-62,96),(62,96),(76,140),(-76,140)],G1,K,7); rect(c,-62,-34,124,124,mix(col,C1,.18),K,6,12); [rect(c,s*70-18,-196,36,20,PAP,K,5,6) for s in (-1,1)]; tone_(c,20,-160,60,320,al(K,.4),16,.3)
# ------------------------------------------------ the car park: the first and the last picture
PJ=.6; HOP=lambda t:(t%PJ)/PJ
def mudfloor(c,y0,seed=3,col=L1):
    rect(c,-60,y0,1240,2000-y0,col); tone_(c,-60,y0,1240,2000-y0,al(L0,.8),30,.30); q=random.Random(seed)
    for i in range(9): x,y=q.uniform(0,1080),lerp(y0+30,1880,(i+.5)/9); w=lerp(60,190,(y-y0)/(1920-y0)); oval(c,x,y,w,w*.19,G1); oval(c,x-w*.1,y-w*.03,w*.72,w*.10,al(C2,.50))
def barrier(c,a,sign=0.,pop=1.):
    """the arm of the car park, a = angle, 0 shut"""
    with at(c,46,1236,1,a):
        c.save(); c.new_path(); rr(c,0,-34,1120,68,14); fill(c,C1,True); c.clip(); c.new_path(); [pg(c,[(i*150,-40),(i*150+75,-40),(i*150+35,40),(i*150-40,40)],K) for i in range(9)]; c.restore(); c.new_path(); rr(c,0,-34,1120,68,14); stroke(c,K,11)
        if sign>0:
            with at(c,494,40,pop,-a+.10*math.sin(sign*9)*math.exp(-2.4*sign)): [line(c,(s*150,-30),(s*150,40),K,12) for s in (-1,1)]; rect(c,-250,30,500,190,A1,K,14,20); text(c,LG,'YASAK',0,30+95+LG.cap*82,164,K,.5,.03)
    rect(c,-20,1130,130,560,A1,K,12,14); rect(c,4,1180,76,60,K,None,0,8); tone_(c,50,1140,54,540,al(L1,.7),17,.3)
def lot(c,t,ba=-1.60,sign=0.,title=1.,z=1.,pop=1.):
    bg(c,G0); tone_(c,0,0,1080,1000,al(G1,1.),34,.33); c.save(); c.translate(CX,1200); c.scale(z,z); c.translate(-CX,-1200)
    mudfloor(c,1090); line(c,(-60,1090),(1140,1090),K,12,0)
    for x,y,s,col,pl in ((228,1180,.72,G2,'NA 1985'),(872,1180,.72,L2,'NA 1010')): carf(c,x,y,s,col,pl,1.); [glow(c,x+q*208*s,y-234*s,150,.75) for q in (-1,1)]
    p=HOP(t); k=math.sin(math.pi*p); up=max(0,1-abs(p-0)/.22)+max(0,1-abs(p-1)/.22); b=.0
    kx,ky,fx,fy=lerp(80,150,up),lerp(470,392,up),lerp(88,214,up),lerp(622,452,up); dy=-14*up
    oval(c,CX,1586,230,30,al(K,.45)); diego(c,CX,980+dy,.94,((-76,470,-84,622+dy*-1),(kx,ky,fx,fy)),.75+.25*up,.95+.35*up,.55,.5,rot=-.03*up)
    bx=lerp(766,766,p)+26*math.sin(math.pi*p); by=1372-4*760*p*(1-p); ballq(c,bx,by,72,t*2*math.pi/PJ); 
    [circ(c,766+math.cos(a_)*(60+240*p),1390+math.sin(a_)*(60+200*p)+260*p*p,13*(1-p),L1,K,4) for a_ in (-2.6,-2.1,-1.2,-.7,-.3) if p<.5]
    rain(c,t); barrier(c,ba,sign,pop); c.restore()
    if title>0: out(c,'MARADONA',CX,lerp(100,430,title),fit(LG,'MARADONA',880),C1,K,30)
def tag2(c,s,t,y=600,mx=190,w=820,col=A1): out(c,s,CX,y,min(mx,fit(LG,s,w)),col,K,24)
# ------------------------------------------------ 1
TYA=WD('a1','yasak')-.06; T2=S('a2')-.05; [sfx(PJ*i+.0,'kick',.8) for i in range(4) if PJ*i<T2]; sfx(0.,'thunk',1.); sfx(TYA+.02,'whoosh',.7); sfx(TYA+.12,'stamp',1.2); sfx(TYA+.14,'boom',.8)
def v1(c,t):
    # the arm is already down at second 0; at "yasakladılar" the sign jumps at the viewer
    p=back(ph(t,TYA+.10,TYA+.30),1.4); c.save(); c.translate(0,shake(t,TYA+.12,20,14,8)); lot(c,t,-.05*abs(math.sin(t*16))*math.exp(-6*t),t+.5,z=1+.13*p,pop=1+.32*p); c.restore()
# ------------------------------------------------ 2 through the barrier, then the car park from above
TOT=WD('a2','Hem')-.04; TBR=T2+.16; T3=S('a3')-.08; sfx(T2,'whoosh',.9); sfx(TBR,'snap',1.2); sfx(TBR,'kick',1.2); sfx(TBR+.03,'crowd2',.5); sfx(TOT,'slide',.8); [sfx(TOT+.2+.27*i,'kick',.6) for i in range(6)]
def v2(c,t):
    if t<TOT:
        u=t-TBR; bg(c,A1); rays(c,CX,1050,1900,20,t*.3,al(A2,.6)); rect(c,-20,1560,1120,500,L1); tone_(c,-20,1560,1120,500,al(L0,.8),30,.3); line(c,(-20,1560),(1100,1560),K,12,0)
        q=out3(ph(t,T2-.02,TBR+.10)); k=shake(t,TBR,26,14,7); c.save(); c.translate(k,k*.5)
        diego(c,CX,lerp(1500,930,q)-30*math.sin(6*max(0,u)),lerp(.7,1.08,q),((-150,420,-210,300),(150,430,190,560)),2.3,2.5,.25,.2,rot=.05*math.sin(t*9))
        for s in (-1,1):
            w=max(0,u); ang=s*(.10+2.2*w) if u>0 else 0; dx,dy=s*760*w,-300*w+1500*w*w
            with at(c,CX+s*(12 if u<0 else 40)+dx,1230+dy,1,ang):
                c.save(); c.new_path(); c.rectangle(0 if s>0 else -640,-46,640,92); fill(c,C1,True); c.clip(); c.new_path(); [pg(c,[(i*170,-50),(i*170+85,-50),(i*170+45,50),(i*170-40,50)],K) for i in range(-5,5)]; c.restore(); c.new_path(); c.rectangle(0 if s>0 else -640,-46,640,92); stroke(c,K,13)
        burst(c,CX,1230,t,TBR,120,460,18,PAP,20,.3); q_=random.Random(5)
        if u>0: [pg(c,[(CX+a*u*1.4+j[0],1230+b*u+900*u*u+j[1]) for j in ((-20,-8),(24,-14),(10,22))],C1,K,5) for a,b in [(q_.uniform(-900,900),q_.uniform(-900,-100)) for _ in range(14)]]
        c.restore(); bigo(c,'AMA ÇIKTI!',430,900,C1,t,T2+.03,330); return
    u=t-TOT; p=ph(t,TOT,T3+.1); bg(c,L1); tone_(c,0,0,1080,1920,al(L0,.8),32,.30); cy=-420*io(p); c.save(); c.translate(0,cy)
    for i in range(11):
        y=360+i*250; [line(c,(a,y),(b,y),al(PAP,.9),13,0) for a,b in ((-20,300),(780,1100))]
    for x,y,w in ((430,900,120),(650,1500,150),(470,2050,120),(600,560,90)): oval(c,x,y,w,w*.6,G1); oval(c,x-10,y-8,w*.7,w*.36,al(C2,.45))
    for i,col in enumerate((G2,A1,None,L3,G3,C2,A2,G1)):
        if col: cartop(c,126,485+i*250,math.pi/2+.03*math.sin(i*3),.92,col)
    for i,col in enumerate((L3,G3,C2,None,A1,G2,L2,G3)):
        if col: cartop(c,954,485+i*250,-math.pi/2+.03*math.sin(i*2+1),.92,col)
    W_=spline([(420,560),(640,760),(430,980),(650,1210),(440,1440),(640,1660),(480,1900)],14); g=cut(W_,0,p); path(c,g,al(PAP,.85),12,[30,22]) if len(g)>1 else None
    x,y=pt(W_,p); x2,y2=pt(W_,min(1,p+.02)); a=math.atan2(y2-y,x2-x); topman(c,x,y,a-math.pi/2,1.25,t,'10',C1,G0); ballq(c,x+100*math.cos(a)+14*math.sin(t*12),y+100*math.sin(a),36,t*12); c.restore(); rain(c,t,.35)
    s='OTOPARKTA ISINDI'; bigo(c,s,430,940,A1,t,TOT+.04,230)
def topman(c,x,y,rot,sc,t,num,col,ink,run=1.,arms=0.,hair=HR):
    """a player from straight above, running towards +y"""
    with at(c,x,y,sc,rot):
        w=math.sin(t*14)*run
        oval(c,12,14,84,48,al(K,.35)); [line(c,(s*26,0),(s*28,s*w*52),K,40) for s in (-1,1)]; [line(c,(s*26,0),(s*28,s*w*52),L0,28) for s in (-1,1)]
        for s in (-1,1): e=(s*92,-s*w*34+arms*50); line(c,(s*62,0),e,K,38); line(c,(s*62,0),e,SK,27); circ(c,e[0],e[1],17,SK,K,5)
        oval(c,0,0,80,40,col,K,8); circ(c,0,4,35,hair,K,7)
        if hair==HR: [circ(c,22*math.cos(i),4+22*math.sin(i),8,al(L2,.7)) for i in range(6)]
# ------------------------------------------------ 3 the most expensive player in the world
TPA=WD('a3','pahalı')-.10; TAR=WD('a3','arabaların')-.06; T4=S('a4')-.08; sfx(T3,'cloth',.9); sfx(TPA,'thunk',.8); sfx(TPA+.02,'ding',.8); sfx(TAR,'whoosh',.8); [sfx(TAR+.08+.09*i,'click',.9,-.6+.24*i) for i in range(5)]
def v3(c,t):
    if t<TAR:
        bg(c,C1); rays(c,CX,980,1900,22,t*.15,al(C2,.9)); q=back(ph(t,T3,T3+.22),1.3); sw=.10*math.sin((t-T3)*7)*math.exp(-.8*(t-T3)); rect(c,-20,560,1120,34,L1,K,10)
        with at(c,CX-60,578,q,sw):
            path(c,[(0,0),(0,40),(-190,150),(190,150),(0,40)],K,18); shirt(c,0,470,1.75,'10',C1,G2,G0); [splat(c,a,b,r,L1,s) for a,b,r,s in ((-160,755,52,11),(150,745,58,12),(60,560,24,13),(-140,520,20,14))]
        w=back(ph(t,TPA,TPA+.2),1.6)
        if w>0:
            with at(c,790,880,w,.28+.16*math.sin((t-TPA)*8)*math.exp(-1.6*(t-TPA))):
                path(c,[(-60,-190),(0,0)],K,9); pg(c,[(-190,90),(-90,0),(90,0),(190,90),(190,470),(-190,470)],A1,K,13); circ(c,0,56,24,C1,K,8); text(c,J8,'TRANSFER',0,190,58,K,.5,.02); text(c,LG,'DÜNYA',0,312,136,K,.5); text(c,LG,'REKORU',0,430,136,K,.5)
        bigo(c,'EN PAHALISI',430,860,A1,t,TPA,270) if t>=TPA else out(c,'DÜNYANIN',CX,430,270,C1,K,26)
    else:
        u=t-TAR; bg(c,G2); tone_(c,0,0,1080,1100,al(G1,.9),32,.32); mudfloor(c,1130,9); line(c,(0,1130),(1080,1130),K,12,0); z=1.18-.14*ph(t,TAR,T4); c.save(); c.translate(CX,1200); c.scale(z,z); c.translate(-CX,-1200)
        for i,(x,y,s,col) in enumerate(((60,1150,.6,A1),(330,1150,.6,C2),(750,1150,.6,L2),(1020,1150,.6,G3))): on=float(t>TAR+.08+.09*i); carf(c,x,y,s,col,'',on); [glow(c,x+q*208*s,y-234*s,110,.7) for q in (-1,1)] if on else None
        a=.9+.55*math.sin(u*9); diego(c,CX,1050,.80,((-110,470,-150,622),(110,470,150,622)),a+.9,2.0-a*.6,.4,.4,rot=.13*math.sin(u*9))
        for i,(x,y,s,col) in enumerate(((150,1800,1.0,L1),(930,1800,1.0,G1))): carf(c,x,y,s,col,('NA 84','NA 85')[i],1.); [glow(c,x+q*208*s,y-234*s,170,.6) for q in (-1,1)]
        c.restore(); rain(c,t,.35); bigo(c,'ARABALARIN ARASINDA',430,940,A1,t,TAR+.03,230)
# ------------------------------------------------ 4 the club's telephone, the insurance paper
TSK=WD('a4','Sakat')-.06; TOD=WD('a4','ödemezdi')-.05; T5=S('a5')-.06; [sfx(T4+.02+.13*i,'ding',.35) for i in range(5)]; sfx(TSK,'paper',1.); sfx(TSK+.30,'snap',.9); sfx(TOD,'stamp',1.4); sfx(TOD+.02,'boom',.8)
def handset(c,x,y,sc,rot,col=K):
    with at(c,x,y,sc,rot):
        c.new_path(); c.move_to(-250,40); c.curve_to(-200,-110,200,-110,250,40); stroke(c,K,96,keep=True); stroke(c,col,70)
        for s in (-1,1): rect(c,s*250-78,0,156,120,col,K,12,30); [circ(c,s*250+dx,70,7,K) for dx in (-34,0,34)]
def phone(c,x,y,sc,hs=True,jit=0.):
    with at(c,x,y,sc,.03*jit):
        pg(c,spline([(-300,250),(-250,20),(-120,-60),(120,-60),(250,20),(300,250)],8),L1,K,13); circ(c,0,130,118,PAP,K,11); circ(c,0,130,44,L1,K,9); [circ(c,86*math.cos(a),130+86*math.sin(a),17,K) for a in np.linspace(-2.4,2.6,10)]
        if hs: handset(c,0,-120-10*abs(jit),1.05,.04*jit,L2)
def v4(c,t):
    if t<TSK:
        j=math.sin(t*70)*(1 if (t-T4)%.52<.34 else .1); bg(c,L0); tone_(c,0,0,1080,1920,al(L1,.8),32,.31); circ(c,CX,1050,560,al(L1,.8)); rect(c,-20,1330,1120,700,G1,K,12); phone(c,CX,1070,1.32,True,j)
        for s in (-1,1): [path(c,[(CX+s*(430+k*52)+8*j,760-60*k+i*0),(CX+s*(500+k*52)+8*j,900),(CX+s*(430+k*52)+8*j,1040+60*k)],A1,17) for k in (0,1) for i in (0,)]
        bigo(c,'KULÜP KORKUYORDU',430,930,C1,t,T4+.03,250); return
    k=shake(t,TOD,20,14,8); bg(c,G1); tone_(c,0,0,1080,1920,al(G0,.8),32,.31); q=back(ph(t,TSK-.02,TSK+.2),1.1); c.save(); c.translate(k,k*.5)
    with at(c,CX,lerp(2600,1130,q),1,-.05-.2*(1-q)):
        rect(c,-380,-520,790,1090,al(K,.4)); rect(c,-400,-540,790,1090,PAP,K,11); rect(c,-400,-540,790,150,G2,K,11); text(c,LG,'SİGORTA',-5,-428,128,C1,.5,.06); text(c,J8,'No: 10',-350,-318,50,K); [line(c,(-350,-270+i*46),(350-(i==2)*200,-270+i*46),al(C3,.9),9,0) for i in range(3)]
        g=back(ph(t,TSK+.28,TSK+.42),1.5)
        with at(c,-20,240,1,0):
            for a,b,s in ((-1,-1,1),(1,1,1)): pass
            c.save(); c.new_path(); c.rectangle(-400,-600,800,560-0); c.clip(); c.new_path(); 
            with at(c,-20*g,0,1,-.13*g): rect(c,-62,-330,124,300,SK,K,11,30); rect(c,-66,-190,132,170,C1,K,11,16); [line(c,(-60,-150+i*36),(60,-150+i*36),G2,14,0) for i in range(2)]
            c.restore()
            with at(c,26*g,8*g,1,.16*g): rect(c,-60,-40,120,130,C1,K,11,10); boot(c,-110,240,.36,bow=True)
            if g>0: path(c,[(-120,-36),(-60,-58),(-24,-20),(20,-62),(60,-22),(124,-50)],K,14,cap=0); burst(c,0,-40,t,TSK+.28,90,260,14,A2,16,.25)
        if t>TOD: stamp(c,0,40,'ÖDEMEZ',-.22,L1,ph(t,TOD,TOD+.12),1.62)
    c.restore(); bigo(c,'SAKATLANIRSA?',430,900,A1,t,TSK+.04,250)
# ------------------------------------------------ 5 he puts the receiver down and turns out his pocket
TSI=WD('a5','Sigorta')-.06; TKE=WD('a5','kendi')-.06; T6=S('b1')-.1; sfx(T5,'thunk',1.); sfx(T5+.05,'click',1.); sfx(TSI,'cloth',1.1); [sfx(TSI+.16+.075*i,'ding' if i%4==0 else 'click',.42 if i%4==0 else .7) for i in range(22) if TSI+.16+.075*i<T6-.05]; sfx(TKE,'boom',.4)
_c=random.Random(12); COIN=[(_c.uniform(-420,420),_c.uniform(-760,-220),_c.uniform(0,6),_c.uniform(28,46)) for _ in range(46)]
def coin(c,x,y,r,rot): 
    w=abs(math.cos(rot)); oval(c,x+4,y+6,r*max(w,.15),r,K); oval(c,x,y,r*max(w,.15),r,A1,K,6); oval(c,x,y,r*.62*max(w,.12),r*.62,A2) if w>.3 else None
def v5(c,t):
    if t<TSI:
        u=t-T5; bg(c,A1); rays(c,CX,900,1900,20,t*.2,al(A2,.55)); rect(c,-20,860,1120,120,L1,K,12); rect(c,-20,980,1120,1000,L0); phone(c,360,560+40,.0001,False) if 0 else None
        with at(c,330,742,.62): pass
        phone(c,330,700,.62,False); a=.42*math.sin(u*6+.4)*math.exp(-.5*u); ex,ey=760+430*math.sin(a),900+430*math.cos(a)
        q=[(490,820),(620,790),(720,850)]; P=[(lerp(720,ex-30,i/26)+22*math.cos(i*1.9),lerp(850,ey-60,i/26)+16*math.sin(i*1.9)) for i in range(27)]; path(c,spline(q,8),K,26); path(c,P,K,24); path(c,spline(q,8),L2,12); path(c,P,L2,11)
        handset(c,ex,ey+140,1.0,math.pi/2+a,L2); bigo(c,'DİNLEMEDİ!',430,900,C1,t,T5+.04,330); return
    u=t-TSI; bg(c,G2); tone_(c,0,0,1080,1920,al(G1,.8),32,.31); k=5*math.sin(t*34)
    # shorts, close up, one pocket turned out
    pg(c,[(-40,900),(1120,900),(1180,1560),(600,1580),(560,1330),(520,1580),(-100,1560)],C1,K,16); rect(c,-60,860,1200,110,G0,K,14); [line(c,(x,900),(x,930),al(C1,.6),9) for x in range(20,1080,70)]; path(c,[(CX,960),(CX+4,1330)],K,10); [rect(c,a,1560,330,500,SK,K,14,40) for a in (70,690)]; path(c,[(486,880),(430,1120),(470,1190)],C2,18); path(c,[(560,880),(620,1090),(580,1170)],C2,18)
    tone_(c,860,980,260,560,al(C3,.9),22,.3); q=back(ph(t,TSI+.02,TSI+.2),1.5)
    with at(c,800+k*.4,1080,1,.22): path(c,[(-120,-60),(110,-90)],K,16); pg(c,[(-112,-60),(104,-88),(140*1,120*q+10),(70,250*q),(-60,240*q),(-130,100*q)],PAP,K,13); path(c,[(-60,-20),(-66,150*q)],C3,7); path(c,[(50,-40),(72,150*q)],C3,7)
    with at(c,250,1130,1,0): line(c,(-360,520),(-40,60),K,150); line(c,(-360,520),(-40,60),SK,126); circ(c,0,0,96,SK,K,13); [line(c,(20,-66+i*42),(92,-70+i*44),K,46) for i in range(4)]; [line(c,(20,-66+i*42),(92,-70+i*44),SK,30) for i in range(4)]
    for i,(vx,vy,r0,r) in enumerate(COIN):
        w=u-.12-.036*i
        if w>0: x,y=820+vx*w*.9,1290+vy*w*.9+1500*w*w; coin(c,x,y,r,r0+w*11) if y<2000 else None
    v=out3(ph(t,TSI+.1,T6-.45)); s=f'{max(1,int(round(12*v)))} MİLYON LİRET'; out(c,s,CX,430,fit(LG,'12 MİLYON LİRET',900),A1,K,26)
    if t>TKE: out(c,'KENDİ CEBİNDEN',CX,640,190*(1+.25*(1-out3(ph(t,TKE,TKE+.16)))),C1,K,24)
# ------------------------------------------------ 6 why? a cot at night
TBB=WD('b1','Bir')-.06; T7=S('b2')-.08; sfx(T6,'puff',.8); sfx(T6+.1,'kick',.8); sfx(TBB,'cloth',.8); [sfx(TBB+.25+.42*i,'ding',.35) for i in range(4)]
def cot(c,t,full=True,sc=1.):
    with at(c,CX,1290,sc):
        rect(c,-390,-250,780,560,al(K,.25),None,0,20)
        if full:
            pg(c,spline([(-250,120),(-240,20),(-120,-40),(60,-56+5*math.sin(t*4)),(230,-10),(260,120)],10),A1,K,11); [circ(c,a,b,20,PAP) for a,b in ((-60,30),(60,6),(150,60),(-10,90),(-140,60))]; circ(c,-212,-20,86,SK,K,10); path(c,[(-236,-104),(-214,-128),(-190,-110)],HR,12); path(c,spline([(-268,-26),(-250,-14),(-232,-26)],6),K,8); path(c,spline([(-206,-26),(-188,-14),(-170,-26)],6),K,8); rect(c,-262,16,66,30,PAP,K,6,14)
        rect(c,-390,120,780,70,C1,K,11,10); [rect(c,-370+i*98,-200,34,330,C1,K,9,14) for i in range(8)]; [rect(c,s*390-34,-330,68,700,C2,K,12,26) for s in (-1,1)]; rect(c,-380,-230,760,54,C1,K,11,20); rect(c,-380,250,760,60,C1,K,11,16)
def v6(c,t):
    if t<TBB:
        u=t-T6; bg(c,K); tone_(c,0,0,1080,1920,al(G0,1.),30,.33); s=1.+.5*(1-out3(ph(t,T6,T6+.2)))
        with at(c,CX,960,s*(1+.03*math.sin(t*5)),-.05): c.new_path(); q=spline([(-230,-250),(-190,-420),(0,-500),(200,-420),(240,-240),(120,-70),(10,30),(4,170)],14); poly(c,q,False); stroke(c,A1,120); 
        ballq(c,CX+18,960+330*s-60*abs(math.sin(u*9))*math.exp(-3*u),84,t*4); out(c,'NEDEN?',CX,1590,240,C1,K,24); return
    bg(c,G0); tone_(c,0,0,1080,1920,al(G1,1.),34,.33); rect(c,330,560,420,330,K,C2,20,10); c.save(); c.rectangle(340,570,400,310); c.clip(); c.new_path(); rect(c,330,560,420,330,G1); circ(c,640,650,46,C1); rain(c,t,.5); c.restore(); c.new_path(); line(c,(CX,560),(CX,890),C2,14,0); rect(c,-20,1640,1120,400,L0,K,10)
    z=1+.07*ph(t,TBB,T7); c.save(); c.translate(CX,1250); c.scale(z,z); c.translate(-CX,-1250); circ(c,CX,1150,470,al(A1,.16)); circ(c,CX,1150,340,al(A1,.16)); line(c,(CX,890),(CX,930),K,10); a=t*1.1
    for i in range(4): x=CX+210*math.cos(a+i*math.pi/2); y=930+18*math.sin(a+i*math.pi/2); line(c,(CX,926),(x,y),C2,10); line(c,(x,y),(x,y+60),C2,5); ballq(c,x,y+84,30,t) if i%2==0 else pg(c,[(x+(26 if j%2==0 else 11)*math.sin(j*math.pi/5),y+84-(26 if j%2==0 else 11)*math.cos(j*math.pi/5)) for j in range(10)],A1,K,5)
    cot(c,t); c.restore(); bigo(c,'BİR BEBEK İÇİN',430,900,A1,t,TBB+.05,260)
# ------------------------------------------------ 7 Naples to France, and an empty purse
TAI=WD('b2','Ailesinin')-.06; TYK=WD('b2','yoktu')-.06; T8=S('o')-.1; sfx(T7,'paper',.9); sfx(T7+.3,'whoosh',.7); [sfx(T7+.3+.12*i,'tick',.5) for i in range(9)]; sfx(TAI,'thunk',.8); sfx(TAI+.12,'creak',.6); sfx(TYK,'puff',.9)
def mapbg(q):
    bg(q,G1); tone_(q,0,0,1080,1920,al(G0,.75),32,.31); M=Map(7.4,44.6,CX,1010,62)
    for nm in ('Spain','Switzerland','Germany','Austria','Belgium','Luxembourg','Slovenia','Croatia','Bosnia and Herz.','Tunisia','Algeria','United Kingdom','Netherlands','Albania','Montenegro'): 
        try: M.draw(q,nm,G2,G0,5)
        except IndexError: pass
    M.draw(q,'France',C1,K,8); M.draw(q,'Italy',L2,K,8); 
def v7(c,t):
    if t<TAI:
        F.cached(c,'s8map',mapbg); M=Map(7.4,44.6,CX,1010,62); a=[float(v) for v in M(14.37,40.95)]; b=[float(v) for v in M(2.6,46.6)]; q=spline([a,(a[0]-190,a[1]-420),(b[0]+190,b[1]-150),b],16); p=io(ph(t,T7+.22,TAI-.12)); path(c,q,al(K,.4),9,[22,20]); g=cut(q,0,p); path(c,g,A1,17,[34,22]) if len(g)>1 else None
        x,y=pt(q,p); x2,y2=pt(q,min(1,p+.02)); an=math.atan2(y2-y,x2-x) if p<.98 else -2.9
        circ(c,a[0],a[1],24,A1,K,9); pill(c,'NAPOLİ',a[0]-120,a[1]+92,56); s=1+.12*math.sin(t*10); 
        with at(c,b[0],b[1],s): rect(c,-74,-74,148,148,PAP,K,12,26); rect(c,-20,-52,40,104,L1); rect(c,-52,-20,104,40,L1)
        pill(c,'FRANSA',b[0],b[1]+170,62)
        with at(c,x,y,.9,an): pg(c,[(-14,-14),(-70,-120),(-34,-120),(44,-14)],C2,K,8); pg(c,[(-14,14),(-70,120),(-34,120),(44,14)],C2,K,8); pg(c,[(-94,-6),(-128,-52),(-100,-52),(-62,-6)],C2,K,7); pg(c,[(-94,6),(-128,52),(-100,52),(-62,6)],C2,K,7); rect(c,-120,-22,240,44,PAP,K,8,22)
        bigo(c,'AMELİYAT FRANSA’DA',430,930,C1,t,T7+.05,230); return
    bg(c,L2); tone_(c,0,0,1080,1920,al(L1,.8),32,.31); op=back(ph(t,TAI+.06,TAI+.32),1.2); u=t-TYK; circ(c,CX,1080,440,al(L3,.6))
    with at(c,CX,1090,1.35,.04*math.sin(t*5)):
        pg(c,spline([(-270,20),(-300,170),(-210,270),(0,290),(210,270),(300,170),(270,20)],10),G2,K,13); oval(c,0,20,262,20+66*op,K); path(c,[(262*math.cos(a),20-(20+66*op)*math.sin(a)) for a in np.linspace(0,math.pi,24)],A1,28); path(c,[(262*math.cos(a),20+(20+66*op)*math.sin(a)) for a in np.linspace(0,math.pi,24)],K,38); path(c,[(262*math.cos(a),20+(20+66*op)*math.sin(a)) for a in np.linspace(0,math.pi,24)],A1,22); [circ(c,s*20,-46-60*op,20,A1,K,8) for s in (-1,1)]; tone_(c,60,120,170,130,al(G0,.8),16,.3); path(c,spline([(-180,150),(-120,210),(-40,232)],6),al(C1,.5),10)
    if u>-.1:
        for i in range(3): p=ph(t,TYK+.1*i,TYK+1.+.1*i); circ(c,CX+(i-1)*90,1080-420*p,(20+46*p),al(C2,.75*(1-p))) if 0<p<1 else None
        x,y=CX+40+170*math.sin(u*3),900-330*max(0,u)+0; w=abs(math.sin(t*26)); [pg(c,[(x,y),(x+s*70*w+6,y-46),(x+s*58*w+6,y+34)],C1,K,6) for s in (-1,1)]; rect(c,x-8,y-28,16,60,K,None,0,8)
    bigo(c,'PARA YOKTU',430,860,C1,t,TAI+.06,300)
# ------------------------------------------------ 8 bence: the mud pushes the cup off its shelf
TDK=WD('o','kazandığı')-.06; TBY=WD('o','büyüktü')-.08; T9=S('c1')-.1; sfx(T8,'whoosh',.6); sfx(T8+.1,'thunk',.8); sfx(TDK,'thunk',.9,.3); sfx(TBY-.02,'slide',.9); sfx(TBY+.12,'stamp',1.1); sfx(TBY+.14,'boom',.9)
def cup(c,x,y,sc,rot=0.):
    with at(c,x,y,sc,rot):
        for s in (-1,1): c.new_path(); c.move_to(s*120,-400); c.curve_to(s*250,-430,s*250,-250,s*92,-228); stroke(c,K,50,keep=True); stroke(c,A2,30)
        pg(c,[(-34,-190),(34,-190),(52,-60),(-52,-60)],A2,K,11)
        c.new_path(); c.move_to(-150,-450); c.curve_to(-150,-270,-90,-180,0,-176); c.curve_to(90,-180,150,-270,150,-450); c.close_path(); fill(c,A1,True); stroke(c,K,12,keep=True); c.save(); c.clip(); tone_(c,30,-460,150,320,al(L1,.6),17,.32); c.new_path(); c.move_to(-104,-430); c.curve_to(-104,-320,-80,-260,-52,-236); stroke(c,PAP,18); c.restore(); c.new_path()
        rect(c,-170,-476,340,44,A1,K,11,20); rect(c,-96,-74,192,74,L0,K,11,10); circ(c,0,-338,40,PAP,K,8)
def v8(c,t):
    p=back(ph(t,TBY-.05,TBY+.22),1.1); k=shake(t,TBY+.14,20,13,8); xd=lerp(CX,905,p); bg(c,C1); c.save(); c.translate(0,k)
    q2=back(ph(t,TDK,TDK+.22),1.3); rect(c,xd,-60,1200,2060,G1); tone_(c,xd,-60,1100,2060,al(G0,.8),30,.31)
    if q2>0: cup(c,lerp(820,1000,p),1430,lerp(1.05,.62,p)*q2,.30*p); pill(c,'1986',lerp(820,1010,p),1560,lerp(80,52,p),A1,K,K)
    c.save(); c.rectangle(-60,-60,xd+60,2100); c.clip(); c.new_path(); bg(c,L2); tone_(c,0,0,1080,1920,al(L1,.8),30,.31); rect(c,-60,1420,1200,700,L1,K,12)
    q=back(ph(t,T8+.04,T8+.26),1.2); s=lerp(.50,.86,p)*q; x=lerp(270,470,p); oval(c,x,1450+30*p,s*330,34,L0); diego(c,x,1430-640*s,s,((-76,470,-84,622),(120,420,150,540)),1.0+1.2*p,1.0+1.2*p,.5-.3*p,.5-.3*p,rot=.03*math.sin(t*6)); rain(c,t,.4,PAP); pill(c,'1985',lerp(270,300,p),1560+20*p,lerp(80,92,p),K,A1); c.restore(); line(c,(xd,-60),(xd,2000),K,22,0); c.restore()
    with at(c,CX,226,back(ph(t,T8+.02,T8+.2),1.5),-.03): rect(c,-180,-70,360,130,G1,K,10,24); text(c,LG,'BENCE',0,38,112,C1,.5,.05)
    if p>0: 
        with at(c,CX,520+k,min(1.06,p),-.03): out(c,'DAHA BÜYÜKTÜ',0,0,fit(LG,'DAHA BÜYÜKTÜ',900),A1,K,28)
    elif t>TDK: out(c,'DÜNYA KUPASI MI?',CX,480,fit(LG,'DÜNYA KUPASI MI?',880),C1,K,26)
    else: out(c,'BU MAÇ',CX,480,240,C1,K,26)
# ------------------------------------------------ 9 umbrellas; then the mud
TON=WD('c1','on')-.05; TCM=WD('c1','Her')-.08; T10=S('c2')-.08; [sfx(T9+.03+.05*i,'pop',.5,-.6+.08*i) for i in range(16)]; sfx(TON,'crowd',1.); sfx(TCM+.1,'stamp',1.2); sfx(TCM+.1,'puff',1.3); sfx(TCM+.12,'boom',.6)
_u=random.Random(44); UMB=[(x*112+(56 if r%2 else 0)+_u.uniform(-14,14),660+r*118+_u.uniform(-10,10),_u.choice([G2,A1,C1,L2,G3,C2,A2,L1]),_u.uniform(0,1),r) for r in range(7) for x in range(-1,11)]
def umb(c,x,y,r,col,a=0.):
    with at(c,x,y,1,a):
        circ(c,0,34,r*.36,SK,K,6); c.new_path(); c.arc(0,0,r,math.pi,2*math.pi); n=4
        for i in range(n): c.curve_to(r-2*r*(i+.25)/n,-r*.22,r-2*r*(i+.75)/n,-r*.22,r-2*r*(i+1)/n,0)
        c.close_path(); fill(c,col,True); stroke(c,K,8); [path(c,spline([(0,-r),(s*r*.42,-r*.55),(s*r*.5,-r*.05)],6),K,5) for s in (-1,1)]; line(c,(0,-r),(0,-r-16),K,8)
def v9(c,t):
    if t<TCM:
        bg(c,G1); tone_(c,0,0,1080,1920,al(G0,.8),32,.31); rect(c,-20,1480,1120,500,L1,K,12); tone_(c,0,1490,1080,430,al(L0,.8),30,.3); path(c,[(-20,1560),(1100,1560)],PAP,12,cap=0); v=ph(t,T9-.05,TCM-.25)
        for x,y,col,q,r in UMB:
            a=back(ph(v,q*.8-.08,q*.8+.10),1.5)
            if a>0: umb(c,x,y+(1-a)*120+7*math.sin(t*5+x),74*a,col,.09*math.sin(t*3+y))
        rain(c,t,.45); n=int(round(10000*io(ph(t,T9+.1,TON+.5))/100)*100); s=f'{n:,}'.replace(',','.'); out(c,s,CX,430,300,A1 if n>=10000 else C1,K,28); pill(c,'5.000 KİŞİLİK TRİBÜN',CX,540,46) if t<TON else pill(c,'KİŞİ GELDİ',CX,540,52,A1,K,K); return
    u=t-TCM-.1; k=shake(t,TCM+.1,26,13,7); bg(c,C2); tone_(c,0,0,1080,1920,al(C3,.7),30,.3); rain(c,t,.4,G1); c.save(); c.translate(0,k); y=lerp(200,1500,in3(ph(t,TCM-.02,TCM+.1))) if u<0 else 1500+40*out3(u*3)
    boot(c,150,y,.86,sock=(C1,G2)); rect(c,-60,1440,1200,600,L1); pts=[(-60,1440)]+[(x,1440+(26 if (x//60)%2 else -10)-(70*math.exp(-6*max(0,u)) if 120<x<1000 and u>0 else 0)) for x in range(0,1100,60)]+[(1140,1440)]; pg(c,spline(pts,5).tolist()+[(1140,2000),(-60,2000)],L1,K,14); tone_(c,-60,1500,1200,500,al(L0,.8),30,.3)
    if u>0: [oval(c,560,1640,q_*560*out3(u*2),q_*80*out3(u*2),(0,0,0,0),al(L0,.9),9) for q_ in (.5,.8,1.)]; [spray(c,560+dx,1450,t,TCM+.1,1.25,90+dx,L1 if dx<0 else L2,20) for dx in (-260,0,260)]; [splat(c,a,b,r*back(ph(u,.02,.12),1.4)+.1,L1,s_,K) for a,b,r,s_ in ((120,700,70,21),(930,640,90,22),(860,980,46,23),(230,960,38,24))]
    c.restore(); bigo(c,'HER YER ÇAMUR',430,920,L1 if 0 else C1,t,TCM+.1,280)
# ------------------------------------------------ 10 he did not spare himself; the slalom
TSV=WD('c2','Savunma')-.06; TGO=TL['lines']['c2']['pauses'][-1][1]+S('c2')-.03 if TL['lines']['c2']['pauses'] else WD('c2','Gol')-.03; T11=S('d1')-.1; sfx(T10,'whoosh',.8); sfx(T10+.25,'puff',1.2); sfx(T10+.27,'thunk',.7); sfx(TSV,'whoosh',.6); [sfx(TSV+.12+.26*i,'kick',.7) for i in range(6) if TSV+.12+.26*i<TGO-.15]; sfx(TGO-.12,'kick',1.2); sfx(TGO,'net',1.5); sfx(TGO,'goal',1.2); sfx(TGO+.02,'crowd',1.2)
DF=[(330,1290),(760,1130),(340,960),(740,800)]; SL=spline([(560,1560),(250,1420),(500,1230),(880,1060),(520,960),(230,830),(560,740),(860,690),(600,610)],14); GX=(300,780,470,600)
def v10(c,t):
    if t<TSV:
        u=t-T10; bg(c,G2); tone_(c,0,0,1080,1920,al(G1,.9),32,.31); mudfloor(c,1180,14); line(c,(0,1180),(1080,1180),K,12,0); q=ph(t,T10-.04,T10+.26); x=lerp(200,CX,out3(q)); y=lerp(760,1130,in3(q)); r=lerp(-.35,-1.12,io(q)); hit_=T10+.24
        oval(c,CX+40,1530,430*out3(ph(t,hit_,hit_+.5))+.1,86*out3(ph(t,hit_,hit_+.5))+.1,al(C2,.55),K,8) if t>hit_ else None
        diego(c,x,y,.88,((-170,400,-240,560),(120,450,230,560)),2.2,2.4,.3,-.2,rot=r); ballq(c,lerp(700,880,q),lerp(980,1360,q)-90*math.sin(math.pi*q),66,t*10); [spray(c,CX+dx,1480,t,hit_,1.35,70+dx,(L1,L2)[dx>0],20) for dx in (-220,-20,200)]; rain(c,t,.4); bigo(c,'HİÇ SAKINMADI',430,900,C1,t,T10+.05,280); return
    bg(c,L1); tone_(c,0,0,1080,1920,al(L0,.7),32,.30); k=shake(t,TGO,22,14,7); c.save(); c.translate(k,0)
    path(c,[(130,GX[3]),(130,1000),(950,1000),(950,GX[3])],al(PAP,.55),12); line(c,(-20,GX[3]),(1100,GX[3]),al(PAP,.8),13,0); [oval(c,x,y,w,w*.55,G1) or oval(c,x-8,y-6,w*.7,w*.32,al(C2,.45)) for x,y,w in ((180,1180,90),(900,1380,110),(620,1420,70),(930,900,70))]
    hits=[(560,560,-1.5*math.exp(-3.5*(t-TGO))*math.cos(10*(t-TGO)),80)] if t>TGO else []; rect(c,GX[0],GX[2],GX[1]-GX[0],GX[3]-GX[2],al(K,.35)); net(c,GX[0],GX[2],GX[1],GX[3],24,hits,al(PAP,.9),3); path(c,[(GX[0],GX[3]),(GX[0],GX[2]),(GX[1],GX[2]),(GX[1],GX[3])],PAP,20,cap=0)
    p=ph(t,TSV,TGO-.10); p=lerp(p,io(p),.3); g=cut(SL,0,p); path(c,g,L0,40) if len(g)>1 else None; path(c,g,al(C2,.55),9,[26,20]) if len(g)>1 else None; x,y=pt(SL,p); x2,y2=pt(SL,min(1,p+.015)); a=math.atan2(y2-y,x2-x) if p<.985 else -1.7
    for i,(dx,dy) in enumerate(DF):
        near=ph(t,TSV+(i+.55)*(TGO-.2-TSV)/4.6,TSV+(i+.55)*(TGO-.2-TSV)/4.6+.18); topman(c,dx+(30 if dx<CX else -30)*near,dy+34*near,(math.pi*.5 if dx<CX else -math.pi*.5)*near*1.2,1.2,t+i,'',G3,C1,1-near,near,L0); [splat(c,dx+q*70,dy+80,20*near+.1,MUD,i+q+5) for q in (-1,1)] if near>.2 else None
    topman(c,CX+130*math.sin(t*1.5)*(t<TGO)-120*(t>=TGO),660,0 if t<TGO else 1.3,1.15,t,'',A1,K,.3,.8,L0)
    topman(c,x,y,a-math.pi/2,1.4,t,'10',C1,G0) if t<TGO+.05 else topman(c,x,y+20,math.pi,1.5,t,'10',C1,G0,.2,-1.2)
    if t<TGO-.12: ballq(c,x+92*math.cos(a),y+92*math.sin(a),34,t*14)
    else: q=ph(t,TGO-.12,TGO); ballq(c,lerp(x,560,q),lerp(y-60,560,q),34,t*14)
    c.restore(); rain(c,t,.3); burst(c,560,560,t,TGO,60,300,16,PAP,16,.3)
    if t<TGO: bigo(c,'TEK TEK GEÇTİ',400,900,A1,t,TSV+.04,240)
    else: out(c,'GOL!',CX,1130,520*(1+.3*(1-out3(ph(t,TGO,TGO+.16)))),A1,K,36)
# ------------------------------------------------ 11 the box fills; a lamp above a door
TPK=WD('d1','Peki')-.08; T12=S('q')-.1; [sfx(T11+.06+.1*i,'click',.8,-.4+.08*i) for i in range(12)]; sfx(TPK-.42,'ding',.9); sfx(TPK,'thunk',.7); sfx(TPK+.05,'tick',.8); sfx(TPK+.5,'tick',.8)
_m=random.Random(21); DROP=[(_m.uniform(-230,230),_m.uniform(0,6),_m.uniform(0,1),_m.choice([0,0,0,1])) for _ in range(44)]
def v11(c,t):
    if t<TPK:
        bg(c,G2); rays(c,CX,1150,1900,20,t*.15,al(G3,.45)); rect(c,-20,1590,1120,400,L0,K,12); lv=io(ph(t,T11,TPK-.42)); top=lerp(1560,960,lv)
        for i,(x,r0,q,kd) in enumerate(DROP):
            w=(t-T11+.1)*1.9-q*1.6
            if w>0:
                y=560+1100*w*w
                if y<top: coin(c,CX+x*.75,y,38,r0+w*9) if kd==0 else None
                if y<top and kd: 
                    with at(c,CX+x*.75,y,1,r0+w*3): rect(c,-70,-34,140,68,C1,K,8,6); circ(c,0,0,18,G2)
        c.save(); c.new_path(); rr(c,240,840,600,750,60); c.clip(); c.new_path(); rect(c,230,top,620,900,A1); q=random.Random(6)
        for i in range(150):
            x,y,r=q.uniform(240,840),q.uniform(960,1600),q.uniform(0,3)
            if y>top+12: coin(c,x,y,36,r)
        tone_(c,700,840,140,760,al(K,.28),20,.3); c.restore(); c.new_path(); rr(c,240,840,600,750,60); fill(c,al(PAP,.14),True); stroke(c,K,18); path(c,[(290,920),(290,1420)],al(PAP,.8),22); rect(c,215,790,650,80,L1,K,13,20); 
        with at(c,CX,1260,1,-.03): rect(c,-240,-90,480,180,PAP,K,11,10); text(c,LG,'AMELİYAT',0,LG.cap*64,128,G0,.5,.03)
        if t>TPK-.42: bigo(c,'PARA TOPLANDI!',430,920,A1,t,TPK-.42,280)
        else: out(c,'PARA TOPLANIYOR',CX,430,fit(LG,'PARA TOPLANIYOR',900),C1,K,26)
        return
    u=t-TPK; bg(c,G0); tone_(c,0,0,1080,1920,al(G1,.9),34,.32); pg(c,[(200,1640),(880,1640),(1180,1980),(-100,1980)],al(A1,.22)); z=1+.10*ph(t,TPK,T12); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100); rect(c,170,700,740,950,K)
    for s in (-1,1):
        x0=CX+s*180; rect(c,x0-176,720,352,930,C2,K,13); rect(c,x0-90,830,180,230,A1 if t>TPK+.05 else G1,K,11,90); tone_(c,x0-176+(200 if s>0 else 0),1080,150,560,al(C3,.9),20,.3); rect(c,x0-s*140-14,1130,28,190,L1,K,9,12); rect(c,x0-176,1500,352,150,C3,K,10)
    c.save(); c.new_path(); [ell(c,CX+s*180,945,82,108) or c.new_sub_path() for s in (-1,1)]; c.clip(); c.new_path(); q=(u*.9)%1.4; diego(c,-100+900*q,1130,.55,num='',col=G1,trim=G1,curls=False,hair=G1,mud=0,dark=.6); c.restore(); c.new_path()
    on=t>TPK+.05 and not TPK+.12<t<TPK+.17; glow(c,CX,620,260,.55,A1) if on else None; rect(c,CX-230,560,460,120,A1 if on else L1,K,13,24); text(c,LG,'AMELİYAT',CX,620+LG.cap*46,92,K if on else C2,.5,.06); c.restore(); bigo(c,'PEKİ YA BEBEK?',430,900,C1,t,TPK+.06,270)
# ------------------------------------------------ 12 the question: three number plates light up
TYR=WD('q','yarın')-.08; TYO=WD('q','Yorum')-.08; TAB=WD('q','abone'); T13=S('z')-.10; sfx(T12,'slide',.8); [(sfx(TYR+.04+.24*i,'click',1.3),sfx(TYR+.06+.24*i,'thunk',.6)) for i in range(3)]; sfx(TYO,'pop',.9); sfx(TAB+.08,'click',1.5); sfx(TAB+.10,'pop',.8)
def v12(c,t):
    bg(c,L0); tone_(c,0,0,1080,1920,al(L1,.7),34,.31); s_='YARIN KİM?' if t>=TYR else 'ÖNCE SEN SÖYLE'; out(c,s_,CX,392,min(230,fit(LG,s_,860)),A1 if t>=TYR else C1,K,26)
    for i,(nm,col) in enumerate((('RONALDINHO',G2),('PELÉ',L2),('?',G3))):
        q=back(ph(t,T12+.02+.08*i,T12+.26+.08*i),1.1); x=CX+(1-q)*(1200 if i%2 else -1200); y=590+i*300; on=t>TYR+.04+.24*i; b=.0 if not on else 1.
        with at(c,x,y,1,.006*math.sin(t*22+i)):
            rect(c,-480,-124,960,250,al(K,.5),None,0,40); rect(c,-480,-138,960,250,col,K,13,46); tone_(c,-460,10,920,90,al(K,.4),20,.31); rect(c,-500,66,1000,50,C3,K,11,22)
            for s in (-1,1): rect(c,s*394-66,-104,132,132,mix(C3,PAP,b),K,11,22); [line(c,(s*394-32+j*32,-94),(s*394-32+j*32,18),al(C3,.8),5,0) for j in range(3)]; glow(c,s*394,-38,150,.55*b) if on else None
            pz=1+.10*math.sin(math.pi*ph(t,TYR+.04+.24*i,TYR+.24+.24*i)); 
            with at(c,0,-20,pz): 
                blink=i==2 and on and (t*3)%1<.5
                rect(c,-306,-96,612,186,(A1 if blink else PAP) if on else C3,K,13,18); circ(c,-284,-4,8,K); circ(c,284,-4,8,K)
                if on: z=min(160,fit(LG,nm,490)); text(c,LG,nm,0,-4+LG.cap*z/2,z,K,.5,.02)
    F.secim(c,t,TYO,TAB,y=1482)
# ------------------------------------------------ 13 seventeen years later; and back to the car park
_p=TL['lines']['z']['pauses']; TBE=WD('z','bebek')-.06; TKR=WD('z','karşısına')-.06; TTE=WD('z','teşekkür')-.06; TRE=S('z')+(_p[-1][0]+.02 if _p else 3.2); sfx(T13,'flip',.8); [sfx(T13+.1+.055*i,'tick',.6) for i in range(17)]; sfx(TKR,'thunk',.7); sfx(TKR+.05,'cloth',.8); sfx(TTE,'ding',.9); sfx(TTE+.02,'crowd2',.5); sfx(TRE,'whoosh',1.); TDN=END-.34; sfx(TDN,'stamp',1.1); sfx(TDN+.01,'boom',.6)
def v13(c,t):
    yr=1985+int(round(17*io(ph(t,T13+.05,TBE)))); m=io(ph(t,TKR-.02,TTE)); bg(c,A1); rays(c,CX,1000,1900,22,t*.12,al(A2,.55)); circ(c,CX,1040,460,al(PAP,.65)); rect(c,-20,1560,1120,500,G2,K,12); tone_(c,0,1570,1080,400,al(G1,.8),30,.3)
    gr=back(ph(t,T13+.05,TBE+.05),1.); xa,xb=lerp(-200,330,m),lerp(CX,735,m)
    if m<.02: 
        # a baby's bundle becomes a young man, seen from behind
        h=lerp(.30,.86,gr); diego(c,CX,1560-650*h,h,num='',col=L2,trim=L2,mud=0,curls=False,hair=HR,trousers=G0,aL=.25+.5*(1-gr),aR=.25+.5*(1-gr),wide=lerp(1.35,.98,gr),rot=.05*math.sin(t*9)*(1-gr))
    else:
        s=1-out3(ph(t,TTE,TTE+.22)); w=.05*math.sin(t*16)*ph(t,TTE,TTE+.05); diego(c,xb,1000,.86,num='',col=L2,trim=L2,mud=0,curls=False,hair=HR,trousers=G0,aL=lerp(.25,.78,m)+w,bL=lerp(0,.45,m),aR=.22,wide=.98,rot=-.04*m)
        diego(c,xa,1040,.80,num='',col=G0,trim=G0,mud=0,trousers=K,aR=lerp(.25,.80,m)-w,bR=lerp(0,.52,m),aL=lerp(.25,2.5,back(ph(t,TTE,TTE+.25),1.2)) if t>TTE else .25,wide=1.2,rot=.04*m)
        burst(c,CX-10,1060,t,TTE,70,230,14,PAP,14,.35)
    if t<TKR: [plate(c,152+i*200,240,184,230,d,1.,G0,A1 if yr==2002 else C1,size=215) for i,d in enumerate(str(yr))]
    else: bigo(c,'TEŞEKKÜR ETTİ',430,920,C1,t,TTE,280) if t>=TTE else out(c,'2002',CX,430,280,C1,K,28)
    if t>=TRE:
        r=1500*in3(ph(t,TRE,TRE+.30))**.8; c.save(); c.new_path(); c.arc(766,1100,max(1,r),0,7); c.clip(); c.new_path(); q_=ph(t,TDN-.2,TDN); lot(c,t,lerp(-1.60,0,in3(q_)) if q_<1 else -.05*abs(math.sin((t-TDN)*16))*math.exp(-6*(t-TDN)),max(.001,t-END+.5) if t>TDN-.05 else 0.); c.restore(); c.new_path()
        if r<1480: c.arc(766,1100,max(1,r),0,7); stroke(c,K,22)
SHOTS=[(0,v1),(T2,v2),(TOT,v2),(T3,v3),(TAR,v3),(T4,v4),(TSK,v4),(T5,v5),(TSI,v5),(T6,v6),(TBB,v6),(T7,v7),(TAI,v7),(T8,v8),(T9,v9),(TCM,v9),(T10,v10),(TSV,v10),(T11,v11),(TPK,v11),(T12,v12),(T13,v13)]; _S=None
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
