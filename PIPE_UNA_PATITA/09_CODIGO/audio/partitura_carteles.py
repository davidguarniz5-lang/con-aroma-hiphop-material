"""Partitura y efectos del video 3 (Mexico bajo el poder de los carteles). Musica original: guitarra, trompeta, cuerdas, piano y percusion, todo sintetizado aqui.
Cada golpe nace de los mismos tiempos que la imagen (cues.json). uso: partitura_carteles.py <datos> <salida>"""
import sys; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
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
# ================= 1 · parece una pelicula (0-4,4)
for i,t in enumerate(rejilla(0,c.pero+.02,.291)): put('perc',t,bombo(.9) if i%2==0 else chasquido(.7),1); put('perc',t,bajo([45,45,52,50][i%4],.22,.8),1); put('perc',t+.145,shaker(.9),1,.3)
rasgueo(0,[57,60,64,69],.75,.5); rasgueo(.87,[57,60,64,69],.6,.4); rasgueo(1.455,[53,57,60,65],.65,.5); tromp(.02,69,.24,.62); tromp(.29,72,.22,.60); tromp(.58,76,.62,.70); tromp(1.455,77,.26,.5); tromp(1.75,76,.5,.55); GG(0,golpe(50,.8,.1),.8); [moneda(q,.10,p) for q,p in ((.12,-.5),(.5,.6),(.95,-.3),(1.4,.5),(1.9,-.6))]
n=int(.42*SR); x=np.sin(pi2*np.cumsum(np.linspace(520,60,n))/SR)*np.linspace(1,0,n)**.6*.22; X(c.pero+.02,x,.75)   # la musica se frena de golpe
estalla(c.pero+.60,.75); [moneda(c.pero+.30+i*.052+.02*R.random(),.20*(1-i/16),(-1)**i*.7*R.random()) for i in range(14)]; GG(c.pero+.78,golpe(60,.5,.3),.7); dron(c.pero+.5,c.como,[33,45,46],1.0,.5); GG(c.fic,golpe(38,1.4,.05),.8); subgrave(c.pero+.5,c.como,.9)
# ================= 2 · la pregunta y el titulo (4,4-9,3)
G2=rejilla(c.como,c.poder,.263); [pulso(t,[33,33,45,33,40,33,45,44][i%8],.65+.03*i) for i,t in enumerate(G2)]; [put('perc',t,tic(.5,2100),1,.4) for t in G2[1::2]]; [X(c.como+.35+i*.22,campana([69,72,76,77,81,84,88][i],1.0,.8),.24,-.6+.2*i) for i in range(7)]; dron(c.como,c.poder,[33,45,52],.8,.6); crece(c.poder,.9,.42)
estalla(c.poder+.02,1.0); dron(c.poder,c.todo-.1,[28,33,45,48,52],1.5,.05); tromp(c.poder+.9,64,.40,.42); tromp(c.poder+1.35,69,.75,.46); [tom(c.poder+q,m,.55,p) for q,m,p in ((.78,45,-.3),(1.05,43,.3),(1.32,40,0),(1.85,40,0))]
# ================= 3 · la sierra: calido (9,3-14,3)
G3=rejilla(c.todo,c.ycon,.62); CH=[[45,57,60,64],[45,57,60,64],[41,57,60,65],[41,57,60,65],[48,55,60,64],[48,55,60,64],[43,55,59,62],[43,55,59,62]]
for i,t in enumerate(G3): q=CH[i%8]; GU(t,q[0],.75,1.3,-.1); [GU(t+.155*(j+1),q[1+j],.42,.9,.1*j) for j in range(3)]
cuerdas(c.todo-.1,[57,60,64],2.4,.55,.8); cuerdas(c.todo+2.4,[55,60,64],2.4,.6,.6); tromp(c.todo+.1,76,.42,.26,.5,1); tromp(c.todo+3.35,72,.3,.22,.5,1); brisa(c.todo,c.ycon,.42); [pajaro(c.todo+q,.34,p,b) for q,p,b in ((.15,-.7,2500),(1.5,.6,2900),(3.0,-.4,2700),(4.1,.7,3000))]; grillos(c.todo,c.ycon,.10)
# la gorra tapa el sobre
gor=c.ycon-.1+.8*(c.corr+.55-c.ycon); dron(c.ycon,c.ochenta,[33,45,46],1.1,.25); aire(gor-.42,.42,.30,1600,300); GG(gor,golpe(72,.45,.35),1.0); GG(gor,golpe(40,1.0,.05),.7); pulso(c.ycon,33,1.)
# ================= 4 · el muro (16-21,8)
G4=rejilla(c.ochenta,c.arr-.05,.262); [put('perc',t,pizz([33,40,45,44,33,40,43,40][i%8],1.),.95,-.1) for i,t in enumerate(G4)]; [put('perc',t,tic(.55,1500+300*(i%2)),1,.35) for i,t in enumerate(G4) if i%2]; [put('perc',t,shaker(.5),1,-.4) for t in G4[2::4]]; dron(c.ochenta,c.arr,[33,45,52],.65,1.)
nh=6; hh=[c.unio-.15+(c.felix+.1-c.unio+.15)*(i+.5)/nh for i in range(nh)]; [(X(t,soplo(.16,900,3400,.5,1.2),.20,(-1)**i*.6),put('perc',t+.10,pizz([57,60,64,65,69,72][i],.8),.7,(-1)**i*.4)) for i,t in enumerate(hh)]; tromp(c.felix+.05,64,.9,.30,.4,1); GG(c.felix,golpe(44,.9,.05),.6)
GG(c.arr+.08,golpe(96,.30,.7),1.15); GG(c.arr+.08,golpe(46,.8,.1),.9); [X(c.arr+.18+i*.03,guit(76-3*i,.22)*np.linspace(1,0,len(guit(76-3*i,.22))),.42,(-1)**i*.6) for i in range(5)]
# ================= 5 · el imperio se rompe (21,8-24,5)
crece(c.rompio,.85,.50); dron(c.su,c.rompio,[33,34,45],1.1,.7); estalla(c.rompio,1.25,40); grieta(c.rompio+.02,.85); grieta(c.pedazos,.55); GG(c.pedazos,golpe(50,.6,.2),.7); dron(c.rompio,c.ahi,[28,33,45,46],1.5,.05)
# ================= 6 · nacen los carteles: percusion que empuja (24,5-39,2)
def marcha(a,b,base,v,llena=0):
    q=rejilla(a,b,.25)
    for i,t in enumerate(q):
        pulso(t,base+[0,0,12,0,7,0,12,10][i%8],.62*v); 
        if i%8 in (0,3,6): tom(t,40,.80*v,0)
        if i%8==4: put('perc',t,chasquido(.8*v),1,.1); tom(t,47,.45*v,-.2)
        if llena: put('perc',t,shaker(.8*v),1,.35 if i%2 else -.35); tom(t+.125,45+i%3,.28*v,(-1)**i*.5)
    dron(a,b,[base-12+12*(base<40),base+12,base+19],.55*v,.15)
marcha(c.ahi,c.golfo0,33,.85); marcha(c.golfo0,c.desin,38,.95); marcha(c.desin,c.cada,36,1.,1); marcha(c.cada,c.guerra,33,1.15,1)
for t,m,g in ((c.tij,69,.8),(c.jua,72,.85),(c.sin,76,1.),(c.golfo,65,.85),(c.zetas,68,1.),(c.sin2,69,.7),(c.blo,72,.9),(c.jal,79,1.)): GG(t,golpe(52,.55,.18),.85*g); X(t,campana(m,1.2,1.),.30*g); rasgueo(t,[m-24,m-12,m-5,m],.42*g,.9)
cruza(c.trai-.26,.30,.45); estalla(c.trai+.06,1.1); grieta(c.trai+.06,.6); crece(c.guerra,1.0,.45); estalla(c.guerra,1.3,38); grieta(c.guerra+.05,.6); GG(c.guerra+.35,golpe(44,.7,.2),.9); [tom(c.guerra+q,40+k%3,.8*(1-.1*k),(-1)**k*.4) for k,q in enumerate((.16,.32,.48,.62,.74,.84))]; dron(c.guerra,c.famoso,[28,33,45,46],1.3,.05)
# ================= 7 · la ducha y el tunel (39,2-45,1)
[X(c.famoso+.12+i*.41,gota(900+170*(i%3)),.65,(-1)**i*.35) for i in range(int((c.por-c.famoso)/.41))]; n=int((c.por-c.famoso)*SR); A(c.famoso,rms_(filt(rn((n,2)),'band',[1500,6000],1))*orilla(n,.2,.1)[:,None],.16)
G7=rejilla(c.famoso,c.por,.36); [put('perc',t,pizz([45,48,52,48,44,47,51,47][i%8],1.),.85,(-1)**i*.2) for i,t in enumerate(G7)]; dron(c.famoso,c.por,[33,45],.5,.6); X(c.escapo,campana(81,.8,.7),.18,.4)
piedra(c.por,.60,.62); GG(c.por+.60,golpe(66,.35,.4),.6); X(c.ducha-.08,pop(240,820,.16),.75); cruza(c.tun0-.05,.62,.62,2600,180); GG(c.tun0+.52,golpe(50,.7,.15),.8)
t0=c.tun0+.55; n=int((c.hoyc-t0)*SR); k=np.arange(n)/SR; ph=np.cumsum(26+5*k)/SR; mo=(np.exp(-((ph%1)*6))*np.sin(pi2*92*k)+.5*np.exp(-((ph%1)*9))*np.sin(pi2*184*k)); A(t0,rms_(mo)*orilla(n,.12,.06),.75); [(metal(t0+i*.21,.13,(-1)**i*.5,1250),metal(t0+i*.21+.05,.09,(-1)**i*.5,1400)) for i in range(int((c.hoyc-t0)/.21))]
for i,t in enumerate(rejilla(t0,c.hoyc,.158)): put('perc',t,shaker(1.),1,(-1)**i*.4); pulso(t,[33,33,45,33][i%4],.75,.14); (tom(t,42,.8) if i%4==0 else None)
rasgueo(t0,[57,60,64,69],.5,.4); tromp(c.km+.45,69,.16,.40); tromp(c.km+.62,72,.16,.42); tromp(c.km+.79,76,.30,.46)
# la celda
dron(c.hoyc,c.y9,[28,33,40],1.2,.2); piedra(c.hoyc+.15,c.cadena-c.hoyc-.17,.38); reja(c.cadena,1.0); X(c.perp+.35,campana(57,2.2,1.),.26); subgrave(c.hoyc,c.y9,.8,36)
# ================= 8 · el telefono-trampa (47,5-52,2)
G8=rejilla(c.y9,c.trampa,.205); [put('perc',t,pizz([69,72,76,72,68,71,76,71][i%8],.55),.7,(-1)**i*.45) for i,t in enumerate(G8)]; [pulso(t,33,.6) for t in G8[::2]]; dron(c.y9,c.trampa,[33,45],.6,.5); [aviso(t,.75) for t in (c.cabe+.06,c.buen,c.casa,c.sin_)]; crece(c.trampa,.6,.38)
reja(c.trampa,1.15); dron(c.trampa,c.pero2-.15,[28,33,39,45],1.7,.03); [latido(c.trampa+.42+i*.46,.95) for i in range(2)]
# ================= 9 · los nombres que importan: silencio (52,2-55,9)
subgrave(c.pero2+.2,c.sanf,.5,34,1.2,.6); X(c.nombres-.25,filt(rn(int(.28*SR)),'band',[1800,6500])*np.hanning(int(.28*SR))**.5,.16,.3); P(c.nombres+.05,69,.42,3.); P(c.otros+.05,64,.44,3.); P(c.otros+.40,57,.38,3.)
# ================= 10 · las victimas: piano, cuerda y casi nada mas (55,9-81)
def pad(t0,t1,ns,g): cuerdas(t0-.1,ns,t1-t0+.1,g,1.0)
pad(c.sanf,c.alle,[45,57,60,64],.62); mel([(c.sanf+.1,45,.40,3.5),(c.sanf+.12,69,.40,2.4),(c.set+.75,72,.36,2.4),(c.migr+.55,71,.38,2.6),(c.alle-.52,64,.34,2.)]); brisa(c.sanf,c.alle,.34,120,480); [X(c.sanf+.2+i*(c.migr+.1-c.sanf)/18,campana(81+[0,3,7,10,12][i%5],.9,.6),.075,(-1)**i*.7) for i in range(18)]
pad(c.alle,c.ayo,[41,53,57,60],.62); mel([(c.alle+.1,41,.40,3.5),(c.alle+.12,65,.38,2.4),(c.fam+.55,69,.34,2.2),(c.desap+.75,64,.36,2.6)]); X(c.alle+.2,campana(48,3.6,1.1),.34,.2); brisa(c.alle,c.ayo,.42,120,460); [X(c.fam-.1+i*(c.desap+.5-c.fam)/8,tic(.9,900-50*i),.26,(-1)**i*.6) for i in range(9)]
pad(c.ayo,c.hoy,[40,52,55,59],.62); mel([(c.ayo+.1,40,.40,3.5),(c.ayo+.12,67,.38,2.4),(c.est+.65,71,.36,2.2),(c.solo-.05,64,.32,2.2)]); [(P(c.tres-.45+i*.26,[76,79,83][i],.40,2.6),X(c.tres-.45+i*.26,filt(rn(int(.18*SR)),'band',[1800,6500])*np.hanning(int(.18*SR))**.5,.08,(-1)**i*.5)) for i in range(3)]
pad(c.hoy,c.mas,[45,57,60,64],.70); pad(c.mas,c.eso-.1,[41,53,57,60,65,69],.95); mel([(c.hoy+.1,45,.44,3.5),(c.hoy+.14,76,.42,2.4),(c.faltan-.15,74,.38,2.),(c.mil+.05,72,.46,3.),(c.mil+.05,41,.44,3.)]); GG(c.mil+.25,golpe(40,1.6,.03),.55); [X(c.hoy+.3+i*(c.mil+.1-c.hoy)/26,campana(76+[0,5,8,12,15][i%5],.9,.6),.065,(-1)**i*.8) for i in range(26)]
# la silla vacia: un reloj, el viento de la puerta y una nota
[X(c.eso+.25+i*.98,tic(.9,1300 if i%2 else 1050),.34,-.4) for i in range(int((c.conocer-c.eso-.3)/.98)+1)]; brisa(c.eso,c.conocer,.36,130,520); mel([(c.eso+.15,69,.36,2.6),(c.una-.35,72,.32,2.4),(c.una+1.15,71,.32,2.4),(c.alg+.02,64,.34,2.6),(c.espera+.55,57,.32,2.6)]); pad(c.una,c.conocer,[45,52,59],.34); grillos(c.eso,c.conocer,.10)
# ================= 11 · amanecer (81-99)
def paso3(a,b,q,v): [GU(t,([q[0]]+q[1:]+q[1:][::-1])[i%6],(.62 if i%6==0 else .36)*v,1.2,.12*(-1)**i) for i,t in enumerate(rejilla(a,b,.27))]
pad(c.conocer,c.es2,[45,57,60,64],.60); mel([(c.conocer+.1,45,.42,3.),(c.conocer+.12,69,.38,2.5),(c.admi+.65,68,.36,1.6)]); pad(c.es2,c.porque,[41,53,57,60],.72); paso3(c.es2,c.porque,[41,53,57,60],.8); mel([(c.es2+.02,65,.42,2.),(c.recordar+.55,69,.40,2.)])
m1=(c.porque+c.vale)/2; pad(c.porque,m1,[48,55,60,64],.80); pad(m1,c.vale,[43,55,59,62],.85); pad(c.vale,c.vida,[45,57,60,64],.95); pad(c.vida,c.soy,[41,53,57,60,65],1.10); paso3(c.porque,m1,[48,55,60,64],.9); paso3(m1,c.vale,[43,55,59,62],.9); paso3(c.vale,c.vida,[45,57,60,64],1.); paso3(c.vida,c.soy,[41,57,60,65],1.); mel([(c.vida,41,.5,3.),(c.vida+.02,77,.46,2.6)]); tromp(c.vida+.62,72,.26,.30,.35,1); tromp(c.vida+.90,76,.24,.32,.35,1); tromp(c.vida+1.16,79,.42,.36,.35,1); X(c.vida-.6,soplo(1.1,500,3200,.5,1.6),.10)
Q=[(c.soy,[48,55,60,64]),(c.pipe+.72,[45,57,60,64]),(c.cada2,[41,57,60,65]),(c.hist,[43,55,59,62]),(c.ysi-.35,[48,55,60,64]),(c.ysi+.7,[41,57,60,65]),(c.sigue,[48,55,60,64])]
for i,(t,q) in enumerate(Q): e=Q[i+1][0] if i+1<len(Q) else c.end-.9; paso3(t,e,q,1.); pad(t,e,q,.72); P(t+.02,q[0],.44,2.2)
mel([(c.pipe+.05,76,.40,1.4),(c.pipe+.62,79,.42,1.6),(c.cada2+.1,77,.36,1.4),(c.hist+.1,74,.36,1.4),(c.hist+.95,76,.40,1.2),(c.ysi+.55,72,.36,1.2),(c.sigue+.3,79,.42,1.2),(c.sigue+.6,84,.44,2.4)]); rasgueo(c.sigue+.62,[48,55,60,64,72],.55,1.9,.03); [X(c.sigue+.2+i*.07,campana([84,88,91,96][i],1.3,.8),.18,-.4+.27*i) for i in range(4)]; X(c.pipe-.05,pop(300,700,.12),.5); X(c.cada2-.08,pop(260,620,.13),.45); X(c.sigue+.08,pop(340,800,.12),.45); [pajaro(t,.26,p) for t,p in ((c.soy+.3,-.7),(c.hist+.9,.7),(c.sigue+1.2,-.5))]
# ================= mezcla
def ir(T,lp,seed,hp=180): r=np.random.default_rng(seed); n=int(T*1.3*SR); t=np.arange(n)/SR; x=r.normal(size=(n,2))*np.exp(-t*6.9/T)[:,None]; x[:int(.018*SR)]=0; x=filt(filt(x,'low',lp),'high',hp); return x/np.sqrt((x**2).sum(0))
rev=lambda x,I: np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in (0,1)],1); db=lambda x: 10**(x/20); norm=lambda x,l: x*db(l)/np.sqrt((x**2).mean()+1e-12)
pi_=filt(bus['piano'],'low',5200,1); pi_=pi_+.55*rev(pi_,ir(3.2,3600,1)); cu=filt(bus['cuerdas'],'high',55); cu=cu+.45*rev(cu,ir(3.,2600,2)); gu=filt(bus['guit'],'low',6500,1); gu=gu+.28*rev(gu,ir(1.8,4200,12)); tr=filt(filt(bus['tromp'],'low',4200,1),'high',220); tr=.6*tr+.75*rev(tr,ir(2.6,3600,13)); pe=bus['perc']+.16*rev(bus['perc'],ir(1.1,3000,5,60))
det=bus['det']+.25*rev(bus['det'],ir(1.6,6000,31)); go=bus['golpes']+.22*rev(bus['golpes'],ir(2.4,2400,11,45)); am=filt(bus['amb'],'low',6000,1)
v,sr=sf.read(f'{D}/voz_limpia.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N].astype(float)
p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=90,equalizer=f=240:t=q:w=1:g=-1,equalizer=f=3300:t=q:w=1.1:g=2.4,highshelf=f=8000:g=1.6,acompressor=threshold=-25dB:ratio=2.6:attack=8:release=140:makeup=2,deesser=i=0.25','-f','f32le','-'],input=v.astype('<f4').tobytes(),capture_output=True,check=True); v=np.frombuffer(p.stdout,'<f4')[:N].astype(float); v=np.pad(v,(0,N-len(v)))
rms=lambda x: np.sqrt((x**2).mean()); act=np.abs(v)>.02; v*=db(-17.5)/rms(v[act]); vs=np.stack([v,v],1); vs=vs+.04*rev(vs,ir(.7,4600,4))
iv=[]
for l in TL['lines']:
    for w in l['words']:
        if iv and w['t']-iv[-1][1]<.55: iv[-1][1]=w['e']
        else: iv.append([w['t'],w['e']])
tt=np.arange(N)/SR; duck=np.zeros(N)
for a,b in iv: duck=np.maximum(duck,np.clip(np.minimum((tt-a+.16)/.14,(b+.36-tt)/.30),0,1))
duck=(duck*duck*(3-2*duck))[:,None]; baja=lambda d: 10**(-d*duck/20); auto=lambda P: np.interp(tt,[p[0] for p in P],[db(p[1]) for p in P])[:,None]
mus=norm(pi_,-29)+norm(cu,-29.5)+norm(gu,-31)+norm(tr,-33)+norm(pe,-27.5); pres=mus-filt(mus,'low',1100,1); mus=mus-.45*pres*duck   # la voz se queda con su franja
mus*=baja(8)*auto([(0,1.5),(c.pero,1.5),(c.como,.5),(c.todo-.1,1),(c.todo,2),(c.ochenta,2.5),(c.ahi-.05,2.5),(c.ahi,4),(c.famoso-.1,4),(c.famoso,4.5),(c.hoyc,3),(c.y9,2.5),(c.pero2,2),(c.pero2+.1,.5),(c.hoy,0),(c.mil,1),(c.eso,0),(c.conocer,.5),(c.es2,1),(c.vida,2.5),(c.soy,2),(c.end,2)])
go=np.tanh(go/np.abs(go).max()*2.0)*db(-6.5)*baja(9); det=np.tanh(norm(det,-31)*1.5)/1.5*baja(8); am=norm(am,-38)*baja(7)
resto=mus+go+det+am; n=int(DUR*SR); fin=np.ones(N); fin[n-int(.45*SR):n]=np.linspace(1,0,int(.45*SR))**1.3; fin[n:]=0; ini=np.minimum(1,np.arange(N)/SR/.004); mix=(vs+resto)*(fin*ini)[:,None]; print('pico previo',round(np.abs(mix).max(),2))
for nme,x in (('mezcla_previa',mix),('musica_sola',resto*fin[:,None])): sf.write(f'{O}/{nme}.wav',(x[:n]/max(1,np.abs(x).max()/.95)).astype(np.float32),SR)
seg=lambda x,a,b: round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); pr=0
for q0 in ('como','todo','ochenta','su','ahi','golfo0','desin','famoso','tun0','hoyc','y9','pero2','sanf','alle','ayo','hoy','eso','conocer','porque','soy','end'): b=C[q0]; print(f'{pr:5.1f}-{b:4.1f} '+' '.join(f'{m} {seg(x,pr,b):6}' for m,x in (('voz',vs),('mus',mus),('golp',go),('det',det),('amb',am)))); pr=b
hab=lambda x: filt(x.mean(1),'band',[300,4000]); HV,HR=hab(vs),hab(resto); w=[]
for l in TL['lines']:
    a,b=int(l['words'][0]['t']*SR),int(l['words'][-1]['e']*SR); m=np.abs(HV[a:b])>.012; d=10*np.log10((HV[a:b][m]**2).mean()/((HR[a:b][m]**2).mean()+1e-12)); w.append(d); print(f"  voz sobre fondo {d:5.1f} dB  {' '.join(x['w'] for x in l['words'])[:46]}")
print('minimo',round(min(w),1))
