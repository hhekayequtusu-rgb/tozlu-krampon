"""Tozlu Krampon drawing kit: four inks, vintage print look, everything drawn with cairo."""
import cairocffi as cairo, numpy as np, cv2, math, json, os, random
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer
from fontTools.pens.basePen import BasePen
import uharfbuzz as hb
W,H,FPS=int(os.environ.get('KIT_W',1920)),int(os.environ.get('KIT_H',1080)),30
HERE=os.path.dirname(os.path.abspath(__file__))
def hx(s,a=1.0): s=s.lstrip('#'); return tuple(int(s[i:i+2],16)/255 for i in (0,2,4))+(a,)
G0,G1,G2,G3=hx('0A2B22'),hx('10453A'),hx('1C6350'),hx('3E8570')   # greens
C1,C2,C3=hx('F4E8CE'),hx('DDCDA6'),hx('B9A67C')                   # creams
A1,A2=hx('F3A52E'),hx('D27C17')                                   # amber
L0,L1,L2,L3=hx('4C2413'),hx('8A4523'),hx('B4622F'),hx('D98A4A')   # leather
K=hx('0B1714')                                                    # ink
def al(c,a): return (c[0],c[1],c[2],a)
def mix(a,b,t): return tuple(a[i]+(b[i]-a[i])*t for i in range(4))
# ---------- easing ----------
def cl(x,a=0.,b=1.): return a if x<a else b if x>b else x
def ph(t,a,b): return cl((t-a)/(b-a)) if b>a else float(t>=a)
def out3(x): x=cl(x); return 1-(1-x)**3
def out5(x): x=cl(x); return 1-(1-x)**5
def in3(x): x=cl(x); return x**3
def io(x): x=cl(x); return x*x*(3-2*x)
def io5(x): x=cl(x); return 16*x**5 if x<.5 else 1-(-2*x+2)**5/2
def back(x,s=1.5): x=cl(x)-1; return x*x*((s+1)*x+s)+1
def lerp(a,b,t): return a+(b-a)*t
def shake(t,t0,amp=1.,f=16.,d=7.): 
    u=t-t0
    return 0. if u<0 else amp*math.exp(-d*u)*math.sin(2*math.pi*f*u+.6)
def spring(t,t0,f=2.6,d=5.):
    u=t-t0
    return 0. if u<=0 else 1-math.exp(-d*u)*math.cos(2*math.pi*f*u)
# ---------- text ----------
class _P(BasePen):
    def __init__(s,gs): super().__init__(gs); s.o=[]
    def _moveTo(s,p): s.o.append((0,)+tuple(p))
    def _lineTo(s,p): s.o.append((1,)+tuple(p))
    def _curveToOne(s,a,b,c): s.o.append((2,)+tuple(a)+tuple(b)+tuple(c))
    def _closePath(s): s.o.append((3,))
    def _endPath(s): pass
class Font:
    def __init__(s,path,axes=None,tag=''):
        p=os.path.join(HERE,'fonts',path)
        if axes:
            q=p[:-4]+'_'+'_'.join(f'{k}{int(v)}' for k,v in axes.items())+'.static.ttf'
            if not os.path.exists(q): f=instancer.instantiateVariableFont(TTFont(p),axes); f.save(q)
            p=q
        s.tt=TTFont(p); s.gs=s.tt.getGlyphSet(); s.upm=s.tt['head'].unitsPerEm; s.order=s.tt.getGlyphOrder()
        s.hb=hb.Font(hb.Face(hb.Blob.from_file_path(p))); s.c={}; s.g={}
        o=s.tt['OS/2']; s.cap=(getattr(o,'sCapHeight',0) or .7*s.upm)/s.upm
    def glyph(s,n):
        if n not in s.g: p=_P(s.gs); s.gs[n].draw(p); s.g[n]=p.o
        return s.g[n]
    def shape(s,t,tr=0.):
        k=(t,tr)
        if not t: return [],0.
        if k not in s.c:
            b=hb.Buffer(); b.add_str(t); b.guess_segment_properties(); b.language='tr'; hb.shape(s.hb,b,{'kern':True,'liga':False}); x=0; o=[]
            for i,p in zip(b.glyph_infos,b.glyph_positions): o.append((s.order[i.codepoint],(x+p.x_offset)/s.upm,p.y_offset/s.upm,i.cluster)); x+=p.x_advance+tr*s.upm
            s.c[k]=(o,(x-tr*s.upm)/s.upm)
        return s.c[k]
    def w(s,t,z,tr=0.): return s.shape(t,tr)[1]*z
    def path(s,c,t,x,y,z,tr=0.,align=0.,per=None):
        """per(i,n) -> (dx,dy,scale) per glyph, for animated lettering"""
        g,w=s.shape(t,tr); x-=w*z*align; k=z/s.upm; n=len(g)
        for i,(name,gx,gy,_) in enumerate(g):
            dx=dy=0.; sc=1.
            if per:
                r=per(i,n)
                if r is None: continue
                dx,dy,sc=r
            ox=x+gx*z+dx; oy=y-gy*z+dy; q=k*sc
            for o in s.glyph(name):
                if o[0]==0: c.move_to(ox+o[1]*q,oy-o[2]*q)
                elif o[0]==1: c.line_to(ox+o[1]*q,oy-o[2]*q)
                elif o[0]==2: c.curve_to(ox+o[1]*q,oy-o[2]*q,ox+o[3]*q,oy-o[4]*q,ox+o[5]*q,oy-o[6]*q)
                else: c.close_path()
        return w*z
LG=Font('LeagueGothic_wdth.ttf',{'wdth':100}); J5=Font('Jost_wght.ttf',{'wght':500}); J6=Font('Jost_wght.ttf',{'wght':600}); J8=Font('Jost_wght.ttf',{'wght':800})
def text(c,f,t,x,y,z,col,align=0.,tr=0.,per=None):
    c.new_path(); w=f.path(c,t,x,y,z,tr,align,per); c.set_source_rgba(*col); c.fill(); return w
# ---------- surfaces ----------
def surf(w,h): s=cairo.ImageSurface(cairo.FORMAT_ARGB32,int(w),int(h)); return s,cairo.Context(s)
_tiles={}
class Dots:
    """print screen tone: repeat pattern of round dots, tiled at the scale it is drawn at"""
    def __init__(s,col,pitch=11,r=.30,ang=.52): s.a=(col,pitch,r,ang)
    def pattern(s,c):
        col,pitch,r,ang=s.a; m=c.get_matrix(); z=math.hypot(m.xx,m.yx); q=max(.4,round(z*1.25*4)/4) if z*1.25>.4 else .4; k=(col,pitch,r,q)
        if k not in _tiles:
            n=max(1,round(28/(pitch*q))); N=max(4,round(pitch*q*n)); u=N/n; t,d=surf(N,N); d.set_source_rgba(*col)
            for i in range(n):
                for j in range(n):
                    for px,py in ((.25,.25),(.75,.75)): d.arc(u*(i+px),u*(j+py),u*r*.72,0,7); d.fill()
            _tiles[k]=(t,N/(pitch*n))
        t,q2=_tiles[k]; p=cairo.SurfacePattern(t); p.set_extend(cairo.EXTEND_REPEAT); p.set_filter(cairo.FILTER_BILINEAR); mm=cairo.Matrix(); mm.scale(q2,q2); mm.rotate(ang); p.set_matrix(mm); return p
dots=Dots
def poly(c,pts,close=True):
    c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]
    if close: c.close_path()
def rr(c,x,y,w,h,r):
    c.new_sub_path(); c.arc(x+w-r,y+r,r,-math.pi/2,0); c.arc(x+w-r,y+h-r,r,0,math.pi/2); c.arc(x+r,y+h-r,r,math.pi/2,math.pi); c.arc(x+r,y+r,r,math.pi,1.5*math.pi); c.close_path()
def fill(c,col,keep=False):
    if isinstance(col,Dots): col=col.pattern(c)
    if isinstance(col,tuple): c.set_source_rgba(*col)
    else: c.set_source(col)
    c.fill_preserve() if keep else c.fill()
def stroke(c,col,w,cap=1,dash=None,keep=False):
    c.set_source_rgba(*col); c.set_line_width(w); c.set_line_cap([cairo.LINE_CAP_BUTT,cairo.LINE_CAP_ROUND][cap]); c.set_line_join(cairo.LINE_JOIN_ROUND)
    if dash: c.set_dash(dash)
    c.stroke_preserve() if keep else c.stroke()
    if dash: c.set_dash([])
def bg(c,col): c.set_source_rgba(*col); c.paint()
class at:
    """with at(c,x,y,scale,rot): ..."""
    def __init__(s,c,x=0,y=0,sc=1.,rot=0.,sy=None): s.a=(c,x,y,sc,rot,sy)
    def __enter__(s): c,x,y,sc,rot,sy=s.a; sc=sc if abs(sc)>1e-3 else 1e-3; sy=sy if sy is None or abs(sy)>1e-3 else 1e-3; c.save(); c.translate(x,y); c.rotate(rot); c.scale(sc,sc if sy is None else sy); return c
    def __exit__(s,*e): s.a[0].restore()
# ---------- curves ----------
def spline(pts,n=16,closed=False):
    P=[np.array(p,float) for p in pts]; o=[]
    if closed: P=[P[-1]]+P+[P[0],P[1]]
    else: P=[2*P[0]-P[1]]+P+[2*P[-1]-P[-2]]
    for i in range(1,len(P)-2):
        a,b,c_,d=P[i-1:i+3]
        for k in range(n):
            t=k/n; o.append(.5*((2*b)+(-a+c_)*t+(2*a-5*b+4*c_-d)*t*t+(-a+3*b-3*c_+d)*t**3))
    o.append(P[-2]); return np.array(o)
def cut(pts,p0,p1):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; L=d[-1]; a,b=cl(p0)*L,cl(p1)*L
    if b-a<1e-6: return pts[:1]
    k=(d>a)&(d<b); f=lambda s:np.array([np.interp(s,d,pts[:,0]),np.interp(s,d,pts[:,1])])
    return np.vstack([f(a),pts[k],f(b)])
def pt(pts,p):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(pts,axis=0).T))]; s=cl(p)*d[-1]; return float(np.interp(s,d,pts[:,0])),float(np.interp(s,d,pts[:,1]))
def lace(c,pts,p1=1.,p0=0.,w=13,col=C1,edge=None,tips=True,weave=True,shadow=None):
    """the bootlace that runs through the whole film"""
    q=cut(np.asarray(pts,float),p0,p1)
    if len(q)<2: return
    if shadow: c.save(); c.translate(shadow[0],shadow[1]); c.new_path(); poly(c,q,False); stroke(c,shadow[2],w); c.restore()
    c.new_path(); poly(c,q,False); stroke(c,edge or C3,w+3,keep=True); stroke(c,col,w,keep=True)
    if weave: stroke(c,al(C3,.75),w*.34,cap=0,dash=[w*.42,w*.62])
    c.new_path()
    if tips:
        for e,g in ((q[-1],q[max(0,len(q)-4)]),(q[0],q[min(len(q)-1,3)])):
            a=math.atan2(e[1]-g[1],e[0]-g[0])
            with at(c,e[0],e[1],1,a): rr(c,-w*.3,-w*.5,w*2.6,w,w*.45); fill(c,A1,True); stroke(c,A2,1.5)
# ---------- ball ----------
def ball(c,x,y,r,rot=0.,base=L2,line=L0,lite=L3,shade=True):
    with at(c,x,y,r/100,rot):
        c.arc(0,0,100,0,7); fill(c,base,True); c.save(); c.clip()
        for s in (-1,1):                                      # centre group: three vertical strips
            c.new_path(); c.move_to(s*34,-110); c.curve_to(s*42,-40,s*42,40,s*34,110); stroke(c,line,5)
            c.move_to(s*12,-110); c.curve_to(s*14,-40,s*14,40,s*12,110); stroke(c,line,3.4)
            for k in (-1,1): c.move_to(s*40,k*20); c.curve_to(s*62,k*22,s*82,k*30,s*110,k*44); stroke(c,line,3.4)
        c.new_path(); c.move_to(0,-34); c.line_to(0,34); stroke(c,line,3)
        for k in range(-2,3): c.move_to(-8,k*13-3); c.line_to(8,k*13+3); stroke(c,C1,4.2)
        c.restore(); c.new_path()
    if shade:
        with at(c,x,y,r/100,0):
            c.arc(0,0,100,0,7); c.clip(); c.new_path(); c.arc(0,0,102,0,7); c.arc_negative(-24,-28,104,7,0); fill(c,al(L0,.55))
            c.arc(-38,-42,22,0,7); fill(c,al(lite,.55))
    c.new_path(); c.arc(x,y,r,0,7); stroke(c,line,max(1.5,r*.035))
_bs={}
def ballq(c,x,y,r,rot=0.,a=1.,gray=False):
    """cached ball sprite"""
    if r<.6: return
    k=(next((q for q in (22,34,54,66,100,160,320,640) if q>=r-.5),1000),gray)
    if k not in _bs:
        n=int(2*(k[0]+4)); s,q=surf(n,n)
        if gray: ball(q,n/2,n/2,k[0],0,C2,L1,C1,shade=False)
        else: ball(q,n/2,n/2,k[0],0,shade=False)
        _bs[k]=s
    s=_bs[k]; n=s.get_width()
    with at(c,x,y,r/k[0],rot): c.set_source_surface(s,-n/2,-n/2); c.paint_with_alpha(a)
    if not gray:
        c.new_path(); c.save(); c.arc(x,y,r,0,7); c.clip(); c.new_path(); c.arc(x,y,r*1.03,0,7); c.arc_negative(x-.25*r,y-.29*r,r*1.05,7,0); fill(c,al(L0,.5*a)); c.restore()
# ---------- boot (side view, toe to the right, ground at y=0) ----------
_BU=[(0,40,-38),(2,12,-120,16,-215,52,-315),(2,76,-390,84,-455,70,-540),(2,160,-572,270,-572,362,-545),(2,384,-470,404,-418,452,-366),(2,520,-300,618,-268,706,-240),(2,800,-212,884,-206,932,-156),(2,968,-116,968,-72,952,-38),(3,)]
def ops(c,o):
    for k in o:
        if k[0]==0: c.move_to(*k[1:])
        elif k[0]==1: c.line_to(*k[1:])
        elif k[0]==2: c.curve_to(*k[1:])
        else: c.close_path()
def boot(c,x,y,sc=1.,rot=0.,flip=False,leather=(L0,L1,L2,L3),lc=C1,sole=0.,laced=1.,missing=(),bow=True,sock=None,ghost=False):
    d0,d1,d2,d3=leather
    c.save(); c.translate(x,y); c.rotate(rot); c.scale(-sc if flip else sc,sc)
    if ghost:
        c.new_path(); ops(c,_BU); stroke(c,lc,12,0,dash=[30,20]); poly(c,[(30,-38),(960,-38),(952,2),(40,2)]); stroke(c,lc,12,0,dash=[30,20]); c.restore(); return
    if sock:
        c.new_path(); c.move_to(96,-500); c.curve_to(90,-700,40,-900,30,-1500); c.line_to(470,-1500); c.curve_to(430,-900,350,-700,338,-500); c.close_path(); fill(c,sock[0],True); c.save(); c.clip()
        for yy in (-800,-880): c.rectangle(-100,yy,800,44); fill(c,sock[1])
        c.move_to(96,-500); c.curve_to(90,-700,40,-900,30,-1500); c.line_to(160,-1500); c.curve_to(170,-900,190,-700,180,-500); c.close_path(); fill(c,dots(al(C3,.9),20,.32)); c.restore(); c.new_path()
    # tongue behind the lacing
    c.move_to(330,-540); c.curve_to(345,-600,395,-625,430,-598); c.curve_to(425,-520,450,-440,510,-368); c.curve_to(580,-315,650,-285,720,-262); c.line_to(690,-225); c.line_to(380,-420); c.close_path(); fill(c,d2,True); stroke(c,d0,6)
    # sole + studs (can hinge open)
    c.save(); c.translate(300,-20); c.rotate(sole); c.translate(-300,20)
    for i,sx in enumerate((112,236,548,668,786,892)):
        if i in missing: continue
        poly(c,[(sx-34,-4),(sx+34,-4),(sx+24,46),(sx-24,46)]); fill(c,K,True); stroke(c,d0,4)
        c.rectangle(sx-28,6,56,7); fill(c,al(d2,.8))
    c.move_to(26,-40); c.line_to(958,-40); c.curve_to(972,-22,962,2,936,4); c.line_to(52,4); c.curve_to(22,2,16,-22,26,-40); c.close_path(); fill(c,d0,True); stroke(c,K,5)
    if sole>.03:
        for k in range(9): c.move_to(420+k*58,-42); c.line_to(424+k*58,-62-6*(k%2)); stroke(c,C2,5)
    c.restore()
    # upper
    c.new_path(); ops(c,_BU); fill(c,d1,True); c.save(); c.clip()
    c.new_path(); c.move_to(0,-30); c.curve_to(300,-130,620,-120,980,-60); c.line_to(980,0); c.line_to(0,0); c.close_path(); fill(c,dots(al(d0,.9),19,.33))
    c.move_to(0,-30); c.line_to(0,-600); c.line_to(110,-600); c.curve_to(150,-420,90,-250,150,-30); c.close_path(); fill(c,dots(al(d0,.9),19,.33))
    c.new_path(); c.move_to(770,-20); c.curve_to(738,-100,748,-178,800,-240); c.line_to(1000,-260); c.line_to(1000,-20); c.close_path(); fill(c,d0,True); stroke(c,K,5)          # toe cap
    c.move_to(752,-20); c.curve_to(720,-100,730,-178,782,-240); stroke(c,C2,4,cap=0,dash=[13,9])
    c.move_to(-20,-20); c.line_to(212,-20); c.curve_to(196,-120,176,-210,120,-268); c.curve_to(80,-300,30,-300,-20,-290); c.close_path(); fill(c,d0,True); stroke(c,K,5)            # heel counter
    c.move_to(230,-20); c.curve_to(214,-126,192,-222,130,-286); stroke(c,C2,4,cap=0,dash=[13,9])
    c.move_to(470,-20); c.curve_to(446,-130,470,-230,512,-330); c.line_to(596,-296); c.curve_to(556,-210,542,-120,566,-20); c.close_path(); fill(c,d2,True); stroke(c,d0,5)         # strap
    c.move_to(456,-545); c.line_to(40,-560); c.line_to(40,-505); c.curve_to(180,-525,290,-525,400,-498); c.close_path(); fill(c,d2,True); stroke(c,d0,5)                            # collar
    c.move_to(800,-150); c.curve_to(850,-178,900,-168,925,-128); stroke(c,al(d3,.75),13)                                                                                            # shine
    c.move_to(250,-300); c.curve_to(300,-250,350,-190,372,-120); stroke(c,al(d3,.55),12); c.restore()
    c.new_path(); ops(c,_BU); stroke(c,d0,8)
    # eyelets and laces
    E=[(338,-505),(352,-452),(376,-402),(414,-356),(464,-316),(520,-284),(584,-258),(650,-236)]; F=[(382,-520),(398,-466),(424,-416),(464,-370),(516,-330),(574,-300),(640,-276),(700,-256)]
    for ex,ey in E: c.arc(ex,ey,10,0,7); fill(c,K)
    n=round(laced*len(E))
    for i in range(len(E)-1,len(E)-1-n,-1):
        a=E[i]; b=F[i]; c.move_to(*a); c.line_to(b[0]+8,b[1]-10); stroke(c,C3,21,keep=True); stroke(c,lc,15)
        if i>0: c.move_to(*a); c.line_to(F[i-1][0]-6,F[i-1][1]+8); stroke(c,C3,17,keep=True); stroke(c,lc,11)
    if laced>.95:
        for yy in (-452,-424): c.move_to(66,yy-10); c.curve_to(170,yy+22,280,yy+20,392,yy-22); stroke(c,C3,21,keep=True); stroke(c,lc,15)
        if bow:
            for p in ([(392,-470),(470,-560),(540,-520),(396,-462)],[(392,-470),(440,-400),(520,-400),(396,-462)]):
                q=spline(p+[],10); c.new_path(); poly(c,q,False); stroke(c,C3,20,keep=True); stroke(c,lc,14)
            c.arc(394,-466,15,0,7); fill(c,lc,True); stroke(c,C3,4)
    c.restore()
def pair(c,x,y,sc=1.,**k):
    boot(c,x-150*sc,y-46*sc,sc*.96,leather=(hx('3A1A0E'),hx('6B341A'),hx('8A4823'),hx('A86231')),bow=False); boot(c,x,y,sc,**k)
# ---------- shirt / net / scoreboard ----------
def shirt(c,x,y,sc,num='',col=C1,trim=A1,ink=G1,rot=0.,shade=al(C3,.8),a=1.):
    with at(c,x,y,sc,rot):
        if a<1: c.push_group()
        def body(): 
            c.new_path(); c.move_to(-62,-206); c.curve_to(-110,-196,-140,-186,-168,-168); c.line_to(-262,-58); c.line_to(-196,-8); c.line_to(-134,-74); c.curve_to(-126,20,-128,120,-134,214); c.line_to(134,214); c.curve_to(128,120,126,20,134,-74); c.line_to(196,-8); c.line_to(262,-58); c.line_to(168,-168); c.curve_to(140,-186,110,-196,62,-206); c.curve_to(40,-180,-40,-180,-62,-206); c.close_path()
        body(); fill(c,col,True); c.save(); c.clip()
        c.new_path(); c.move_to(60,-220); c.curve_to(110,-60,80,80,96,230); c.line_to(300,230); c.line_to(300,-220); c.close_path(); fill(c,dots(shade,12,.31))
        for s in (-1,1): poly(c,[(s*262,-58),(s*196,-8),(s*180,-24),(s*246,-76)]); fill(c,trim)
        c.restore(); body(); stroke(c,ink,6)
        c.move_to(-64,-208); c.curve_to(-40,-172,40,-172,64,-208); c.curve_to(48,-226,-48,-226,-64,-208); c.close_path(); fill(c,trim,True); stroke(c,ink,5)
        if num: text(c,LG,num,0,118,250,ink,.5)
        if a<1: c.pop_group_to_source(); c.paint_with_alpha(a)
def net(c,x0,y0,x1,y1,step,hits,col,lw=3.,sag=0.):
    """goal net seen front-on; hits=[(x,y,strength,radius)] push the mesh"""
    xs=np.arange(x0,x1+step,step); ys=np.arange(y0,y1+step,step); n=60
    def d(X,Y):
        dx=np.zeros_like(X); dy=np.zeros_like(Y)
        for hx_,hy,s,r in hits:
            ux,uy=X-hx_,Y-hy; g=np.exp(-(ux*ux+uy*uy)/(2*r*r))*s; dx-=ux*g; dy-=uy*g
        return X+dx,Y+dy+sag*np.sin((X-x0)/(x1-x0)*math.pi)
    c.new_path(); v=np.linspace(0,1,n)
    for x in xs:
        X,Y=d(np.full(n,float(x)),y0+(y1-y0)*v); c.move_to(X[0],Y[0]); [c.line_to(a,b) for a,b in zip(X[1:],Y[1:])]
    for y in ys:
        X,Y=d(x0+(x1-x0)*v,np.full(n,float(y))); c.move_to(X[0],Y[0]); [c.line_to(a,b) for a,b in zip(X[1:],Y[1:])]
    stroke(c,col,lw)
def rays(c,x,y,r,n,rot,col):
    c.new_path()
    for i in range(n): a=rot+i*2*math.pi/n; c.move_to(x,y); c.line_to(x+r*math.cos(a),y+r*math.sin(a)); c.line_to(x+r*math.cos(a+math.pi/n),y+r*math.sin(a+math.pi/n)); c.close_path()
    fill(c,col)
def plate(c,x,y,w,h,s,f=1.,face=G0,ink=C1,size=None,font=LG):
    """scoreboard plate; f<1 while flipping"""
    with at(c,x+w/2,y+h/2,1,0,max(.02,abs(f))):
        rr(c,-w/2,-h/2,w,h,10); fill(c,face,True); stroke(c,K,4)
        c.rectangle(-w/2+3,-h/2+3,w-6,h*.5-3); fill(c,al(C1,.05)); z=size or h*.92
        text(c,font,s,0,font.cap*z/2,z,ink,.5); c.move_to(-w/2,0); c.line_to(w/2,0); stroke(c,al(K,.8),3)
def flip(t,t0,d=.26):
    """-> (use_new, scale)"""
    p=ph(t,t0,t0+d); return (p>=.5, abs(math.cos(p*math.pi)))
# ---------- map ----------
_T=None
def _topo():
    global _T
    if _T is None: _T=json.load(open(os.path.join(HERE,'npm/wa/package/countries-50m.json')))
    return _T
def country(name):
    T=_topo(); s,tr=T['transform']['scale'],T['transform']['translate']
    if '_arcs' not in T: T['_arcs']=[np.cumsum(np.array(a),0)*s+tr for a in T['arcs']]
    g=[g for g in T['objects']['countries']['geometries'] if g['properties']['name']==name][0]
    P=g['arcs'] if g['type']=='MultiPolygon' else [g['arcs']]; out=[]
    for p in P:
        r=[T['_arcs'][i] if i>=0 else T['_arcs'][~i][::-1] for i in p[0]]; out.append(np.vstack([a if k==0 else a[1:] for k,a in enumerate(r)]))
    return out
class Map:
    def __init__(s,lon0,lat0,x,y,scale): s.a=(lon0,lat0,x,y,scale); s.k=math.cos(math.radians(lat0))
    def __call__(s,lon,lat): l0,p0,x,y,z=s.a; return x+(np.asarray(lon)-l0)*s.k*z,y-(np.asarray(lat)-p0)*z
    def draw(s,c,name,col,edge=None,lw=3,minpts=8):
        for r in country(name):
            if len(r)<minpts: continue
            X,Y=s(r[:,0],r[:,1]); c.new_path(); poly(c,list(zip(X,Y))); fill(c,col,True)
            if edge: stroke(c,edge,lw)
            else: c.new_path()
# ---------- tag / stamp ----------
def tag(c,x,y,rot,l1,l2,f=1.,sc=1.,col=C1,ink=G0):
    """luggage label hanging from (x,y)"""
    with at(c,x,y,sc,rot):
        c.move_to(0,0); c.line_to(0,64); stroke(c,C2,7)
        c.translate(0,60); c.scale(max(.03,abs(f)),1)
        poly(c,[(-120,60),(-66,0),(66,0),(120,60),(120,330),(-120,330)]); fill(c,col,True); stroke(c,ink,6); c.arc(0,34,15,0,7); fill(c,A1,True); stroke(c,ink,5)
        c.save(); poly(c,[(60,0),(66,0),(120,60),(120,330),(60,330)]); c.clip(); c.rectangle(0,0,200,340); fill(c,dots(al(C3,.7),12,.3)); c.restore(); c.new_path()
        text(c,J6,l1,0,120,min(34,204/J6.w(l1,1.,.08)),ink,.5,.08); c.move_to(-88,140); c.line_to(88,140); stroke(c,ink,4)
        if l2: z=min(104,190/ (LG.w(l2,1.) or 1)); text(c,LG,l2,0,262,z,ink,.5)
_noise=None
def stamp(c,x,y,s,rot,col,p=1.,sc=1.):
    """rubber stamp with worn ink"""
    global _noise
    if p<=0: return
    z=1+1.1*(1-out3(p)); w=LG.w(s,120,.04)+70; h=160; S,q=surf(w+20,h+20)
    rr(q,10+6,10+6,w-12,h-12,16); stroke(q,col,11); rr(q,10+20,10+20,w-40,h-40,8); stroke(q,col,4); text(q,LG,s,10+w/2,10+h/2+120*LG.cap/2,120,col,.5,.04)
    if _noise is None:
        r=np.random.default_rng(5); n=cv2.GaussianBlur(r.random((400,1400)).astype(np.float32),(0,0),2.2); n=(n-n.mean())/n.std(); m=np.clip((n+1.55)*2.2,0,1); _noise=(m*255).astype(np.uint8)
    a=np.frombuffer(S.get_data(),np.uint8).reshape(S.get_height(),S.get_stride()//4,4); m=_noise[:a.shape[0],:a.shape[1]]; a[...]=cv2.multiply(a,cv2.merge([m]*4),scale=1/255); S.mark_dirty()
    with at(c,x,y,sc*z,rot): c.set_source_surface(S,-S.get_width()/2,-S.get_height()/2); c.paint_with_alpha(out3(p*2))
# ---------- paper finish ----------
_paper=None
def paper():
    global _paper
    if _paper is None:
        r=np.random.default_rng(11); f=cv2.GaussianBlur(r.standard_normal((H,W)).astype(np.float32),(0,0),1.1); f/=f.std(); g=cv2.GaussianBlur(r.standard_normal((H//8+1,W//8+1)).astype(np.float32),(0,0),6); g=cv2.resize(g/g.std(),(W,H),interpolation=cv2.INTER_CUBIC)
        yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-W/2)/(W*.62),(yy-H/2)/(H*.72)); v=1-.17*np.clip(d-.55,0,1)**1.6
        m=np.clip((.968+f*.0085+g*.007)*v*255,0,255).astype(np.uint8); _paper=cv2.merge([m,m,m])
    return _paper
def finish(s):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(H,W,4); return cv2.multiply(cv2.cvtColor(a,cv2.COLOR_BGRA2BGR),paper(),scale=1/255)
