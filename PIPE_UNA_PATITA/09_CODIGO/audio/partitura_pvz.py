"""Musica y sonido del video 5. Las cuatro canciones las envio el usuario (no van en el repositorio): cada una suena en su escenario.
uso: MUSICA=<carpeta con menu/fog/horda/zen .wav a 48 kHz> partitura_pvz.py <datos> <salida> [sin]   (sin = solo voz y efectos)"""
import sys,os,json; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from efectos import *
SIN=len(sys.argv)>3 and sys.argv[3]=='sin'; MU=os.environ.get('MUSICA','.'); bus['cancion']=np.zeros((N,2)); bus['bajo']=np.zeros((N,2))
P={n:a for n,a,_ in C['planos']}; LI={l['k']:l for l in TL['lines']}; w=lambda k,i=0: LI[k]['words'][i]['t']; e_=lambda k: LI[k]['words'][-1]['e']
# ---------- canciones: entran en un golpe del compas y al nivel de la mezcla
SON={}
def son(n):
    if n not in SON:
        x,_=sf.read(f'{MU}/{n}.wav'); f_=f'{MU}/{n}.golpes.json'
        if not os.path.exists(f_): import librosa; _,b=librosa.beat.beat_track(y=librosa.resample(x.mean(1),orig_sr=SR,target_sr=22050),sr=22050,units='time'); json.dump([float(q) for q in b],open(f_,'w'))
        SON[n]=(x,np.array(json.load(open(f_))))
    return SON[n]
def suena(n,t0,t1,desde,g=0,fi=.03,fo=.14,freno=0,ant=None):
    """n cancion, t0-t1 en el video, desde = segundo de la cancion (se ajusta al golpe mas cercano), freno = la cinta se detiene al final"""
    if SIN or t1-t0<.2: return
    x,b=son(n); a=max(0,b[np.argmin(abs(b-desde))]-.012) if desde>.05 else 0; m=int((t1-t0+fo)*SR); i=int(a*SR); y=x[i:i+m].copy(); r=np.sqrt((x[i:i+int((t1-t0)*SR)]**2).mean())+1e-6; y=np.pad(y,((0,m-len(y)),(0,0))); k=np.arange(m)/SR
    if freno: # como una cinta que se frena: baja el tono y calla
        q=int(freno*SR); v=np.linspace(1,0,q)**1.2; p=i+int((t1-t0)*SR)+np.cumsum(v); j=p.astype(int); fr=(p-j)[:,None]; z=(x[np.minimum(j,len(x)-2)]*(1-fr)+x[np.minimum(j+1,len(x)-1)]*fr)*(1-np.linspace(0,1,q)**4)[:,None]; y=np.concatenate([y[:int((t1-t0)*SR)],z]); k=np.arange(len(y))/SR; env=np.minimum(1,(k+1e-4)/fi)
    else: env=np.minimum(1,(k+1e-4)/fi)*np.clip((t1-t0+fo-k)/fo,0,1)**1.2
    j=int(t0*SR); y=y*(env*10**(g/20)/r)[:,None]; bus['cancion'][j:j+len(y)]+=y[:max(0,N-j)]; print(f'  {n:6s} {t0:6.2f}-{t1:6.2f} desde {a:6.2f}')
yo=c.yo
suena('menu',0,P['cae'],0,1)                                    # portada: el jardin y el logo
suena('fog',P['cae'],P['uno'],.58,0)                            # el patio de noche con piscina
suena('horda',P['uno'],P['zenA'],52,.5); suena('zen',P['zenA'],P['piensa'],8,1); suena('horda',P['piensa'],P['dos'],68,.5)     # 1 llegan los zombis (y un guiño al jardin zen)
suena('zen',P['dos'],P['tres'],.58,1)                           # 2 girasoles y tuberculos
suena('fog',P['tres'],c.tope,60,1,freno=.42); suena('fog',c.sigue+.12,P['cuatro'],84,0)                       # 3 el tiempo se detiene
suena('menu',P['cuatro'],P['espera'],36,.5,fo=.05); suena('menu',P['nombres'],P['cinco'],50,1)               # 4 los nombres
suena('zen',P['cinco'],P['seis'],17,1)                          # 5 comedia
suena('horda',P['seis'],P['contando'],108,1)                    # 6 las olimpiadas
suena('fog',P['contando'],P['siete'],29,-1)
suena('horda',P['siete'],P['ocho'],164,1); suena('horda',P['ocho'],P['otravez'],52,1); suena('horda',P['otravez'],P['nueve'],60,4.5)   # 7 y 8 baile
suena('fog',P['nueve'],P['dieztit'],98,.5)                      # 9 nivel de niebla
suena('fog',P['dieztit'],P['momento'],134,-1,freno=.35)         # 10 lo que borraron
suena('horda',P['decide']+.25,yo,48.6,-1,fi=.9,fo=.04); suena('menu',yo,P['cierre'],36,1.5); suena('zen',P['cierre'],TL['dur']-.2,.58,1,fo=1.2)
# ---------- transiciones: suaves, siempre pegadas al corte
MUDAS={'jardin','bala','momento','no','yo','ficha','cierre','espera'}
for (n,a,d3),tr in zip(C['planos'],C['tr']):
    if n in MUDAS or a<.2: continue
    g=.15+.05*(a*7%1)
    if tr in 'lrud': cruza(a-.10,.24,g,*((420,2400) if tr in 'ud' else (2200,480)))
    elif tr=='Z': cruza(a-.30,.52,.42,280,3400); GG(a,golpe(44,.7,.06),.7)
    elif tr=='f': GG(a,golpe(70,.24,.22),.42)
    else: cruza(a-.07,.18,g*.8,600,1900)
# ---------- golpes de lo que se ve
def cae(t,g=.7,p=0): GG(t,golpe(58,.34,.18),g,p); X(t,rms_(filt(rn(int(.14*SR)),'band',[700,4200])*np.exp(-np.arange(int(.14*SR))/SR/.035)),g*.7,p)
def salta(t,g=.4,p=0): X(t,np.sin(pi2*np.cumsum(np.linspace(190,430,int(.13*SR)))/SR)*np.hanning(int(.13*SR))**.7*.5,g*.55,p)
def silba(t,d,g,a=1500,b=420,p=0): X(t,np.sin(pi2*np.cumsum(np.linspace(a,b,int(d*SR)))/SR)*np.sin(np.pi*np.linspace(0,1,int(d*SR)))**.6*.35,g,p)
def agua(t,g,d=.9,p=0): n=int(d*SR); k=np.arange(n)/SR; X(t,rms_(filt(rn((n,2)),'band',[500,5200],1)*(np.exp(-k/(.16*d))*np.minimum(1,k/.006))[:,None])*2.0,g,p); GG(t,golpe(88,.34,.35),g*.8,p); [X(t+.05+.05*i+.03*R.random(),gota(R.uniform(420,1300)),g*.9*(1-.05*i),R.uniform(-.6,.6)) for i in range(int(14*d))]
def monedas(t,n,g,d=.05): [moneda(t+i*d+.02*R.random(),g*(1-.5*i/n),R.uniform(-.6,.6)) for i in range(n)]
def tic(t,g,p=0): X(t,filt(rn(int(.02*SR)),'band',[1800,5000])*np.exp(-np.arange(int(.02*SR))/SR/.004)*1.2,g,p)
def gong(t,g): [X(t,campana(m,1.1,.8),g*v) for m,v in ((69,1),(76,.7),(81,.5))]
def grun(t,g,d=.5,w0=88,p=0): n=int(d*SR); k=np.arange(n)/SR; h=w0*(1+.12*np.sin(pi2*3.1*k)+.06*np.sin(pi2*23*k)); s_=np.sign(np.sin(pi2*np.cumsum(h)/SR))*.5+.5*rn(n)*.4; X(t,rms_(filt(s_,'band',[160,1300]))*np.sin(np.pi*np.linspace(0,1,n))**.5*2.4,g,p)
def ladra(t,g,p=0,k0=1): n=int(.17*SR); k=np.arange(n)/SR; h=(330+190*np.exp(-((k-.045)/.035)**2))*k0; ph=pi2*np.cumsum(h)/SR; x=sum(np.sin(q*ph)/q**.8 for q in range(1,10))+.7*rn(n); X(t,rms_(filt(x,'band',[320,2600]))*np.minimum(1,k/.008)*np.exp(-np.maximum(0,k-.07)/.03)*3.,g,p)
SEC=[('s4',1),('b1',0),('c1',0),('d1',0),('e1',0),('f1',0),('g1',0),('h1',0),('i1',0),('j1',1)]
for k,i in SEC: cae(w(k,i)-.03,.5); GG(w(k,i+1)-.03,golpe(66,.32,.26),.75); X(w(k,i+1)-.02,campana(81,1.,.8),.13)
silba(.02,c.golpe-.02,.55,1700,300); estalla(c.golpe,1.05,42); cae(c.golpe,.9); [cae(w('s1',i)-.03,.30) for i in (1,2)]; [cae(w('s1',i)-.03,.6) for i in (4,5)]           # cae el logo
t=P['cae']; [cae(t+.36*(i+.6)-.04,.42,-.2) for i in range(4) if t+.36*(i+.6)<P['lado']]; t=P['lado']; [(salta(t+.33*(i-.2),.28,-.1),cae(t+.33*(i-.2+.72),.42,-.1)) for i in range(5) if .02<.33*(i-.2)+.02 and t+.33*(i+.5)<P['agua']]
agua(c.toque,.40,.7,.35); [X(c.toque+q,gota(h),.45,.3) for q,h in ((.24,620),(.50,760))]; grillos(P['cae'],P['uno'],.7)
X(c.ruido-.02,rms_(filt(rn(int(.34*SR)),'band',[700,4500])*(.3+.7*np.abs(np.sin(pi2*9*np.arange(int(.34*SR))/SR)))*np.hanning(int(.34*SR))),1.0,.75); GG(P['luna'],golpe(38,1.1,.05),.9); salta(c.salto,.8); agua(c.cae,.85,1.1); GG(c.cae,golpe(44,.8,.2),1.)
grun(P['malos']+.05,.34,.6); n=int((P['otro']-P['ovni'])*SR); k=np.arange(n)/SR; X(P['ovni'],np.sin(pi2*np.cumsum(520+230*np.sin(pi2*6.5*k)+260*k)/SR)*orilla(n,.10,.12)*.22,.8); X(P['ovni'],np.sin(pi2*np.cumsum(262+110*np.sin(pi2*6.5*k)+130*k)/SR)*orilla(n,.10,.12)*.25,.6)  # la nave
agua(P['otro']+.02,.30,.6); [X(P['acecha']+.05+.11*i,gota(R.uniform(380,800)),.55,.6-.18*i) for i in range(9)]; agua(P['acecha']+.42,.42,.6,.2); cae(P['fan']+.40,.6); [cae(P['ensalada']+.18+.22*i,.32,.3) for i in range(4)]
X(P['piensa']+.02,campana(88,.9,.8),.20); grun(P['cabezas']+.02,.30,.7,76); [cae(P['lento']+.18+.52*i,.34) for i in range(4) if P['lento']+.18+.52*i<P['corre']]; [cae(P['corre']+.095+.19*i,.40,-.3+.1*i) for i in range(12) if P['corre']+.19*(i+1)<P['spud']]; estalla(P['spud']+.05,.85,48)
X(c.poof,pop(700,180,.16),.7); cruza(c.poof-.02,.34,.34,2400,400); t=P['tuber']; [(X(t+q*.8+.16,pop(360+70*i,620+90*i,.10),.5,(-.4,.4,-.2,.3,0)[i]),cae(t+q*.8+.20,.35)) for i,q in enumerate((0,.16,.30,.22,.40))]
[X(w('b1',10)+.03*i+.02*R.random(),gota(R.uniform(900,2200)),.40,R.uniform(-.7,.7)) for i in range(26)]; piedra(P['pala']+.02,.28,.5); cae(P['pala']+.12,.6); X(P['pala']+.30,pop(300,900,.12),.5); monedas(P['vende']+.03,13,.42)
X(P['guis']+.12,pop(500,210,.10),.55,.2); GG(P['guis']+.12,golpe(120,.12,.5),.5); X(P['tomate'],pop(260,520,.14),.6); [(X(P['escupe']+q,pop(480,200,.09),.5,.2),GG(P['escupe']+q,golpe(130,.10,.5),.4)) for q in (.05,.35,.65,.95) if P['escupe']+q<P['tres']]
[tic(P['reloj']+.30+.19*i,.8 if i%2 else .55,.2) for i in range(12) if P['reloj']+.30+.19*i<P['bala']]; cae(P['reloj']+.2,.7); agua(c.tope-.30,.55,.7); GG(c.tope,golpe(34,1.4,.04),1.1); X(c.tope,rms_(filt(rn((int(.9*SR),2)),'band',[1800,5200],1)*np.exp(-np.arange(int(.9*SR))/SR/.20)[:,None]),.35)
silba(c.panel-.02,.17,.35,900,260); cae(c.panel+.16,1.); reja(c.panel+.16,.10); [tic(c.panel+.62+.40*i,.38,.1) for i in range(5) if c.panel+.62+.40*i<c.sigue-.2]; tic(c.sigue-.13,1.1); X(c.sigue-.13,pop(520,760,.07),.6); cruza(c.sigue,.40,.50,500,3000); agua(c.sigue+.05,.45,.8)
X(P['borraron']+.02,pop(620,160,.18),.7); cruza(P['borraron'],.35,.35,2600,400); piedra(P['nace'],.45,.55); cae(P['nace']+.36,.7); cae(P['lawn']+.2,.85); GG(P['lawn']+.2,golpe(38,1.,.05),.8); grun(P['muertos']+.1,.26,.6,82); grun(P['peli']+.25,.30,.7,70); cae(P['disco']+.20,.75); [X(w('g1',20)+.05*i,pop(520+160*i,240,.12),.55,(-1)**i*.5) for i in (0,1)]; gong(w('g1',20)+.06,.10); [tic(P['peli']+.055*i,.30 if i%2 else .20,.15*(-1)**i) for i in range(34)]; [X(P['peli']+q,campana(84,.10,.5),.10) for q in (.02,.28)]
[tic(P['programa']+.05+.075*i+.02*R.random(),.55,R.uniform(-.3,.3)) for i in range(26) if P['programa']+.05+.075*i<P['grune']-.05]; grun(P['grune']+.02,.62,min(1.3,P['espera']-P['grune']-.05),74); obtur(P['graba']+.05,.5,.2)
[tic(P['espera']+.10+.24*i,.5) for i in range(5) if P['espera']+.10+.24*i<P['no']-.08]; estalla(P['no'],1.0,40); reja(P['no'],.12); D=(P['vuelve']-P['nombres'])/3; [(cae(P['nombres']+D*i+.02,.6),X(P['nombres']+D*i+.17,rms_(filt(rn(int(.12*SR)),'band',[900,3800])*np.hanning(int(.12*SR))),.5)) for i in range(3)]
[(cae(w('d4',8+i)+.01,.85),GG(w('d4',8+i)+.01,golpe(44+6*i,.6,.1),.8)) for i in range(3)]; X(P['bano']+.05,gota(520),.8); X(P['bano']+.32,gota(690),.7,.3); X(P['papa']+.02,pop(240,520,.2),.6); X(P['hermano']+.05,pop(330,560,.13),.4)
silba(P['seis'],.30,.35,2300,2100,.2); silba(P['seis']+.36,.40,.35,2300,2500,.2); cae(P['summer']+.2,.8); cae(w('f1',9)+.05,1.); monedas(w('f1',9)+.10,9,.36); GG(P['boxeo']+.03,golpe(76,.26,.35),1.); GG(P['boxeo']+.20,golpe(70,.26,.35),.9); X(P['boxeo']+.24,campana(84,.7,1.),.32); [tic(P['bici']+.03*i,.5,-.5+.05*i) for i in range(18) if P['bici']+.03*i<P['arco']]; cruza(P['arco']+.18,.22,.45,900,3200); cae(P['arco']+.42,.6)
t=P['slot']; Q=[w('f2',8)+.01,w('f2',9)-.03,w('f2',9)+.31]; [tic(t+q,.42,-.2) for q in np.arange(.02,Q[2]-t,.052)]; [(cae(q,.85,-.4+.4*i),X(q,campana(76+4*i,.5,1.),.24)) for i,q in enumerate(Q)]; aviso(Q[2]+.03,.4); monedas(Q[2]+.06,18,.42,.045)
[X(w('g0',i)-.02,campana(72+3*i,.6,.9),.14) for i in range(3)]; GG(P['duele'],golpe(36,1.2,.04),1.); [GG(P['duele']+.55*i+q,golpe(44,.28,.03),.6) for i in range(3) for q in (0,.17) if P['duele']+.55*i+q<P['siete']-.1]
GG(P['michael'],golpe(52,.5,.1),.8); obtur(P['michael']+.04,.55,-.2); GG(P['reclama']+.02,golpe(80,.22,.4),.9); GG(P['reclama']+.24,golpe(80,.22,.4),.8); [cruza(P['otravez']-.12,.30,.35,400,2600)]; [X(w('h1',8)+.02,campana(m,.9,.8),.14) for m in (76,83)]
brisa(P['nueve'],P['diam'],.55,180,700); cruza(P['aventura']+.1,.6,.26,300,1400); GG(P['yeti'],golpe(40,1.,.06),1.1); grun(P['yeti']+.02,.55,.75,64); [cae(P['huye']+.24*i+.10,.45,.1*i) for i in range(6) if P['huye']+.24*i<P['diam']]; [X(P['diam']+.03*i,campana(m,1.1,.9),.20,(-1)**i*.4) for i,m in enumerate((84,88,91,96,100,103))]; monedas(P['diam']+.1,10,.30)
[tic(P['archivo']+.05*i,.30,R.uniform(-.6,.6)) for i in range(int((P['gig']-P['archivo'])/.05))]; cruza(P['archivo'],1.2,.36,260,1500); cae(P['gig']+.02,.9); [(salta(P['ard']+.24*i,.42),cae(P['ard']+.24*(i+.95),.24)) for i in range(6) if P['ard']+.24*(i+1)<P['helice']]; n=int(max(.3,P['uno10']-P['helice'])*SR); k=np.arange(n)/SR; X(P['helice'],rms_(filt(rn(n),'band',[250,1400])*(np.sin(pi2*17*k)>0))*orilla(n,.05,.1),.9)
brisa(P['uno10'],P['decide'],.6,140,560); [cae(P['uno10']+.26+.52*i,.26,.3) for i in range(4) if P['uno10']+.26+.52*i<P['momento']]; grun(P['uno10']+.3,.22,.6,70,.3); [ladra(e_('j2')+q,.55,-.35,.78) for q in (.06,.26)]
GG(P['momento'],golpe(34,1.5,.05),1.15); X(P['momento']-.05,rms_(filt(rn((int(.34*SR),2)),'band',[600,3400],1)*np.linspace(0,1,int(.34*SR))[:,None]**2),.45); grillos(P['momento']+.3,P['decide']+.2,.75); ladra(P['unperro']+.10,.5,0,.8); [X(c.borra+.02*i,campana(96-i%7*2,.4,.7),.055,R.uniform(-.7,.7)) for i in range(26)]; aire(c.borra,.6,.35,2400,500)
[X(P['solito']+q,campana(m,1.8,.7),.13,.1) for q,m in ((.05,69),(.42,65),(.80,64))]; crece(yo,min(1.5,yo-P['decide']-.2),.40); GG(P['decide']+.02,golpe(46,.7,.1),.8); t=P['entraya']; [cae(t+.21*(i+.56),.45) for i in range(12) if t+.21*(i+.6)<yo-.34]; salta(yo-.40,.9)
estalla(yo,1.05,42); cae(yo,1.); [ladra(yo+.16+q,.70,0,1.15) for q in (0,.20)]; [X(yo+.05*i,campana(m,1.,.9),.16) for i,m in enumerate((76,81,84,88))]; [(X(P[f'fav{i}']+.03,pop(340+70*i,600+90*i,.11),.45)) for i in range(5)]; cae(P['fav1']+.35,.5); X(P['fav4']+.12,pop(500,210,.10),.5)
brisa(P['cierre'],TL['dur'],.5,160,620); [pajaro(P['cierre']+q,.10,p,b_) for q,p,b_ in ((1.1,.6,2600),(3.4,-.5,3100),(5.2,.3,2400))]; X(e_('k2')+.42,campana(81,1.6,.8),.13); X(e_('k2')+.54,campana(88,1.6,.8),.11,.2)
import mezcla_voz as mz
mz.mezclar([(0,-1.5),(w('s1',3),-1),(P['cae'],0),(w('c1',4),0),(w('c1',5),-1.5),(c.tope,-1.5),(c.sigue,0),(P['cierre'],0),(P['cierre']+.4,-2),(e_('k2')+.3,-2),(e_('k2')+1.2,1.5)],dict(piano=-60,guit=-60,perc=-60,bajo=-60,tromp=-60,cuerdas=-60,amb=-41,det=-29,cancion=-20.0),bajada=9,cola=.6,golpes=-7.5)
