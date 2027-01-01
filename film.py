from kit import *
import timeline as tl
EP=os.path.join(HERE,'ep1'); TL=json.load(open(f'{EP}/timeline.json'))
S=lambda i:TL['lines'][i]['t0']; E=lambda i:TL['lines'][i]['t1']; WD=lambda i,s,a=False:tl.at(TL,i,s,a)
SFX=[]                                   # (time, name, gain, pan) filled beside the pictures that make the sound
def sfx(t,n,g=1.,p=0.): SFX.append((round(t,3),n,g,p))
_cache={}
def cached(c,key,fn,a=1.):
    if key not in _cache: s,q=surf(W,H); fn(q); _cache[key]=s
    c.set_source_surface(_cache[key]); c.paint_with_alpha(a) if a<1 else c.paint()
def rise(c,f,s,x,y,z,col,t,t0,align=0.,tr=0.,st=.022,d=.38):
    """letters climb out of their own baseline"""
    if t<t0: return
    w=f.w(s,z,tr); c.save(); c.rectangle(x-w*align-z*.2,y-z*1.05,w+z*.4,z*1.36); c.clip()
    text(c,f,s,x,y,z,col,align,tr,per=lambda i,n:(0,(1-out5(ph(t,t0+i*st,t0+i*st+d)))*z*1.25,1.)); c.restore()
def fade(c,f,s,x,y,z,col,t,t0,align=0.,tr=0.,d=.25):
    p=ph(t,t0,t0+d)
    if p>0: text(c,f,s,x,y+(1-out3(p))*18,z,al(col,col[3]*p),align,tr)
def abone(c,t,t0,y=1600,face=G0,ink=C1,hot=A1):
    """small follow line for the question scene; y = baseline, keep it at 1620 or less"""
    p=ph(t,t0,t0+.25)
    if p<=0: return
    a,b="Her gün 20:00’de yeni hikâye",'ABONE OL'; z=44; wa,wb=J6.w(a,z),J8.w(b,z,.03); w=wa+wb+96; x=W/2-w/2; dy=(1-out3(p))*18
    rr(c,x,y-54+dy,w,78,39); fill(c,al(face,p)); text(c,J6,a,x+34,y+dy,z,al(ink,p)); text(c,J8,b,x+wa+62,y+dy,z,al(hot,p),0,.03)
def secim(c,t,t0,press=None,y=1480,ink=C1,btn=A1,on=G0,top='En çok istenen futbolcu yarın burada',hit='ABONE OL'):
    """the reason to follow, for the question scene: one line and a big button that is pressed at time `press` (the word "abone"). Takes y-110 .. y+150."""
    p=ph(t,t0,t0+.25)
    if p<=0: return
    dy=(1-out3(p))*24; text(c,J8,top,W/2,y-44+dy,50,al(ink,p),.5)
    k=1; 
    if press: k=1-.09*max(0,1-abs(t-press-.1)/.12)
    z=92; w=(J8.w(hit,z,.03)+130)*k; h=150*k; cy=y+72+dy
    rr(c,W/2-w/2,cy-h/2+10,w,h,h/2); fill(c,al(G0 if on!=G0 else L0,p*.8)); rr(c,W/2-w/2,cy-h/2,w,h,h/2); fill(c,al(btn,p)); text(c,J8,hit,W/2,cy+z*k*.35,z*k,al(on,p),.5,.03)
def abone_orta(c,t,t0,press,t1,y=1330,top='Katılıyorsan'):
    """subscribe button in the MIDDLE of the story, over the running scene: slides up at t0, is pressed at `press` (the word "abone"), slides away by t1. Takes y .. y+290."""
    p=out3(ph(t,t0,t0+.28))*(1-ph(t,t1-.22,t1)**2)
    if p<=0: return
    dy=(1-p)*120; w=780; x=W/2-w/2; yy=y+dy
    rr(c,x,yy+12,w,278,56); fill(c,al(K,.35*p)); rr(c,x,yy,w,278,56); fill(c,al(G0,p)); text(c,J6,top,W/2,yy+78,56,al(C1,p),.5)
    k=1-.1*max(0,1-abs(t-press-.1)/.14); z=90*k; bw=620*k; bh=138*k; cy=yy+182
    rr(c,W/2-bw/2,cy-bh/2,bw,bh,bh/2); fill(c,al(A1 if t<press+.1 else L0,p)); text(c,J8,'ABONE OL',W/2,cy+z*.35,z,al(G0 if t<press+.1 else C1,p),.5,.03)
def burst(c,x,y,t,t0,r0=40,r1=150,n=9,col=C1,w=9,d=.28):
    p=ph(t,t0,t0+d)
    if 0<p<1:
        for i in range(n): a=i*2*math.pi/n+.3; q0=lerp(r0,r1,out3(p)); q1=lerp(r0,r1,out3(cl(p*1.8))); c.move_to(x+q0*math.cos(a),y+q0*math.sin(a)); c.line_to(x+q1*math.cos(a),y+q1*math.sin(a)); stroke(c,col,w*(1-p*.6))
_r=random.Random(3); CONF=[(_r.uniform(-60,1980),_r.uniform(-1300,-40),_r.uniform(330,620),_r.uniform(0,6),_r.uniform(3,9),_r.choice([C1,G1,G2,L1,C1]),_r.uniform(12,24)) for _ in range(150)]
def confetti(c,t,t0):
    u=t-t0
    if u<0: return
    for x,y,v,a,w,col,s in CONF:
        yy=y+v*u+90; 
        if -40<yy<1120:
            with at(c,x+36*math.sin(a+u*2.2),yy,1,a+u*w*.5): c.rectangle(-s/2,-s*.32*abs(math.cos(a+u*w)),s,s*.64*abs(math.cos(a+u*w))+1); fill(c,col)
def hang(c,x,y,tx,ty,sc,rot,flip=False,**k):
    """draw a boot so that its bow sits at (tx,ty) under the nail (x,y)"""
    vx,vy=(-1 if flip else 1)*sc*372,-sc*500; cs,sn=math.cos(rot),math.sin(rot); boot(c,tx-(vx*cs-vy*sn),ty-(vx*sn+vy*cs),sc,rot,flip,bow=False,**k)
def hung(c,x,y,sc,sw,drop=330):
    """pair of boots hanging from a nail by their laces"""
    with at(c,x,y,1,sw):
        for tx,ty,rot,fl,lea in ((-70*sc,drop+30,-.72,True,(hx('3A1A0E'),hx('6B341A'),hx('8A4823'),hx('A86231'))),(64*sc,drop,.62,False,(L0,L1,L2,L3))):
            for o in (-9,9): c.move_to(o*.4,0); c.line_to(tx+o*1.6,ty+16*sc); stroke(c,C3,15,keep=True); stroke(c,C1,10)
            hang(c,0,0,tx,ty,sc,rot,fl,leather=lea)
    c.arc(x,y-4,17,0,7); fill(c,C3,True); stroke(c,K,5)
def sole(c,x,y,sc,rot,col,line,a=1.):
    with at(c,x,y,sc,rot):
        q=spline([(-10,-300),(78,-250),(104,-120),(74,30),(66,150),(72,250),(0,300),(-70,250),(-62,140),(-70,20),(-108,-120),(-88,-250)],10,True); poly(c,q); fill(c,al(col,a),True); stroke(c,line,9)
        for sx,sy in ((-40,-210),(44,-210),(-52,-110),(50,-110),(-34,200),(34,200)): c.arc(sx,sy,19,0,7); fill(c,line)
        c.move_to(-60,96); c.line_to(60,96); stroke(c,line,7)
# ============================================================ 1  open
T13=WD('a1','on üç')+.04; HIT=[.80+(T13-.80)*(i/12)**.96 for i in range(13)]; TR=WD('a2','kırılamadı')+.22
_r=random.Random(12); HP=[(_r.uniform(360,1560),_r.uniform(260,700)) for _ in range(13)]; HP[0]=(960,470); HP[12]=(960,430)
REST=[(960+(i-3.5)*128,1004) for i in (3,5,1,6,2,4,0,7)]+[(960+(i-2)*128,895) for i in (2,0,3,1,4)]
sfx(.30,'whoosh',.7); sfx(.37,'kick',1.)
for i,h in enumerate(HIT): sfx(h,'net',.42+.03*i,(HP[i][0]-960)/1400)
sfx(T13,'boom',.9); sfx(TR,'thunk',.9,.3)
def s_open(c,t):
    bg(c,G1)
    if t<.60:
        c.rectangle(0,930,W,150); fill(c,G0); c.move_to(0,930); c.line_to(W,930); stroke(c,C1,8,0)
        th=lerp(.98,-.06,in3(ph(t,-.12,.37))) if t<.37 else lerp(-.06,-.62,out3(ph(t,.37,.7)))
        p=ph(t,.37,.60); py=min(-236,922-(575*math.sin(th)+1146*math.cos(th)))
        if p<.45: 
            with at(c,640,py,1,th): boot(c,-250,1106,.86,sock=(C1,A1))
        ball(c,lerp(1384,960,io(p)),lerp(834,540,io(p)),96+1500*p**2.2,p*2.4)
        if t<.37:
            with at(c,640,py,1,th): boot(c,-250,1106,.86,sock=(C1,A1))
        burst(c,1300,840,t,.37,60,240,8,A1,14,.2); return
    k=sum(shake(t,h,9,13,14) for h in HIT); n=sum(t>=h for h in HIT)
    c.save(); c.translate(k*.6,k)
    hits=[(x,y,1.15*math.exp(-5.5*(t-h))*math.cos(11*(t-h)),215) for (x,y),h in zip(HP,HIT) if 0<=t-h<.8]
    big=n>=13; z=980; yb=478+LG.cap*z/2
    def num():
        s=str(max(1,n)); pop=1+.16*(1-out3(ph(t,HIT[n-1],HIT[n-1]+.16))) if n else 1
        if big: pop=1+.30*(1-out5(ph(t,T13,T13+.3)))
        with at(c,960+shake(t,TR,-30,12,6),478,pop,shake(t,TR,.03,9,5)): text(c,LG,s,0,LG.cap*z/2,z,A1 if big else C1,.5)
    if n and not big: num()
    net(c,-80,-80,2000,1010,78,hits,al(C1,.30),3.2)
    c.rectangle(-60,1066,2040,80); fill(c,G0)
    if big: num()
    for i,h in enumerate(HIT):
        (x,y),(fx,fy)=HP[i],REST[i]
        if i==0 and .60-1e-6<=t<h: p=ph(t,.60,h); ball(c,lerp(960,x,p),lerp(540,y,p),64*(1+20*(1-p)**2.4),2.4+p*3) if p<.55 else ballq(c,lerp(960,x,p),lerp(540,y,p),64*(1+20*(1-p)**2.4),2.4+p*3)
        elif h-.2<=t<h: p=ph(t,h-.2,h); ballq(c,lerp(960+(x-960)*2.2,x,p),lerp(1180,y,p),64*(1+8*(1-p)**2),p*3)
        elif t>=h:
            u=t-h; tf=math.sqrt(2*max(1,fy-y)/4200)
            if u<tf: ballq(c,lerp(x,fx,(u/tf)),y+2100*u*u,64,3+u*5)
            else: v=u-tf; ballq(c,fx,fy-58*abs(math.sin(math.pi*v/.24))*math.exp(-6.5*v),64,3+tf*5+i)
    c.restore()
    if big: burst(c,960,470,t,T13,430,820,16,C1,14,.3); fade(c,J6,"TEK DÜNYA KUPASI’NDA ATTIĞI GOL",960,92,46,C1,t,T13+.15,.5,.12)
    if t>=TR-.34:
        if t<TR: p=ph(t,TR-.34,TR); x,y=lerp(2080,1262,p),lerp(-90,330,p)
        else: u=t-TR; x,y=1262+760*u,330-700*u+1500*u*u
        ballq(c,x,y,72,t*9); burst(c,1225,345,t,TR,40,170,9,C1,11)
TF=WD('a3','onun')-.10
sfx(5.72,'whoosh',.8); sfx(TF+.1,'flip',.9); sfx(TF+.2,'ding',.55)
def s_tag(c,t):
    bg(c,C1); c.arc(960,560,452,0,7); fill(c,A1); c.arc(960,560,452,0,7); c.save(); c.clip(); c.rectangle(0,640,W,500); fill(c,dots(al(A2,.9),20,.33)); c.restore(); c.new_path()
    c.rectangle(0,884,W,300); fill(c,G1); c.move_to(0,884); c.line_to(W,884); stroke(c,G0,8,0)
    z=1+.10*io(ph(t,6.,9.3)); tx,ty=890,372
    with at(c,tx,520,z): 
        c.translate(-tx,-520); pair(c,520,840,.94)
        new,f=flip(t,TF,.42); sw=.10*math.exp(-1.1*(t-5.9))*math.sin(5*(t-5.9))+shake(t,TF+.2,.07,2.2,2.2)
        if new: tag(c,tx,ty+18,sw,'SAHİBİ','S. BRUEY',f,1.12)
        else: tag(c,tx,ty+18,sw,'DÜNYA KUPASI','1958',f,1.12,A1)
def shot_1(c,t):
    p=io5(ph(t,5.70,6.12))
    if p<1: c.save(); c.translate(0,-1080*p); s_open(c,t); c.restore()
    if p>0: c.save(); c.translate(0,1080*(1-p)); c.rectangle(0,0,W,H); c.clip(); s_tag(c,t); c.restore()
# ============================================================ 2  title
TT=9.3; sfx(TT,'boom',.8); sfx(TT+.05,'whoosh',.5)
def shot_2(c,t):
    u=t-TT; bg(c,A1); c.arc(1450,560,420*back(ph(t,TT,TT+.4),1.1)+.1,0,7); fill(c,G1,True); c.save(); c.clip(); c.rectangle(900,640,1100,460); fill(c,dots(al(G0,.9),20,.33)); c.restore(); c.new_path()
    c.move_to(1400,-10); 
    hung(c,1450,40,.52,.34*math.exp(-.75*u)*math.cos(3.1*u),250)
    k=800; z1=k/LG.w('ÖDÜNÇ',1); z2=k/LG.w('KRAMPON',1); y1=196+LG.cap*z1; y2=y1+118+LG.cap*z2
    rise(c,LG,'ÖDÜNÇ',96,y1,z1,G0,t,TT+.06); rise(c,LG,'KRAMPON',96,y2,z2,C1,t,TT+.26)
    lace(c,spline([(100,y2+66),(330,y2+50),(620,y2+76),(890,y2+58)]),io5(ph(t,TT+.55,TT+1.2)),w=15)
    fade(c,J6,'Just Fontaine, 1958',98,y2+150,54,G0,t,TT+.95)
# ============================================================ 3  1958, France to Sweden
EUR=['France','Spain','Portugal','Italy','Switzerland','Germany','Belgium','Netherlands','Luxembourg','Austria','Czechia','Poland','Denmark','Norway','Sweden','Finland','United Kingdom','Ireland','Estonia','Latvia','Lithuania','Belarus','Ukraine','Slovakia','Hungary','Slovenia','Croatia','Bosnia and Herz.','Serbia','Romania','Bulgaria','Montenegro','Albania','Macedonia','Greece','Moldova','Russia','Kosovo','Morocco','Algeria','Tunisia','Turkey','Iceland']
M1=Map(9.5,54.3,1260,590,35); T3=12.6; B3=T3+2.1
sfx(T3,'thunk',.6); sfx(B3,'whoosh',.6); sfx(WD('b1','Fransa')+.1,'pop',.6,.2); sfx(WD('b1','İsveç')+.15,'pop',.7,.3)
def shot_3(c,t):
    def base(q):
        bg(q,G1)
        for n in EUR:
            try: R=[r for r in country(n) if len(r)>=8 and r[:,0].min()>-30 and r[:,0].max()<100 or n=='Russia' and len(r)>2000]
            except IndexError: continue
            for r in R: X,Y=M1(np.where(r[:,0]<-40,r[:,0]+360,r[:,0]),r[:,1]); q.new_path(); poly(q,[(min(x,4000),max(y,-3000)) for x,y in zip(X,Y)]); fill(q,G2,True); stroke(q,G2,2)
    m=io5(ph(t,B3-.1,B3+.5)); bg(c,G1)
    with at(c,1240,520,lerp(1.25,1.0,m)+.03*ph(t,B3,17.8)):
        c.translate(-1240,-520); cached(c,'eur',base,1.)
        for n,w in (('France',WD('b1','Fransa')),('Sweden',WD('b1','İsveç'))):
            p=ph(t,w,w+.2)
            if p>0: M1.draw(c,n,mix(G2,A1,out3(p)),G0,4,minpts=30)
        a=M1(2.35,48.86); b=M1(15.6,59.0); q=spline([a,(a[0]+40,a[1]-190),(b[0]-190,b[1]-20+60),b]); p=io(ph(t,WD('b1','Fransa')+.35,WD('b1','gidiyordu')+.2))
        if p>0: lace(c,q,p,w=13,edge=G0); c.arc(a[0],a[1],15,0,7); fill(c,C1,True); stroke(c,G0,6)
        for s,x,y,w,al_ in (('FRANSA',a[0]-196,a[1]+34,WD('b1','Fransa'),1.),('İSVEÇ',b[0]+150,b[1]-6,WD('b1','İsveç')+.1,0.)): fade(c,J8,s,x,y,50,C1,t,w,al_,.06)
    if m<1: c.rectangle(0,0,W,H); fill(c,al(G0,.62*(1-m)))
    z=lerp(1130,400,m); w=LG.w('1958',z); x=lerp(960-w/2,96,m); y=lerp(540+LG.cap*1130/2,120+LG.cap*400,m)
    rise(c,LG,'1958',x,y,z,A1 if m<.5 else C1,t,T3-.02,st=.05)
    fade(c,J6,'Dünya Kupası, İsveç',100,y+80,44,C1,t,B3+.55)
# ============================================================ 4  the squad line
T4=S('b2')-.2; TN=WD('b2','Jüst')-.12; SP=424
sfx(T4,'whoosh',.6); sfx(TN,'whoosh',.5); sfx(TN+.12,'ding',.5)
def shot_4(c,t):
    bg(c,G1); c.arc(lerp(960,600,io5(ph(t,TN-.05,TN+.42))),560,430,0,7); fill(c,G2); p=io5(ph(t,T4-.1,TN-.25)); cx=lerp(1.6,16,p)*SP; q=io5(ph(t,TN-.05,TN+.42)); ax=lerp(960,600,q); z=lerp(1.,1.62,q)
    LYY=lerp(300,85,q); X=np.linspace(-200,2120,90); Y=LYY+np.sin((X+cx)/SP*math.pi)*-7+16*np.exp(-((X-ax)/260)**2)
    lace(c,np.c_[X,Y],1,w=16,tips=False)
    for i in range(22):
        x=ax+(i*SP-cx)*lerp(1,1.6,q)
        if not -330<x<2250 or i==16: continue
        d=in3(ph(t,TN-.08+.02*abs(i-16),TN+.45+.02*abs(i-16)))*1300; shirt(c,x,545+d,.96,str(i+1),rot=.045*math.sin(t*2.2+i)+d*.0004*(-1)**i)
        if d<5:
            for s in (-1,1): rr(c,x+s*60-11,318-30,22,70,6); fill(c,A2,True); stroke(c,G0,3)
    i=16; x=ax+(i*SP-cx); k=lerp(.96,1.27,q); hot=out3(ph(t,TN,TN+.2)); shirt(c,x,lerp(545,560,q),k,'17',rot=.035*math.sin(t*2.2+1)*(1-q),col=mix(C1,A1,hot),trim=mix(A1,C1,hot))
    for s in (-1,1): rr(c,x+s*60*k/.96-11,lerp(288,72,q),22,lerp(70,240,q),6); fill(c,A2,True); stroke(c,G0,3)
    rise(c,LG,'JUST',1000,430,250,C1,t,TN+.08); rise(c,LG,'FONTAINE',1000,700,320,A1,t,TN+.2)
    fade(c,J6,'24 yaşında, forvet',1004,800,56,C1,t,TN+.55)
# ============================================================ 5  five caps
T5=S('b3')-.1; TB=WD('b3','yalnızca')
sfx(T5,'thunk',.5)
for i in range(5): sfx(TB+.12+i*.2,'pop',.7,.1+.12*i)
def shot_5(c,t):
    bg(c,C1); c.arc(600,560,430,0,7); fill(c,C2); shirt(c,600,560,1.27,'17',col=A1,trim=C1,rot=.02*math.sin(t*2)); x0,x1=1010,1800
    p=io5(ph(t,T5+.1,T5+1.)); lace(c,spline([(x0,470),(x0+260,464),(x1-250,476),(x1,470)]),p,w=15,edge=C3)
    for x in (x0,x1): 
        if p>(x-x0)/(x1-x0)-.01: c.move_to(x,430); c.line_to(x,510); stroke(c,G1,8)
    fade(c,LG,'4,5 YIL',(x0+x1)/2,296,190,G1,t,T5+.45,.5,.01)
    for i in range(5):
        h=TB+.12+i*.2
        if t>=h-.25: u=t-h; y=470-64-(0 if u>0 else 1400*u*u*7)-(40*abs(math.sin(math.pi*u/.22))*math.exp(-7*u) if u>0 else 0); ballq(c,x0+80+i*157,y,60,i*.7+min(u,0)*5)
    rise(c,LG,'5 MAÇ',(x0+x1)/2,850,330,L1,t,TB+.55,.5)
# ============================================================ 6  the suitcase
T6=S('b4')-.1; TC=WD('b4','Yanına')+.05; TG=WD('b4','tek çift')
sfx(T6,'thunk',.7); sfx(T6+.8,'cloth',.7,-.3); sfx(TC+.28,'thunk',.8,-.2); sfx(TG+.1,'pop',.6,.3)
def shot_6(c,t):
    bg(c,A1); c.rectangle(0,900,W,200); fill(c,A2); c.move_to(0,900); c.line_to(W,900); stroke(c,G0,8,0); o=back(ph(t,T6-.05,T6+.4),1.2); z=1+.04*ph(t,T6,T6+4)
    with at(c,960,600,z):
        c.translate(-960,-600)
        with at(c,960,560,1,0,max(.02,o)):
            rr(c,-600,-440,1200,470,54); fill(c,G1,True); stroke(c,G0,9); rr(c,-556,-398,1112,410,34); fill(c,G2,True); c.save(); c.clip(); c.rectangle(-560,-120,1120,200); fill(c,dots(al(G0,.8),20,.33)); c.restore(); c.new_path()
            for s in (-1,1): c.move_to(s*468,-398); c.line_to(s*468,12); stroke(c,L1,30,0); rr(c,s*468-26,-210,52,44,8); fill(c,A1,True); stroke(c,G0,5)
        ps=back(ph(t,T6+.55,T6+.95),1.2)
        if ps>0: shirt(c,610,lerp(-300,372,ps),.70,'17',col=A1,trim=C1,rot=-.05)
        p=ph(t,TC,TC+.30)
        if p>0: pair(c,470,lerp(-60,836,in3(p))-22*abs(math.sin(math.pi*ph(t,TC+.3,TC+.5)))*(p>=1),.62)
        g=out3(ph(t,TG,TG+.3))
        if g>0: c.push_group(); boot(c,1010,836,.60,ghost=True,lc=C1); c.pop_group_to_source(); c.paint_with_alpha(g*(.75+.25*math.cos(t*6)))
        rr(c,330,752,1260,250,50); fill(c,G1,True); stroke(c,G0,9); c.save(); rr(c,330,752,1260,250,50); c.clip(); c.rectangle(330,890,1260,150); fill(c,dots(al(G0,.9),20,.33)); c.restore(); c.new_path()
        for s in (-1,1): rr(c,960+s*400-46,734,92,96,12); fill(c,A2,True); stroke(c,G0,7); c.arc(960+s*400,786,13,0,7); fill(c,G0)
        c.move_to(850,836); c.curve_to(850,906,1070,906,1070,836); stroke(c,L0,40,1,keep=True); stroke(c,L1,27)
        if g>0: fade(c,LG,'YEDEK YOK',1130,390,150,C1,t,TG+.15,.5,.02)
# ============================================================ 7  the board of plans
T7=S('c1')-.2; TX=WD('c1','sakatlandı'); TP=WD('c1','Forma')-.05
sfx(T7,'whoosh',.4); sfx(TX,'thunk',.8,-.3); sfx(TX+.22,'thunk',.8,.3); sfx(TX+.6,'whoosh',.5); sfx(TP+.35,'kick',.7)
def shot_7(c,t):
    def base(q):
        bg(q,G1)
        for i in range(0,8,2): q.rectangle(180+i*195,0,195,H); fill(q,mix(G1,G2,.35))
        q.rectangle(180,70,1560,1200); stroke(q,C1,8,0); q.rectangle(600,70,720,330); stroke(q,C1,8,0); q.rectangle(780,70,360,130); stroke(q,C1,8,0); q.arc(960,300,130,.88,2.26); stroke(q,C1,8,0); q.arc(960,300,9,0,7); fill(q,C1); q.arc(960,1080,190,math.pi,0); stroke(q,C1,8,0); q.move_to(180,1076); q.line_to(1740,1076); stroke(q,C1,8,0); q.rectangle(860,30,200,40); stroke(q,C1,8,0)
    cached(c,'pitch',base); c.new_path(); c.arc(960,640,212,0,7); stroke(c,al(A1,.95),8,0,dash=[30,22])
    for k,(nm,x) in enumerate((('BLIARD',560),('CISOWSKI',1360))):
        a=back(ph(t,T7+.05+.12*k,T7+.40+.12*k),1.4); tx=TX+.22*k; f=ph(t,TX+.62,TX+1.15)**2
        if a<=0 or f>=1: continue
        with at(c,x,610+f*1000,a,f*(-1)**k*.9):
            shirt(c,0,0,.86); w=J8.w(nm,46,.04)/2+26; rr(c,-w,206,2*w,66,12); fill(c,G0); text(c,J8,nm,0,255,46,C1,.5,.04)
            for j,(x0,y0,x1,y1) in enumerate(((-150,-150,150,150),(150,-150,-150,150))):
                p=out3(ph(t,tx+.08*j,tx+.16+.08*j))
                if p>0: c.move_to(x0,y0); c.line_to(lerp(x0,x1,p),lerp(y0,y1,p)); stroke(c,G0,46,keep=True); stroke(c,A1,32)
    p=io5(ph(t,TP-.1,TP+.38))
    if p>0: shirt(c,960,lerp(1330,640,p),lerp(.8,1.12,p)*(1+.06*math.exp(-6*max(0,t-TP-.38))*math.sin(20*max(0,t-TP-.38))),'17',col=A1,trim=C1); burst(c,960,640,t,TP+.34,240,330,14,C1,10,.3)
# ============================================================ 8  the boot falls apart
T8=S('c2')-.2; TS=WD('c2','parçalandı')+.02
sfx(T8+.45,'step',.6,-.2); sfx(T8+.95,'step',.7); sfx(TS,'rip',1.); sfx(TS+.02,'boom',.7); sfx(TS+.5,'tick',.6,.4); sfx(TS+.62,'tick',.5,.5)
_r=random.Random(8); BITS=[(_r.uniform(-.9,.9),_r.uniform(-1.5,-.5),_r.uniform(8,24),_r.choice([L0,L1,L2,C2])) for _ in range(26)]
def shot_8(c,t):
    bg(c,C1); c.rectangle(0,930,W,150); fill(c,G1); c.move_to(0,930); c.line_to(W,930); stroke(c,G0,8,0); u=t-TS
    if u>0:
        k=back(cl(u/.22),1.8); q=[]
        for i in range(36): a=i*math.pi/18; r=(610 if i%2 else 455)*k; q.append((1080+r*1.18*math.cos(a+.05),600+r*math.sin(a+.05)))
        poly(c,q); fill(c,A1,True); c.save(); c.clip(); c.rectangle(0,620,W,500); fill(c,dots(al(A2,.9),22,.33)); c.restore(); c.new_path()
        c.rectangle(0,930,W,150); fill(c,G1); c.move_to(0,930); c.line_to(W,930); stroke(c,G0,8,0)
    hop=0
    for h in (T8+.45,T8+.95):
        v=ph(t,h-.34,h); hop+=70*math.sin(math.pi*v) if 0<v<1 else 0
    dx=shake(t,TS,26,15,6)+(7*ph(t,TS-.75,TS)**2*math.sin(t*95) if u<0 else 0); so=.20*spring(t,TS,3.2,5.5)
    boot(c,360+dx,888-hop-70*so*4*(u>0),1.22,rot=-.02*(hop>0)-.10*so*5*.6,sole=so,laced=1. if u<0 else .5,bow=u<0,missing=() if u<0 else (4,5))
    if u>0:
        for j,(vx,vy,s,col) in enumerate(BITS):
            x,y=1010+vx*760*u,760+vy*820*u+1500*u*u
            if y<1100:
                with at(c,x,y,1,u*9*vx+j): c.rectangle(-s/2,-s/3,s,s*.66); fill(c,col)
        for j,(vx,vy) in enumerate(((560,-760),(330,-620))):
            tf=.5+.12*j; v=min(u,tf*1.28); x,y=1330+j*110+vx*v,min(905,900+vy*v+1.9*760*v*v)
            with at(c,x,y,1.22,v*8+j): poly(c,[(-34,-24),(34,-24),(24,26),(-24,26)]); fill(c,K,True); stroke(c,L0,5); c.rectangle(-28,-14,56,7); fill(c,L2)
# ============================================================ 9  no sponsor, no spare
T9=S('c3')-.1; TY1=WD('c3','yoktu')-.02; TY2=WD('c3','krampon yoktu')+.52
sfx(T9,'thunk',.7); sfx(TY1,'zip',.9,-.2); sfx(TY2,'zip',1.,.2)
def shot_9(c,t):
    bg(c,G0)
    for s,z,y,t0,ty in (('SPONSOR',360,470,T9-.04,TY1),('YEDEK KRAMPON',360,890,WD('c3','Yedek')-.12,TY2)):
        p=io5(ph(t,ty,ty+.26)); w=LG.w(s,z); rise(c,LG,s,960,y,z,mix(C1,G3,out3(ph(t,ty+.1,ty+.35))),t,t0,.5,st=.014,d=.3)
        if p>0: ym=y-LG.cap*z/2; lace(c,spline([(960-w/2-70,ym+26),(960-w/4,ym-12),(960+w/5,ym+18),(960+w/2+70,ym-22)]),p,w=30,col=A1,edge=A2,weave=False,tips=False)
# ============================================================ 10 Bruey
T10=S('c4')-.2; TA=WD('c4','Ayak')-.12; TE=WD('c4','aynıydı')-.05
sfx(T10+.1,'whoosh',.6,.4); sfx(WD('c4','Stefan'),'ding',.5); sfx(TA,'thunk',.6); sfx(TE,'kick',.7)
def shot_10(c,t):
    if t<TA:
        bg(c,G1); p=back(ph(t,T10+.25,T10+.75),1.1); c.arc(1310,560,440,0,7); fill(c,G2); shirt(c,lerp(2300,1310,p),560,1.5,'15',col=C1,trim=A1,rot=.12*(1-p)+.02*math.sin(t*2))
        fade(c,J6,'Yedek forvet',114,300,56,C1,t,WD('c4','takımın')); rise(c,LG,'STÉPHANE',108,560,250,C1,t,WD('c4','Stefan')-.12); rise(c,LG,'BRUEY',108,890,390,A1,t,WD('c4','Brüe')-.1)
    else:
        bg(c,C1); c.arc(960,540,450,0,7); fill(c,C2); p=io5(ph(t,TA+.15,TE)); d=lerp(560,0,p); k=1+.08*math.exp(-7*max(0,t-TE))*math.sin(22*max(0,t-TE))
        sole(c,960+d,500,1.30*k,.10*(1-p),A1,G0); sole(c,960-d,500,1.30*k,-.10*(1-p),L2,G0,1. if p<1 else .82)
        a=1-ph(t,TE-.3,TE-.05)
        if a>0:
            text(c,LG,'17',960-d,1040,150,al(G1,a),.5); text(c,LG,'15',960+d,1040,150,al(G1,a),.5)
        if t>=TE: burst(c,960,530,t,TE,440,580,18,A1,12,.3); 
        rise(c,LG,'AYNI',668,590,270,G1,t,TE+.02,1.); rise(c,LG,'NUMARA',1232,590,270,G1,t,TE+.08)
# ============================================================ 11 the loan
T11=S('c5')-.1; TH=WD('c5','kendi')+.1; TK=WD('c5','ödünç')+.1
sfx(TH+.05,'slide',.9); sfx(TK+.05,'thunk',.7,-.4); sfx(TK+.35,'ding',.45,-.4)
def shot_11(c,t):
    def base(q):
        bg(q,G1); q.rectangle(0,0,W,250); fill(q,mix(G1,G0,.55)); q.move_to(0,250); q.line_to(W,250); stroke(q,G0,10,0)
        for x in range(120,1900,240): q.move_to(x,250); q.line_to(x,850); stroke(q,mix(G1,G0,.5),4,0)
        rr(q,60,836,1800,60,14); fill(q,L2,True); stroke(q,L0,7); 
        for x in (200,960,1720): rr(q,x-30,896,60,220,6); fill(q,L1,True); stroke(q,L0,7)
        for x in (440,1480): rr(q,x-14,214,28,46,8); fill(q,A2,True); stroke(q,K,5)
    cached(c,'bench',base); p=io5(ph(t,TH,TK)); v=(io5(ph(t+.05,TH,TK))-io5(ph(t-.05,TH,TK)))
    shirt(c,440,420,.84,'17',col=A1,trim=C1,rot=.03*math.sin(t*2.3)+shake(t,TK,.05,2.5,2.5)); shirt(c,1480,420,.84,'15',rot=.03*math.sin(t*2.1+1))
    x=lerp(1270,230,p); pair(c,x,810,.50); tag(c,x+187,588,-1.7*v+shake(t,TK,.35,1.7,1.7),'SAHİBİ','S. BRUEY',1,.60)
# ============================================================ 12 the run
CITY={'NORRKÖPING':(16.18,58.59),'VÄSTERÅS':(16.55,59.61),'ÖREBRO':(15.21,59.27),'SOLNA':(18.0,59.36),'GÖTEBORG':(11.97,57.71)}
RUN=[('d1','PARAGUAY','7','3',3,'8 HAZİRAN','NORRKÖPING','Üç gol'),('d2','YUGOSLAVYA','2','3',2,'11 HAZİRAN','VÄSTERÅS','İki gol'),('d3','İSKOÇYA','2','1',1,'15 HAZİRAN','ÖREBRO','Bir gol'),('d4','K. İRLANDA','4','0',2,'19 HAZİRAN','NORRKÖPING','İki gol')]
T12=S('d1')-.3; M2=Map(15.4,58.35,1560,470,124); GO=[]
for r in RUN:
    g=WD(r[0],r[7])+.02
    for j in range(r[4]): GO.append(g+.16*j)
sfx(T12,'thunk',.7)
for r in RUN: sfx(S(r[0])-.12,'flip',.9,-.4)
for i,g in enumerate(GO): sfx(g,'goal',.75,-.8+.13*i)
SLOT=lambda i:(960+(i-6)*132,948)
def slots(c,t,n,goals,r=54):
    for i in range(13):
        x,y=SLOT(i); c.new_path(); c.arc(x,y,r-3,0,7); fill(c,al(G0,.75),True); stroke(c,al(C1,.42),4,0,dash=[13,10])
    for i,g in enumerate(goals[:n]):
        x,y=SLOT(i); u=t-g
        if u<-.22: continue
        if u<0: p=1+u/.22; ballq(c,lerp(x-420,x,p),lerp(380,y,p*p),r*lerp(1.7,1,p),p*5)
        else: ballq(c,x,y-26*abs(math.sin(math.pi*u/.2))*math.exp(-8*u),r,5+i); burst(c,x,y,t,g,r+6,r+44,10,A1,7,.24)
def board(c,x,y,w,h,head,foot):
    rr(c,x-26,y-26,w+52,h+52,22); fill(c,L1,True); stroke(c,L0,9); c.save(); c.clip(); c.rectangle(x-26,y+h*.55,w+52,h); fill(c,dots(al(L0,.8),19,.33)); c.restore(); c.new_path(); rr(c,x,y,w,h,12); fill(c,G0,True); stroke(c,K,6)
    text(c,J6,head,x+w/2,y+58,36,A1,.5,.12)
    if foot: text(c,J6,foot,x+w/2,y+h-28,38,C1,.5,.10)
def row(c,x,y,w,h,nm,sc,f1=1.,f2=1.,col=C1,z=None):
    plate(c,x,y,w-h*.98-16,h,nm,f1,mix(G0,G1,.55),col,z or min(h*.9,(w-h-90)/(LG.w(nm,1) or 1))); plate(c,x+w-h*.98,y,h*.98,h,sc,f2,C1,G0)
def shot_12(c,t):
    def base(q):
        bg(q,G1); q.save(); q.rectangle(1206,0,W,850); q.clip()
        for n in ('Sweden','Norway','Denmark','Finland'): M2.draw(q,n,G2 if n=='Sweden' else mix(G1,G2,.35),G0 if n=='Sweden' else None,4,20)
        q.restore(); q.rectangle(0,850,W,230); fill(q,mix(G1,G0,.6)); q.move_to(0,850); q.line_to(W,850); stroke(q,G0,7,0)
    cached(c,'run',base); k=max([i for i,r in enumerate(RUN) if t>=S(r[0])-.12],default=-1); x,y,w=86,92,1070
    cur=RUN[max(k,0)]; prv=RUN[k-1] if k>0 else (0,'','','',0,'','',''); t0=S(cur[0])-.12
    n1,f1=flip(t,t0,.3) if k>=0 else (True,1.); tg=WD(cur[0],cur[7]) if k>=0 else 1e9; n2,f2=flip(t,tg,.3)
    board(c,x,y,w,680,'DÜNYA KUPASI 1958',(cur if n1 else prv)[5]+'  ·  '+(cur if n1 else prv)[6] if (n1 or k>0) else '')
    row(c,x+36,y+100,w-72,226,'FRANSA',cur[2] if n2 else '',1.,f2,A1); row(c,x+36,y+346,w-72,226,cur[1] if n1 else prv[1],cur[3] if n2 else '',f1,f2)
    path=[CITY[r[6]] for r in RUN]; P=[M2(*p) for p in path]
    for i in range(1,4):
        ti=S(RUN[i][0]); p=io(ph(t,ti-.1,ti+.55)); a,b=P[i-1],P[i]
        if p>0: mx,my=(a[0]+b[0])/2+(b[1]-a[1])*.22,(a[1]+b[1])/2-(b[0]-a[0])*.22; lace(c,spline([a,(mx,my),b]),p,w=9,edge=G0,tips=False,weave=False)
    done=set()
    for i,(r,p) in enumerate(zip(RUN,P)):
        ti=S(r[0])+(.05 if i==0 else .5)
        if t>=ti and r[6] not in done or (i==k and t>=ti):
            a=back(ph(t,ti,ti+.25),2.); c.new_path(); c.arc(p[0],p[1],17*a+.1,0,7); fill(c,A1 if i==k else C1,True); stroke(c,G0,6)
            if r[6] not in done: rt=r[6]!='ÖREBRO'; text(c,J6,r[6].title().replace('ı','i') if 0 else r[6],p[0]+(28 if rt else -28),p[1]+(46 if r[6]=='NORRKÖPING' else -14),31,C1,0. if rt else 1.,.04)
            done.add(r[6])
    slots(c,t,8,GO)
# ============================================================ 13 Brazil
T13b=S('d5')-.3; TZ=WD('d5','turnuvada'); TAT=WD('d6','attı')+.02; TL2=WD('d6','Ama')-.05
sfx(T13b,'thunk',.7)
for i in range(4): sfx(TZ+.3*i,'tick',.8,-.4+.25*i)
sfx(TAT-.12,'whoosh',.8); sfx(TAT,'boom',.9); sfx(TAT+.03,'goal',.9); sfx(TL2,'thunk',.9)
def shot_13(c,t):
    bg(c,A1); c.rectangle(0,760,W,320); fill(c,dots(al(A2,.95),24,.33)); u=t-TAT; sh=shake(t,TAT,24,14,7)
    c.save(); c.translate(sh,sh*.5); p=ph(t,TL2-.1,TL2+.12); rise(c,LG,'BREZİLYA',960,300,270,al(G0,1-p),t,T13b-.02+.1,.5); fade(c,J6,'İLK 4 MAÇTA YEDİĞİ GOL',960,386,50,al(G0,1-p),t,TZ-.1,.5,.10)
    for i in range(4):
        x,y=960+(i-1.5)*330,690; a=back(ph(t,TZ+.3*i,TZ+.3*i+.22),1.6)
        if a<=0: continue
        rot=dx=dy=0.
        if u>0: v=(i-1.2); dx=v*620*u+260*u; dy=-(720-120*abs(v))*u+1700*u*u; rot=v*2.6*u+1.2*u
        with at(c,x+dx,y+dy,a,rot): rr(c,-134,-206,268,412,22); fill(c,G1,True); stroke(c,G0,8); text(c,LG,'0',0,LG.cap*380/2,380,C1,.5)
    if -.2<u<0: p=1+u/.2; ballq(c,lerp(-200,820,p),lerp(1150,690,p),lerp(260,120,p),p*4)
    elif u>=0: q=io(cl(u/.5)); ball(c,lerp(820,960,q),lerp(690,700,q),lerp(120,190,back(cl(u/.35))),4+u*1.4); burst(c,880,690,t,TAT,150,520,16,C1,16,.32)
    c.restore(); p=ph(t,TL2,TL2+.34)
    if p>0:
        c.rectangle(0,0,W,H); fill(c,al(G0,.72*p)); yy=lerp(-760,216,out3(p))-14*math.exp(-6*max(0,t-TL2-.34))*math.sin(18*max(0,t-TL2-.34)); board(c,370,yy,1180,660,'YARI FİNAL','24 HAZİRAN  ·  SOLNA'); row(c,406,yy+94,1108,222,'FRANSA','2',1,1,A1); row(c,406,yy+336,1108,222,'BREZİLYA','5')
# ============================================================ 14 nine so far
T14=S('d7')-.2; sfx(T14,'thunk',.6)
def shot_14(c,t):
    bg(c,G1); c.rectangle(0,850,W,230); fill(c,mix(G1,G0,.6)); c.move_to(0,850); c.line_to(W,850); stroke(c,G0,7,0); w=LG.w('5 MAÇ',470); w2=LG.w('9 GOL',470); x=960-(w+w2+120)/2
    rise(c,LG,'5 MAÇ',x,620,470,C1,t,T14+.12); rise(c,LG,'9 GOL',x+w+120,620,470,A1,t,WD('d7','dokuz')-.1); slots(c,t,9,[T14-9]*8+[T14+.35])
sfx(T14+.35,'goal',.6,.2)
# ============================================================ 15 the last match
T15=S('e1')-.2; TW=WD('e1','Batı')-.1
sfx(T15,'whoosh',.4); sfx(TW,'flip',.9); sfx(TW+.12,'flip',.7); sfx(TW-.3,'whistle',.35)
def shot_15(c,t):
    bg(c,G0); c.arc(960,540,620,0,7); fill(c,mix(G0,G1,.7)); z=1+.03*ph(t,T15,T15+4.3)
    with at(c,960,540,z*(.9+.1*out5(ph(t,T15-.05,T15+.4)))):
        c.translate(-960,-540); n1,f1=flip(t,TW,.3); n2,f2=flip(t,TW+.12,.3); n3,f3=flip(t,TW+.24,.3)
        board(c,330,170,1260,740,'BEŞ MAÇ BİTTİ' if not n1 else 'ÜÇÜNCÜLÜK MAÇI','28 HAZİRAN  ·  GÖTEBORG' if n3 else '')
        if n1: row(c,372,284,1176,250,'FRANSA','–',f1,f1,A1)
        else: plate(c,372,284,1176,250,'SON',f1,mix(G0,G1,.55),C1,225)
        if n2: row(c,372,558,1176,250,'BATI ALMANYA','–',f2,f2)
        else: plate(c,372,558,1176,250,'MAÇ',f2,mix(G0,G1,.55),A1,225)
# ============================================================ 16 eleven, and the four that beat it
T16=S('e2')-.1; BY,BR=972,33; LY=BY-11*2*BR-4; KX,FX=520,1000; TK1=WD('e2','Macar'); TL1=WD('e2','On bir')-.1; T9b=S('e3')+.02; TN3=WD('e3','üç gol'); NG=[S('n')+1.2*i+.03 for i in range(4)]
for i in range(11): sfx(TK1+.055*i,'tick',.5,-.4)
sfx(TL1,'zip',.7)
for i in range(9): sfx(T9b+.045*i,'tick',.55,.1)
for i,g in enumerate(NG): sfx(g-.2,'whoosh',.5+.1*i,.4); sfx(g,'kick',.8+.07*i,.05); sfx(g,'goal',.7+.1*i,.05)
sfx(NG[2]+.02,'snap',1.); sfx(NG[3],'boom',1.); sfx(NG[3]+.02,'crowd',1.)
def col(c,x,n,t,t0,dt=.05,gray=False):
    for i in range(n):
        h=t0+dt*i
        if t>=h-.12: p=ph(t,h-.12,h); ballq(c,x,BY-BR-i*2*BR-(1-p)**2*240,BR,i*1.3,cl(p*3),gray)
def under(c,x,nm,yr,t,t0,col1=C1): fade(c,J8,nm,x,BY+50,36,col1,t,t0,.5,.05); fade(c,J6,yr,x,BY+90,32,al(col1,.8),t,t0+.05,.5,.05)
def shot_16(c,t):
    win=t>=NG[3]; bg(c,A1 if win else G1); u=t-NG[3]
    if win: rays(c,FX,540,1700,16,u*.16,al(A2,.55))
    sh=sum(shake(t,g,10+7*i,14,8) for i,g in enumerate(NG)); fg=G0 if win else C1
    m=io5(ph(t,NG[0]-.75,NG[0]-.15))*(1-io5(ph(t,NG[3]-.02,NG[3]+.42))); z=lerp(1,1.72,m); k=sum(t>=g for g in NG)
    c.save(); c.translate(sh*.5,sh); c.translate(lerp(0,760,m),lerp(0,560,m)); c.scale(z,z); c.translate(-FX*m,-318*m)
    c.rectangle(150,BY,1300,8); fill(c,fg)
    col(c,KX,11,t,TK1,.055,True); under(c,KX,'KOCSIS','1954',t,TK1,fg)
    col(c,FX,9,t,T9b,.045); under(c,FX,'FONTAINE','1958',t,T9b,fg)
    if k==0: rise(c,LG,'11',KX-62,BY-22,300,C2,t,TK1+.35,1.); rise(c,LG,'9',FX+62,BY-22,300,A1,t,T9b+.25)
    p=io5(ph(t,TL1,TL1+.5)); v=shake(t,NG[1],16,9,3)
    if p>0 and t<NG[2]:
        X=np.linspace(190,1410,60); lace(c,np.c_[X,LY+v*np.sin((X-190)/1220*math.pi)],p,w=16); fade(c,J8,'REKOR',196,LY-34,48,A1,t,TL1+.3,0,.05)
    elif t>=NG[2]:
        w=t-NG[2]
        for s,(xa,xb) in ((-1,(190,FX-60)),(1,(1410,FX+60))):
            q=np.linspace(0,1,40); L_=xb-xa; kk=out3(w/.5); X=xa+L_*q*(1-.45*kk); Y=LY+(900*w*w)*q**1.6+80*kk*np.sin(q*9-w*7)*q
            if Y[0]<1100: lace(c,np.c_[X,Y+(max(0,w-.5)**2*1500)],1,w=16,tips=False)
        burst(c,FX,LY,t,NG[2],60,260,14,C1,13,.3)
    if TN3<=t<NG[2]+.05:
        for i in range(9,12):
            if t<NG[i-9]: a=out3(ph(t,TN3+.08*(i-9),TN3+.2+.08*(i-9))); w_=.5+.5*math.cos((t-TN3)*5.2-(i-9)*.9); c.new_path(); c.arc(FX,BY-BR-i*2*BR,BR-3+3*w_,0,7); fill(c,al(A1,.22*a*w_),True); stroke(c,al(A1,a),6,0,dash=[12,9])
    for i,g in enumerate(NG):
        y=BY-BR-(9+i)*2*BR
        if g-.26<=t<g: p=ph(t,g-.26,g); ballq(c,lerp(2080,FX,p),lerp(900,y,out3(p))-160*math.sin(math.pi*p),lerp(120,BR,p),p*9)
        elif t>=g: ballq(c,FX,y,BR*(1+.5*(1-out3(ph(t,g,g+.2)))),i*1.3); burst(c,FX,y,t,g,44,150+30*i,12,C1,10,.26)
    c.restore(); c.save(); c.translate(sh*.5,sh)
    if k:
        g=NG[k-1]; pop=1+(.35 if k==4 else .18)*(1-out5(ph(t,g,g+.3))); zz=640 if k<4 else 800
        with at(c,1530,500 if k<4 else 470,pop): text(c,LG,str(9+k),0,LG.cap*zz/2,zz,A1 if k==3 else C1,.5)
        if win: fade(c,J8,'YENİ REKOR',1530,900,78,G0,t,g+.35,.5,.06)
    c.restore()
    if win: confetti(c,t,NG[3])
# ============================================================ 17 on their shoulders
T17=S('f1')-.3; SK=hx('D9975B')
def fig(c,x,y,sc,num,aL,aR,hair=K,col=C1,trim=A1,rot=0.,seat=False):
    """player seen from behind; arm angles: 0 hangs down, pi is straight up"""
    with at(c,x,y,sc,rot):
        rr(c,-134,190,268,150 if not seat else 118,26); fill(c,G1,True); stroke(c,G0,6)
        if not seat:
            for s in (-1,1): c.move_to(s*72,330); c.line_to(s*76,620); stroke(c,G0,92,keep=True); stroke(c,SK,80)
        c.move_to(0,-190); c.line_to(0,-250); stroke(c,G0,74,keep=True); stroke(c,SK,62)
        for s,a in ((-1,aL),(1,aR)):
            sx,sy=s*116,-142; ex,ey=sx+s*math.sin(a)*118,sy+math.cos(a)*118; hx_,hy=ex+s*math.sin(a*1.02)*150,ey+math.cos(a*1.02)*150
            c.move_to(ex,ey); c.line_to(hx_,hy); stroke(c,G0,60,keep=True); stroke(c,SK,48); c.arc(hx_,hy,33,0,7); fill(c,SK,True); stroke(c,G0,6)
            c.move_to(sx,sy); c.line_to(ex,ey); stroke(c,G0,104,0,keep=True); stroke(c,col,92,0); ux,uy=(ex-sx)/118,(ey-sy)/118; c.move_to(ex-ux*20,ey-uy*20); c.line_to(ex,ey); stroke(c,trim,92,0)
        c.move_to(-66,-206); c.curve_to(-120,-200,-160,-176,-164,-130); c.curve_to(-140,-40,-138,100,-140,214); c.line_to(140,214); c.curve_to(138,100,140,-40,164,-130); c.curve_to(160,-176,120,-200,66,-206); c.close_path(); fill(c,col,True); stroke(c,G0,6,keep=True); c.save(); c.clip(); c.rectangle(60,-220,200,460); fill(c,dots(al(C3,.8),12,.31)); c.restore(); c.new_path()
        rr(c,-70,-222,140,32,14); fill(c,trim,True); stroke(c,G0,5); text(c,LG,num,0,130,262,G1,.5)
        for s in (-1,1): c.arc(s*62,-296,15,0,7); fill(c,SK,True); stroke(c,G0,5)
        c.new_path(); c.save(); c.translate(0,-304); c.scale(1,1.14); c.arc(0,0,62,0,7); c.restore(); fill(c,hair,True); stroke(c,G0,6)
sfx(T17,'crowd2',.8)
def shot_17(c,t):
    bg(c,A1); rays(c,960,640,1800,16,(t-NG[3])*.16,al(A2,.55)); p=back(ph(t,T17-.1,T17+.5),1.1); y=(1-p)*900+9*math.sin((t-T17)*6.5)
    confetti(c,t,NG[3]-.2)
    fig(c,650,800+y*.96,1.02,'16',2.35+.1*math.sin(t*5),2.75,rot=.03); fig(c,1270,800+y*.96,1.02,'21',2.75,2.35+.1*math.sin(t*5+2),hair=L0,rot=-.03)
    fig(c,230,960+y*.9,.9,'5',2.55+.15*math.sin(t*6+2),2.4,hair=L1,rot=-.05); fig(c,1690,960+y*.9,.9,'18',2.4,2.55+.15*math.sin(t*6),rot=.05)
    fig(c,960,470+y,.98,'17',2.72+.12*math.sin(t*6),2.72+.12*math.sin(t*6+1),hair=hx('2A1408'),seat=True,col=A1,trim=C1)
# ============================================================ 18 no golden boot in 1958
T18=S('f2')-.2; TV=WD('f2','verilmiyordu')+.1
sfx(T18,'thunk',.5); sfx(TV+.15,'click',.8)
def shot_18(c,t):
    bg(c,G0); on=1-ph(t,TV+.1,TV+.28)
    if on>0: poly(c,[(870,-20),(1050,-20),(1440,900),(480,900)]); fill(c,al(C1,.13*on)); c.save(); c.translate(960,900); c.scale(1,.16); c.arc(0,0,480,0,7); c.restore(); fill(c,al(C1,.16*on))
    d=mix(G2,C2,.25+.75*on); rr(c,700,640,520,60,8); fill(c,d,True); stroke(c,K,7); c.rectangle(750,700,420,230); fill(c,mix(G2,C1,.2+.8*on),True); stroke(c,K,7); c.rectangle(1040,704,126,222); fill(c,dots(al(C3 if on>.5 else G0,.9),14,.32)); rr(c,690,925,540,70,8); fill(c,d,True); stroke(c,K,7); rr(c,830,760,260,104,8); fill(c,G0); text(c,LG,'1958',960,846,90,A1 if on>.5 else G3,.5,.03)
    a=out3(ph(t,WD('f2','Altın')-.15,WD('f2','Altın')+.2)); 
    if a>0: c.push_group(); boot(c,700,618,.54,ghost=True,lc=A1); c.pop_group_to_source(); c.paint_with_alpha(a*(on if on<1 else 1))
    fade(c,LG,'ALTIN AYAKKABI',960,200,150,mix(G3,A1,on),t,WD('f2','Altın')-.1,.5,.02)
    if t>TV+.1: fade(c,J6,'O yıl böyle bir ödül yoktu',960,276,48,C1,t,TV+.2,.5)
# ============================================================ 19 the air rifle
T19=S('f3')-.2; TU=WD('f3','havalı')-.08
sfx(T19,'paper',.9,-.3); sfx(TU,'whoosh',.6,.3); sfx(TU+.3,'thunk',.7,.2)
def rifle(c,x,y,sc,rot):
    with at(c,x,y,sc,rot):
        c.move_to(-560,40); c.curve_to(-470,10,-330,-20,-200,-26); c.line_to(150,-22); c.line_to(300,-10); c.line_to(300,30); c.line_to(140,40); c.curve_to(40,48,-60,48,-130,62); c.curve_to(-250,90,-400,150,-540,186); c.close_path(); fill(c,L1,True); c.save(); c.clip(); c.rectangle(-600,60,900,200); fill(c,dots(al(L0,.9),14,.33)); c.restore(); c.new_path()
        c.move_to(-560,40); c.curve_to(-470,10,-330,-20,-200,-26); c.line_to(150,-22); c.line_to(300,-10); c.line_to(300,30); c.line_to(140,40); c.curve_to(40,48,-60,48,-130,62); c.curve_to(-250,90,-400,150,-540,186); c.close_path(); stroke(c,L0,7)
        rr(c,-568,36,26,154,6); fill(c,K); rr(c,-190,-62,360,46,10); fill(c,mix(K,G3,.35),True); stroke(c,K,6); rr(c,165,-52,560,26,8); fill(c,mix(K,G3,.35),True); stroke(c,K,6); poly(c,[(690,-52),(716,-52),(712,-80),(700,-80)]); fill(c,K); poly(c,[(-120,-62),(-84,-62),(-88,-86),(-112,-86)]); fill(c,K)
        c.new_path(); c.arc(-88,66,46,0,math.pi); stroke(c,K,10); c.move_to(-92,58); c.curve_to(-104,76,-96,90,-84,96); stroke(c,K,10)
def shot_19(c,t):
    bg(c,C1); c.rectangle(0,0,W,H); fill(c,dots(al(C2,.9),26,.30)); p=back(ph(t,T19-.05,T19+.45),1.)
    with at(c,lerp(-500,lerp(960,520,io5(ph(t,TU-.32,TU+.12))),p),540,1.06,-.07-.5*(1-p)):
        c.rectangle(-318,-424,660,880); fill(c,al(K,.22)); c.rectangle(-330,-440,660,880); fill(c,hx('FBF4E2'),True); stroke(c,G0,6); text(c,LG,'TIDNINGEN',0,-300,146,G0,.5,.01); c.rectangle(-290,-276,580,5); fill(c,G0); text(c,J6,'SVERIGE  1958',0,-236,28,G0,.5,.16); c.rectangle(-290,-218,580,5); fill(c,G0)
        c.rectangle(-290,-190,580,340); fill(c,G2); c.save(); c.rectangle(-290,-190,580,340); c.clip(); rays(c,0,-20,500,14,.1,al(G1,.8)); ball(c,0,-20,120,.4); c.restore(); c.new_path()
        text(c,LG,'13 MÅL',0,270,118,L1,.5,.02)
        for i in range(4): c.rectangle(-290,296+i*32,580 if i<3 else 360,11); fill(c,al(G0,.45))
    q=back(ph(t,TU,TU+.42),1.1)
    if q>0:
        x,y=lerp(2700,1322,q),470; r=-.16+.02*math.sin(t*2); rifle(c,x,y,.74,r); tag(c,x-52,y+58,.05*math.sin(t*2.4)+shake(t,TU+.3,.25,1.6,1.8),'GOL KRALINA','13 GOL',1,1.0,A1)
# ============================================================ 20 the road ahead
T20=S('g1')-.3
def shot_20(c,t):
    hy=470; bg(c,A1); u=t-T20; rays(c,960,hy,1700,22,.05*u,al(A2,.45)); c.arc(960,hy,170,0,7); fill(c,C1); c.rectangle(0,hy,W,H-hy); fill(c,G1); z=(u*.35)%1
    for k in range(-1,9):
        a,b=1.9**-(k-z+1),1.9**-(k-z+.5); ya,yb=hy+a*900,hy+b*900
        if yb>hy+2: c.rectangle(0,ya,W,min(yb,1100)-ya); fill(c,G2)
    poly(c,[(956,hy),(964,hy),(1010,1080),(910,1080)]); fill(c,C1)
    for k in range(6,-1,-1):
        d=k-u*.32+.62; s=1/(.34+d*.62)
        if d<-.1 or s<.05: continue
        for sd in (1,):
            x,y=960+sd*430*s,hy+330*s; a=cl(1.4-d*.12)*cl((d+.1)*4)
            with at(c,x,y,s*.62): c.rectangle(-9,-210,18,210); fill(c,al(L0,a)); rr(c,-128,-330,256,140,12); fill(c,al(C1 if k else A1,a),True); stroke(c,al(G0,a),8); text(c,LG,str(1958+k),0,-216,112,al(G0,a),.5,.02)
    x,y=960-430/.98,hy+330/.98
    fade(c,LG,'24',150,1010-60,430,C1,t,T20+.25); fade(c,J8,'YAŞINDA',160,1030,64,A1,t,T20+.4,0,.06)
# ============================================================ 21 the break
T21=S('g2')-.2; TQ1=WD('g2','kırıldı')+.12; TQ2=WD('g3','kırıldı')+.12; TKN=S('g3')+.62
sfx(T21,'creak',.7); sfx(TQ1,'snap',1.); sfx(TQ1+.01,'boom',1.); sfx(S('g3')+.1,'slide',.6); sfx(TKN,'thunk',.7); sfx(TQ2-.5,'creak',.6); sfx(TQ2,'snap',1.); sfx(TQ2+.01,'boom',.9)
def half(c,side,u,xb,fall,w=34):
    q=np.linspace(0,1,60); xa=-80 if side<0 else 2000; k=out3(u/.35); X=xa+(xb-xa)*q*(1-.22*k*q); Y=540+q**2*(260*k+fall)+70*k*np.sin(q*7-u*5)*q**1.5*math.exp(-1.2*u); lace(c,np.c_[X,Y],1,w=w,tips=False)
    e=(X[-1],Y[-1]); 
    for j in range(5): a=(0 if side<0 else math.pi)+(j-2)*.32+math.atan2(Y[-1]-Y[-4],abs(X[-1]-X[-4]))*(1 if side<0 else -1); c.move_to(*e); c.line_to(e[0]+46*math.cos(a),e[1]+46*math.sin(a)); stroke(c,C1,6)
def shot_21(c,t):
    dark=TQ1<=t<TKN or t>=TQ2; bg(c,G0 if dark else G1); X=np.linspace(-80,2000,80); BX=1040; sh=shake(t,TQ1,26,13,6)+shake(t,TQ2,26,13,6); c.save(); c.translate(sh*.4,sh)
    if not dark: c.rectangle(0,700,W,400); fill(c,dots(al(G0,.8),26,.32))
    if t<TQ1: a=ph(t,T21,TQ1); lace(c,np.c_[X,540+(3+9*a)*np.sin(X/2080*math.pi*2)*math.sin(t*46)],1,w=34-5*a,tips=False); 
    elif t<S('g3')+.1: half(c,-1,t-TQ1,BX-20,0); half(c,1,t-TQ1,BX+20,0); burst(c,BX,540,t,TQ1,60,420,16,A1,16,.34)
    elif t<TKN: p=io5(ph(t,S('g3')+.1,TKN)); half(c,-1,.35*(1-p)+.001,BX+10*p-20,0); half(c,1,.35*(1-p)+.001,BX+20-10*p,0)
    elif t<TQ2:
        a=ph(t,TKN,TQ2); lace(c,np.c_[X,540+(3+9*a)*np.sin(X/2080*math.pi*2)*math.sin(t*46)],1,w=34-4*a,tips=False); k=1+.25*(1-out3(ph(t,TKN,TKN+.25)))
        with at(c,BX,540,k):
            for s in (-1,1): lace(c,spline([(0,0),(s*70,-70),(s*120,-34),(s*66,10),(0,0)]),1,w=24,tips=False); lace(c,spline([(0,0),(s*46,60),(s*92,120)]),1,w=22,tips=False)
            c.arc(0,0,33,0,7); fill(c,C1,True); stroke(c,C3,5)
        burst(c,BX,540,t,TKN,150,240,12,A1,10,.25)
    else: u=t-TQ2; half(c,-1,u,BX-20,900*u*u); half(c,1,u,BX+20,900*u*u); burst(c,BX,540,t,TQ2,60,420,16,A1,16,.34)
    c.restore(); g=ph(t,TQ1,TQ1+.01)
    if t<S('g3')+.15: rise(c,LG,'1960',110,350,320,A1 if not dark else G3,t,WD('g2','bin')-.05)
# ============================================================ 22 hung up
T22=S('g4')-.2
sfx(T22+.02,'thunk',.6,.2)
def shot_22(c,t):
    def base(q):
        bg(q,mix(G1,G0,.35)); 
        for x in range(0,W+1,160): q.move_to(x,0); q.line_to(x,900); stroke(q,mix(G1,G0,.75),5,0)
        q.arc(1330,470,520,0,7); fill(q,al(G2,.55)); q.rectangle(0,900,W,180); fill(q,G0)
    cached(c,'wall',base); u=t-T22; sw=.42*math.exp(-.55*u)*math.cos(2.7*u)
    c.push_group(); hung(c,1330,140,.62,sw,330); c.pop_group_to_source(); p=c.get_source(); m=cairo.Matrix(); m.translate(-46,-34); c.save(); c.translate(46,34); c.set_source_rgba(0.02,.06,.05,.42); q=p; q.set_matrix(m) if False else None; c.restore()
    c.set_source(p); c.paint()
    rise(c,LG,'28',130,760,760,A1,t,T22+.1,st=.06); fade(c,J8,'YAŞINDA BIRAKTI',142,860,66,C1,t,T22+.45,0,.05)
# ============================================================ 23 what was left
T23=S('g5')-.2; TM=WD('g5','yirmi'); TO=WD('g5','otuz')
sfx(T23,'thunk',.5)
for i in range(7): sfx(TM+.09*i,'tick',.35,-.8+.25*i)
for i in range(10): sfx(TO+.055*i,'tick',.5,-.7+.15*i)
def shot_23(c,t):
    bg(c,A1); c.rectangle(0,560,W,520); fill(c,G1); c.move_to(0,560); c.line_to(W,560); stroke(c,G0,8,0)
    for i in range(21):
        a=back(ph(t,TM+.03*i,TM+.03*i+.2),1.7)
        if a>0: shirt(c,960+(i-10)*82,430,.148*a,'')
    fade(c,LG,'21 MAÇ',960,300,250,G0,t,TM-.08,.5,.01)
    for i in range(30):
        a=back(ph(t,TO+.018*i,TO+.018*i+.2),1.7)
        if a>0: ballq(c,960+(i%15-7)*114,890+(i//15)*112,48*a+.1,i*.9)
    fade(c,LG,'30 GOL',960,800,250,A1,t,TO-.08,.5,.01)
# ============================================================ 24 the line nobody reached
T24=S('h1')-.3; L13=BY-13*2*BR-4; H3=[(620,'GERD MÜLLER','1970',10,WD('h1','Gerd')-.05),(1080,'RONALDO','2002',8,S('h2')-.05),(1540,'MBAPPÉ','2026',10,WD('h3','Kilyan')-.05)]; TYY=WD('h3','Yine')-.03
sfx(T24,'whoosh',.4); sfx(T24+.3,'zip',.6)
for x,_,_,n,h in H3:
    for i in range(n): sfx(h+.05*i,'tick',.5,(x-960)/1000)
sfx(TYY,'thunk',.7,.5)
def shot_24(c,t):
    bg(c,G1)
    for i,(yr,a0) in enumerate((('1958',T24-1),('1970',H3[0][4]),('2002',H3[1][4]),('2026',H3[2][4]))):
        a1=(H3[i][4] if i<3 else 1e9); rise(c,LG,yr,1080,870,800,mix(G1,G2,.42*(1-ph(t,a1-.12,a1))),t,a0,.5,st=.04) if t<a1 else None
    c.rectangle(90,BY,1740,8); fill(c,C1); col(c,190,13,t,T24-3); fade(c,J8,'FONTAINE',190,BY+50,36,A1,t,T24-1,.5,.05); fade(c,J6,'1958',190,BY+90,32,al(A1,.85),t,T24-1,.5,.05)
    p=io5(ph(t,T24+.25,S('h1')+1.1)); X=np.linspace(150,1830,80); lace(c,np.c_[X,np.full(80,L13)+3*np.sin(X/200+t*3)],p,w=16); text(c,LG,'13',262,L13+118,130,A1,0)
    for x,nm,yr,n,h in H3:
        col(c,x,n,t,h,.05); under(c,x,nm,yr,t,h-.05); a=ph(t,h+.05*n,h+.05*n+.15)
        if a>0: text(c,LG,str(n),x+56,BY-n*2*BR+104,130*(1+.3*(1-out3(a))),C1,0)
    if t>=TYY:
        a=out3(ph(t,TYY,TYY+.25)); x=H3[2][0]
        for i in range(10,13): c.new_path(); c.arc(x,BY-BR-i*2*BR,BR-3,0,7); stroke(c,al(A1,a*(.6+.4*math.cos((t-TYY)*7))),6,0,dash=[12,9])
        fade(c,J8,'3 GOL EKSİK',x-60,BY-11.5*2*BR+16,46,A1,t,TYY+.1,1.,.04)
# ============================================================ 25 farewell
T25=S('i1')-.3
def shot_25(c,t):
    u=t-T25; bg(c,C1); c.arc(960,430,372,0,7); fill(c,A1,True); c.save(); c.clip(); c.rectangle(0,470,W,400); fill(c,dots(al(A2,.9),20,.33)); c.restore(); c.new_path(); z=1.06-.05*io(ph(t,T25,T25+5.2))
    with at(c,960,700,z): c.translate(-960,-700); c.rectangle(-200,716,2400,500); fill(c,G1); c.move_to(-200,716); c.line_to(2200,716); stroke(c,G0,8,0); pair(c,650,682,.72)
    _d=random.Random(6)
    for i in range(26): x=_d.uniform(0,W)+30*math.sin(u*.8+i); y=(_d.uniform(0,H)-u*_d.uniform(14,40))%700; c.arc(x,y,_d.uniform(2.5,6),0,7); fill(c,al(L3,.5))
    fade(c,LG,'JUST FONTAINE',960,900,170,C1,t,S('i1')+.1,.5,.01); fade(c,J6,'1933 – 2023',960,990,60,A1,t,WD('i1','iki bin'),.5,.06)
# ============================================================ 26 the loan card
T26=S('i2')-.3; TI1=WD('i2','geri')+.12; TI2=WD('i3','kimseye')+.1
sfx(T26,'paper',.8); sfx(TI1,'stamp',.9,.2); sfx(TI2,'stamp',1.,.2); sfx(TI2+.02,'boom',.8)
def shot_26(c,t):
    bg(c,G1); c.arc(960,540,610,0,7); fill(c,mix(G1,G2,.55)); p=back(ph(t,T26-.05,T26+.45),.9); k=shake(t,TI1,8,12,9)+shake(t,TI2,14,12,8); z=1+.05*io(ph(t,T26,T26+6))
    with at(c,960,lerp(1700,540,p)+k,z,-.025-.2*(1-p)):
        rr(c,-706,-386,1440,800,30); fill(c,al(K,.28)); rr(c,-720,-400,1440,800,30); fill(c,C1,True); stroke(c,G0,8); c.save(); rr(c,-720,-400,1440,800,30); c.clip(); c.rectangle(-720,-400,1440,196); fill(c,G0); c.restore(); c.new_path()
        text(c,LG,'ÖDÜNÇ KARTI',-640,-252,150,C1,0,.02); text(c,J6,'Just Fontaine, 1958',640,-268,44,A1,1.); c.arc(0,-400,0,0,0); c.new_path()
        for x,s in ((-640,'NE ALDI'),(-84,'KİMDEN'),(256,'DURUM')): text(c,J8,s,x,-140,34,L1,0,.08)
        for y in (-112,110,336): c.rectangle(-640,y,1280,5); fill(c,al(G0,.55))
        for x in (-118,222): c.rectangle(x,-190,4,526); fill(c,al(G0,.35))
        text(c,LG,'1 ÇİFT KRAMPON',-640,34,104*1.0,G0); text(c,LG,'S. BRUEY',-84,34,104,G0)
        a=ph(t,S('i3')-.15,S('i3')+.15); text(c,LG,'GOL REKORU',-640,258,104,al(G0,a)); text(c,LG,'S. KOCSIS',-84,258,104,al(G0,a))
        stamp(c,462,0,'İADE EDİLDİ',-.06,G2,ph(t,TI1-.10,TI1+.06),.84); stamp(c,462,226,'İADE EDİLMEDİ',-.08,L1,ph(t,TI2-.10,TI2+.06),.80)
# ============================================================ 27 sign-off
T27=S('j1')-.4
sfx(T27+.05,'step',.8); sfx(T27+.07,'puff',.8)
def logo(c,x,y,r,t=9.,t0=0.):
    with at(c,x,y,r/500):
        c.arc(0,0,500,0,7); fill(c,A1,True); stroke(c,C1,26); c.save(); c.arc(0,0,487,0,7); c.clip(); c.rectangle(-500,170,1000,400); fill(c,G0); c.rectangle(-500,-40,1000,210); fill(c,dots(al(A2,.95),30,.33)); d=out3(ph(t,t0,t0+.7)); a=1-ph(t,t0+.1,t0+1.6)*.35
        for px,py,pr in ((-380,150,84),(-300,120,66),(-430,90,56),(352,150,78),(420,106,60),(300,176,50)): c.arc(px*(.6+.4*d),py-10*d,pr*d+.1,0,7); fill(c,al(C1,.95*a))
        h=(1-out3(ph(t,t0-.12,t0)))*-240; boot(c,-372,132+h,.76); c.restore()
def shot_27(c,t):
    bg(c,G1); rays(c,960,370,1500,18,.03*(t-T27),al(G2,.35)); logo(c,960,342,262*back(ph(t,T27-.2,T27+.12),1.1)+.1,t,T27+.05)
    rise(c,LG,'TOZLU KRAMPON',960,852,250,C1,t,T27+.35,.5,.012); fade(c,J6,'Eski futbolcular, gerçek hikâyeler',960,946,56,A1,t,WD('j1','Eski'),.5,.02)
    f=ph(t,TL['end']-.7,TL['end']-.05)
    if f>0: c.rectangle(0,0,W,H); fill(c,al(K,f))
SHOTS=[(0,shot_1),(TT,shot_2),(T3,shot_3),(T4,shot_4),(T5,shot_5),(T6,shot_6),(T7,shot_7),(T8,shot_8),(T9,shot_9),(T10,shot_10),(T11,shot_11),(T12,shot_12),(T13b,shot_13),(T14,shot_14),(T15,shot_15),(T16,shot_16),(T17,shot_17),(T18,shot_18),(T19,shot_19),(T20,shot_20),(T21,shot_21),(T22,shot_22),(T23,shot_23),(T24,shot_24),(T25,shot_25),(T26,shot_26),(T27,shot_27)]
END=TL['end']; _S=None
def frame(t):
    global _S
    if _S is None: _S=surf(W,H)
    s,c=_S; f=[f for a,f in SHOTS if t>=a-1e-6][-1]; c.save(); c.new_path(); f(c,t); c.restore(); s.flush(); return finish(s)
if __name__=='__main__':
    import sys,time
    ts=[float(x) for x in sys.argv[2].split(',')]; n=int(sys.argv[3]) if len(sys.argv)>3 else 3; w=int(sys.argv[4]) if len(sys.argv)>4 else 640; out=[]
    for t in ts: a=time.time(); im=frame(t); print(f'{t:.2f} {1000*(time.time()-a):.0f}ms',end=' '); im=cv2.resize(im,(w,w*9//16),interpolation=cv2.INTER_AREA); cv2.putText(im,f'{t:.2f}',(8,20),0,.5,(255,255,255),2); cv2.putText(im,f'{t:.2f}',(8,20),0,.5,(0,0,0),1); out.append(im)
    while len(out)%n: out.append(np.zeros_like(out[0]))
    cv2.imwrite(sys.argv[1],np.vstack([np.hstack(out[i:i+n]) for i in range(0,len(out),n)])); print()
