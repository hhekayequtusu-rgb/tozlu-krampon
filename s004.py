import os; os.environ['KIT_W']='1080'; os.environ['KIT_H']='1920'
from kit import *
import timeline as tl, film as F
from film import rise,fade,burst,fig,SK,SFX
EP=os.path.join(HERE,'s004'); tl.GAP.update({'a1':.10,'a2':.2,'b1':.4,'b2':.2,'c1':.4,'c2':.25,'e1':.4,'e2':.2,'e3':.2,'e4':.2,'f1':.45,'q':.5,'z':.15})
TL=tl.build(EP); TL['end']=round(TL['lines']['z']['t1']+.5,2); END=TL['end']
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX.clear(); sfx=F.sfx; CX=540; PAP=hx('FBF4E2')
def fit(f,s,w): return w/f.w(s,1)
def big(c,s,y,w,col,t,t0,mx=400,st=.022,x=CX): z=min(mx,fit(LG,s,w)); rise(c,LG,s,x,y,z,col,t,t0,.5,st=st); return z
def circ(c,x,y,r,col,edge=None,w=8): c.new_path(); c.arc(x,y,max(.01,r),0,7); fill(c,col,True); stroke(c,edge,w) if edge else c.new_path()
_r=random.Random(404); CONF=[(_r.uniform(-60,1140),_r.uniform(-2000,-40),_r.uniform(520,900),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,L2,G3,G0,C1]),_r.uniform(16,30)) for _ in range(130)]
def confetti(c,t,t0):
    u=t-t0
    for x,y,v,a,w,col,s in CONF:
        yy=y+v*u+300
        if -40<yy<1960:
            with at(c,x+40*math.sin(a+u*2.2),yy,1,a+u*w*.5): h=abs(math.cos(a+u*w)); c.rectangle(-s/2,-s*.32*h,s,s*.64*h+1); fill(c,col)
# ---- the two shirts of this story: halves (home) and stripes (the rival)
NAVY=G0; RED=L2
def halves(c,x0=-280,x1=280): c.rectangle(x0,-240,-x0,480); fill(c,A1); c.rectangle(0,-240,x1,480); fill(c,RED)
def stripes(c,x0=-280,x1=280,w=40):
    c.rectangle(x0,-240,x1-x0,480); fill(c,A1); k=0; x=-w/2-w*2*8
    while x<x1: c.rectangle(x,-240,w,480); x+=2*w
    fill(c,NAVY)
def bodyp(c):
    c.new_path(); c.move_to(-62,-206); c.curve_to(-110,-196,-140,-186,-168,-168); c.line_to(-262,-58); c.line_to(-196,-8); c.line_to(-134,-74); c.curve_to(-126,20,-128,120,-134,214); c.line_to(134,214); c.curve_to(128,120,126,20,134,-74); c.line_to(196,-8); c.line_to(262,-58); c.line_to(168,-168); c.curve_to(140,-186,110,-196,62,-206); c.curve_to(40,-180,-40,-180,-62,-206); c.close_path()
def kit2(c,x,y,sc,kind,num='',rot=0.,wipe=None,sx=1.):
    """kind 'h' halves / 's' stripes; wipe 0..1 turns halves into stripes along a slanted edge"""
    with at(c,x,y,sc,rot):
        c.scale(max(.03,abs(sx)),1); bodyp(c); c.save(); c.clip(); (halves if kind=='h' else stripes)(c)
        if num: text(c,LG,num,0,112,240,C1,.5)
        if wipe:
            e=lerp(-420,420,wipe); c.save(); poly(c,[(-600,-260),(e+90,-260),(e-90,260),(-600,260)]); c.clip(); stripes(c); c.restore()
            if wipe<1: c.new_path(); c.move_to(e+90,-260); c.line_to(e-90,260); stroke(c,C1,16,0)
        c.new_path(); c.move_to(70,-220); c.curve_to(110,-60,80,80,96,230); c.line_to(300,230); c.line_to(300,-220); c.close_path(); fill(c,dots(al(K,.55),12,.27)); c.restore(); bodyp(c); stroke(c,K,7)
        c.move_to(-64,-208); c.curve_to(-40,-172,40,-172,64,-208); c.curve_to(48,-226,-48,-226,-64,-208); c.close_path(); fill(c,C1,True); stroke(c,K,5)
def hanger(c,x,y,sc,rot=0.):
    with at(c,x,y,sc,rot):
        c.new_path(); c.move_to(0,-262); c.curve_to(0,-300,46,-290,40,-326); c.curve_to(30,-360,-22,-352,-24,-322); stroke(c,C3,11); c.move_to(-170,-172); c.line_to(0,-262); c.line_to(170,-172); stroke(c,L0,26,keep=True); stroke(c,L3,16)
def man(c,x,y,sc,kind,num='',aL=.12,aR=-.12,hair=K,rot=0.):
    fig(c,x,y,sc,'',aL,aR,hair=hair,col=A1 if kind=='h' else NAVY,trim=RED if kind=='h' else A1,rot=rot)
    with at(c,x,y,sc,rot):
        q=lambda:(c.new_path(),c.move_to(-66,-206),c.curve_to(-120,-200,-160,-176,-164,-130),c.curve_to(-140,-40,-138,100,-140,214),c.line_to(140,214),c.curve_to(138,100,140,-40,164,-130),c.curve_to(160,-176,120,-200,66,-206),c.close_path())
        q(); c.save(); c.clip(); (halves if kind=='h' else stripes)(c)
        if num: text(c,LG,num,0,120,250,C1,.5)
        c.rectangle(70,-220,200,460); fill(c,dots(al(K,.5),12,.27)); c.restore(); q(); stroke(c,K,6); rr(c,-70,-222,140,32,14); fill(c,C1,True); stroke(c,G0,5)
def feet(c,x,y,sc,sock=C1):
    for s in (-1,1): c.move_to(x+s*76*sc,y+560*sc); c.line_to(x+s*76*sc,y+640*sc); stroke(c,sock,82*sc,0); rr(c,x+s*76*sc-52*sc,y+630*sc,104*sc,60*sc,18*sc); fill(c,K)
# ---- 1 one shirt becomes the other
TW=WD('a1','Fenerbahçe')-.02; T2=S('a2')-.18
sfx(.02,'whoosh',.7); sfx(.12,'cloth',.9); sfx(TW-.05,'zip',1.); sfx(TW+.30,'boom',.7); sfx(TW+.32,'stamp',.6)
def v1(c,t):
    bg(c,G1); rays(c,CX,1020,1700,18,.05*t,al(G2,.55)); circ(c,CX,1020,430,C1,G0,12); k=shake(t,TW+.3,16,12,8); z=1.72*(1+.10*(1-out3(ph(t,-.1,.25)))+.07*math.exp(-6*max(0,t-TW-.3))*(t>TW+.3)); sw=.05*math.sin(t*2.6)*(t<TW)+shake(t,TW+.3,.05,3,3)
    c.save(); c.translate(k,0); hanger(c,CX,1050,z,sw); kit2(c,CX,1050,z,'h','10',sw,io(ph(t,TW-.05,TW+.32))); c.restore(); burst(c,CX,1020,t,TW+.30,440,640,22,A1,16,.35)
    z=fit(LG,'METİN OKTAY',920); text(c,LG,'METİN OKTAY',CX,214+LG.cap*z,z,C1,.5)
    fade(c,J8,'VEDA MAÇI',CX,1548,78,A1,t,WD('a1','veda')-.1,.5,.10) if t<TW else big(c,'FENERBAHÇE FORMASIYLA',1572,920,A1,t,TW+.02,190,st=.01)
# ---- 2 the net bursts towards us
TD=WD('a2','deldiği')+.05; T3=S('b1')-.25; HX,HY=540,1000
_r=random.Random(8); HOLE=[(math.cos(i*2*math.pi/22)*(235 if i%2 else 320)*_r.uniform(.92,1.12),math.sin(i*2*math.pi/22)*(235 if i%2 else 320)*_r.uniform(.92,1.12)) for i in range(22)]; TAIL=[(_r.uniform(-.5,.5),_r.uniform(50,120),_r.uniform(0,6)) for _ in range(22)]
def torn(c,x,y,q,t,col,lw,sc=1.):
    """loose strands round a hole"""
    for (a,b),(d,l,f) in zip(HOLE,TAIL):
        r=math.hypot(a,b); an=math.atan2(b,a); x0,y0=x+a*q*sc,y+b*q*sc; w=d+.25*math.sin(t*5+f); c.new_path(); c.move_to(x+a*q*sc*1.18,y+b*q*sc*1.18); c.line_to(x0,y0); c.curve_to(x0-math.cos(an+w)*l*.4*sc,y0-math.sin(an+w)*l*.4*sc,x0-math.cos(an-w)*l*.6*sc,y0-math.sin(an-w)*l*.6*sc+14*sc,x0-math.cos(an+w*2)*l*.8*sc,y0-math.sin(an+w*2)*l*.8*sc+40*sc); stroke(c,col,lw)
def holenet(c,x,y,q,hits,col,lw,step=92,sc=1.,box=(-60,-60,1140,1980)):
    c.save()
    if q>.02:
        c.new_path(); c.rectangle(box[0],box[1],box[2]-box[0],box[3]-box[1]); poly(c,[(x+a*q*sc,y+b*q*sc) for a,b in HOLE]); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING)
    net(c,*box,step,hits,col,lw); c.restore(); c.new_path()
sfx(T2,'whoosh',.5); sfx(TD-.42,'kick',.9); sfx(TD,'rip',1.); sfx(TD+.02,'snap',.8); sfx(TD+.03,'boom',.8)
def v2(c,t):
    bg(c,G0); c.rectangle(0,0,1080,1920); fill(c,dots(al(G1,.9),34,.31)); circ(c,HX,HY+10,400,al(G2,.9)); kit2(c,HX,HY+10,1.45*(1+.06*io(ph(t,T2,T3))),'s'); k=shake(t,TD,24,13,7); c.save(); c.translate(k*.5,k)
    p=ph(t,TD-.42,TD+.05); u=t-TD; push=-1.3*io(p)*(u<.05)-(.5*math.exp(-6*u)*math.cos(16*u) if u>=.05 else 0); q=back(ph(t,TD,TD+.16),2.); holenet(c,HX,HY,q,[(HX,HY,push,240)],C1,7)
    if u>0: torn(c,HX,HY,q,t,C1,7)
    if t>=TD-.42 and u<.6: r=lerp(46,190,p**2) if u<0 else 190+1900*u; ballq(c,HX+(0 if u<0 else 620*u),HY+(0 if u<0 else -500*u+1900*u*u),r,t*9)
    c.restore(); burst(c,HX,HY,t,TD,240,620,20,A1,16,.35); c.rectangle(0,0,1080,585); fill(c,G0); c.move_to(0,585); c.line_to(1080,585); stroke(c,C1,14,0); fade(c,J8,'YILLAR ÖNCE',CX,285,84,C1,t,T2+.05,.5,.10); big(c,'AĞLARINI DELDİ',520,940,A1,t,TD+.04,330)
# ---- 3 Izmir, the factory
T4=S('b2')-.2; sfx(T3,'whoosh',.5); [sfx(T3+.25+.42*i,'thunk',.45,.4) for i in range(6)]; sfx(WD('b1','fabrika')-.05,'puff',.9)
def gear(c,x,y,r,n,rot,col,edge):
    with at(c,x,y,1,rot):
        c.new_path(); d=math.pi/n
        for i in range(n):
            a=i*2*d
            for da,rr_ in ((-.55*d,1.),(-.38*d,1.2),(.38*d,1.2),(.55*d,1.)): c.line_to(r*rr_*math.cos(a+da),r*rr_*math.sin(a+da))
        c.close_path(); fill(c,col,True); stroke(c,edge,10); circ(c,0,0,r*.62,edge); circ(c,0,0,r*.30,col)
        for i in range(5): a=i*2*math.pi/5; c.move_to(0,0); c.line_to(r*.7*math.cos(a),r*.7*math.sin(a)); stroke(c,col,r*.15,0)
        circ(c,0,0,r*.12,edge)
def v3(c,t):
    u=t-T3; bg(c,A1); circ(c,250,740,150,C1); c.rectangle(0,560,1080,800); fill(c,dots(al(A2,.75),24,.30))
    for x,h in ((700,640),(870,520)):
        c.new_path(); poly(c,[(x-34,1190-h+60),(x+34,1190-h+60),(x+48,1200),(x-48,1200)]); fill(c,L1,True); stroke(c,G0,9); c.rectangle(x-42,1190-h+44,84,26); fill(c,G0)
        for i in range(6): p=((u*.45+i/6+x*.001)%1.); circ(c,x-200*p**1.3-20*math.sin(i*2+u),1190-h+30-260*p,26+70*p,al(C2,.85*(1-p)))
    c.new_path(); poly(c,[(330,1300),(330,1080)]+[q for i in range(5) for q in ((330+i*150,960),(480+i*150,1080))]+[(1080,1300)]); fill(c,L2,True); stroke(c,G0,10)
    for i in range(5): rr(c,372+i*150,1130,70,90,4); fill(c,A1 if int(u*3+i*1.7)%4 else C1,True); stroke(c,G0,8)
    c.rectangle(0,1290,1080,700); fill(c,C3); c.rectangle(0,1290,1080,360); fill(c,dots(al(L3,.45),26,.30)); c.rectangle(0,1650,1080,400); fill(c,G2); c.move_to(0,1650); c.line_to(1080,1650); stroke(c,G0,10,0); c.move_to(0,1290); c.line_to(1080,1290); stroke(c,G0,10,0)
    for k in range(6):
        c.new_path(); X=np.linspace(-20,1100,40); poly(c,[(x,1690+k*46+7*math.sin(x*.028+u*3+k*1.3)) for x in X],False); stroke(c,al(G3,.75),6)
    gear(c,960,1330,190,12,u*.9,L3,G0); gear(c,690,1450,120,8,-u*1.38+.2,C2,G0)
    b=abs(math.sin(u*5)); man_=fig; fig(c,215,1210-10*b,.62,'',.14+.1*math.sin(u*5),-.55,hair=K,col=G1,trim=G0); fig(c,395,1383-14*b,.36,'',.55,-.12-.1*math.sin(u*5),hair=L0,col=C1,trim=A1); ballq(c,475,1590-46*abs(math.sin(u*5.5)),32,u*5)
    big(c,'İZMİR',420,900,G0,t,T3-.05,330); big(c,'İŞÇİ ÇOCUĞU',560,620,L0,t,WD('b1','işçi')-.1,150)
# ---- 4 the contract
TSG=WD('b2','imza')-.1; TC=WD('b2','Bir oto')-.12; T5=S('c1')-.25
sfx(T4,'paper',.9); sfx(TSG,'slide',.7); sfx(WD('b2','Karşılığı')-.05,'pop',.7); sfx(TC-.1,'whoosh',.9); sfx(TC+.42,'thunk',.7); sfx(TC+.5,'ding',.5)
SG=spline([(-250,20),(-190,-90),(-150,40),(-110,-60),(-70,20),(-20,-30),(20,24),(70,-70),(110,30),(160,-20),(260,-36)],14)
def v4(c,t):
    bg(c,L1); [(c.rectangle(0,i*240,1080,236),fill(c,mix(L1,L0,.18*(i%2)))) for i in range(9)]; p=back(ph(t,T4-.05,T4+.4),1.); z=1+.05*ph(t,T4,TC)
    with at(c,CX,lerp(2700,1040,p),z,-.045):
        rr(c,-396,-560,800,1140,10); fill(c,al(K,.35)); rr(c,-410,-580,820,1140,10); fill(c,PAP,True); stroke(c,G0,8); c.new_path(); text(c,LG,'GALATASARAY',0,-390,190,G0,.5); c.rectangle(-330,-350,660,8); fill(c,L2)
        for i in range(5): c.rectangle(-330,-290+i*56,(660,610,640,560,380)[i],16); fill(c,al(C3,.8))
        text(c,J6,'5 YIL',-330,96,64,L1); text(c,J6,'1955',330,96,64,L1,1.); c.save(); c.translate(0,310); c.move_to(-320,60); c.line_to(320,60); stroke(c,G0,6); q=io(ph(t,TSG,TSG+.75)); c.new_path(); s=cut(SG,0,q)
        if len(s)>1: poly(c,s,False); stroke(c,G1,13)
        if 0<q<1:
            x,y=pt(SG,q)
            with at(c,x,y,1,.6): poly(c,[(0,0),(-16,-40),(16,-40)]); fill(c,K); rr(c,-18,-330,36,292,10); fill(c,A1,True); stroke(c,G0,7)
        c.restore(); text(c,J6,'İmza',-320,425,44,L1)
        if t>WD('b2','Karşılığı')-.1: stamp(c,170,-60,'KARŞILIĞI ?',-.10,L1,ph(t,WD('b2','Karşılığı')-.08,WD('b2','Karşılığı')+.08),.95)
    c.rectangle(0,0,1080,420); fill(c,G0); big(c,'19 YAŞINDA',362,900,A1,t,T4+.02,240)
def car(c,x,y,sc,rot,wheel):
    with at(c,x,y,sc,rot):
        def b(): c.new_path(); c.move_to(-470,-70); c.curve_to(-492,-170,-470,-228,-400,-240); c.line_to(-250,-252); c.curve_to(-200,-370,-130,-398,20,-398); c.curve_to(130,-396,176,-340,226,-250); c.line_to(400,-232); c.curve_to(480,-216,500,-150,488,-70); c.close_path()
        b(); fill(c,L2,True); c.save(); c.clip(); c.rectangle(-600,-150,1200,200); fill(c,dots(al(L0,.8),18,.33)); c.rectangle(-600,-206,1200,18); fill(c,C1); c.restore(); b(); stroke(c,K,12)
        c.new_path(); c.move_to(-206,-258); c.curve_to(-170,-350,-120,-366,-26,-366); c.line_to(-26,-258); c.close_path(); fill(c,C1,True); stroke(c,K,9); c.new_path(); c.move_to(4,-258); c.line_to(4,-366); c.curve_to(100,-364,138,-330,180,-258); c.close_path(); fill(c,C1,True); stroke(c,K,9)
        c.move_to(-12,-250); c.line_to(-12,-80); stroke(c,K,6); rr(c,18,-226,56,12,6); fill(c,C1); circ(c,462,-178,30,C1,K,8); rr(c,-500,-98,130,32,14); fill(c,C2,True); stroke(c,K,7); rr(c,390,-98,130,32,14); fill(c,C2,True); stroke(c,K,7)
        for wx in (-290,300):
            circ(c,wx,-50,98,K); circ(c,wx,-50,64,C1,K,4); circ(c,wx,-50,38,A1,K,5)
            for i in range(5): a=wheel+i*2*math.pi/5; circ(c,wx+24*math.cos(a),-50+24*math.sin(a),6,K)
def v4b(c,t):
    bg(c,A1); rays(c,CX,1050,1700,20,.06*t,al(A2,.5)); c.rectangle(0,1330,1080,600); fill(c,G1); c.move_to(0,1330); c.line_to(1080,1330); stroke(c,G0,10,0); p=out3(ph(t,TC-.1,TC+.5)); u=t-TC-.45; dip=.05*math.exp(-5*max(0,u))*math.sin(15*max(0,u)); x=lerp(-700,CX,p); [(c.rectangle(((i*300-x*1.0)%1500)-200,1470,170,16),fill(c,C1)) for i in range(5)]
    circ(c,CX,1370,1,G0); c.save(); c.translate(x,1372); c.scale(1,.07); circ(c,0,0,500,al(K,.5)); c.restore(); car(c,x,1372,.91,dip,x/60)
    for i in range(4):
        q=ph(t,TC+.05*i,TC+.55+.05*i)
        if 0<q<1: circ(c,x-520-120*i*q,1340-60*q,40*(.4+q),al(C1,.8*(1-q)))
    big(c,'BİR OTOMOBİL',560,940,G0,t,TC+.02,330)
# ---- 5 1959, and the shot
TR=WD('c1','Rakip')-.1; TM=WD('c1','Metin')-.2; TK=WD('c1','vurdu')+.08; TN=WD('c1','top')+.02; TP=WD('c1','delip')+.02; T6=S('c2')-.2
[sfx(T5+.1+.09*i,'flip',.6,-.3+.2*i) for i in range(4)]; sfx(TR+.05,'flip',.8); sfx(TR+.1,'crowd2',.7); sfx(TM,'whoosh',.6); sfx(TK,'kick',1.2); sfx(TK+.05,'whoosh',.8); sfx(TN,'net',1.1,.4); sfx(TN+.1,'creak',1.,.4); sfx(TP,'rip',1.2,.4); sfx(TP+.01,'boom',.9); sfx(TP+.05,'crowd',.9)
_r=random.Random(43); CRW=[(x*36+(18 if y%2 else 0)-10,1240+y*40,_r.choice([G3,G2,C3,L2,G2,L1,C2]),_r.uniform(0,6)) for y in range(18) for x in range(32)]
def crowdq(q):
    bg(q,G1); q.rectangle(0,1200,1080,800); fill(q,G0)
    for x,y,col,_ in CRW: circ(q,x,y,13,col); rr(q,x-16,y+11,32,30,10); fill(q,col)
    for x in (120,960): q.move_to(x,240); q.line_to(x,1230); stroke(q,G0,20,0)
def v5(c,t):
    F.cached(c,'cr4',crowdq); p=back(ph(t,T5-.05,T5+.25),1.); c.save(); c.translate(0,-900*(1-p)); rr(c,70,300,940,860,26); fill(c,L1,True); stroke(c,K,12)
    for i,d in enumerate('1959'): n_,f=flip(t,T5+.08+.09*i,.26); plate(c,110+i*220,350,200,330,d if n_ else '0',f,G0,A1 if n_ else C3)
    plate(c,110,720,860,180,'GALATASARAY',1.,A1,G0,size=170); n_,f=flip(t,TR,.28); plate(c,110,930,860,180,'FENERBAHÇE' if n_ else 'RAKİP ?',f,C1 if n_ else G0,G0 if n_ else C1,size=170); c.restore()
def v5b(c,t):
    slow=io(ph(t,TN,TP)); u=t-TP; hy=1450; k=shake(t,TP,26,12,6)+shake(t,TK,10,15,9); c.save(); c.translate(k,k*.6); bg(c,G0); c.rectangle(-60,560,1200,900); fill(c,mix(G0,G1,.75))
    for x,y,col,ph_ in CRW:
        if y<1930: circ(c,x,y-620-(14*abs(math.sin(t*9+ph_)) if u>0 else 0),12,mix(col,G0,.45 if u<0 else .15))
    c.rectangle(-60,1322,1200,130); fill(c,L1); c.move_to(-60,1322); c.line_to(1140,1322); stroke(c,K,9,0)
    c.rectangle(-60,hy,1200,800); fill(c,G2); [(c.rectangle(k_*240-60,hy,120,800),fill(c,mix(G2,G1,.45))) for k_ in range(6)]; c.move_to(-60,hy); c.line_to(1140,hy); stroke(c,C1,10,0)
    # the goal from the side: post, stay, and a net that stretches
    px,top=690,880; by=1130; bulge=(170*slow if u<0 else 60*math.exp(-5*u)*math.cos(20*u)); bk=lambda y:905+bulge*math.exp(-((y-by)/95)**2)+25*math.sin((y-top)/(hy-top)*math.pi); Y=np.linspace(top,hy,46); q=back(ph(t,TP,TP+.14),1.6)*92; hole=lambda y:abs(y-by)<q
    for f_ in (.25,.5,.75,1.):
        c.new_path(); pen=False
        for y in Y:
            x=px+(bk(y)-px)*f_
            if f_==1. and u>0 and hole(y): pen=False; continue
            (c.line_to if pen else c.move_to)(x,y); pen=True
        stroke(c,C1,6 if f_==1 else 4)
    for i in range(9): y=lerp(top,hy,i/8); c.new_path(); c.move_to(px,y); c.line_to(bk(y)-(60 if u>0 and hole(y) else 0),y); stroke(c,al(C1,.85),4)
    if u>0:
        for i in range(8): s=-1 if i%2 else 1; y0=by+s*q; w=.5*math.sin(t*9+i); c.new_path(); c.move_to(bk(y0),y0); c.curve_to(bk(y0)+30,y0-s*10,bk(y0)+60+10*i,y0+w*30,bk(y0)+50+16*i,y0+20*i%50+w*30-s*20); stroke(c,C1,5)
    rr(c,px-16,top-16,32,hy-top+20,8); fill(c,C1,True); stroke(c,K,7); c.move_to(px,top); c.line_to(905,top); stroke(c,K,20,1,keep=True); stroke(c,C1,12)
    # the boot
    sw=io(ph(t,TM,TK-.12)); hitp=ph(t,TK-.12,TK); rot=lerp(.15,.75,sw) if t<TK-.12 else lerp(.75,-.35,hitp*hitp) if t<TK else -.35-.25*out3(ph(t,TK,TK+.35)); back_=lerp(0,-150,sw) if t<TK-.12 else lerp(-150,40,hitp); bx,by_=-150+back_,hy-6-330*sw*(1-hitp)-90*ph(t,TK,TK+.4); c.save(); c.rectangle(-60,560,1200,1400); c.clip()
    with at(c,bx,by_,.50,rot): poly(c,[(50,-1480),(450,-1480),(520,-2600),(0,-2600)]); fill(c,SK,True); stroke(c,K,14)
    boot(c,bx,by_,.50,rot=rot,sock=(C1,A1),bow=False); c.restore()
    # the ball
    if t<TK: x,y=400,hy-66; r=66
    elif t<TN: p=ph(t,TK,TN); x,y,r=lerp(400,850,p**.8),lerp(hy-66,by,p**.7),62; [(c.new_path(),c.move_to(x-90-j*18,y+j*26-26),c.line_to(x-260*p-90,y+j*26-26+70*p),stroke(c,al(C1,.8),9)) for j in range(3)]
    elif u<0: x,y,r=850+165*slow,by,62; x+=5*math.sin(t*90)*slow
    else: x,y,r=1015+1500*u,by-260*u+900*u*u,62
    if x<1200: ballq(c,x,y,r,(t-TK)*(16 if t>TK else 0))
    c.restore(); burst(c,1000,by,t,TP,80,420,18,A1,16,.35)
    if t<TP: big(c,'ÖYLE BİR VURDU Kİ',430,940,C1,t,WD('c1','öyle')-.12,260)
    else: big(c,'AĞLARI DELDİ!',480,940,A1,t,TP+.02,330)
# ---- 6 out? goal!
TL_=WD('c2','Sonra')-.15; TY=WD('c2','Yırtılmıştı')-.05; TG=WD('c2','Gol')-.02; TAU=WD('c2','aut')-.08
sfx(T6+.02,'whistle',1.); sfx(TAU,'whoosh',.8); sfx(TAU+.12,'thunk',.8); sfx(TL_,'whoosh',.5); sfx(TL_+.3,'slide',.6); sfx(TY,'ding',.7); sfx(TG,'stamp',1.); sfx(TG+.01,'boom',.9); sfx(TG+.05,'crowd',1.)
def v6(c,t):
    bg(c,C1); c.rectangle(0,0,1080,1920); fill(c,dots(al(C3,.5),30,.30)); up=back(ph(t,T6,TAU+.1),1.4); a=lerp(1.9,.12,up)+.05*math.sin(t*4)
    with at(c,330,1760,1,a):
        rr(c,-30,-30,60,560,20); fill(c,G1,True); stroke(c,K,8); rr(c,-13,-1010,26,990,10); fill(c,L3,True); stroke(c,K,7); X=np.linspace(0,470,18); w=lambda x:26*math.sin(x*.016-t*11)*x/470
        for i in range(2):
            for j in range(2):
                xs=np.linspace(13+i*235,13+(i+1)*235,10); y0=-1000+j*170; c.new_path(); poly(c,[(x,y0+w(x)) for x in xs]+[(x,y0+170+w(x)) for x in xs[::-1]]); fill(c,A1 if (i+j)%2 else L2)
        xs=np.linspace(13,483,20); c.new_path(); poly(c,[(x,-1000+w(x)) for x in xs]+[(x,-660+w(x)) for x in xs[::-1]]); stroke(c,K,9); circ(c,0,-120,58,SK,K,8); rr(c,-52,-150,104,24,10); fill(c,SK,True); stroke(c,K,6); rr(c,-52,-116,104,24,10); fill(c,SK,True); stroke(c,K,6)
    big(c,'AUT?',580,900,G0,t,TAU,470)
def v6b(c,t):
    win=t>=TG; bg(c,A1 if win else G1)
    if win: rays(c,CX,980,1900,18,.25*(t-TG),al(A2,.6))
    k=shake(t,TG,24,12,7); c.save(); c.translate(k,k); net(c,-60,480,1140,1980,74,[],al(C1 if not win else G0,.42),5); p=io(ph(t,TL_+.05,TY)); x=lerp(150,540,p)+40*math.sin(t*4)*(1-p); y=lerp(1480,1000,p)+140*math.sin(p*math.pi*2)*(1-p); R=300*(1+.10*math.exp(-6*max(0,t-TY))*(t>TY)); 
    if win: R=330
    with at(c,x,y,1,.75): rr(c,-34,R-6,68,470,30); fill(c,L1,True); stroke(c,K,10); rr(c,-26,R-10,52,60,8); fill(c,A2,True); stroke(c,K,8)
    circ(c,x,y,R,C1); c.save(); c.arc(x,y,R,0,7); c.clip(); c.new_path(); q=1.; hx_=540+(540-x)*1.4; hy_=1000+(1000-y)*1.4; c.save(); c.new_path(); c.rectangle(-100,-100,1300,2200); poly(c,[(hx_+a*.86,hy_+b*.86) for a,b in HOLE]); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip(); c.set_fill_rule(cairo.FILL_RULE_WINDING); ox=(hx_%124)-124; oy=(hy_%124)-124; net(c,ox-124,oy,1300,2100,124,[],G1,15); c.restore(); torn(c,hx_,hy_,1.,t,G1,13,.86); c.restore(); c.new_path(); c.arc(x,y,R,0,7); stroke(c,K,46,keep=True); stroke(c,A2 if not win else L2,30); c.new_path(); c.arc(x,y,R-40,-2.5,-1.9); stroke(c,al(PAP,.9),16); c.restore()
    if not win: big(c,'AĞLARA BAKTILAR' if t<TY else 'YIRTILMIŞ!',430,940,C1 if t<TY else A1,t,TL_+.08 if t<TY else TY,300)
    else:
        confetti(c,t,TG); z=out3(ph(t,TG,TG+.14)); 
        with at(c,CX,1000,lerp(1.6,1.,z),-.06): text(c,LG,'GOL!',0,LG.cap*330,660,G0,.5) if False else None; w=LG.w('GOL!',620); rr(c,-w/2-60,-290,w+120,580,30); fill(c,G0,True); stroke(c,C1,14); text(c,LG,'GOL!',0,LG.cap*310,620,C1,.5)
T8=S('e1')-.22
# ---- 8 ten years, one wish
TVE=WD('e1','veda')-.12; TON=WD('e1','onları')-.06; T9=S('e2')-.2; YF=[T8+.06+(TVE-T8-.02)*i/10 for i in range(11)]
[sfx(y,'flip' if i%3==0 else 'tick',.55) for i,y in enumerate(YF)]; sfx(TVE,'whoosh',.6); sfx(TVE+.15,'thunk',.5); sfx(TON,'flip',.9); sfx(TON+.14,'thunk',.9); sfx(TON+.18,'crowd2',.6)
def v8(c,t):
    bg(c,C1); c.arc(CX,1000,520,0,7); fill(c,A1); n=sum(t>=y for y in YF)-1; n=max(0,n); m=io5(ph(t,TVE-.1,TVE+.25)); y0=lerp(1000,520,m); z=lerp(1.,.52,m)
    with at(c,CX,y0,z):
        rr(c,-350,-330,720,760,24); fill(c,al(K,.3)); rr(c,-370,-360,740,760,24); fill(c,PAP,True); stroke(c,G0,11); c.save(); rr(c,-370,-360,740,760,24); c.clip(); c.rectangle(-370,-360,740,170); fill(c,L2); c.restore(); [circ(c,s*200,-352,30,G0) for s in (-1,1)]; c.new_path(); text(c,LG,str(1959+n),0,300,480,G0,.5)
        if n<10 and t>YF[0]:
            p=ph(t,YF[n],YF[min(10,n+1)]); c.save(); c.translate(0,-190); c.scale(1,max(.02,1-p)); c.rectangle(-366,0,732,586); fill(c,mix(PAP,C2,p)); text(c,LG,str(1959+max(0,n-1)),0,490,480,al(G0,1),.5); c.restore()
    if m>0:
        q=back(ph(t,TVE,TVE+.4),1.)
        with at(c,CX,lerp(2500,1190,q)):
            rr(c,-460,-360,920,720,26); fill(c,G1,True); stroke(c,K,12); text(c,LG,'VEDA MAÇI',0,-196,180,A1,.5,.02); plate(c,-410,-140,820,200,'GALATASARAY',1.,A1,G0,size=185); n_,f=flip(t,TON,.28); plate(c,-410,100,820,200,'FENERBAHÇE' if n_ else '?',f,C1 if n_ else G0,G0 if n_ else C1,size=185)
# ---- 9 one condition
TOD=WD('e2','On dakika')-.05; TFO=WD('e2','bizim')-.05; T10=S('e3')-.18
sfx(T9,'whoosh',.5); [sfx(TOD+.13*i,'tick',.8) for i in range(7)]; sfx(TOD,'click',.9); sfx(TFO+.1,'cloth',1.); sfx(TFO+.12,'pop',.7); sfx(T10+.1,'pop',.9); sfx(WD('e3','Şeref'),'ding',.7)
def v9(c,t):
    bg(c,G1); c.rectangle(0,0,1080,1920); fill(c,dots(al(G0,.6),36,.30)); cy=1060; z=back(ph(t,T9-.12,T9+.25),1.1); w=10/60*2*math.pi*io(ph(t,TOD,TFO+.3))
    with at(c,CX,cy,z,shake(t,TOD,.03,9,6)):
        rr(c,-46,-560,92,120,14); fill(c,A2,True); stroke(c,K,10); rr(c,-86,-590,172,56,16); fill(c,A1,True); stroke(c,K,10); circ(c,0,0,440,L2,K,14); circ(c,0,0,384,PAP,K,9)
        c.new_path(); c.move_to(0,0); c.arc(0,0,372,-math.pi/2,-math.pi/2+w+.001); c.close_path(); fill(c,A1)
        for i in range(60): a=i*math.pi/30; r0=330 if i%5==0 else 354; c.move_to(r0*math.cos(a),r0*math.sin(a)); c.line_to(372*math.cos(a),372*math.sin(a)); stroke(c,G0,11 if i%5==0 else 5,0)
        [text(c,LG,s,x,y+30,92,G0,.5) for s,x,y in (('60',0,-272),('15',275,0),('30',0,272),('45',-275,0))] if t<TFO else None; a=-math.pi/2+w; c.move_to(0,0); c.line_to(310*math.cos(a),310*math.sin(a)); stroke(c,L1,16); circ(c,0,0,26,L1,K,6)
    s=back(ph(t,TFO,TFO+.28),1.6)
    if s>0: hanger(c,CX,cy+30,1.02*s,.05*math.sin(t*4)); kit2(c,CX,cy+30,1.02*s,'s','',.05*math.sin(t*4))
    big(c,'TEK ŞART' if t<TOD else '10 DAKİKA',405,900,C1 if t<TOD else A1,t,T9+.05 if t<TOD else TOD,300)
    if t>=TFO: big(c,'BİZİM FORMAMIZ',1610,860,C1,t,TFO+.05,150)
def bubble(c,x,y,l1,l2,p,ink=G0):
    if p<=0: return
    with at(c,x,y,back(p,1.6)):
        rr(c,-440,-235,880,470,60); fill(c,C1,True); stroke(c,K,12); poly(c,[(-20,228),(110,228),(30,340)]); fill(c,C1,True); stroke(c,K,12); c.rectangle(-12,200,112,34); fill(c,C1); z=fit(LG,l1,760); z=min(z,230); text(c,LG,l1,0,-20,z,ink,.5); text(c,LG,l2,0,196,min(230,fit(LG,l2,760)),L2,.5)
TE=S('e4')-.18
def v10(c,t):
    bg(c,A1); rays(c,CX,1240,1900,20,.05*t,al(A2,.55)); c.rectangle(0,1700,1080,300); fill(c,G1); c.move_to(0,1700); c.line_to(1080,1700); stroke(c,G0,10,0); u=t-T10; z=1.05+.05*u; b=6*math.sin(t*4)
    man(c,CX,1250+b,z*1.06,'h','10',.2,-.2+.0*u); bubble(c,CX,510,'ŞEREF','DUYARIM',ph(t,WD('e3','Şeref')-.1,WD('e3','Şeref')+.16))
# ---- 11 the swap
TX=WD('e4','onun')-.05; TX2=TX+.55; T11=S('f1')-.25
sfx(TE,'whoosh',.5); sfx(TX,'cloth',1.,-.3); sfx(TX+.08,'whoosh',.9,.3); sfx(TX2,'thunk',.8); sfx(TX2+.02,'crowd2',1.)
def v11(c,t):
    bg(c,G2); c.rectangle(0,0,540,1920); fill(c,G1); c.move_to(540,0); c.line_to(540,1920); stroke(c,C1,12,0); c.new_path(); c.arc(CX,1000,250,0,7); stroke(c,C1,12); sw=t>=TX2; b=10*math.sin(t*5); hop=-70*math.sin(math.pi*ph(t,TX2,TX2+.3)); a=.14+.05*math.sin(t*5); up=2.6*io(ph(t,TX2,TX2+.25)); sc=.92
    for x,k0,k1,h in ((275,'h','s',K),(805,'s','h',L0)):
        if t<TX or sw: man(c,x,950+(hop if sw else 0)+b*(1 if x<540 else -1)*.5,sc,(k1 if sw else k0),'',a+up*(x<540)*sw,-a-up*0,hair=h) if False else man(c,x,950+(hop if sw else 0),sc,(k1 if sw else k0),'',a+(up if sw and x<540 else 0),-a if x<540 or not sw else -a+up,hair=h)
        else: fig(c,x,950,sc,'',a,-a,hair=h,col=PAP,trim=PAP)
        feet(c,x,950+(hop if sw else 0),sc)
    if TX<=t<TX2:
        p=io(ph(t,TX,TX2)); h=math.sin(math.pi*p); kit2(c,lerp(275,805,p),950-300*h,sc*(1+.25*h),'h','',p*6.28); kit2(c,lerp(805,275,p),950+240*h,sc*(1+.12*h),'s','',-p*6.28)
    if sw: burst(c,275,950,t,TX2,190,330,14,A1,12,.3); burst(c,805,950,t,TX2,190,330,14,A1,12,.3)
    for x,n1,n2,t0 in ((275,'METİN','OKTAY',TE),(805,'CAN','BARTU',S('e4')-.05)): rise(c,LG,n1,x,350,190,C1,t,t0,.5); rise(c,LG,n2,x,530,190,A1,t,t0+.06,.5)
# ---- 12 the handshake
THS=WD('f1','Ama')-.08; TDU=WD('f1','düşman')-.05; T12=S('q')-.25
sfx(T11,'whoosh',.6); sfx(THS,'thunk',1.); sfx(THS+.01,'kick',.6); sfx(TDU+.05,'stamp',.8)
def sleeve(c,kind):
    c.save(); rr(c,-900,-120,560,240,30); c.clip(); c.new_path()
    if kind=='h': c.rectangle(-900,-140,600,280); fill(c,A1); c.rectangle(-460,-140,140,280); fill(c,RED)
    else:
        c.rectangle(-900,-140,600,280); fill(c,A1)
        for k in range(4): c.rectangle(-900,-120+k*70,600,36); fill(c,NAVY)
    c.rectangle(-900,20,600,120); fill(c,dots(al(K,.5),14,.28)); c.restore(); rr(c,-900,-120,560,240,30); stroke(c,K,11)
def hand(c,front):
    c.new_path(); c.move_to(-360,-78); c.line_to(-150,-86); c.curve_to(-100,-130,-20,-150,40,-128); c.curve_to(110,-104,120,-60,110,0); c.curve_to(112,60,70,112,0,110); c.curve_to(-70,110,-120,90,-150,80); c.line_to(-360,78); c.close_path(); fill(c,SK,True); stroke(c,K,11)
def v12(c,t):
    u=t-T11; bg(c,C1); circ(c,CX,950,425,G1,G0,12); p=back(ph(t,T11,THS),.9); d=(1-p)*700+shake(t,THS,18,9,6); pump=26*math.sin((t-THS)*11)*math.exp(-1.8*max(0,t-THS))*(t>THS); y=960+pump
    with at(c,CX-20-d,y,1.,.10): sleeve(c,'h'); hand(c,0)
    with at(c,CX+20+d,y,1.,-.10):
        c.scale(-1,1); sleeve(c,'s'); hand(c,1)
    if t>=THS-.03:
        with at(c,CX-20,y,1,.10):                                        # fingers of the left hand close over the right one
            for k in range(4): rr(c,-10+0*k,-104+k*50,130-8*abs(k-1.5),46,23); fill(c,SK,True); stroke(c,K,9)
            c.new_path(); c.move_to(-120,-92); c.curve_to(-70,-168,10,-176,52,-150); c.curve_to(76,-128,50,-104,18,-112); c.curve_to(-30,-116,-60,-80,-110,-50); c.close_path(); fill(c,SK,True); stroke(c,K,9)
    burst(c,CX,940,t,THS,220,440,18,A1,15,.32)
    big(c,'RAKİP',420,900,L2 if t<THS else al(L2,1),t,T11+.05,330); big(c,'DÜŞMAN DEĞİL',1600,920,G0,t,TDU,250)
# ---- 13 the question, and tomorrow
TRK=WD('q','rakibin')-.1; TGY=WD('q','giyer')-.08; TJ=WD('q','Yorumlara')-.1; TZ=S('z')-.12; TZI=WD('z','Zidan')-.05
sfx(T12,'whoosh',.6); sfx(TRK,'cloth',.7); sfx(TGY,'pop',.7,-.4); sfx(TGY+.12,'pop',.7,.4); sfx(TJ,'pop',.6); sfx(TZ+.05,'flip',.9); sfx(TZI,'flip',.8); sfx(TZI+.1,'thunk',.7)
def v13(c,t):
    bg(c,A1); c.rectangle(0,0,1080,1920); fill(c,dots(al(A2,.6),32,.30)); circ(c,CX,950,290,C1,G0,12); tq=min(t-T12,4*1.15+.7); n0=int(tq/1.15); f=n0*math.pi+math.pi*io5(ph(tq-n0*1.15,.75,1.15)); k=math.cos(f); hanger(c,CX,975,1.02); kit2(c,CX,975,1.02,'h' if k>0 else 's','',0,None,k)
    big(c,'RAKİBİN FORMASINI',370,930,G0,t,T12+.05,280); big(c,'GİYER MİYDİN?',560,820,L1,t,TGY,230)
    for i,(x,s,col,ink) in enumerate(((168,'EVET',G1,C1),(904,'HAYIR',L1,C1))):
        a=back(ph(t,TGY+.12*i,TGY+.25+.12*i),1.6)
        if a>0:
            with at(c,x,950,a,(-.10,.10)[i]+.03*math.sin(t*5+i)): rr(c,-116,-76,232,152,28); fill(c,col,True); stroke(c,K,9); text(c,LG,s,0,LG.cap*56,112,ink,.5)
    g=ph(t,TJ,TJ+.2)*(1-ph(t,TZ-.02,TZ+.1)*0)
    if g>0 and t<TZ+.12:
        with at(c,CX,1390,back(g,1.4)): rr(c,-400,-82,800,164,40); fill(c,G1,True); stroke(c,G0,9); text(c,LG,'YORUMLARA YAZ',0,LG.cap*64,128,C1,.5,.01)
    o=out5(ph(t,TZ-.05,TZ+.28))
    if o>0:
        with at(c,(1-o)*1200,0): rr(c,60,1268,960,250,28); fill(c,G1,True); stroke(c,G0,10); n_,f2=flip(t,TZI,.24); plate(c,84,1292,250,202,'YARIN',1.,C1,G0,size=112); plate(c,350,1292,646,202,'ZIDANE' if n_ else '?',f2,G0,A1 if n_ else C1,size=190)
    F.abone(c,t,T12+.35,y=1604)
SHOTS=[(0,v1),(T2,v2),(T3,v3),(T4,v4),(TC-.12,v4b),(T5,v5),(TM,v5b),(T6,v6),(TL_,v6b),(T8,v8),(T9,v9),(T10,v10),(TE,v11),(T11,v12),(T12,v13)]; _S=None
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
