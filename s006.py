import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *; from kit import _topo
import timeline as tl, film as F
from film import rise,fade,burst,fig,SFX
EP=os.path.join(HERE,'s006'); tl.GAP.update({'a1':.05,'a2':.12,'b1':.15,'b2':.12,'b3':.12,'c1':.15,'c2':.12,'d1':.2,'d2':.15,'d3':.15,'d4':.25,'e1':.25,'e2':.12,'f1':.15,'q':.25,'z':.08})
TL=tl.build(EP); TL['end']=round(TL['lines']['z']['t1']+.5,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2'); SK=hx('74401F'); F.SK=SK; CI="Côte d'Ivoire"
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.014,x=CX): z=min(mx,fit(LG,s,w)); rise(c,LG,s,x,y,z,col,t,t0,.5,st=st); return z
def out(c,s,x,y,z,col,edge=K,w=24): c.new_path(); LG.path(c,s,x,y,z,0,.5); stroke(c,edge,w,keep=True); fill(c,col)
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
def ell(c,x,y,a,b,a0=0.,a1=2*math.pi): c.save(); c.translate(x,y); c.scale(max(a,.01),max(b,.01)); c.arc(0,0,1,a0,a1); c.restore()
def rect(c,x,y,w,h,col,edge=None,lw=8,r=0):
    c.new_path(); rr(c,x,y,w,h,r) if r else c.rectangle(x,y,w,h); fill(c,col,True); stroke(c,edge,lw,0) if edge else c.new_path()
def tone_(c,x,y,w,h,col,p=26,r=.30): c.new_path(); c.rectangle(x,y,w,h); fill(c,dots(col,p,r))
def line(c,a,b,col,w,cap=1): c.new_path(); c.move_to(*a); c.line_to(*b); stroke(c,col,w,cap)
_r=random.Random(606)
def legs(c,x,y,sc,p,sock=C1,rot=0.):
    """legs of a player seen from behind; p 0 upright .. 1 on his knees (we see the soles)"""
    with at(c,x,y,sc,rot):
        for s in (-1,1):
            ky=lerp(620,400,p); line(c,(s*70,330),(s*74,ky),G0,92); line(c,(s*70,330),(s*74,ky),SK,78)
            if p<.55: line(c,(s*73,lerp(480,390,p)),(s*74,ky),G0,92,0); line(c,(s*73,lerp(480,390,p)+4),(s*74,ky),sock,80,0); rect(c,s*74-46,ky-10,92,56,L0,K,7,18)
            else:
                rr(c,s*78-46,372,92,96,40); fill(c,sock,True); stroke(c,G0,7)
                rr(c,s*82-44,430,88,150,42); fill(c,L1,True); stroke(c,K,8)
                for i in range(3):
                    for j in (-1,1): circ(c,s*82+j*20,462+i*42,8,C2,K,3)
def man(c,x,y,sc,num,aL,aR,p=0.,col=A1,trim=C1,rot=0.,hair=K):
    yy=y+215*sc*p; legs(c,x,yy,sc,p,rot=rot); fig(c,x,yy,sc,num,aL,aR,hair=hair,col=col,trim=trim,rot=rot,seat=True)
def kid(c,x,y,sc,aL=.12,aR=.12,col=C1,trim=L2,rot=0.,num='',hd=1.42):
    """a child from behind: the same body, a much bigger head"""
    with at(c,x,y,sc,rot):
        for s in (-1,1): line(c,(s*66,300),(s*68,470),G0,88); line(c,(s*66,300),(s*68,470),SK,74); rect(c,s*68-46,452,92,56,L0,K,7,18)
    fig(c,x,y,sc,num,aL,aR,col=col,trim=trim,rot=rot,seat=True)
    with at(c,x,y,sc,rot):
        for s in (-1,1): circ(c,s*62*hd,-318,18,SK,G0,6)
        ell(c,0,-330,62*hd,70*hd); fill(c,K,True); stroke(c,G0,6)
def mic(c,x,y,sc,rot=0.):
    """hand microphone, head up, 0,0 = middle of the grille"""
    with at(c,x,y,sc,rot):
        poly(c,[(-52,60),(52,60),(34,420),(-34,420)]); fill(c,K,True); stroke(c,G0,8); poly(c,[(8,70),(40,70),(26,410),(4,410)]); fill(c,al(G3,.5))
        rect(c,-66,48,132,40,A1,K,8,12); circ(c,0,-20,92,C2,K,10); c.save(); c.arc(0,-20,87,0,7); c.clip(); c.new_path()
        for i in range(-6,7): line(c,(i*18-40,-130),(i*18+40,90),al(L0,.75),4); line(c,(i*18+40,-130),(i*18-40,90),al(L0,.75),4)
        c.new_path(); c.arc(0,-20,92,0,7); c.arc_negative(-26,-46,92,7,0); fill(c,al(L0,.45)); c.restore(); c.new_path()
# ================= 1 on his knees before the camera
TK=WD('a1','diz')-.02; TY=WD('a1','Ve bütün')-.02; T2=S('a2')-.15
sfx(.03,'click',.8); sfx(TK+.18,'boom',.9); sfx(TK+.18,'thunk',.9); sfx(TY,'whoosh',.5); sfx(TY+.1,'stamp',.5)
def tvcam(c,x,y,sc,t):
    with at(c,x,y,sc):
        for s in (-1,0,1): line(c,(s*30,150),(s*230,900),K,34); line(c,(s*30,150),(s*230,900),L1,18)
        rect(c,-70,120,140,70,L0,K,10,12); rect(c,-190,-170,380,300,G2,K,12,30); tone_(c,30,-160,150,280,al(G0,.8),16,.31); rect(c,190,-110,70,150,L2,K,10,14); rect(c,-262,-60,74,60,L1,K,9,10)
        rect(c,-120,-196,240,30,K,K,6,8)
        for r,col in ((132,K),(112,L1),(92,K),(70,G0),(40,G1)): circ(c,0,-20,r,col)
        c.new_path(); c.arc(0,-20,74,3.4,4.6); stroke(c,al(C1,.9),12); circ(c,24,8,9,al(C1,.8))
        circ(c,150,-138,17,A1 if math.sin(t*9)>-.2 else L0,K,6)
def v1(c,t):
    p=back(ph(t,TK,TK+.22),1.2); k=shake(t,TK+.18,22,13,8); bg(c,G0); z=1.05+.012*t
    c.save(); c.translate(CX,1000+k); c.scale(z,z); c.translate(-CX,-1000)
    c.new_path(); poly(c,[(470,660),(610,660),(1500,2100),(-420,2100)]); fill(c,al(G2,.95)); poly(c,[(500,660),(580,660),(1050,2100),(30,2100)]); fill(c,al(G3,.8)); tone_(c,-100,1300,1300,800,al(G0,.5),30,.30)
    tvcam(c,CX,945,1.15,t)
    c.new_path(); ell(c,CX,1770,330,50); fill(c,al(K,.55)); man(c,CX,lerp(1300,1200,p),.80,'11',.16+.12*p,.16+.12*p,p); c.restore()
    for sx,sy in ((-1,-1),(1,-1),(-1,1),(1,1)):
        x,y=CX+sx*470,965+sy*865; line(c,(x,y),(x-sx*100,y),C1,9); line(c,(x,y),(x,y-sy*100),C1,9)
    circ(c,120,152,16,A1 if math.sin(t*9)>-.2 else L1); text(c,J8,'KAYIT',152,168,40,C1,0,.06)
    out(c,'DROGBA',CX,480,fit(LG,'DROGBA',800),C1,K,26)
    s_,t0=('DİZ ÇÖKTÜ',TK) if t<TY else ('ÜLKESİNE YALVARDI',TY)
    if t>=t0-.02: q=1+.5*(1-out3(ph(t,t0,t0+.16))); z=fit(LG,s_,700 if t<TY else 880); c.save(); c.translate(CX,640); c.scale(q,q); out(c,s_,0,0,min(z,170),A1,K,22); c.restore()
# ================= 2 down the wall chart, 27 to 5
T3=S('b1')-.15; TS5=WD('a2','beş')-.05; sfx(T2,'whoosh',.6); [sfx(T2+.35+.09*i,'tick',.5) for i in range(12)]; sfx(TS5+.12,'ding',.7)
def v2(c,t):
    p=io(ph(t,T2+.3,TS5+.12)); u=t-T2; bg(c,C1)
    for i in range(12): rect(c,i*96-20,0,46,1700,al(C2,.75))
    rect(c,0,1650,1080,300,L1); line(c,(0,1650),(1080,1650),K,12,0); tone_(c,0,1680,1080,260,al(L0,.7),24,.30)
    # the chart
    rect(c,110,560,190,1090,A1,K,11,10); hgt=lambda cm:1650-(cm-40)*6.9
    for cm in range(60,195,10): w=90 if cm%50==0 else 56; line(c,(112,hgt(cm)),(112+w,hgt(cm)),K,8,0); text(c,J8,str(cm),210,hgt(cm)+14,38,K) if cm%50==0 else None
    s=lerp(.96,.78,p*2) if p<.5 else lerp(.86,.54,(p-.5)*2)
    if p<.5: man(c,700,1650-668*s,s,'11',.14,.14,0)
    else: kid(c,700,1650-506*s,s,.14,.14,col=C1 if p<1 else PAP,trim=L2,hd=lerp(1.1,1.42,(p-.5)*2))
    ty=1650-(1040 if p<.5 else lerp(975,935,(p-.5)*2))*s; rect(c,300,ty-26,520,30,G1,K,8,6); poly(c,[(300,ty-46),(300,ty+24),(236,ty-11)]); fill(c,L1,True); stroke(c,K,8)
    n_=round(lerp(27,5,p)); rect(c,0,0,1080,470,G1); line(c,(0,470),(1080,470),K,12,0); text(c,LG,f'{n_} YAŞINDA',CX,400,250,C1 if p<1 else A1,.5)
# ================= 3 a flight north
TV=WD('b1','bir akra')-.05; T4=S('b2')-.15; sfx(T3,'whoosh',.8); sfx(T3+.1,'paper',.8); sfx(TV,'pop',1.); sfx(TV+.05,'ding',.4)
MP=Map(-1.,27.,560,1125,19.); _ms=None
def world():
    global _ms
    if _ms is None:
        _ms,q=surf(W,H); bg(q,G2)
        for i in range(26): y=i*78; q.new_path(); q.move_to(-20,y); [q.curve_to(j*120+20,y-14,j*120+60,y+14,j*120+100,y) for j in range(10)]; stroke(q,al(G1,.8),5)
        for g in _topo()['objects']['countries']['geometries']:
            n=g['properties']['name']
            for r in country(n):
                X,Y=MP(r[:,0],r[:,1])
                if len(r)<8 or X.max()<-40 or X.min()>1120 or Y.max()<-40 or Y.min()>1960 or X.max()-X.min()>2600: continue
                q.new_path(); poly(q,list(zip(X,Y))); fill(q,C1 if n=='France' else A1 if n==CI else C2,True); stroke(q,K if n in('France',CI) else C3,7 if n in('France',CI) else 3)
        tone_(q,0,0,1080,1920,al(C3,.25),30,.24)
        for n in ('France',CI):
            r=max(country(n),key=len); X,Y=MP(r[:,0],r[:,1]); q.new_path(); poly(q,list(zip(X,Y))); stroke(q,K,8)
    return _ms
def v3(c,t):
    p=io(ph(t,T3+.15,TV+.02)); a=MP(-4.02,5.4); b=MP(2.2,47.2); P=spline([a,(a[0]-150,a[1]-280),(b[0]-250,(a[1]+b[1])/2-90),(b[0]-60,b[1]+170),b],20); x,y=pt(P,p); x2,y2=pt(P,min(1,p+.02)); x1,y1=pt(P,max(0,p-.02))
    z=1.0+.06*ph(t,T3,T4); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1100); c.set_source_surface(world(),0,0); c.paint()
    q=cut(P,0,p); 
    if len(q)>1: c.new_path(); poly(c,q,False); stroke(c,K,13,0,dash=[30,20]); c.new_path(); poly(c,q,False); stroke(c,PAP,7,0,dash=[30,20])
    circ(c,a[0],a[1],17,L1,K,7); 
    rect(c,a[0]-215,a[1]+26,430,76,K,A1,7,20); text(c,J8,'FİLDİŞİ SAHİLİ',a[0],a[1]+79,42,C1,.5)
    v=back(ph(t,TV,TV+.22),1.8)
    if v>0:
        with at(c,b[0],b[1],v): c.new_path(); c.move_to(0,0); c.curve_to(-30,-70,-86,-96,-86,-156); c.arc(0,-156,86,math.pi,0); c.curve_to(86,-96,30,-70,0,0); c.close_path(); fill(c,L2,True); stroke(c,K,10); ballq(c,0,-156,56,.4)
        with at(c,b[0]+210,b[1]+20,v): rect(c,-120,-46,250,92,K,A1,7,20); text(c,J8,'FRANSA',5,17,48,C1,.5)
    if p<1:
        with at(c,x,y,1.25,math.atan2(y2-y1,x2-x1)): poly(c,[(80,0),(-60,-62),(-30,0)]); fill(c,PAP,True); stroke(c,K,8); poly(c,[(80,0),(-60,62),(-30,0)]); fill(c,C2,True); stroke(c,K,8)
    c.restore(); rect(c,0,0,1080,450,G0); line(c,(0,450),(1080,450),C1,12,0); big(c,'AİLESİNDEN UZAĞA',395,930,C1,t,T3+.05,240)
# ================= 4 the window, three years
TO=WD('b2','çok')-.05; TU=WD('b2','Üç')-.1; TG=WD('b2','geri')-.05; T5=S('b3')-.15; TYR=[TU,TU+(TG-TU)/3,TU+2*(TG-TU)/3]
sfx(T4,'puff',.5); [sfx(x,'flip',.8) for x in TYR]; sfx(TG,'whoosh',.8); sfx(TG+.08,'ding',.7)
DR=[(_r.uniform(150,950),_r.uniform(0,900),_r.uniform(.7,1.3)) for _ in range(80)]
def palm(c,x,y,sc,t):
    with at(c,x,y,sc,.02*math.sin(t*2)):
        c.new_path(); c.move_to(-26,0); c.curve_to(-10,-200,20,-330,60,-460); c.line_to(92,-452); c.curve_to(60,-320,36,-200,30,0); c.close_path(); fill(c,L1,True); stroke(c,K,9)
        for a in (-2.9,-2.3,-1.6,-.9,-.25,.35,3.0): 
            ex,ey=76+230*math.cos(a),-456+190*math.sin(a)+60; c.new_path(); c.move_to(76,-456); c.curve_to(76+120*math.cos(a),-520+110*math.sin(a),ex-20,ey-50,ex,ey+30); c.curve_to(ex-40*math.cos(a),ey,76+90*math.cos(a),-440+70*math.sin(a),76,-456); c.close_path(); fill(c,G2,True); stroke(c,K,8)
        for d in (-20,18): circ(c,76+d,-432,22,L0,K,6)
def v4(c,t):
    n=sum(t>=x for x in TYR); hot=t>=TG; u=t-T4; bg(c,G1); 
    for i in range(10): rect(c,i*120-20,0,60,1920,al(G0,.28))
    x0,y0,w,h=150,560,780,760; c.save(); c.rectangle(x0,y0,w,h); c.clip(); c.new_path()
    rect(c,x0,y0,w,h,A1 if hot else (G3,mix(G3,C2,.5),G3,mix(G3,L3,.4))[n])
    if hot:
        q=out3(ph(t,TG,TG+.4)); rays(c,700,y0+260,900,16,t*.4,al(A2,.5)); circ(c,700,y0+260,120*q,PAP); rect(c,x0,y0+610,w,200,L3,K,9); palm(c,330,y0+640+400*(1-q),1.05,t); rect(c,560,y0+520+300*(1-q),260,130,C1,K,9); poly(c,[(530,y0+525+300*(1-q)),(690,y0+420+300*(1-q)),(850,y0+525+300*(1-q))]); fill(c,L2,True); stroke(c,K,9); rect(c,660,y0+570+300*(1-q),60,80,G1,K,7)
    else:
        for i in range(6): hh=150+60*((i*7)%4); rect(c,x0+i*140-20,y0+640-hh,142,hh+200,mix(G1,K,.25),K,8); [rect(c,x0+i*140+14+k*50,y0+680-hh,28,40,A1 if (i+k)%3==0 else G0) for k in range(2)]
        for x,y,v in DR:
            if n==0 or n==2: yy=y0+(y+1300*v*t)%900; line(c,(x,yy),(x-14,yy+54),al(C1,.75),5) 
            elif n==1: circ(c,x+20*math.sin(t*3+y),y0+(y+260*v*t)%900,9*v,PAP)
            else:
                with at(c,x+40*math.sin(t*3+y),y0+(y+330*v*t)%900,v,t*3+y): c.new_path(); ell(c,0,0,20,9); fill(c,A1 if y>450 else L1)
    c.restore(); rect(c,x0,y0,w,h,(0,0,0,0),K,46); c.new_path(); c.rectangle(x0,y0,w,h); stroke(c,L2,28,0); line(c,(CX,y0),(CX,y0+h),K,34,0); line(c,(CX,y0),(CX,y0+h),L2,18,0); line(c,(x0,y0+330),(x0+w,y0+330),K,34,0); line(c,(x0,y0+330),(x0+w,y0+330),L2,18,0); rect(c,x0-50,y0+h,w+100,50,L3,K,10,6)
    up=back(ph(t,TG+.05,TG+.3),1.6); b=-24*abs(math.sin((t-TG)*8))*up; kid(c,CX,1690+b,1.0,.12+2.4*up,.12+2.4*up,col=C1,trim=L2,rot=.012*math.sin(u*2))
    if hot: big(c,'EVE DÖNDÜ',430,860,A1,t,TG,280)
    elif n: big(c,f'{n}. YIL',430,700,C1,t,TYR[n-1]-.12,300,st=.0)
    else: big(c,'EVİNİ ÖZLEDİ',430,900,C1,t,T4+.12,270)
# ================= 5 two time cards, one suitcase
TIS=WD('b3','işsiz')-.02; TYF=WD('b3','Yine')-.08; T6=S('c1')-.15
sfx(T5,'cloth',.6); sfx(TIS,'stamp',1.); sfx(TIS+.16,'stamp',1.); sfx(TYF,'slide',.9); sfx(TYF+.32,'thunk',.9); sfx(TYF+.34,'click',.8)
def v5(c,t):
    u=t-T5; bg(c,L2); tone_(c,0,0,1080,1920,al(L1,.8),32,.30); k=shake(t,TIS,16,14,9)+shake(t,TIS+.16,16,14,9)
    c.save(); c.translate(0,k); rect(c,90,560,900,760,L0,K,14,18); rect(c,120,590,840,700,L1,K,8,12); text(c,J8,'İŞ KARTLARI',CX,668,56,C1,.5,.12)
    for i,nm in enumerate(('ANNE','BABA')):
        x=325+i*430; p=back(ph(t,T5+.03+.1*i,T5+.33+.1*i),1.1); y=lerp(420,960,p); a=TIS+.16*i
        with at(c,x,y,1,(-.03,.025)[i]*(1+2*ph(t,a,a+.1))):
            rect(c,-165,-230,330,470,PAP,K,10,14); rect(c,-165,-230,330,110,G1,K,10,14); text(c,LG,nm,0,-140,96,C1,.5,.03)
            for j in range(5): rect(c,-130,-90+j*58,120,34,C2); rect(c,10,-90+j*58,120,34,C2)
        rect(c,x-185,1110,370,150,L2,K,10,8)
        if t>=a:
            z=1+1.2*(1-out3(ph(t,a,a+.13)))
            with at(c,x,925,z,-.16+.1*i): rect(c,-190,-74,380,148,al(PAP,.92),L1,15,18); text(c,LG,'İŞSİZ',0,LG.cap*68,136,L1,.5,.04)
    c.restore()
    q=out3(ph(t,TYF,TYF+.32)); x=lerp(1700,540,q); rect(c,0,1700,1080,300,G1,K,12)
    with at(c,x,1420,1,.05*math.sin((t-TYF)*18)*math.exp(-5*max(0,t-TYF-.3))):
        c.new_path(); c.arc(0,-200,74,math.pi,0); stroke(c,K,38,keep=True); stroke(c,L0,20); rect(c,-370,-200,740,480,A2,K,14,40); tone_(c,60,-190,300,460,al(L1,.7),20,.32)
        for s in (-1,1): rect(c,s*230-34,-200,68,480,L0,K,9); rect(c,s*230-44,-40,88,60,C2,K,8,8)
        with at(c,0,60,1,-.07): rect(c,-170,-86,340,172,PAP,K,9,12); text(c,LG,'FRANSA',0,LG.cap*62,124,L1,.5,.02)
    if t<TYF: big(c,'ANNE BABA İŞSİZ',430,930,C1,t,T5+.1,260)
    else: big(c,'YİNE FRANSA',430,900,A1,t,TYF,270)
# ================= 6 the boy and his shadow
TCH=WD('c1','Çelsi')-.06; T7=S('c2')-.12; sfx(T6,'whoosh',.6); sfx(TCH,'boom',.7); sfx(TCH+.05,'crowd2',1.1); [sfx(TCH+.12+.09*i,'tick',.6) for i in range(5)]
def v6(c,t):
    p=io(ph(t,T6+.1,TCH+.2)); bg(c,A1); 
    for j in range(24):
        for i in range(-1,7): rect(c,i*190+(95 if j%2 else 0),440+j*54,184,48,al(A2,.30),None,0,4)
    c.new_path(); poly(c,[(180,1690),(330,1690),(1300,300),(-160,300)]); fill(c,al(PAP,.42)); rect(c,0,1480,1080,500,L1); line(c,(0,1480),(1080,1480),K,12,0); tone_(c,0,1500,1080,420,al(L0,.7),28,.30)
    h=lerp(.45,1.16,p); a=lerp(.2,2.55,io(ph(t,TCH-.15,TCH+.2))); yy=lerp(1480-560*.45,965,p)
    c.push_group(); man(c,600,yy,h,'',a+.05*math.sin(t*9),a-.05*math.sin(t*9)); c.set_operator(cairo.OPERATOR_ATOP); c.set_source_rgba(*G0); c.paint(); c.set_operator(cairo.OPERATOR_OVER); c.pop_group_to_source(); c.save(); c.rectangle(0,0,1080,1480); c.clip(); c.paint_with_alpha(.96); c.restore(); c.new_path()
    q=back(ph(t,TCH,TCH+.25),1.6)
    if q>0:
        with at(c,600,yy,h*q): text(c,LG,'11',0,130,262,C1,.5)
        for i in range(5):
            s=back(ph(t,TCH+.12+.09*i,TCH+.36+.09*i),2.)
            if s>0:
                with at(c,(150,930,110,985,860)[i],(700,640,1010,980,1330)[i],s*(1.1,1.3,.9,1.,.8)[i],.2*math.sin(t*3+i)): poly(c,[((58 if k%2==0 else 25)*math.sin(k*math.pi/5),-(58 if k%2==0 else 25)*math.cos(k*math.pi/5)) for k in range(10)]); fill(c,PAP,True); stroke(c,K,8)
    kid(c,250,1560,.52,.2,.2,col=C1,trim=L2); ballq(c,370,1800,44,t)
    rect(c,0,0,1080,440,G1); line(c,(0,440),(1080,440),K,12,0)
    if t<TCH: big(c,'İŞTE O ÇOCUK',385,860,C1,t,T6+.05,240)
    else: big(c,'CHELSEA’NİN YILDIZI',385,940,A1,t,TCH,250,st=.006)
# ================= 7 the opinion
TET=WD('c2','Eto')-.05; TBY=WD('c2','daha')-.05; TDG=WD('c2','Drogba')-.05; T8=S('d1')-.2
sfx(T7,'whoosh',.7); sfx(TDG,'thunk',1.); sfx(TET,'thunk',.9); sfx(TBY,'stamp',1.); sfx(TBY+.02,'boom',.6)
def v7(c,t):
    g=back(ph(t,TBY,TBY+.25),1.4); e=ph(t,TET,TET+.2); m=lerp(lerp(1920,1160,out3(e)),1390,g); k=shake(t,TBY,18,13,8); bg(c,G2); rays(c,CX,900,1900,20,t*.12,al(G1,.75))
    c.save(); c.translate(k,0); q=back(ph(t,TDG,TDG+.22),1.4)
    if q>0:
        with at(c,CX,0,1): shirt(c,0,lerp(1060,1050,g),(1.18+.32*g)*q,'11',A1,C1,G0)
    c.new_path(); poly(c,[(-60,m+70),(1140,m-70),(1140,2000),(-60,2000)]); fill(c,L1); line(c,(-60,m+70),(1140,m-70),K,34,0); line(c,(-60,m+70),(1140,m-70),C1,16,0)
    if e>0: shirt(c,800,m+lerp(330,270,g),lerp(.95,.66,g)*out3(e),'9',C1,L2,G0); z=lerp(300,210,g); out(c,'ETO’O',330,m+lerp(420,330,g),z*out3(e)+1,C1,K,20)
    c.restore()
    with at(c,CX,238,back(ph(t,T7+.02,T7+.2),1.5),-.03): rect(c,-190,-76,380,140,PAP,K,10,24); text(c,LG,'BENCE',0,40,120,L1,.5,.05)
    if q>0: out(c,'DROGBA',CX,lerp(620,668,g),fit(LG,'DROGBA',lerp(720,930,g))*min(1,q),C1,K,26)
    if g>0:
        with at(c,CX,m,g*1.0,-.12): rect(c,-450,-88,900,176,A1,K,12,30); text(c,LG,'DAHA BÜYÜKTÜ',0,LG.cap*78,156,G0,.5,.02)
# ================= 8 a country torn in two
TBL=WD('d1','ikiye')-.05; T9=S('d2')-.18; sfx(T8,'puff',.7); sfx(TBL,'rip',1.2); sfx(TBL+.1,'rip',.9); sfx(TBL+.15,'boom',.9)
CM=Map(-5.55,7.55,540,1090,136); _rj=random.Random(8); JAG=[(-60+i*60,CM(0,7.25)[1]+_rj.uniform(-34,34)+24*math.sin(i*.7)) for i in range(21)]
def halves(c,gap,rot,cN=A1,cS=C1,edge=K,extra=None,sT=C3):
    r=max(country(CI),key=len); X,Y=CM(r[:,0],r[:,1]); PTS=list(zip(X,Y))
    for s in (-1,1):
        c.save(); c.translate(CX,1090+s*gap); c.rotate(s*rot); c.translate(-CX,-1090); 
        c.save(); poly(c,JAG+[(1200,1090+s*900),(-100,1090+s*900)]); c.clip(); c.new_path(); c.save(); c.translate(16,22); poly(c,PTS); fill(c,al(K,.5)); c.restore()
        poly(c,PTS); fill(c,cN if s<0 else cS); c.save(); poly(c,PTS); c.clip(); c.new_path(); tone_(c,0,500,1080,1200,al(A2 if s<0 else sT,.6),30,.28); poly(c,JAG,False); stroke(c,PAP,34,0) if gap>1 else c.new_path(); c.restore(); c.new_path(); poly(c,PTS); stroke(c,edge,11); c.restore()
        if gap>1: c.save(); poly(c,PTS); c.clip(); c.new_path(); poly(c,JAG,False); stroke(c,edge,9); c.restore()
        if extra: extra(c,s)
        c.restore()
def v8(c,t):
    u=t-T8; q=out3(ph(t,TBL,TBL+.45)); bg(c,G0); k=shake(t,TBL+.1,20,13,6); tone_(c,0,0,1080,1920,al(G1,1.),36,.33); c.save(); c.translate(k,0); z=.94+.03*u; c.translate(CX,1090); c.scale(z,z); c.translate(-CX,-1090); halves(c,1+58*q+10*ph(t,TBL,T9) if q>0 else 0,.045*q,cN=mix(A1,A1,0),cS=mix(A1,C1,q),sT=mix(A2,C3,q)); c.restore()
    if t<TBL: big(c,'FİLDİŞİ SAHİLİ',430,930,C1,t,WD('d1','Fildişi')-.12,270)
    else: big(c,'İKİYE BÖLÜNDÜ',430,930,A1,t,TBL,270)
# ================= 9 the passport stamp
TWC=WD('d2','Dünya')-.05; TST=WD('d2','bileti')-.02; T10=S('d3')-.18
sfx(T9,'paper',1.); sfx(TST,'stamp',1.2); sfx(TST+.03,'crowd2',1.1); sfx(TST+.02,'boom',.5)
CONF=[(_r.uniform(-60,1140),_r.uniform(-300,1900),_r.uniform(380,700),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,A1,L3,C1]),_r.uniform(16,28)) for _ in range(90)]
def conf(c,u):
    for x,y,v,a,w,col,s in CONF:
        yy=(y+v*u)%2200-150
        with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
def v9(c,t):
    u=t-T9; p=back(ph(t,T9-.03,T9+.3),1.); k=shake(t,TST+.05,20,13,8); bg(c,G3); tone_(c,0,0,1080,1920,al(G2,.9),34,.32); 
    if t>TST: conf(c,t-TST)
    with at(c,CX+k,lerp(2600,1080,p),1.,-.04):
        rect(c,-440,-520,880,1080,L0,K,14,40); rect(c,-410,-495,820,505,PAP,K,7,22); rect(c,-410,20,820,515,PAP,K,7,22); tone_(c,-410,-60,820,150,al(C3,.8),18,.33); line(c,(-410,14),(410,14),K,8,0)
        for i in range(9): c.new_path(); c.arc(0,-250,50+i*22,0,7); stroke(c,al(C2,.8),5)
        shirt(c,-240,-250,.62,'11',A1,C1,G0); 
        for j,w in enumerate((330,250,300,200)): rect(c,-20,-390+j*74,w,30,C3)
        for j in range(3): text(c,J8,'<'*21,-370,440+j*34-20,30,al(C3,1.))
        if t>=TST-.12:
            z=1+1.6*(1-out3(ph(t,TST-.12,TST+.04)))
            with at(c,0,225,z,.07): rect(c,-350,-160,700,320,al(PAP,.0),L1,18,30); rect(c,-322,-132,644,264,al(PAP,0),L1,6,20); text(c,LG,'DÜNYA KUPASI',0,10,fit(LG,'DÜNYA KUPASI',580),L1,.5); text(c,J8,'İLK KEZ',0,96,72,L1,.5,.12)
    big(c,'2005',420,640,C1 if t<TWC else A1,t,T9+.05,310)
# ================= 10 the dressing room goes down on its knees
TMI=WD('d3','mikro')-.12; TKN=WD('d3','diz')-.04; T11=S('d4')-.2
sfx(T10,'crowd2',1.1); [sfx(T10+.05+.3*i,'step',.6,-.3+.15*i) for i in range(5)]; sfx(TMI,'zip',.7); sfx(TMI+.25,'thunk',.6); [sfx(TKN+.05*i,'thunk',.7,-.4+.2*i) for i in range(5)]; sfx(TKN+.12,'boom',.9)
def v10(c,t):
    u=t-T10; calm=io(ph(t,TMI,TMI+.4)); bg(c,G1); rect(c,-20,440,1120,1060,L2)
    for i in range(6): rect(c,-60+i*200,470,192,1000,L1 if i%2 else L2,K,10); [line(c,(-20+i*200,540+j*26),(90+i*200,540+j*26),K,8) for j in range(4)]; circ(c,100+i*200,900,13,C2,K,5); shirt(c,36+i*200,800,.30,'',C1 if i%2 else A1,G2,G0)
    rect(c,-20,1470,1120,500,C2); line(c,(0,1470),(1080,1470),K,12,0)
    for i in range(-2,10): line(c,(CX+(i-3.5)*140,1470),(CX+(i-3.5)*330,1960),al(C3,.9),6)
    z=1+.10*io(ph(t,TMI,T11)); c.save(); c.translate(CX,1300); c.scale(z,z); c.translate(-CX,-1300)
    for i,(x,nm,y,sc) in enumerate(((95,'5',1150,.66),(985,'4',1150,.66),(300,'19',1190,.74),(780,'10',1190,.74),(540,'11',1235,.86))):
        d=TKN+(.10 if i<2 else .05 if i<4 else 0); p=back(ph(t,d,d+.24),1.1); j=-46*abs(math.sin((u*5.2)+i*1.1))*(1-calm)
        arm=(2.5+.25*math.sin(t*9+i))*(1-calm)+1.30*calm
        if i==4: aL,aR=(2.5+.2*math.sin(t*9))*(1-calm)+.25*calm,lerp(2.6,2.05,calm)
        else: aL=aR=arm; 
        if i in(0,1) or i in(2,3): aL,aR=(aL,aR) if not calm else (lerp(aL,1.25,calm),lerp(aR,1.25,calm))
        if i==4: mz=calm; mx,my=x+116*sc+sc*math.sin(aR)*270,y+215*sc*p+j-142*sc+sc*math.cos(aR)*270; mic(c,mx+18,my-90*mz,.62*mz,.18) if mz>.05 else None
        man(c,x,y+j,sc,nm,aL,aR,p,rot=.03*math.sin(t*8+i)*(1-calm))
    c.restore(); rect(c,0,0,1080,450,G0); line(c,(0,450),(1080,450),C1,12,0)
    if t<TMI: big(c,'SOYUNMA ODASI',392,930,C1,t,T10+.03,250)
    elif t<TKN-.05: big(c,'MİKROFONU ALDI',392,930,C1,t,TMI,250)
    else: big(c,'DİZ ÇÖKTÜLER',392,900,A1,t,TKN-.03,270,st=.006)
# ================= 11 the words
TAF=WD('d4','Affedin')-.05; TSB=WD('d4','Silah')-.05; T12=S('e1')-.2
sfx(T11,'puff',.6); sfx(TAF,'ding',.5); sfx(TSB,'ding',.5)
def v11(c,t):
    u=t-T11; bg(c,L0)
    for i in range(9):
        r=(u*230+i*150)%1350; c.new_path(); c.arc(CX,1390,150+r,0,7); stroke(c,al(L2,.85*(1-r/1350)),20)
    c.new_path(); c.arc(CX,1390,330,0,7); fill(c,dots(al(L1,1.),28,.33)); mic(c,CX,1390,1.9,.05*math.sin(u*1.4))
    for i,(s_,t0,col,w) in enumerate((('“SİZE YALVARIYORUZ.',S('d4')-.08,C1,900),('AFFEDİN.',TAF,A1,560),('SİLAHLARI BIRAKIN.”',TSB,C1,900))):
        if t>=t0: big(c,s_,(400,650,880)[i],w,col,t,t0,260,st=.018)
# ================= 12 the match crosses the line
TA=WD('e1','Ama iki')-.1; TMM=WD('e1','milli')-.08; TTS=WD('e1','öbür')-.05; T13=S('e2')-.18
sfx(T12,'cloth',.6); sfx(TA,'flip',.8); sfx(TA+.25,'flip',.8); [sfx(TMM+.16*i,'step',.6) for i in range(int((TTS+.6-TMM)/.16))]; sfx(TTS+.62,'thunk',1.); sfx(TTS+.66,'crowd2',1.)
def v12(c,t):
    u=t-T12; bg(c,C1); tone_(c,0,0,1080,1920,al(C2,1.),34,.33); m=io(ph(t,TMM,TTS+.62)); A=CM(-4.02,5.42); B=CM(-5.03,7.69); near=io(ph(t,TMM,T13)); gap=lerp(66,20,near); rot=lerp(.045,.01,near)
    z=.92+.10*io(ph(t,TA,T13)); c.save(); c.translate(CX,1100); c.scale(z,z); c.translate(-CX,-1090); halves(c,gap,rot,cN=A1,cS=G3)
    # the lace pulls the edges together stitch by stitch
    n_=int(7*ph(t,TMM,TTS+.7)+.01)
    for i in range(n_): x=215+i*108; y=CM(0,7.25)[1]; lace(c,[(x-26,y-62-gap*.6),(x+4,y),(x+30,y+62+gap*.6)],w=19,col=L2,edge=K,tips=False)
    A=(A[0],A[1]+gap); B=(B[0],B[1]-gap); P=spline([A,(A[0]+70,A[1]-170),(B[0]+40,B[1]+190),B],20); 
    if m>0:
        q=cut(P,0,m); c.new_path(); poly(c,q,False) if len(q)>1 else None; stroke(c,K,16,0,dash=[34,22]); x,y=pt(P,m); ballq(c,x,y-34*abs(math.sin(m*14)),62,m*16)
    circ(c,A[0],A[1],20,L1,K,8); rect(c,A[0]-165,A[1]+34,330,82,K,C1,7,18); text(c,J8,'ABİDJAN',A[0],A[1]+91,46,C1,.5)
    v=back(ph(t,TTS+.6,TTS+.82),1.8)
    if v>0:
        with at(c,B[0]+10,B[1]-160,v): rect(c,-175,-56,350,112,L1,K,10,24); poly(c,[(-30,54),(30,54),(0,100)]); fill(c,L1); text(c,LG,'BOUAKÉ',0,LG.cap*42,84,C1,.5,.04)
    c.restore(); rect(c,0,0,1080,480,G1); line(c,(0,480),(1080,480),K,12,0)
    if t<TA: big(c,'BARIŞ HEMEN GELMEDİ',400,940,C1,t,T12+.08,250,st=.008)
    elif t<TMM: 
        n,f=flip(t,TA+.12,.24); c.save(); c.translate(CX,245); c.scale(1,max(.03,f)); text(c,LG,'2007' if n else '2005',0,LG.cap*160,320,A1,.5,.03); c.restore()
    else: big(c,'MAÇ KARŞI YAKADA' if t>TTS-.1 else 'DROGBA İSTEDİ',400,920,A1 if t>TTS-.1 else C1,t,TTS-.1 if t>TTS-.1 else TMM,250,st=.008)
# ================= 13 five
TSG=WD('e2','Son')-.05; TDB=WD('e2','Tabii')-.05; T14=S('f1')-.18; HT=[T13+.10+.12*i for i in range(4)]; H5=TDB+.10; HP=[(270,800),(800,770),(400,1040),(760,1060)]
[(sfx(h-.03,'kick',.7),sfx(h,'net',.7)) for h in HT]; sfx(H5-.05,'kick',1.3); sfx(H5,'net',1.2); sfx(H5+.03,'boom',.8); sfx(H5+.03,'crowd',1.2)
def v13(c,t):
    bg(c,G2); k=shake(t,H5,20,13,7); 
    for i in range(10): c.new_path(); poly(c,[(CX+(i*2-10)*75,1200),(CX+(i*2-9)*75,1200),(CX+(i*2-9)*250,2000),(CX+(i*2-10)*250,2000)]); fill(c,G3)
    rect(c,-20,480,1120,720,G0); hits=[]
    for i,h in enumerate(HT): u=t-h; hits.append((HP[i][0],HP[i][1],-1.1*math.exp(-3*u)*math.cos(11*u),80)) if u>0 else None
    if t>H5: hits.append((540,860,-1.6*math.exp(-2.2*(t-H5))*math.cos(10*(t-H5)),150))
    c.save(); c.translate(k,k*.5); c.save(); c.rectangle(70,590,940,610); c.clip(); net(c,70,590,1010,1200,47,hits,C1,4); c.restore()
    c.new_path(); c.move_to(70,1210); c.line_to(70,590); c.line_to(1010,590); c.line_to(1010,1210); stroke(c,K,44,keep=True); stroke(c,C1,28)
    for i,h in enumerate(HT):
        u=t-h
        if u>-.12: q=ph(u,-.12,0); x,y=HP[i]; ballq(c,lerp(CX,x,q),(lerp(2000,y,q) if u<0 else min(1160,y+700*max(0,u-.1)**2)),lerp(130,42,q),t*6 if u<.7 else i)
    u=t-H5
    if u>-.28: q=ph(u,-.28,0); ballq(c,CX,lerp(1500,860,q) if u<0 else 860+6*math.sin(t*3),lerp(150,92,q),t*8 if u<0 else 1.); burst(c,CX,860,t,H5,110,330,16,A1,15,.32)
    c.restore(); p=back(ph(t,TDB-.12,TDB+.12),1.2); jump=70*abs(math.sin((t-H5)*6)) if t>H5 else 0
    if p>0: a=2.55 if t>H5 else .5; man(c,CX,lerp(2500,1510,p)-jump,.86,'11',a+.08*math.sin(t*10),a-.08*math.sin(t*10))
    n=sum(t>=h for h in HT)+(t>=H5); rect(c,0,0,1080,500,L0); line(c,(0,500),(1080,500),C1,12,0)
    if t<TSG or t>=H5: plate(c,200,215,300,250,str(n),1.,A1 if n==5 else G0,G0 if n==5 else C1,size=270); plate(c,580,215,300,250,'0',1.,G0,C1,size=270); text(c,LG,'–',CX,400,200,C1,.5)
    else: big(c,'SON GOL?',430,820,C1,t,TSG,290)
# ================= 14 one stand, two uniforms
TAY=WD('f1','aynı')-.08; TTZ=WD('f1','tezah')-.08; T15=S('q')-.2
sfx(T14,'crowd',1.0); sfx(TTZ,'crowd2',1.2); [sfx(TTZ+.3*i,'step',.6) for i in range(5)]
def soldier(c,x,y,sc,col,aL,aR,hat,rot=0.):
    fig(c,x,y,sc,'',aL,aR,col=col,trim=mix(col,K,.35),rot=rot,seat=True)
    with at(c,x,y,sc,rot):
        rect(c,-150,150,300,42,L0,K,7,8); line(c,(-90,-190),(110,150),L0,26,0)
        if hat: c.new_path(); c.arc(0,-318,84,math.pi,0); c.line_to(92,-296); c.line_to(-92,-296); c.close_path(); fill(c,G1,True); stroke(c,K,9)
        else: c.new_path(); c.move_to(-80,-300); c.curve_to(-96,-410,40,-420,104,-352); c.curve_to(112,-320,84,-306,76,-300); c.close_path(); fill(c,L2,True); stroke(c,K,9); circ(c,-44,-352,11,A1,K,4)
def v14(c,t):
    u=t-T14; m=io(ph(t,TAY-.1,TAY+.45)); j=io(ph(t,TAY,TTZ)); bg(c,A1); rays(c,CX,820,1700,18,t*.10,al(A2,.45))
    # far stand and the pitch below
    rect(c,-20,560,1120,190,L1,K,10)
    for i in range(3):
        for q in range(24): circ(c,q*48+(24 if i%2 else 0),600+i*54-10*abs(math.sin(t*7+q+i)),17,(C2,L3,G1,PAP)[(q*3+i)%4])
    poly(c,[(-60,750),(1140,750),(1240,1100),(-160,1100)]); fill(c,G3,True); stroke(c,K,10); [(c.new_path(),poly(c,[(-60+i*200,750),(40+i*200,750),(CX+(40+i*200-CX)*1.18,1100),(CX+(-60+i*200-CX)*1.18,1100)]),fill(c,al(G2,.8))) for i in range(6)]
    c.new_path(); ell(c,CX,910,120,50); stroke(c,C1,9); line(c,(CX,750),(CX,1100),C1,8,0)
    for row,(y,sc,xs) in enumerate(((1330,.60,(130,400,680,950)),(1640,.80,(20,370,710,1060)))):
        for i,x in enumerate(xs):
            left=i<2; mixd=(i+row)%2==0; g=left if m<.5 else mixd; dx=(-1 if left else 1)*90*(1-m); b=-46*abs(math.sin(t*6.0+(0 if t>TTZ else i)))*j; a=lerp(.35,1.42 if t<TTZ else 2.3,j); 
            soldier(c,x+dx,y+b,sc,G2 if g else L3,a+.1*math.sin(t*6),a-.1*math.sin(t*6),g,.03*math.sin(t*6+i)*j)
        rect(c,-20,y+(150 if row==0 else 235),1120,70,C2,K,10)
    c.new_path(); rect(c,0,0,1080,480,G0); line(c,(0,480),(1080,480),C1,12,0)
    if t<TAY: big(c,'İKİ TARAFIN ASKERLERİ',400,940,C1,t,T14+.05,240,st=.006)
    elif t<TTZ: big(c,'AYNI STATTA',410,900,A1,t,TAY,280)
    else: big(c,'AYNI TEZAHÜRAT',410,940,A1,t,TTZ,280,st=.008)
# ================= 15 the question, and tomorrow
TQE=WD('q','Eto')-.08; TJ=WD('q','Yorum')-.08; TZ=S('z')-.08; TBG=WD('z','Baco')-.04
sfx(T15,'whoosh',.6); sfx(S('q')-.05,'thunk',.7,-.3); sfx(TQE,'thunk',.7,.3); [sfx(TJ+.07*i,'tick',.5) for i in range(9)]; sfx(TZ,'slide',.7); sfx(TBG,'thunk',.9); sfx(TBG+.03,'boom',.5)
def v15(c,t):
    bg(c,L2); 
    for i in range(14): c.new_path(); poly(c,[(-200+i*220,0),(-90+i*220,0),(-490+i*220,1920),(-600+i*220,1920)]); fill(c,al(L1,.55))
    line(c,(-20,560),(1100,560),K,20); line(c,(-20,560),(1100,560),C2,9)
    for i,(x,t0,num,col,trim,nm) in enumerate(((290,S('q')-.05,'11',A1,C1,'DROGBA MI?'),(790,TQE,'9',G2,C1,'ETO’O MU?'))):
        q=back(ph(t,t0,t0+.25),1.5)
        if q>0:
            c.save(); c.translate(x,560); c.rotate(.05*math.sin(t*3+i*2)+.25*math.exp(-5*max(0,t-t0))*math.sin((t-t0)*14)); c.scale(q,q)
            shirt(c,0,262,1.02,'',col,trim,G0); text(c,LG,num,0,262+120,255,C1 if i else G0,.5); [rect(c,s*130-13,22,26,78,C2,K,6,6) for s in (-1,1)]; c.restore()
            z=min(170,fit(LG,nm,430)); out(c,nm,x,435,z*min(1,q),PAP if i else A1,K,20)
    # an empty comment box fills in
    q=back(ph(t,TJ-.05,TJ+.18),1.3)
    if q>0:
        with at(c,CX,1195,q):
            rect(c,-440,-85,880,170,PAP,K,11,40); circ(c,-350,0,52,G2,K,8); ballq(c,-350,0,38,t); s_='Yorumlara yaz'; k=int(len(s_)*ph(t,TJ,TJ+.5)+.99); text(c,J8,s_[:k],-260,28,84,G0); x=-260+J8.w(s_[:k],84)+12
            if int(t*4)%2==0: rect(c,x,-46,9,88,L1)
    o=out3(ph(t,TZ-.02,TZ+.2))
    if o>0:
        x=lerp(-1100,0,o); rect(c,x+90,1340,900,160,G0,K,11,20); text(c,LG,'YARIN',x+140,1420+LG.cap*52,104,C1); n_,f=flip(t,TBG,.2)
        c.save(); c.translate(x+660,1420); c.scale(1,max(.02,f)); text(c,LG,'BAGGIO' if n_ else '?',0,LG.cap*72,144,A1,.5,.03); c.restore()
    F.abone(c,t,T15+.35,y=1604)
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T4,v4),(T5,v5),(T6,v6),(T7,v7),(T8,v8),(T9,v9),(T10,v10),(T11,v11),(T12,v12),(T13,v13),(T14,v14),(T15,v15)]; _S=None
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
