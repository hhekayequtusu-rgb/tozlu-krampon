"""Render the film in parallel chunks, one encode, then join without re-encoding."""
import subprocess,sys,os,multiprocessing as mp,time
import os,importlib; F=importlib.import_module(os.environ.get("SHORT","short"))
FPS=30; NF=int(round(F.END*FPS)); OUT=sys.argv[1]; D=os.path.dirname(os.path.abspath(OUT)); 
def job(a):
    i,x,y=a; import cv2; cv2.setNumThreads(1); o=f'{D}/c{i:02d}.mp4'; tmp=f'{D}/c{i:02d}.part.mp4'
    p=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-vf','scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p','-c:v','libx264','-preset','faster','-crf','19','-profile:v','high','-g','60','-bf','2','-threads','1','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
    for f in range(x,y): p.stdin.write(F.frame(f/FPS).tobytes())
    p.stdin.close(); assert p.wait()==0; os.replace(tmp,o); return o
if __name__=='__main__':
    if len(sys.argv)>3: a,b=int(float(sys.argv[2])*FPS),int(float(sys.argv[3])*FPS); t=time.time(); o=job((99,a,b)); print(o,os.path.getsize(o)/1e6,'MB',round((b-a)/(time.time()-t),1),'fps'); sys.exit()
    cuts=[0]+[int(-(-t*FPS//1)) for t,_ in F.SHOTS[1:]]+[NF]; J=[]; x=0                          # chunks end on real cuts
    for c in cuts[1:]:
        if c-x>=60 or c==NF: J.append((len(J),x,c)); x=c
    t=time.time(); only=float(sys.argv[2]) if len(sys.argv)==3 else None      # one argument: redraw just the piece holding that second
    if only is not None: L=[job(j) if j[1]<=only*FPS<j[2] else f'{D}/c{j[0]:02d}.mp4' for j in J]
    else:
     with mp.get_context('fork').Pool(2) as P: L=P.map(job,J,chunksize=1)
    open(f'{D}/list.txt','w').write(''.join(f"file '{o}'\n" for o in L))
    subprocess.check_call(['ffmpeg','-y','-v','error','-f','concat','-safe','0','-i',f'{D}/list.txt','-i',f'{F.EP}/mix.wav','-map','0:v','-map','1:a','-c:v','copy','-c:a','aac','-b:a','224k','-shortest','-movflags','+faststart',OUT])
    print('done',round(time.time()-t),'s',NF,'frames',os.path.getsize(OUT)/1e6,'MB')
