"""Vertical football quiz in the Questadium look. Usage: quiz.py part.json out.mp4 | quiz.py part.json still t,t,..."""
import sys,json,math,random,subprocess,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
Q=json.load(open(sys.argv[1]));W,H,FPS=1080,1920,30;END=53.533
PL=cv2.cvtColor(cv2.imread('plate.png'),cv2.COLOR_BGR2RGB)
LIME=(200,255,50);WHT=(255,255,255)
LV=[('EASY',(61,220,132)),('MEDIUM',(255,200,60)),('HARD',(255,138,61)),('EXTREME',(255,45,94)),('IMPOSSIBLE',(168,60,255))]
S0=[2.3,11.6,20.37,29.67,38.93];CD=[4.08,12.86,22.14,31.42,41.45];RV=[9.7,18.47,27.75,37.02,46.75];FT=49.37;OUT=52.73
@functools.lru_cache(None)
def font(k,s):
    if k=='A':return ImageFont.truetype('fonts/Anton.ttf',s)
    f=ImageFont.truetype('fonts/Inter.ttf',s);f.set_variation_by_axes([min(32,max(14,s)),int(k)]);return f
@functools.lru_cache(3000)
def txt(s,k,size,col,sp=0,glow=0,shadow=1):
    f=font(k,size);w=sum(f.getlength(c)+sp for c in s)-sp if sp else f.getlength(s);a,d=f.getmetrics();p=40
    m=Image.new('L',(int(w)+2*p,a+d+2*p));dr=ImageDraw.Draw(m)
    if sp:
        x=p
        for c in s:dr.text((x,p),c,255,f);x+=f.getlength(c)+sp
    else:dr.text((p,p),s,255,f)
    M=np.asarray(m,np.float32)/255;o=np.zeros((*M.shape,4),np.float32)
    def over(rgb,al):
        A=o[...,3];n=al+A*(1-al);o[...,:3]=(np.array(rgb)*al[...,None]+o[...,:3]*(A*(1-al))[...,None])/np.maximum(n,1e-6)[...,None];o[...,3]=n
    if glow:over(col,np.clip(cv2.GaussianBlur(M,(0,0),14)*glow,0,.8))
    if shadow:over((0,0,0),np.roll(cv2.GaussianBlur(M,(0,0),3),4,0)*.55)
    over(col,M);bb=m.getbbox();return o,(bb[1]+bb[3])/2
def blit(I,sp,cx,cy,al=1,sc=1,rot=0,ay=None):
    if al<=0:return
    h,w=sp.shape[:2];ay=h/2 if ay is None else ay
    if sc!=1 or rot or cx%1 or cy%1:
        r=math.radians(rot);n=int(math.hypot(w,h)*max(sc,.01))+4;M=np.float32([[sc*math.cos(r),-sc*math.sin(r),0],[sc*math.sin(r),sc*math.cos(r),0]]);x0=int(cx-n/2);y0=int(cy-n/2)
        M[0,2]=cx-x0-(M[0,0]*w/2+M[0,1]*ay);M[1,2]=cy-y0-(M[1,0]*w/2+M[1,1]*ay);pm=np.dstack([sp[...,:3]*sp[...,3:],sp[...,3]]);pm=cv2.warpAffine(pm,M,(n,n),flags=cv2.INTER_LINEAR);c3,A=pm[...,:3],pm[...,3:]
    else:x0=int(cx-w/2);y0=int(cy-ay);A=sp[...,3:];c3=sp[...,:3]*A;n=None
    h,w=A.shape[:2];a,b=max(0,x0),max(0,y0);c,d=min(W,x0+w),min(H,y0+h)
    if a>=c or b>=d:return
    s=np.s_[b-y0:d-y0,a-x0:c-x0];R=I[b:d,a:c];I[b:d,a:c]=(R*(1-A[s]*al)+c3[s]*al+.5).clip(0,255).astype(np.uint8)
def T(I,s,k,size,col,cx,cy,al=1,sc=1,sp=0,glow=0,left=False,rot=0,shadow=1):
    o,ay=txt(s,k,size,col,sp,glow,shadow);w=o.shape[1]
    blit(I,o,round(cx+(w/2-40 if left else 0)) if sc==1 else cx+(w/2-40 if left else 0),round(cy),al,sc,rot,round(ay));return w-80
@functools.lru_cache(3000)
def pill(w,h,col,al,line=0,r=None):
    s=3;i=Image.new('RGBA',(w*s,h*s));ImageDraw.Draw(i).rounded_rectangle((0,0,w*s-1,h*s-1),(r or h//2)*s,(*col,int(al*255)),(255,255,255,int(line*255)) if line else None,2*s);a=np.asarray(i.resize((w,h),Image.LANCZOS),np.float32).copy();a[...,3]/=255;return a
@functools.lru_cache(None)
def flag(c,d=60):
    s=3;i=Image.new('RGBA',(d*s,d*s));D=ImageDraw.Draw(i);D.ellipse((0,0,d*s-1,d*s-1),WHT)
    if c in('yes','no'):
        D.ellipse((9,9,d*s-10,d*s-10),(14,48,30));u=d*s/60
        for l in ([(17,31),(26,40),(43,21)],) if c=='yes' else ([(20,20),(40,40)],[(40,20),(20,40)]):D.line([(x*u,y*u) for x,y in l],WHT,int(5*u),'curve')
    else:g=Image.open(f'flags/{c}.png').convert('RGBA').resize(((d-6)*s,)*2,Image.LANCZOS);i.alpha_composite(g,(3*s,3*s))
    a=np.asarray(i.resize((d,d),Image.LANCZOS),np.float32).copy();a[...,3]/=255;return a
@functools.lru_cache(None)
def ball():
    s=4;d=54;i=Image.new('RGBA',(d*s,d*s));D=ImageDraw.Draw(i);c=d*s/2;D.ellipse((2,2,d*s-3,d*s-3),(240,243,240),(30,36,33),5);K=(24,30,27)
    P=lambda r,a:(c+r*math.cos(a),c+r*math.sin(a));q=math.pi*2/5
    D.polygon([P(33,k*q-math.pi/2) for k in range(5)],K)
    for k in range(5):
        a=k*q-math.pi/2;D.line([P(33,a),P(68,a)],K,6);D.polygon([P(66,a),P(84,a-.33),P(103,a-.28),P(103,a+.28),P(84,a+.33)],K)
    a=np.asarray(i.resize((d,d),Image.LANCZOS),np.float32).copy();a[...,3]/=255;return a
cl=lambda x:max(0.,min(1.,x));ease=lambda x:1-(1-cl(x))**3
def back(x):x=cl(x)-1;return 1+2.7*x**3+1.7*x*x
def dim(c,k):return tuple(int(v*k) for v in c)
def header(I,n,al=1):
    T(I,Q['title'],'A',54,WHT,540,232,al)
    for k,(_,c) in enumerate(LV):blit(I,pill(150,12,c if k<=n else dim(c,.3),1),212+164*k,284,al)
    w=txt(Q['handle'],'600',26,(150,165,157),1)[0].shape[1]-80;p=106;x=540-(w+16+p)/2
    T(I,Q['handle'],'600',26,(150,165,157),x,324,al,sp=1,left=True);blit(I,pill(p,32,LIME,1),x+w+16+p/2,324,al);T(I,f"PART {Q['part']}",'900',19,(12,22,14),x+w+16+p/2,324,al,sp=2,shadow=0)
def tag(I,s,c,al=1,sc=1):
    dark=c!=LV[3][1] and c!=LV[4][1];o=txt(s,'900',25,(12,18,14) if dark else WHT,2,0,0)[0];blit(I,pill(o.shape[1]-80+52,46,c,1),540,394,al,sc);T(I,s,'900',25,(12,18,14) if dark else WHT,540,394,al,sc,sp=2,shadow=0)
def burst(I,t,t0,cols,cx,cy,seed,n=70):
    u=t-t0
    if not 0<=u<1.9:return
    r=random.Random(seed)
    for k in range(n):
        a=r.uniform(-math.pi,0) if r.random()<.75 else r.uniform(0,math.pi);v=r.uniform(150,900);x=cx+math.cos(a)*v*(1-math.exp(-2.6*u))/1.7;y=cy+math.sin(a)*v*(1-math.exp(-2.6*u))/1.7+330*u*u
        s=r.uniform(6,12);c=cols[k%len(cols)];blit(I,pill(int(s)+6,int(s),c,1,0,1),x,y,cl((1.9-u)/.6),1,r.uniform(0,360)+u*r.uniform(-400,400))
def ring(I,p,col,al=1):
    s=3;d=216;i=Image.new('RGBA',(d*s,d*s));D=ImageDraw.Draw(i);b=(9*s,9*s,(d-9)*s,(d-9)*s);D.arc(b,0,360,(255,255,255,45),8*s)
    if p>0:D.arc(b,-90,-90+360*p,(*col,255),9*s)
    a=np.asarray(i.resize((d,d),Image.BILINEAR),np.float32).copy();a[...,3]/=255;blit(I,a,540,514,al)
def rows(q):
    n=len(q['options']);path=q.get('path')
    if path:return [850+100*k for k in range(n)]
    return [902,1040] if n==2 else [850+124*k for k in range(n)]
def level(I,t,n):
    q=Q['levels'][n];nm,c=LV[n];s0,cd,rv=S0[n],CD[n],RV[n];nx=(S0+[FT])[n+1];out=cl((nx-t)/.2) if t>nx-.2 else 1;R=rows(q);ans=q['answer'];path=q.get('path')
    shake=6*math.sin((t-rv)*70)*math.exp(-9*(t-rv)) if t>rv else 0
    header(I,n);al=out
    if t<s0+.62:
        a=min(cl((t-s0)/.15),cl((s0+.62-t)/.12));T(I,q['topic'],'800',26,(205,215,209),540,446,a,sp=5);T(I,nm,'A',150 if len(nm)<8 else 128,c,540,545,a,.85+.15*back((t-s0)/.25),glow=.7)
    elif t<cd-.05:T(I,'?','A',190,WHT,540,514,cl((t-s0-.62)/.15),.6+.4*back((t-s0-.62)/.3),glow=.35)
    elif t<rv-.35:
        k=int((t-cd)//1);u=(t-cd)%1;d=max(1,5-k);col=c if d>2 else (255,200,60) if d==2 else (255,45,94)
        a=cl((rv-.35-t)/.12);ring(I,1-cl((t-cd)/5),col,a);T(I,str(d),'A',160,WHT if d>2 else col,540,514,a,1+.35*(1-ease(u/.25)),glow=.5)
    # question
    if t>s0+.27 and t<rv+.35:
        a=cl((t-s0-.27)/.2)*cl((rv+.35-t)/.25)
        for k,l in enumerate(q['question']):T(I,l,'900',46,WHT,540+shake,(676 if len(q['question'])>1 else 700)+54*k,a)
    # options
    ws=[int(txt(o[1],'800',46,WHT)[0].shape[1]-80)+64 for o in q['options']];wm=max(430,max(ws)+52) if not path else 0;tot=88+(wm or max(ws));x=540-tot/2+31
    st=.25 if path else .245;ty=lambda k:s0+.7+st*k
    last=sum(t>ty(k) for k in range(len(R)))-1
    if last>=0:
        y1=R[-1]+92;yy=R[0]+(y1-R[0])*cl((t-ty(0))/(st*len(R)))
        for y in range(R[0]+38,int(yy)-22,12):
            if min(abs(y-r) for r in R)>34:cv2.circle(I,(int(x),y),2,tuple(int(v*(.5*al)+(1-.5*al)*p) for v,p in zip((170,200,184),I[y,int(x)])),-1,cv2.LINE_AA)
    for k,(fc,o) in enumerate(q['options']):
        if t<ty(k):continue
        e=back((t-ty(k))/.3);a=al*cl((t-ty(k))/.15);w=wm or ws[k];y=R[k]+shake;good=not path and k==ans and t>rv-.33;gone=False;fade=1
        if not path:
            if k==q['strike'] and t>cd+3:gone=True;fade=1-.68*cl((t-cd-3)/.2)
            elif k!=ans and t>rv-.33:fade=1-.62*cl((t-rv+.33)/.2)
        blit(I,flag(fc),x,y,a*(fade if fade>.4 else fade+.1),max(.05,e));px=x+57+w/2+(1-e)*40
        if good:blit(I,pill(w,78,(61,204,122),1),px,y,a)
        else:
            blit(I,pill(w,78,(6,24,14),.82,.13),px,y,a*(1 if fade==1 else max(.45,fade)))
            hl=1-cl((t-ty(k))/.5);blit(I,pill(w,78,c,.4),px,y,a*hl) if hl>0 else 0
        T(I,o,'800',46,WHT,px-w/2+32,y,a*fade,left=True)
        if good:
            z=x+57+w-40;blit(I,pill(44,44,WHT,1),z,y,a,max(.05,back((t-rv+.33)/.3)));cv2.polylines(I,[np.int32([(z-10,y),(z-2,y+8),(z+11,y-8)])],False,(40,150,90),5,cv2.LINE_AA)
        if gone:
            z=int(px-w/2+24);l=int((ws[k]-46)*ease((t-cd-3)/.25));cv2.line(I,(z,int(y)+1),(z+l,int(y)+1),(215,50,84),5,cv2.LINE_AA)
    # ball
    if last>=0 and t<rv+1.2:
        by=R[-1]+92;t2=cd+5
        if t<ty(len(R)-1)+.35:
            u=cl((t-ty(0))/(st*(len(R)-1)+.35));bx,yy=x,R[0]+(by-R[0])*u;ro=u*700
        elif t<t2:bx,yy,ro=x,by,700
        elif t<rv-.33:
            tg=(R[ans] if not path else R[-1]);u=ease((t-t2)/(rv-.33-t2));bx,yy,ro=x,by+(tg+20-by)*u,700-300*u
        else:
            u=cl((t-rv+.33)/.33);sy=R[ans] if not path else R[-1];bx=(1-u)**2*x+2*u*(1-u)*960+u*u*560;yy=(1-u)**2*sy+2*u*(1-u)*(sy-120)+u*u*500;ro=u*900
            if u<1:
                for j in range(12):
                    v=max(0,u-.03*j);cv2.circle(I,(int((1-v)**2*x+2*v*(1-v)*960+v*v*560),int((1-v)**2*sy+2*v*(1-v)*(sy-120)+v*v*500)),max(2,11-j),dim(c,.9-.06*j),-1,cv2.LINE_AA)
        if t<rv:blit(I,ball(),bx,yy,cl((t-ty(0))/.2),1 if t<rv-.33 else 1-.4*cl((t-rv+.33)/.33),ro)
    tag(I,f'LEVEL {n+1}  ·  {nm}',c,cl((t-s0+.05)/.15),max(.05,back((t-s0+.05)/.3)) if t<s0+.3 else 1)
    if t>rv:
        u=t-rv;r=int(120+520*ease(u/.6));a=cl(1-u/.6)
        if a>0:
            L=I.copy();cv2.circle(L,(540,500),r,c,5,cv2.LINE_AA);cv2.addWeighted(L,a*.8,I,1-a*.8,0,I)
        T(I,q['kicker'],'800',30,(235,240,237),540,446,al*cl(u/.15),sp=6)
        big=q['reveal'];sz=150
        while txt(big,'A',sz,WHT,0,.6)[0].shape[1]-80>690:sz-=4
        o=1.35-.35*ease(u/.22);T(I,big,'A',sz,WHT,540,545,al*cl(u/.08),o,glow=.6)
        if u>.35:
            s=34 
            while txt(q['fact'],'900',s,c,1)[0].shape[1]-80>960:s-=1
            cc=tuple(int(v+(255-v)*.22) for v in c);T(I,q['fact'],'900',s,cc,540,706,al*cl((u-.35)/.2),sp=1)
        burst(I,t,rv,[c,LIME,WHT],540,470,n+7)
        f=.16*cl(1-u/.18)
        if f>0:cv2.addWeighted(I,1-f,np.full_like(I,255),f,0,I)
def intro(I,t):
    out=cl((2.3-t)/.35)
    a=cl((t-.12)/.12) if t>.02 else 0;a=max(a,.0)*out
    T(I,'FOOTBALL','A',128,WHT,540,468,a,.7+.3*back((t-.12)/.3));T(I,'QUIZ','A',164,LIME,540,592,a*cl((t-.3)/.1),.6+.4*back((t-.3)/.3),glow=.7)
    if t>.45:b=max(.05,back((t-.45)/.25));blit(I,pill(180,68,LIME,1,0,12),540,376,out,b,-7);T(I,f"PART {Q['part']}",'A',46,(14,24,10),540,376,out,b,rot=-7,shadow=0)
    T(I,Q['sub'],'800',32,(230,236,232),540,702,out*cl((t-.5)/.2),sp=6)
    if t>.6:
        L=txt('CAN YOU GET ','A',84,WHT)[0].shape[1]-80;R=txt('5/5?','A',84,LIME,0,.7)[0].shape[1]-80;x=540-(L+R)/2;b=out*cl((t-.6)/.15);T(I,'CAN YOU GET ','A',84,WHT,x,812,b,left=True);T(I,'5/5?','A',84,LIME,x+L,812,b,left=True,glow=.7)
    for k,(nm,c) in enumerate(LV):
        u=t-.95-.1*k
        if u<=0:continue
        a=out*cl(u/.12);y=926+112*k;x=250+(1-ease(u/.3))*-60;w1=txt(nm,'900',46,c,1)[0].shape[1]-80;w2=txt(Q['levels'][k]['topic'],'800',26,(200,210,204),1)[0].shape[1]-80
        blit(I,pill(64,64,c,1),x,y,a);T(I,str(k+1),'900',32,(10,20,14) if k<3 else WHT,x,y,a,shadow=0);w=w1+w2+72;blit(I,pill(w,78,(6,24,14),.82,.13),x+56+w/2,y,a);T(I,nm,'900',46,c,x+84,y,a,sp=1,left=True);T(I,Q['levels'][k]['topic'],'800',26,(200,210,204),x+84+w1+16,y+3,a,sp=1,left=True)
    burst(I,t,.45,[LIME,WHT],600,420,3)
def full(I,t):
    f=cl((OUT+.15-t)/.25);header(I,4,1 if t<OUT else .5+.5*f);u=t-FT;tag(I,'FULL TIME',LIME,f,max(.05,back(u/.3)))
    T(I,'HOW MANY','A',104,WHT,540,472,f*cl(u/.1),.7+.3*back(u/.3));T(I,'DID YOU GET?','A',104,LIME,540,582,f*cl((u-.15)/.1),.7+.3*back((u-.15)/.3),glow=.6)
    T(I,'COMMENT YOUR SCORE','900',36,WHT,540,674,f*cl((u-.3)/.15),sp=1)
    for k,(nm,c) in enumerate(LV):
        v=u-.45-.12*k
        if v<=0:continue
        q=Q['levels'][k];a=f*cl(v/.12);y=790+128*k;x=330+(1-ease(v/.3))*60;o=q.get('short',q['reveal']);w1=txt(o,'900',48,WHT)[0].shape[1]-80;w2=txt(nm,'900',21,WHT,2,0,0)[0].shape[1]-80+30;w=w1+w2+76
        blit(I,flag(q['flag']),x,y,a);blit(I,pill(w,78,(6,24,14),.82,.13),x+57+w/2,y,a);T(I,o,'900',48,WHT,x+57+30,y,a,left=True);z=x+57+30+w1+18+w2/2;blit(I,pill(w2,34,c,1),z,y,a);T(I,nm,'900',21,(12,18,14) if k<3 else WHT,z,y,a,sp=2,shadow=0)
    if t>OUT:
        a=cl((t-OUT-.05)/.15);T(I,'FOLLOW','A',110,WHT,540,960,a);T(I,Q['handle'].upper(),'A',92,LIME,540,1085,a,glow=.6);T(I,f"FOR PART {Q['part']+1}",'800',38,(225,232,228),540,1190,a,sp=6)
def frame(t):
    I=PL.copy()
    if t<S0[0]:intro(I,t)
    elif t>=FT:full(I,t)
    else:level(I,t,max(k for k in range(5) if t>=S0[k]))
    return I
if __name__=='__main__':
    if sys.argv[2]=='still':
        L=[cv2.resize(frame(float(t)),(432,768),interpolation=cv2.INTER_AREA) for t in sys.argv[3].split(',')];n=6
        while len(L)%n:L.append(L[0]*0)
        cv2.imwrite('stills.png',cv2.cvtColor(np.vstack([np.hstack(L[i:i+n]) for i in range(0,len(L),n)]),cv2.COLOR_RGB2BGR))
    else:
        a,b=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1606)
        p=subprocess.Popen(f'ffmpeg -v error -y -f rawvideo -pix_fmt rgb24 -s {W}x{H} -r {FPS} -i - -vf scale=out_color_matrix=bt709:out_range=tv -c:v libx264 -preset fast -crf 17 -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -threads 1 {sys.argv[2]}'.split(),stdin=subprocess.PIPE)
        for i in range(a,b):p.stdin.write(frame(i/FPS).tobytes())
        p.stdin.close();sys.exit(p.wait())
