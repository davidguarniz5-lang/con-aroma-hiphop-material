"""Instrumentos de PIPE: piano de fieltro, cuerdas, campanas, percusion suave y efectos. Todo sintetizado aqui, sin grabaciones de nadie."""
import sys,json,subprocess,numpy as np,soundfile as sf
from scipy.signal import fftconvolve,butter,sosfilt
D,O=sys.argv[1:3]; SR=48000; TL=json.load(open(f'{D}/timeline.json')); C=json.load(open(f'{D}/cues.json')); DUR=TL['dur']; N=int(DUR*SR)+SR; R=np.random.default_rng(7)
bus={k:np.zeros((N,2)) for k in ('piano','cuerdas','perc','fx')}; cache={}
def put(b,t,x,g=1.,pan=0.):
    i=int(t*SR); 
    if i<0 or i>=N: return
    if x.ndim==1: a=(pan+1)*np.pi/4; x=np.stack([x*np.cos(a),x*np.sin(a)],1)*1.2
    n=min(len(x),N-i); bus[b][i:i+n]+=x[:n]*g
f=lambda m: 440*2**((m-69)/12)
def filt(x,kind,hz,o=2): return sosfilt(butter(o,hz,kind,fs=SR,output='sos'),x,axis=0)
def piano(m,v,dur):
    k=(m,round(v,1),round(dur,1)); 
    if k in cache: return cache[k]
    f0=f(m); L=int((dur+1.1)*SR); t=np.arange(L)/SR; x=np.zeros(L); B=.00035*(f0/261)**1.3; T=5.2*(261/f0)**.55; sl=.62-.20*v
    for n in range(1,int(min(22,9500/f0))+1):
        fn=n*f0*np.sqrt(1+B*n*n); a=np.exp(-(n-1)*sl)*(.35+.65*abs(np.sin(np.pi*n/7.6)))*(1 if n>1 else .9); d=T/(1+.42*(n-1)); ph=R.uniform(0,6.28)
        for dt,w in ((-.35,.5),(.4,.5)): x+=a*w*np.sin(2*np.pi*fn*2**(dt/1200)*t+ph)*(.72*np.exp(-t*6.9/(d*.42))+.28*np.exp(-t*6.9/(d*1.35)))
    at=.004+.007*(1-v); x*=np.minimum(1,t/at)**.7*np.where(t<dur,1,np.exp(-(t-dur)/.22)); nz=R.normal(size=int(.05*SR)); nz=filt(nz,'low',420+300*v)*np.exp(-np.arange(len(nz))/SR/.011); x[:len(nz)]+=nz*.16*v
    x*=v**1.3*.5; cache[k]=x; return x
def P(t,m,v,dur=2.5): put('piano',max(0,t+R.normal(0,.007)),piano(m,min(1,max(.1,v+R.normal(0,.02))),dur),1,np.clip((m-62)/55,-.5,.5))
def cuerdas(t,notes,dur,g,att=1.1):
    L=int((dur+1.4)*SR); tt=np.arange(L)/SR; e=np.minimum(1,tt/att)**1.4*np.where(tt<dur,1,np.exp(-(tt-dur)/.55)); out=np.zeros((L,2))
    for m in notes:
        for k,(d,p) in enumerate(((-7,-.6),(-2,.3),(4,-.2),(8,.6))):
            fr=f(m)*2**(d/1200); ph=2*np.pi*np.cumsum(fr*(1+.0016*np.sin(2*np.pi*(4.6+.3*k)*tt+k*1.7)*np.minimum(1,tt/1.5)))/SR; s=sum(np.sin(n*ph+k*n)/n*np.exp(-(n*fr/1900)**2*.6) for n in range(1,9)); a=(p+1)*np.pi/4; out[:,0]+=s*np.cos(a); out[:,1]+=s*np.sin(a)
    put('cuerdas',t,out*e[:,None]*g*.035)
def campana(m,dur=1.6,v=1):
    t=np.arange(int(dur*SR))/SR; w=f(m); return v*.22*(np.sin(2*np.pi*w*t)*np.exp(-t*3.2/dur*1.6)+.32*np.sin(2*np.pi*w*2.76*t)*np.exp(-t*9/dur)+.12*np.sin(2*np.pi*w*5.4*t)*np.exp(-t*18/dur))*np.minimum(1,t/.003)
def pop(a=320,b=720,d=.11): t=np.arange(int(d*SR))/SR; return .5*np.sin(2*np.pi*np.cumsum(a*(b/a)**(t/d))/SR)*np.sin(np.pi*np.minimum(1,t/d))**.6*np.exp(-t/d*1.6)
def soplo(d,a,b,q=.5,sh=2.):
    n=int(d*SR); x=R.normal(size=(n,2)); t=np.linspace(0,1,n); out=np.zeros((n,2)); B=2400
    for i in range(0,n,B):
        c=a*(b/a)**(i/n); lo,hi=c*(1-q*.6),min(c*(1+q),SR*.45); s=max(0,i-1200); y=filt(x[s:i+B+600],'band',[lo,hi],1); w=np.hanning(len(y))[:,None]; out[s:s+len(y)]+=y*w
    return out*(np.sin(np.pi*t**(1/sh))**2)[:,None]*.6
def golpe(fr=78,d=.32,c=.25): t=np.arange(int(d*SR))/SR; x=np.sin(2*np.pi*np.cumsum(fr*(1+1.2*np.exp(-t/.02)))/SR)*np.exp(-t/(d*.3)); nz=filt(R.normal(size=len(t)),'low',900)*np.exp(-t/.02); return .8*x+c*nz
# ---- armonia: cada seccion se reparte exactamente entre dos momentos de la pelicula
Am,F_,Cc,G_,Em,Dm=(57,60,64),(53,57,60),(48,55,60,64),(55,59,62),(52,59,64),(50,57,62)
V={'Am9':([45,52],[59,60,64]),'Fmaj7':([41,48],[57,60,64]),'C':([48,55],[60,64,67]),'C/E':([40,52],[60,64,67]),'G':([43,50],[59,62,67]),'Gsus':([43,50],[60,62,67]),'Am':([45,52],[60,64,69]),'F':([41,48],[57,60,65]),'Fadd9':([41,48],[57,60,67]),'G/B':([47,55],[59,62,67]),'Em':([40,47],[59,64,67]),'Dm7':([38,50],[57,60,65]),'Cadd9':([36,48],[62,64,67])}
def arp(t0,t1,ch,v,st=0,den=2,pat=(0,2,3,4,3,2)):
    lo,hi=V[ch]; no=[lo[0],lo[1],*hi]; b=max(1,round((t1-t0)/.46)); s=(t1-t0)/b
    for i in range(b):
        if i==0: P(t0,no[0],v+.08,t1-t0+.4); continue
        if den==1 and i%2: continue
        P(t0+i*s,no[pat[(i+st)%len(pat)]],v-.06*(i%2)+.03*np.sin(i),max(.8,t1-t0-i*s+.35))
def sec(t0,t1,chs,v,den=2,cu=0,w=None):
    w=np.array(w or [1]*len(chs),float); T=t0+np.concatenate([[0],np.cumsum(w)/w.sum()])*(t1-t0)
    for k,ch in enumerate(chs):
        arp(T[k],T[k+1],ch,v,k,den); 
        if cu: lo,hi=V[ch]; cuerdas(T[k]-.15,[lo[1]]+hi,T[k+1]-T[k]+.2,cu)
    return T
mel=lambda L: [P(t,m,v,d) for t,m,v,d in L]
S=lambda t,x,g,p=0: put('fx',t,x,g,p)
def pizz(m,v=1): t=np.arange(int(.5*SR))/SR; w=f(m); return v*.34*sum(np.sin(2*np.pi*w*n*t)*np.exp(-t*(9+7*n))/n**1.1 for n in range(1,7))*np.minimum(1,t/.002)
def bajo(m,d,v=1): t=np.arange(int((d+.15)*SR))/SR; w=f(m); return v*.5*(np.sin(2*np.pi*w*t)+.35*np.sin(4*np.pi*w*t)+.12*np.sin(6*np.pi*w*t))*np.minimum(1,t/.012)*np.where(t<d,1,np.exp(-(t-d)/.04))*np.exp(-t*.9)
def bombo(v=1): return v*golpe(52,.34,.06)
def shaker(v=1,d=.06): n=int(d*SR); return v*.22*filt(R.normal(size=n),'high',5200)*np.hanning(2*n)[:n]**.5*np.exp(-np.arange(n)/SR/.03)
def chasquido(v=1): n=int(.12*SR); t=np.arange(n)/SR; return v*.5*filt(R.normal(size=n),'band',[1300,4200])*(np.exp(-t/.012)+.35*np.exp(-np.maximum(0,t-.018)/.02)*(t>.018))
def lapiz(d,v=1): n=int(d*SR); t=np.arange(n)/SR; e=np.abs(np.sin(2*np.pi*3.4*t+.7*np.sin(2*np.pi*1.3*t)))**1.6; return v*.5*filt(R.normal(size=n),'band',[2100,6800])*e*np.minimum(1,t/.02)*np.minimum(1,(d-t)/.03)
def tic(v=1,fr=1800): n=int(.03*SR); t=np.arange(n)/SR; return v*.4*np.sin(2*np.pi*fr*t)*np.exp(-t/.006)
def bip(fr,d,v=1): n=int(d*SR); return v*.16*np.sin(2*np.pi*fr*np.arange(n)/SR)*np.hanning(n)**.5
def riser(d,v=1): n=int(d*SR); t=np.linspace(0,1,n); x=soplo(d,300,5200,.5,3.)*(t**1.6)[:,None]; y=.10*np.sin(2*np.pi*np.cumsum(180*(4**t))/SR)*t**2.2; return v*(x+y[:,None])
def ambiente(t0,t1,v,lo=90,hi=900): n=int((t1-t0)*SR); x=filt(R.normal(size=(n,2)),'band',[lo,hi],1); e=np.minimum(1,np.arange(n)/SR/.5)*np.minimum(1,(n-np.arange(n))/SR/.6); put('fx',t0,x*e[:,None]*.05,v)
