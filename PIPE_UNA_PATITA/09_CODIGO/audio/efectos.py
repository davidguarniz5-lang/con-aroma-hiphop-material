"""Instrumentos y efectos compartidos por las partituras (video 4 en adelante). Todo sintetizado."""
from instrumentos import *
from scipy.signal import lfilter
from types import SimpleNamespace
c=SimpleNamespace(**C); pi2=2*np.pi
for k in ('guit','tromp','amb','det','golpes'): bus[k]=np.zeros((N,2))
# ---------- instrumentos nuevos
_g={}
def guit(m,d=1.6,v=1.): # cuerda pulsada de nailon
    k=(m,round(d,1))
    if k not in _g:
        n=int((d+.3)*SR); p=SR/f(m)-.5; i=int(p); q=p-i; r=np.random.default_rng(m); x=np.zeros(n); e=filt(r.normal(size=i+2),'low',3800); x[:i+2]=e-e.mean(); w=np.convolve([.5,.5],[1-q,q]); a=np.zeros(i+3); a[0]=1; a[i:i+3]-=.9965*w; y=lfilter([1.],a,x); y=filt(y,'high',70); t=np.arange(n)/SR; y*=np.where(t<d,1,np.exp(-(t-d)/.06)); _g[k]=y/np.abs(y).max()*.5
    return _g[k]*v
def GU(t,m,v=.6,d=1.6,p=.15): put('guit',t,guit(m,d),v,p)
def rasgueo(t,ns,v=.5,d=1.6,paso=.016): [GU(t+i*paso,m,v*(1-.05*i),d,-.2+.1*i) for i,m in enumerate(ns)]
def tromp(t,m,d,v=.5,p=.25,sord=0): # trompeta lejana
    n=int((d+.2)*SR); k=np.arange(n)/SR; e=np.minimum(1,k/.045)**.8*np.where(k<d,1,np.exp(-(k-d)/.05))*(.82+.18*np.exp(-k/.12)); fr=f(m)*(1-.02*np.exp(-k/.025))*(1+.0055*np.sin(pi2*5.4*k)*np.clip((k-.22)/.3,0,1)); ph=pi2*np.cumsum(fr)/SR; br=(3.2 if sord else 5.)*(.5+.5*e); put('tromp',t,sum(np.sin(h*ph)*np.exp(-(h-1)/br)/h**.35 for h in range(1,14))*e*.16,v,p)
def latido(t,v=1.): put('perc',t,golpe(46,.30,.03),.9*v); put('perc',t+.17,golpe(40,.30,.02),.6*v)
def tom(t,m=43,v=1.,p=0): n=int(.45*SR); k=np.arange(n)/SR; put('perc',t,(np.sin(pi2*np.cumsum(f(m)*(1+.7*np.exp(-k/.03)))/SR)*np.exp(-k/.11)+.22*filt(R.normal(size=n),'low',1800)*np.exp(-k/.018))*.7,v,p)
def pulso(t,m,v=1.,d=.20): n=int(d*SR); k=np.arange(n)/SR; w=f(m); put('perc',t,sum(np.sin(pi2*w*h*k+h)/h*np.exp(-(h-1)*.35) for h in range(1,9))*np.minimum(1,k/.006)*np.exp(-k/.075)*.30,v,0)   # violonchelo corto
def dron(t0,t1,ns,v,att=1.2):
    n=int((t1-t0+1.)*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for k,m in enumerate(ns):
        for d,p in ((-8,-.7),(8,.7),(0,0)): ph=pi2*f(m)*2**(d/1200)*t; s=np.sin(ph)+.42*np.sin(2*ph+k)+.25*np.sin(3*ph)+.12*np.sin(5*ph); o[:,0]+=s*(1-p)/2; o[:,1]+=s*(1+p)/2
    put('cuerdas',t0,o*(np.minimum(1,t/att)*np.where(t<t1-t0,1,np.exp(-(t-t1+t0)/.28)))[:,None],.045*v)
# ---------- efectos
A=lambda t,x,g,p=0: put('amb',t,x,g,p)
X=lambda t,x,g,p=0: put('det',t,x,g,p)
GG=lambda t,x,g,p=0: put('golpes',t,x,g,p)
rms_=lambda x: x/(np.sqrt((x**2).mean())+1e-9)*.1
rn=lambda n: R.normal(size=n)
def orilla(n,a=.4,b=.4): t=np.arange(n)/SR; return np.clip(np.minimum(t/a,(n/SR-t)/b),0,1)
def lento(n,hz,lo=.4): k=max(4,int(n/SR*hz)+3); return np.interp(np.linspace(0,k-1,n),np.arange(k),lo+(1-lo)*R.random(k))
def brisa(t0,t1,g,lo=140,hi=620): n=int((t1-t0)*SR); A(t0,rms_(filt(rn((n,2)),'band',[lo,hi],1)*lento(n,.7)[:,None])*orilla(n)[:,None],g)
def grillos(t0,t1,g): n=int((t1-t0)*SR); t=np.arange(n)/SR; o=np.zeros((n,2)); [o.__setitem__((slice(None),j),o[:,j]+np.sin(pi2*w*t)*(np.sin(pi2*r*t+w)>.05)*np.clip(np.sin(pi2*30*t),0,1)**2*q) for j,w,r,q in ((0,4050,2.3,1),(1,4420,1.8,.8),(0,3700,2.7,.4),(1,4900,1.3,.4))]; A(t0,rms_(o)*orilla(n)[:,None],g)
def pajaro(t,g,p,b=2600): [X(t+q,np.sin(pi2*np.cumsum((b+w*np.sin(np.pi*np.arange(int(d*SR))/int(d*SR))))/SR)*np.hanning(int(d*SR))*.3,g,p) for q,d,w in ((0,.07,700),(.10,.09,1100),(.24,.06,500),(.33,.12,1300))]
def subgrave(t0,t1,g,w=38,a=.8,b=.3): n=int((t1-t0)*SR); t=np.arange(n)/SR; A(t0,rms_(np.sin(pi2*w*t)*(.7+.3*np.sin(pi2*.3*t))+.5*np.sin(pi2*2.01*w*t)+.22*np.sin(pi2*3.03*w*t))*orilla(n,a,b),g)
def metal(t,g,p=0,w=1650,d=.5): n=int(d*SR); k=np.arange(n)/SR; X(t,sum(np.sin(pi2*w*q*k+q)*np.exp(-k*r)*v for q,r,v in ((1,9,1),(1.48,13,.7),(2.37,18,.5),(3.1,26,.35)))*np.minimum(1,k/.001)*.3,g,p)
def reja(t,g): # hierro pesado que se cierra
    n=int(1.6*SR); k=np.arange(n)/SR; x=sum(np.sin(pi2*w*k+w)*np.exp(-k*r)*v for w,r,v in ((118,4,1),(203,5,.8),(331,6,.7),(547,8,.55),(911,11,.4),(1490,16,.3),(2230,24,.2)))+.8*filt(rn(n),'band',[300,3500])*np.exp(-k/.02); GG(t,x*.42,g); GG(t,golpe(48,.8,.2),1.1*g)
def estalla(t,g,w=44): n=int(1.3*SR); k=np.arange(n)/SR; GG(t,golpe(w,1.2,.12),1.2*g); GG(t,(filt(rn((n,2)),'low',420)*3.2*np.exp(-k/.22)[:,None]+filt(rn((n,2)),'band',[500,2800])*np.exp(-k/.05)[:,None])*.32*np.minimum(1,k/.002)[:,None],g)
def grieta(t,g): [X(t+q,filt(rn(int(.10*SR)),'band',[380,3200])*np.exp(-np.arange(int(.10*SR))/SR/.012)*(1.2-.1*i),g,(-1)**i*.5) for i,q in enumerate((0,.035,.06,.10,.17,.21,.30))]
def piedra(t,d,g): n=int(d*SR); k=np.arange(n)/SR; x=filt(rn((n,2)),'band',[110,900],1)*(.45+.55*np.abs(np.sin(pi2*11*k+2*np.sin(9*k))))[:,None]; X(t,rms_(x)*orilla(n,.06,.08)[:,None]*1.8,g)
def gota(w=1100): n=int(.06*SR); t=np.arange(n)/SR; return np.sin(pi2*np.cumsum(w*(1+14*t))/SR)*np.exp(-t/.016)*np.minimum(1,t/.002)*.5
def moneda(t,g,p): metal(t,g,p,R.uniform(3000,5200),.35)
def aviso(t,g): [X(t+q,campana(m,.45,1.),g,.2) for q,m in ((0,88),(.075,93))]
def cruza(t,d,g,a=300,b=2600): x=soplo(d,a,b,.5,1.3); u=np.linspace(0,1,len(x)); X(t,np.stack([x[:,0]*np.cos(u*np.pi/2),x[:,1]*np.sin(u*np.pi/2)],1)*1.4,g)
def aire(t,d,g,a=2600,b=400): X(t,soplo(d,a,b,.6,1.2),g)
def crece(t1,d,g): X(t1-d,riser(d,1.),g)
rejilla=lambda a,b,s: (lambda n: [a+i*(b-a)/n for i in range(n)])(max(1,round((b-a)/s)))
# ---------- video 4: suspenso
def respira(t,d,g,sale=0,p=0): # una respiracion cercana
    n=int(d*SR); k=np.linspace(0,1,n); e=np.sin(np.pi*k**(.62 if sale else 1.35))**1.5; x=filt(rn(n),'band',[420,1900] if sale else [900,3200])*1.2+filt(rn(n),'band',[250,700])*(1.5 if sale else .5); X(t,rms_(x)*e*3.,g,p)
def trueno(t,g,d=3.2): n=int(d*SR); k=np.arange(n)/SR; x=filt(rn((n,2)),'low',150,2)*lento(n,7,.25)[:,None]*np.exp(-k/1.05)[:,None]*np.minimum(1,k/.03)[:,None]; GG(t,rms_(x)*5.,g); GG(t,rms_(filt(rn((n,2)),'band',[200,1100]))*np.exp(-k/.16)[:,None]*3.,.35*g)
def lluvia(t0,t1,g,dens=26,vid=0): # gotas sueltas, sin manto de ruido encima de la voz
    m=int((t1-t0)*dens); [A(t0+(t1-t0)*q,gota(w)*np.exp(-np.arange(int(.06*SR))/SR/.02),g*v,p) for q,w,v,p in zip(R.random(m),R.uniform(700,1500,m) if vid else R.uniform(1300,4200,m),R.uniform(.15,1,m)**2,R.uniform(-.9,.9,m))]
def sirena(t0,t1,g,p=.5): n=int((t1-t0)*SR); k=np.arange(n)/SR; w=690+170*np.sin(pi2*.42*k); X(t0,filt(np.sin(pi2*np.cumsum(w)/SR)+.3*np.sin(pi2*2*np.cumsum(w)/SR),'band',[400,1500],1)*orilla(n,.5,.5)*.12,g,p)
def zumba(t0,t1,g,w=120): n=int((t1-t0)*SR); k=np.arange(n)/SR; A(t0,rms_(sum(np.sin(pi2*w*h*k)/h for h in (1,2,3,5)))*(.8+.2*np.sin(pi2*7*k))*orilla(n,.2,.1),g)
def ficha(t,g,p,w=1150): n=int(.16*SR); k=np.arange(n)/SR; GG(t,(sum(np.sin(pi2*w*q*k)*np.exp(-k*r)*v for q,r,v in ((1,42,1),(1.63,60,.7),(2.71,90,.45)))+.5*filt(rn(n),'band',[1200,6000])*np.exp(-k/.004))*.5,g,p)
def obtur(t,g,p): [X(t+q,filt(rn(int(.03*SR)),'band',[1800,7000])*np.exp(-np.arange(int(.03*SR))/SR/.005)*1.1,g*v,p) for q,v in ((0,1),(.055,.7))]; n=int(.5*SR); k=np.arange(n)/SR; X(t,np.sin(pi2*np.cumsum(5200*np.exp(-k*1.2))/SR)*np.exp(-k/.18)*.03,g,p)
def cortina(t0,t1,g): # cortina metalica que baja
    q=np.cumsum(np.linspace(.105,.032,60)); q=t0+q[q<t1-t0]; [metal(t,g*(.45+.55*R.random()),-.5+.1*R.random(),R.uniform(620,1250),.16) for t in q]; reja(t1,g*.9)
def cello(t0,m,d,g,att=.35): n=int((d+.6)*SR); k=np.arange(n)/SR; ph=pi2*np.cumsum(f(m)*(1+.004*np.sin(pi2*5.1*k)*np.clip(k-.4,0,1)))/SR; put('cuerdas',t0,sum(np.sin(h*ph)*np.exp(-(h-1)*.42) for h in range(1,11))*np.minimum(1,k/att)*np.where(k<d,1,np.exp(-(k-d)/.22))*.10,g,-.1)
def agudo(t0,t1,m,g): # cuerdas altas que tiemblan
    n=int((t1-t0)*SR); k=np.arange(n)/SR; o=np.zeros((n,2))
    for j,(d,p) in enumerate(((-9,0),(7,1),(3,0),(-4,1))): ph=pi2*f(m)*2**(d/1200)*k; o[:,p]+=(np.sin(ph)+.3*np.sin(2*ph))*(.7+.3*np.sin(pi2*(9+j)*k+j))
    put('cuerdas',t0,o*(np.linspace(0,1,n)**1.7*np.minimum(1,(n-np.arange(n))/SR/.04))[:,None]*.05,g)
