"""Naturalness of a voice take, about 1-5 (UTMOS22 strong, MIT). Trained mostly on English: good for comparing takes, not an absolute grade."""
import os,sys,glob,warnings
warnings.filterwarnings('ignore')
import torch,torchaudio,soundfile as sf
H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/tts/mos/code')
from speechmos.utmos22.strong.model import UTMOS22Strong
_m=UTMOS22Strong(); _m.load_state_dict(torch.load(H+'/tts/mos/utmos.pt',map_location='cpu',weights_only=True)); _m.eval()
def mos(x,sr):
    x=torchaudio.functional.resample(torch.as_tensor(x,dtype=torch.float32),sr,16000); x=x/x.abs().max()*.8
    with torch.no_grad(): return float(_m(x[None],16000)[0])
if __name__=='__main__':
    for f in sys.argv[1:]: print(f,round(mos(*sf.read(f)),2))
