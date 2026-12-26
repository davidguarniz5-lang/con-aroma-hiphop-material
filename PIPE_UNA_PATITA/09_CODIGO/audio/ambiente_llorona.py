"""Capa de ambiente y efectos de "La Llorona": lugares que respiran, cosas que se mueven fuera de cuadro. Todo sintetizado."""
from instrumentos import *
from types import SimpleNamespace
c=SimpleNamespace(**C); pi2=2*np.pi
for k in ('amb','det','fondo'): bus[k]=np.zeros((N,2))   # lechos · detalles cercanos · detalles lejanos (mucha reverberacion)
A=lambda t,x,g,p=0: put('amb',t,x,g,p)
X=lambda t,x,g,p=0: put('det',t,x,g,p)
Z=lambda t,x,g,p=0: put('fondo',t,x,g,p)
rmsn=lambda x: x/(np.sqrt((x**2).mean())+1e-9)*.1
rn=lambda n: R.normal(size=n)
def orilla(n,a=.4,b=.4): t=np.arange(n)/SR; return np.clip(np.minimum(t/a,(n/SR-t)/b),0,1)
def lento(n,hz,lo=.4): k=max(4,int(n/SR*hz)+3); return np.interp(np.linspace(0,k-1,n),np.arange(k),lo+(1-lo)*R.random(k))
# ---- lechos
def rio(t0,t1,g):
    n=int((t1-t0)*SR); x=filt(rn((n,2)),'band',[180,900],1)*lento(n,1.2)[:,None]+.6*filt(rn((n,2)),'band',[900,3600],1)*lento(n,2.5)[:,None]
    for _ in range(int((t1-t0)*7)): # burbujeo: cada gota de la orilla
        d=int(R.uniform(.03,.11)*SR); q=np.arange(d)/SR; w=R.uniform(260,1100); y=np.sin(pi2*np.cumsum(w*(1+R.uniform(.2,1.1)*q*SR/d))/SR)*np.hanning(d)*R.uniform(.1,.5); i=R.integers(0,n-d); p=R.random(); x[i:i+d,0]+=y*p; x[i:i+d,1]+=y*(1-p)
    A(t0,rmsn(x)*orilla(n)[:,None],g)
def viento(t0,t1,g,f0=380,silba=.4,a=.4,b=.4):
    n=int((t1-t0)*SR); x=filt(rn((n,2)),'band',[70,420],1)*lento(n,.7)[:,None]; m=2400; e=lento(n,.8,.1); h=f0*(.8+.7*lento(n,.6,0)); o=np.zeros((n,2))
    for i in range(0,n,m): s=max(0,i-m//2); w=min(n,i+m+m//2)-s; q=h[i]; o[s:s+w]+=filt(rn((w,2)),'band',[q*.90,q*1.11],1)*np.hanning(w)[:,None]
    A(t0,(rmsn(x)+silba*rmsn(o)*(e**1.5)[:,None]*1.6)*orilla(n,a,b)[:,None],g)
def hojas(t0,t1,g): # ramas y hojas secas, a rafagas
    n=int((t1-t0)*SR); x=filt(rn((n,2)),'band',[1800,7500],1)*(lento(n,1.1,0)**2.2)[:,None]*(.5+.5*lento(n,28,0))[:,None]; A(t0,rmsn(x)*orilla(n)[:,None],g)
def noche(t0,t1,g,ranas=1): # grillos cerca y lejos, ranas en coro
    n=int((t1-t0)*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for w,r,p,v,tr in ((4050,2.3,.2,1,30),(4420,1.8,.8,.8,34),(3650,2.9,.55,.45,26),(4900,1.3,.95,.5,40),(4230,2.05,.05,.6,31)):
        e=(np.sin(pi2*r*t+w)>.05)*np.clip(np.sin(pi2*tr*t),0,1)**2*lento(n,.5,.5); y=np.sin(pi2*w*t)*e*v; o[:,0]+=y*(1-p); o[:,1]+=y*p
    o=rmsn(filt(o,'low',6500)); 
    if ranas:
        q=np.zeros((n,2))
        for _ in range(int((t1-t0)*2.2)): d=int(R.uniform(.12,.26)*SR); k=np.arange(d)/SR; w=R.uniform(280,620); y=sum(np.sin(pi2*w*h*k)/h for h in (1,2,3))*np.clip(np.sin(pi2*R.uniform(38,62)*k),0,1)*np.sin(np.pi*k*SR/d); i=R.integers(0,max(1,n-d)); p=R.random(); g0=R.uniform(.2,.8); q[i:i+d,0]+=y*p*g0; q[i:i+d,1]+=y*(1-p)*g0
        o=o+1.0*rmsn(q)
    e=orilla(n,.5,.02); A(t0,o*e[:,None],g)
def subgrave(t0,t1,g,w=36,a=1.,b=.4): n=int((t1-t0)*SR); t=np.arange(n)/SR; x=np.sin(pi2*w*t)*(.6+.4*np.sin(pi2*.21*t))+.6*np.sin(pi2*w*1.51*t+1)*(.5+.5*np.sin(pi2*.33*t))+(.30*np.sin(pi2*3*w*t)+.22*np.sin(pi2*5.03*w*t)+.12*np.sin(pi2*7.06*w*t))*(.6+.4*np.sin(pi2*.47*t)); A(t0,rmsn(x)*orilla(n,a,b),g)
# ---- criaturas y objetos
def buho(w=340): 
    o=np.zeros(int(2.0*SR))
    for q,d,k in ((0,.22,1),(.42,.16,.7),(.66,.62,1)): n=int(d*SR); t=np.arange(n)/SR; y=(np.sin(pi2*np.cumsum(w*k**.05*(1+.05*np.sin(np.pi*t/d)))/SR)+.18*np.sin(2*pi2*w*t))*np.sin(np.pi*t/d)**.7+.05*filt(rn(n),'band',[250,900]); i=int(q*SR); o[i:i+n]+=y
    return o*.5
def aullido(d=2.9,w=330): n=int(d*SR); u=np.linspace(0,1,n); h=w*np.interp(u,[0,.16,.55,.85,1],[.62,1.32,1.42,1.18,.8])*(1+.012*np.sin(pi2*5.2*u*d)); ph=pi2*np.cumsum(h)/SR; return sum(np.sin(k*ph)*a for k,a in ((1,1),(2,.5),(3,.28),(4,.1)))*np.interp(u,[0,.12,.7,1],[0,1,.8,0])*.35
def ladrido(w=330): n=int(.17*SR); t=np.arange(n)/SR; ph=np.cumsum(w*(1+.6*np.exp(-t/.03)-.8*t))/SR; return filt((2*(ph%1)-1)+.5*rn(n),'band',[380,1700],1)*np.minimum(1,t/.008)*np.exp(-t/.055)
def ladridos(t,g,p): [Z(t+q,ladrido(w),g*v,p) for q,w,v in ((0,330,1),(.24,345,.9),(.78,320,1),(1.02,335,.7),(1.24,350,.8))]
def crujido(d=.7,a=22,b=48,w=520): # madera: friccion a saltos
    n=int(d*SR); t=np.arange(n)/SR; ph=np.cumsum(np.interp(t,[0,d*.6,d],[a,b,a*.8])*(1+.15*lento(n,30,0)))/SR; imp=(np.diff(np.floor(ph),prepend=0)>0)*R.uniform(.5,1,n); y=sum(fftconvolve(imp,np.sin(pi2*w*k*np.arange(1800)/SR)*np.exp(-np.arange(1800)/SR/.006))[:n]*v for k,v in ((1,1),(1.9,.7),(3.3,.4))); return y*np.sin(np.pi*t/d)**.6*.35
def gota(w=1100): n=int(.06*SR); t=np.arange(n)/SR; return np.sin(pi2*np.cumsum(w*(1+14*t))/SR)*np.exp(-t/.016)*np.minimum(1,t/.002)*.5
def chapoteo(d=.7): n=int(d*SR); t=np.arange(n)/SR; x=filt(rn((n,2)),'band',[300,3800],1)*np.exp(-t/.16)[:,None]*np.minimum(1,t/.006)[:,None]; [x.__setitem__(slice(i,i+2880),x[i:i+2880]+(gota(R.uniform(400,1300))*.8)[:min(2880,n-i),None]) for i in R.integers(int(.08*SR),n-2900,9)]; return x*.9
def tela(d=1.,hz=10): n=int(d*SR); t=np.arange(n)/SR; return filt(rn((n,2)),'band',[160,1500],1)*(np.abs(np.sin(pi2*hz/2*t+2*np.sin(3*t)))**2.5*np.sin(np.pi*t/d))[:,None]*.9
def lumbre(t0,t1,g,p=.4): # el farol: llama y chispas
    n=int((t1-t0)*SR); x=filt(rn(n),'low',260)*lento(n,9,.2)*.9
    for i in R.integers(0,n-600,int((t1-t0)*11)): x[i:i+500]+=filt(rn(500),'high',1800)*np.exp(-np.arange(500)/R.uniform(30,120))*R.uniform(.3,1.3)
    X(t0,x*orilla(n,.1,.1),g,p)
def metal(t,g,p=.5,w=1650): n=int(.5*SR); k=np.arange(n)/SR; X(t,sum(np.sin(pi2*w*q*k+q)*np.exp(-k*r)*v for q,r,v in ((1,9,1),(1.48,13,.7),(2.37,18,.5),(3.1,26,.35)))*np.minimum(1,k/.001)*.3,g,p)
def susurro(d,seed): # voces sin garganta: solo aire con forma de palabras
    r=np.random.default_rng(seed); n=int(d*SR); o=np.zeros(n); i=0; V=((750,1250,2600),(480,1900,2650),(330,2250,3000),(500,900,2500),(350,760,2400))
    while i<n-3000:
        L=int(r.uniform(.09,.24)*SR); L=min(L,n-i); s=r.normal(size=L); q=V[r.integers(5)]; y=sum(filt(s,'band',[w*.88,w*1.12],1)*v for w,v in zip(q,(1,.8,.5)))+(.5*filt(s,'high',4800) if r.random()<.45 else 0); o[i:i+L]+=y*np.sin(np.pi*np.arange(L)/L)**.8*r.uniform(.6,1); i+=int(L*r.uniform(.8,1.25))
    return o*np.sin(np.pi*np.arange(n)/n)**.5
def coro(t,d,g): [X(t+q,susurro(d-q,s),g*.62,p) for q,s,p in ((0,3,-.95),(.11,8,.95),(.23,21,-.5),(.3,34,.5))]
def aliento(d=.5,entra=0,w=900): n=int(d*SR); t=np.arange(n)/SR; e=np.sin(np.pi*(t/d)**(1.5 if entra else .6))**1.4; return filt(rn(n),'band',[w*(.8 if entra else .55),w*(2.8 if entra else 2.)],1)*e
def jadeo(t0,t1,hz,g,p=0): 
    k=0; d=.5/hz
    while t0+k*d<t1: X(t0+k*d,aliento(d*1.05,k%2==0,1100),g*(.7 if k%2==0 else 1),p); k+=1
def reves(x,d): # algo que llega al reves: crece y se corta justo en el golpe
    n=int(d*SR); r=np.random.default_rng(5); h=np.stack([r.normal(size=n)*np.exp(-np.arange(n)/SR*4.6/d) for _ in (0,1)],1); y=np.stack([fftconvolve(x[:n],h[:,k])[:n] for k in (0,1)],1)[::-1]; y=filt(y,'band',[250,5200],1); return y/np.abs(y).max()*np.minimum(1,np.arange(n)/SR/.05)[:,None]
def paso_aire(t,d,g,a=300,b=2600,izq=1): # algo cruza de un oido al otro
    x=soplo(d,a,b,.5,1.3); u=np.linspace(0,1,len(x)); u=u if izq else 1-u; X(t,np.stack([x[:,0]*np.cos(u*np.pi/2),x[:,1]*np.sin(u*np.pi/2)],1)*1.4,g)
def montar(toma):
    lla=toma(3); lar=toma(0,0,4.2,-2,1.)
    # 0 · muelle
    rio(0,c.sali,.9); noche(.05,c.sali,.62); viento(0,c.sali,.8); lumbre(0,c.sali,.10); X(.0,reves(lla,.9)[::-1],.20); coro(.15,1.5,.42); Z(c.algo+.35,buho(),.9,-.7); X(c.tod+.4,crujido(.8),.55,-.4); Z(3.9,aullido(),.42,.8); [X(t,gota(w),.35,p) for t,w,p in ((1.2,900,-.6),(2.7,1200,.5),(4.4,800,.2))]; [metal(c.tod+.55+i*.17,.10,.5) for i in range(5)]
    # 1 · bosque
    viento(c.sali,c.y,1.0,460); hojas(c.sali,c.y,.55); noche(c.sali,c.y,.75,0); lumbre(c.sali,c.y,.13); [metal(c.sali+i*.952+.22,.20,.5,1500+90*(i%3)) for i in range(int((c.y-c.sali)/.952))]; Z(c.sali+.8,buho(310),.95,.75); X(c.sali+1.7,crujido(.9,14,34,300),.6,-.7); paso_aire(c.val+.2,.7,.34); Z(c.no+.05,buho(365),.7,-.8); [X(c.no-.35+i*.055,tela(.09,20),.30*(1-i/14),-.8+i*.13) for i in range(12)]
    # 2 · rio, hasta el silencio
    rio(c.y,c.callo,1.15); noche(c.y,c.callo,1.0); viento(c.y,c.callo,.7,320); [X(c.y+q,crujido(d,a,a*2,w),.60,p) for q,d,a,w,p in ((.25,.5,20,420,-.3),(1.05,.65,16,360,.3),(2.7,.8,12,300,-.5))]; lumbre(c.y,c.callo,.09); [X(t,gota(w),.5,p) for t,w,p in ((c.y+.6,950,-.7),(c.y+1.9,700,.6),(c.calla+.5,1100,-.2))]; X(c.oi1+.0,reves(lar,.7),.18)
    [X(c.callo+.45+i*.83,gota(820+130*i),.75,.5-.5*i) for i in range(4) if c.callo+.45+i*.83<c.yent]; subgrave(c.callo+.2,c.yent+.2,.8); jadeo(c.ranas+.55,c.yent-.1,1.3,.22)
    # 3 · aparece
    rio(c.yent,c.cuentan,.8); viento(c.yent,c.cuentan,1.1,260,.9); subgrave(c.yent,c.tit,1.3,33); coro(c.yent+.5,1.6,.55); X(c.vi-.9,reves(lar,.9),.42); [X(c.vi+i*.62,tela(.8,7),.45,0) for i in range(3)]; coro(c.vi+.35,1.4,.75); X(c.era-.75,reves(lla,.75),.55); paso_aire(c.era-.05,.6,.7,200,2200,0); X(c.ella+.2,chapoteo(),.6); X(c.tit-.55,reves(lla,.55),.75); X(c.tit,chapoteo(.9),1.0); [X(c.tit+.25+i*.5,tela(.9,9),.55) for i in range(4)]; Z(c.tit+.9,aullido(1.6,300),.35,-.6)
    # 4 · recuerdo
    rio(c.cuentan,c.desde,.75); hojas(c.cuentan,c.una,.28); [Z(c.cuentan+.3+q,campana(m,.5,.8),.30,p) for q,m,p in ((0,98,.6),(.12,101,.6),(.24,98,.6),(1.6,100,-.7),(1.74,103,-.7),(1.88,100,-.7))]; [X(c.hombre+.15+i*.85,chapoteo(.5),.20,.4) for i in range(3)]; X(c.hombre+.5,crujido(.7,15,30,350),.4,.3); viento(c.una,c.agua,1.2,300,.8); subgrave(c.una,c.agua,1.2,36,.8,.05); [X(c.una+.25+i*.75,crujido(.6,14+3*i,30+4*i,330),.65,(-1)**i*.5) for i in range(5)]; X(c.agua-.8,reves(lar,.8),.6); X(c.agua,chapoteo(1.1),1.1); subgrave(c.agua,c.desde,1.0,31); [X(c.llevo+q,gota(w),.7,p) for q,w,p in ((.3,600,-.4),(.55,900,-.3),(.82,560,.4),(1.05,850,.5),(1.4,700,0))]
    # 5 · se levanta y grita
    rio(c.desde,c.reac,1.0); viento(c.desde,c.reac,1.4,240,1.1); coro(c.desde+.6,1.5,.7); [X(c.desde+.3+i*.42,aliento(.34,i%2,700),.38,-.2) for i in range(3)]; [X(c.busca+i*.36,tela(.7,8+2*i),.6) for i in range(4)]; X(c.llanto-1.05,reves(lla,1.05),1.0); X(c.llanto,chapoteo(1.3),1.6); [X(c.llanto+.25+i*.27,chapoteo(.5),.55,(-1)**i*.8) for i in range(9)]; subgrave(c.llanto,c.reac,1.7,30,.02); hojas(c.llanto,c.reac,1.0); [X(c.llanto+.3+i*.55,tela(.9,12),.9) for i in range(6)]; [Z(c.llanto+1.3+i*.55,ladrido(300+20*i),.45,.8) for i in range(4)]
    # 6 · carrera
    X(c.reac,aliento(.45,1,1300),.9); jadeo(c.reac+.5,c.llegue,2.6,.42,.1); viento(c.reac,c.llegue,1.5,560,1.); hojas(c.corri,c.llegue,1.2); [X(c.corri+.2+i*.385,tela(.28,16),.5,-.1) for i in range(int((c.llegue-c.corri)/.385))]; [paso_aire(c.corri+q,.42,.75,350,3200,k) for q,k in ((.35,1),(1.15,0),(2.0,1),(2.75,0),(3.6,1),(4.4,0),(5.1,1))]; [metal(c.corri+i*.385,.30,.6,1550+70*(i%4)) for i in range(int((c.llegue-c.corri)/.385))]; [X(c.corri+q,crujido(.5,30,60,480),.6,p) for q,p in ((.9,-.8),(2.5,.8),(4.1,-.6))]; subgrave(c.eso,c.llegue,1.3,34); X(c.llegue-.7,reves(lla,.7),.6)
    # 7 · pueblo: lo que suena esta lejos o no deberia sonar
    viento(c.llegue,c.apaga,1.0,520,1.2); subgrave(c.pero,c.apaga,1.0,38,1.5,.02); lumbre(c.llegue,c.apaga,.12); ladridos(c.llegue+.8,.55,-.8); [Z(c.llegue+.35+i*1.95,campana(45,4.5,1.5)+.0,.55,.1) for i in range(3)]; [X(q,crujido(.7,18,40,620),.45,p) for q,p in ((c.oi+.2,.8),(c.pense-.3,-.8),(c.cerca-.3,.7),(c.y2-.1,-.7))]; [X(c.llegue+.5+i*.9,gota(1000-60*i),.45,(-1)**i*.6) for i in range(12) if c.llegue+.5+i*.9<c.apaga]; jadeo(c.oi-.5,c.pense-.2,1.7,.25); X(c.salve+.75,aliento(.7,0,800),.45); Z(c.pero+.3,aullido(2.6,300),.40,.8); coro(c.estal+.2,1.2,.35)
    for i in range(9): q=c.estal+(c.apaga-c.estal)*i/8; X(q,np.sign(np.sin(pi2*100*np.arange(3400)/SR))*np.exp(-np.arange(3400)/SR/.02)*.25,.35,(-1)**i*.7)   # cada ventana: zumbido y se va
    X(c.apaga,golpe(44,.9,.1),.7); X(c.apaga+.02,soplo(.5,2400,300),.6)
    # 8 · detras
    viento(c.apaga+.2,c.grito,.55,210,.8); subgrave(c.apaga+.1,c.grito,1.1,29,1.2,.02); [X(c.mira+.1+i*.75,gota(700-60*i),.55,.7-.5*i) for i in range(3)]; coro(c.mira+.2,c.esta-c.mira-.1,.45); [X(q,crujido(.45,12,26,280),.5,.85) for q in (c.mira+.05,c.mira+.75)]; X(c.deti+.05,aliento(.6,1,650),.75,.9); X(c.grito-.55,reves(lla,.55),1.0); X(c.grito,chapoteo(.5),.8)
    # 9 · despues
    n0=c.negro+.35; subgrave(n0,c.vuelve,.7,32); X(c.negro+.85,aliento(.6,1,600),.28,-.6); X(c.negro+1.65,aliento(.7,0,500),.28,.6)
    rio(c.vuelve-.1,c.end,.8); noche(c.vuelve-.1,c.end-.02,.62); viento(c.vuelve,c.end,.6); lumbre(c.vuelve,c.end,.10); Z(c.si+1.5,buho(),.6,-.7); X(c.ayuda-.05,pop(300,700,.14),.5); X(c.end-.9,reves(lla,.88),.16); [X(t,gota(w),.35,p) for t,w,p in ((c.vuelve+1.3,900,-.5),(c.ayuda+.9,1150,.5))]
