"""Alineacion por letra (MMS) -> tiempos de palabra y de letra para los labios."""
import sys,json,torch,torchaudio,re,unicodedata,numpy as np,soundfile as sf
from transformers import AutoModelForCTC, AutoTokenizer
import torchaudio.functional as AF
ID='MahmoudAshraf/mms-300m-1130-forced-aligner'
_m=None
def model():
    global _m
    if _m is None: _m=(AutoModelForCTC.from_pretrained(ID).eval(),AutoTokenizer.from_pretrained(ID))
    return _m
def norm(w):
    w=w.lower(); w=re.sub(r'\b18\b','dieciocho',w); w=re.sub(r'\b31\b','treintaiuno',w).replace('squishy','scuishi').replace('heist','jaist').replace('iphone','aifon').replace('ñ','n'); w=unicodedata.normalize('NFD',w); return re.sub('[^a-z]','',''.join(c for c in w if not unicodedata.combining(c)))
def align(wav,text):
    m,tok=model(); x,sr=sf.read(wav,dtype='float32'); x=x if x.ndim==1 else x.mean(1); x=torchaudio.functional.resample(torch.tensor(x),sr,16000)
    words=text.split(); N=[norm(w) for w in words]; V=tok.get_vocab(); ids=[];own=[]
    for i,w in enumerate(N):
        for c in w: ids.append(V[c]); own.append((i,c))
    with torch.inference_mode(): lp=torch.log_softmax(m((x[None]-x.mean())/(x.std()+1e-6)).logits.float(),-1)
    a,sc=AF.forced_align(lp,torch.tensor([ids]),blank=V.get('<blank>',0)); sp=AF.merge_tokens(a[0],sc[0].exp(),blank=V.get('<blank>',0)); r=len(x)/16000/lp.shape[1]
    ch=[dict(c=own[k][1],w=own[k][0],t=round(s.start*r,3),e=round(s.end*r,3),p=round(float(s.score),2)) for k,s in enumerate(sp)]
    W=[]
    for i,w in enumerate(words):
        cs=[c for c in ch if c['w']==i]
        if cs: W.append(dict(w=w,t=cs[0]['t'],e=cs[-1]['e'],p=round(float(np.mean([c['p'] for c in cs])),2)))
    return W,ch
if __name__=='__main__':
    W,ch=align(sys.argv[1],sys.argv[2]); print(json.dumps(W,ensure_ascii=False))
