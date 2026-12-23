from film import *
import film as F
def out(s,name,w=None):
    a=np.frombuffer(s.get_data(),np.uint8).reshape(s.get_height(),s.get_stride()//4,4)[:,:s.get_width(),:3].copy(); h,ww=a.shape[:2]
    r=np.random.default_rng(3); n=cv2.GaussianBlur(r.standard_normal((h,ww)).astype(np.float32),(0,0),1.1); n/=n.std(); m=np.clip((.975+n*.009)*255,0,255).astype(np.uint8); a=cv2.multiply(a,cv2.merge([m]*3),scale=1/255)
    if w: a=cv2.resize(a,(w,round(h*w/ww)),interpolation=cv2.INTER_AREA)
    cv2.imwrite(name,a); print(name,a.shape)
# avatar: the mark fills the circle that YouTube cuts
s,c=surf(1600,1600); bg(c,A1); c.rectangle(0,1140,1600,500); fill(c,G0); c.rectangle(0,800,1600,340); fill(c,dots(al(A2,.95),42,.33))
for px,py,pr in ((250,1100,150),(400,1060,112),(140,1030,92),(1330,1100,140),(1450,1030,104),(1220,1140,86)): c.new_path(); c.arc(px,py,pr,0,7); fill(c,al(C1,.92))
boot(c,196,1100,1.24); out(s,'out/logo.png',800)
# banner 2560x1440, everything that matters inside the centred 1546x423
s,c=surf(2560,1440); bg(c,G1); rays(c,1280,720,1900,22,.07,al(G2,.38)); c.rectangle(0,1070,2560,370); fill(c,G0); c.rectangle(0,1070,2560,370); fill(c,dots(al(G1,.8),26,.3)); c.move_to(0,1070); c.line_to(2560,1070); stroke(c,C1,8,0)
for i in range(20): ballq(c,64+i*128,1009,57,i*1.1)
hung(c,214,330,.50,.07,250); hung(c,2350,330,.50,-.07,250)
F.logo(c,760,700,200); text(c,LG,'TOZLU KRAMPON',1004,742,218,C1); text(c,J6,'Eski futbolcular, gerçek hikâyeler',1010,826,49,A1)
out(s,'out/kapak.png')
# thumbnail
s,c=surf(1920,1080); bg(c,A1); rays(c,1330,600,1700,18,.12,al(A2,.6)); c.rectangle(0,930,1920,150); fill(c,G1); c.move_to(0,930); c.line_to(1920,930); stroke(c,G0,10,0); c.arc(1330,560,455,0,7); fill(c,G1,True); stroke(c,C1,16); c.save(); c.arc(1330,560,447,0,7); c.clip(); c.rectangle(800,640,1100,500); fill(c,dots(al(G0,.9),24,.33)); c.restore(); c.new_path()
c.rectangle(0,930,1920,150); fill(c,G1); c.move_to(0,930); c.line_to(1920,930); stroke(c,G0,10,0)
boot(c,850,886,1.0); tag(c,1224,430,.07,'SAHİBİ','BAŞKASI',1,1.22)
w=470; z=w/LG.w('13',1); y=74+LG.cap*z; text(c,LG,'13',86,y,z,G0); z2=w/LG.w('GOL',1); k=min(z2,(896-y-34)/LG.cap); text(c,LG,'GOL',86,y+34+LG.cap*k,k,C1); print('gol',z2,k,y)
out(s,'out/kucuk-resim.png',1280)
