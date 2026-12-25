import os,importlib; F=importlib.import_module(os.environ.get("SHORT","film"))
import multiprocessing as mp, traceback
def w(r):
    bad=[]
    for f in range(*r):
        try: F.frame(f/30)
        except Exception as e: bad.append((round(f/30,3),repr(e)[:90],traceback.extract_tb(e.__traceback__)[-3:][0].lineno)); F._S=None
    return bad
if __name__=='__main__':
    n=int(round(F.END*30)); q=[(a,min(n,a+100)) for a in range(0,n,100)]
    with mp.get_context('fork').Pool(2) as P: B=[b for l in P.map(w,q) for b in l]
    print(len(B),B[:12])
