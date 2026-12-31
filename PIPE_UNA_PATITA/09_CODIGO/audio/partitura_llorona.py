"""Partitura de "La Llorona": cada nota, trueno y paso nace de los mismos tiempos que la imagen (cues.json).
uso: partitura_llorona.py <datos: timeline.json, cues.json, voz_limpia.wav> <salida> <carpeta con llanto*.wav>
CANCION=<wav 48k> pone una cancion externa como musica y calla la melodia propia (la cancion no se incluye en el proyecto)."""
import sys,os; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from instrumentos import *
from types import SimpleNamespace
c=SimpleNamespace(**C); LLD=sys.argv[3]; pi2=2*np.pi
# ---------- herramientas de miedo
def ir(T,lp,seed,hp=180): r=np.random.default_rng(seed); n=int(T*1.3*SR); t=np.arange(n)/SR; x=r.normal(size=(n,2))*np.exp(-t*6.9/T)[:,None]; x[:int(.018*SR)]=0; x=filt(filt(x,'low',lp),'high',hp); return x/np.sqrt((x**2).sum(0))
rev=lambda x,I: np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in (0,1)],1)
bus['llanto']=np.zeros((N,2)); bus['trueno']=np.zeros((N,2)); bus['lejos']=np.zeros((N,2))
def ff(x,sr,af): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True).stdout,'<f4').astype(float)
def toma(i,a=0,b=99,semi=0,tempo=1.,mas=''):
    x,sr=sf.read(f'{LLD}/llanto{i}.wav'); x=x if x.ndim==1 else x.mean(1); x=x[int(a*sr):int(b*sr)].copy(); n=int(.03*sr); x[:n]*=np.linspace(0,1,n); x[-n:]*=np.linspace(1,0,n); y=ff(x,sr,f'rubberband=tempo={tempo}:pitch={2**(semi/12):.5f}:pitchq=quality'+mas); return y/np.abs(y).max()
def capa(b,t,x,g,pan=0): put(b,t,x,g,pan)
def trueno(d=3.2,v=1.): n=int(d*SR); t=np.arange(n)/SR; x=filt(R.normal(size=(n,2)),'low',150,2)*6*np.exp(-t*1.5)[:,None]*(1+.6*np.sin(pi2*2.3*t+1)[:,None]); k=filt(R.normal(size=(n,2)),'band',[300,3800])*np.exp(-t*9)[:,None]*.8; return v*.5*(x+k)*np.minimum(1,t/.004)[:,None]
def latido(t,v=1.): put('perc',t,golpe(46,.30,.03),.9*v); put('perc',t+.17,golpe(40,.30,.02),.6*v)
def grillos(t0,t1,v):
    n=int((t1-t0)*SR); t=np.arange(n)/SR+t0; o=np.zeros((n,2))
    for f0,r,p,g in ((4150,2.1,-.6,1),(4480,1.7,.5,.8),(3820,2.6,.1,.5)): e=(np.sin(pi2*r*t+p*5)>.1)*np.clip(np.sin(pi2*31*t),0,1)**2; x=np.sin(pi2*f0*t)*e*g; o[:,0]+=x*(1-p)/2; o[:,1]+=x*(1+p)/2
    e=np.minimum(1,np.arange(n)/SR/.4); e[-int(.05*SR):]*=np.linspace(1,0,int(.05*SR)); put('fx',t0,filt(o,'low',6000)*e[:,None],.020*v)
def agua(t0,t1,v): n=int((t1-t0)*SR); t=np.arange(n)/SR; x=filt(R.normal(size=(n,2)),'band',[350,2400],1)*(.6+.4*np.sin(pi2*.31*t)*np.sin(pi2*.83*t+1))[:,None]; e=np.minimum(1,t/.4)*np.minimum(1,(t1-t0-t)/.4); put('fx',t0,x*e[:,None],.020*v)
def viento(t0,t1,v,f0=420): 
    n=int((t1-t0)*SR); t=np.arange(n)/SR; x=np.zeros((n,2)); B=4800
    for i in range(0,n,B): q=f0*(1+.55*np.sin(.9*(t0+i/SR))+.25*np.sin(2.3*(t0+i/SR))); s=max(0,i-2400); y=filt(R.normal(size=(min(n,i+B+2400)-s,2)),'band',[q*.75,q*1.3],1); x[s:s+len(y)]+=y*np.hanning(len(y))[:,None]
    e=np.minimum(1,t/.5)*np.minimum(1,(t1-t0-t)/.5)*(.65+.35*np.sin(1.1*(t+t0))); put('fx',t0,x*e[:,None],.075*v)
def dron(t0,t1,notas,v,att=1.5,vib=0.):
    n=int((t1-t0+1.2)*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for k,m in enumerate(notas):
        for d,p in ((-9,-.7),(7,.7),(0,0)): ph=pi2*np.cumsum(f(m)*2**(d/1200)*(1+vib*np.sin(pi2*5.6*t+k)))/SR; s=np.sin(ph)+.45*np.sin(2*ph+k)+.28*np.sin(3*ph)+.14*np.sin(5*ph); o[:,0]+=s*(1-p)/2; o[:,1]+=s*(1+p)/2
    e=np.minimum(1,t/att)*np.where(t<t1-t0,1,np.exp(-(t-t1+t0)/.35)); put('cuerdas',t0,o*e[:,None],.045*v)
def racimo(t0,d,base,v,att=.02,sube=0): # cuerdas en racimo: el grito de la orquesta
    n=int((d+.25)*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for k in range(9): fr=f(base+k*.83+(k%3)*.21)*2**(sube*np.minimum(1,t/d)/12)*(1+.012*np.sin(pi2*(6.5+.4*k)*t+k)); ph=pi2*np.cumsum(fr)/SR; s=sum(np.sin(h*ph+k)/h for h in range(1,9)); p=np.sin(k*2.1); o[:,0]+=s*(1-p)/2; o[:,1]+=s*(1+p)/2
    put('susto',t0,o*(np.minimum(1,t/att)*np.where(t<d,1,np.exp(-(t-d)/.05)))[:,None],.05*v)
bus['susto']=np.zeros((N,2))
def pisada(t,v=1.,suelo='tierra',pan=0):
    n=int(.13*SR); k=np.arange(n)/SR
    if suelo=='madera': x=.7*np.sin(pi2*165*k)*np.exp(-k/.030)+.5*np.sin(pi2*310*k)*np.exp(-k/.014)+.25*filt(R.normal(size=n),'low',1600)*np.exp(-k/.012)
    elif suelo=='piedra': x=.45*np.sin(pi2*220*k)*np.exp(-k/.016)+.6*filt(R.normal(size=n),'band',[900,4200])*np.exp(-k/.014)+.22*filt(R.normal(size=n),'high',2500)*np.exp(-((k-.045)/.02)**2)
    else: x=.6*np.sin(pi2*95*k)*np.exp(-k/.028)+.7*filt(R.normal(size=n),'band',[250,2100])*np.exp(-k/.030)
    S(t,x,v,pan)
def pasos(t0,t1,hz,suelo,v): # cada pisada cae cuando la imagen toca el suelo
    k=int(np.ceil(t0*hz-.5)); 
    while (k+.5)/hz<t1: pisada((k+.5)/hz,v*(.9+.2*(k%2)),suelo,.15*(-1)**k); k+=1
def rama(t,v,p=0): n=int(.25*SR); k=np.arange(n)/SR; x=np.zeros(n); [x.__iadd__(np.where(k>q,1,0)*filt(R.normal(size=n),'band',[700,5200])*np.exp(-np.maximum(0,k-q)/.006)) for q in (0,.035,.06,.11)]; S(t,x,v,p)
def chirrido(t,v,p=.3): n=int(.32*SR); k=np.arange(n)/SR; S(t,np.sin(pi2*np.cumsum(760+190*np.sin(pi2*2.4*k)+30*np.sin(pi2*37*k))/SR)*np.sin(np.pi*k/.32)**2*.12,v,p)
def caja(L): [put('piano',t,campana(m,2.4,v),.9,p) for t,m,v,p in L]   # caja de musica
# ---------- 0. el lamento, antes que nada
W=lambda t,x,g,p,b='lejos': capa(b,t,x,g,p)
l0=toma(0); l3=toma(3); lej=toma(0,0,4.2,-1,.92)
W(-.0+.001,toma(3,.0,2.2,-1,.95),.55,.35); dron(0,c.sali,[33,40,45.5],.9,.3); viento(0,c.y,1.0); grillos(.9,c.callo,1.0); agua(0,c.sali,1)
caja([(c.anoche-.1,76,.5,-.2),(c.anoche+.75,72,.42,.2),(c.algo+.3,71,.42,-.1),(c.tod+.5,69,.5,.1),(c.tod+1.2,68,.4,0)]); S(.0,golpe(44,.9,.04),.5)
# ---------- 1. el bosque: caminata traviesa
b0=c.sali; pasos(c.sali,c.no,2.1,'tierra',.42); [put('perc',c.sali+i/2.1,pizz([45,52,48,52,44,52,47,52][i%8],.75),1,(-1)**i*.25) for i in range(int((c.no-c.sali)*2.1))]; [chirrido(c.sali+i*.95+.2,.8,.45) for i in range(int((c.no-c.sali)/.95))]; dron(c.sali,c.no,[33,45],.45,.8)
put('perc',c.no,pizz(57,.9),1,0); put('perc',c.no+.02,pizz(33,1.),1,0); g=int(.75*SR); k=np.arange(g)/SR; S(c.hambre+.26,np.sin(pi2*np.cumsum(88+34*np.sin(pi2*3.1*k)+16*np.sin(pi2*17*k))/SR)*(.5+.5*np.sin(pi2*23*k))*np.sin(np.pi*k/.75)**.7,.55)
# ---------- 2. el rio: primer llanto, y todo se calla
dron(c.y,c.callo,[33,40,41],.8,1.); agua(c.y,c.cuentan,1.2); viento(c.y,c.callo,1.1,330); pasos(c.y,c.oi1-.15,2.2,'madera',.5); W(c.oi1+.05,lej,.52,.55); rama(c.y+1.0,.10,-.6)
for i in range(3): 
    q=c.calla+.17+i*.70
    if q<c.callo-.15: n=int(.22*SR); k=np.arange(n)/SR; S(q,np.sign(np.sin(pi2*92*k))*np.sin(pi2*640*k)*np.sin(np.pi*k/.22),.13,.1)
gl=lambda t,v: (S(t,golpe(210,.25,.5),v),S(t+.03,soplo(.5,700,2600,.8,1.2),v*.35),[S(t+.12+i*.06,pop(500+90*i,900+120*i,.06),v*.18,(-1)**i*.3) for i in range(4)])
S(c.ranas-.12,pop(180,420,.12),.25); gl(c.ranas+.26,.42)
# silencio: solo el corazon
[latido(c.ranas+.75+i*.82,.75+.1*i) for i in range(int((c.yent-c.ranas-.5)/.82)+1)]; bip_=np.sin(pi2*6100*np.arange(int((c.yent-c.ranas-.5)*SR))/SR)*.012; None
# ---------- 3. la vi
dron(c.yent,c.tit,[33,39.95,45,46],1.2,2.0,.004); viento(c.yent,c.cuentan,1.3,300); W(c.yent+.25,toma(1,0,5.,-2,.95),.8,.1); [latido(c.yent+.2+i*.78,.8+.05*i) for i in range(int((c.era-c.yent)/.78))]; S(c.vi-.6,riser(.62,.5),.5); caja([(c.vi+.1,81,.4,.2),(c.vi+.75,80,.4,-.2),(c.vi+1.4,74,.4,.1)])
S(c.era,soplo(1.0,200,1500,.6,2.),.22); S(c.ella+.02,soplo(.32,900,4200,.7,2.),.40); put('trueno',c.ella+.22,trueno(2.6,1.),.9); racimo(c.ella+.20,.55,70,.75,.03,1.5); S(c.ella+.22,golpe(40,1.2,.05),.9)
put('trueno',c.tit,trueno(3.6,1.2),.34); put('perc',c.tit,golpe(36,1.6,.04),.8); dron(c.tit,c.cuentan+.2,[33,45,52,60,63.9],1.7,.05,.004); gl(c.tit+.1,.30); put('trueno',c.tit+.95,trueno(2.2,.6),.7); W(c.tit+.55,toma(2,0,3.4,-2,.9),.55,-.2)
# ---------- 4. el recuerdo: calido, luego se rompe
S(c.cuentan-.35,riser(.38,.5),.35); sec(c.cuentan,c.hombre,['Am','Fadd9','C'],.42,1,.85,[1,1,1]); mel([(c.cuentan+.05,76,.44,2.5),(c.cuentan+.75,81,.40,2.),(c.hermosa-.1,84,.46,2.5),(c.hermosa+.5,83,.36,2)]); agua(c.cuentan,c.agua,.8)
sec(c.hombre,c.una,['Dm7','Am','Em'],.36,1,.80,[1,1,1.1]); mel([(c.hombre+.2,77,.36,2.5),(c.abandono,76,.40,3),(c.hijos,71,.36,3)]); [S(c.hombre+.25+i*.9,soplo(.55,350,1300,.6,1.5),.13,.35) for i in range(int((c.una-c.hombre)/.9))]
dron(c.una,c.agua,[33,45,46],1.0,1.2); sec(c.una,c.agua,['Am','F'],.30,1,.5); pasos(c.una,c.agua,3.31,'madera',.36); [chirrido(c.una+.3+i*.8,.5,(-1)**i*.4) for i in range(int((c.agua-c.una)/.8))]; [put('perc',c.una+i*(c.agua-c.una)/6,golpe(48,.6,.04),.35+.09*i) for i in range(6)]
dron(c.agua,c.desde,[33,40],.8,.3); caja([(c.agua+.15,84,.42,-.3),(c.agua+.62,81,.40,.3),(c.agua+1.1,77,.38,-.2),(c.llevo+.28,76,.5,-.3),(c.llevo+.80,71,.5,.3)]); [S(c.llevo+q,soplo(.35,3200,700),.16,p) for q,p in ((.28,-.3),(.80,.3))]; [gl(c.llevo+q,.14) for q in (.30,.82)]; agua(c.agua,c.llanto,1.6)
# ---------- 5. se levanta
W(c.desde+.05,toma(0,5.5,8.6,-3,1.),.50,.0); dron(c.desde,c.llanto,[33,34,45],1.1,1.); viento(c.desde,c.reac,1.4,260); racimo(c.busca,c.llanto-c.busca,58,.42,c.llanto-c.busca,9); S(c.busca,riser(c.llanto-c.busca,.9),.75)
# ---------- 6. el lamento
put('trueno',c.llanto,trueno(4.2,1.4),1.1); S(c.llanto,golpe(34,1.8,.05),1.2); gl(c.llanto+.02,.6); put('trueno',c.llanto+1.25,trueno(3.,.9),.9); DL=c.reac-c.llanto
capa('llanto',c.llanto+.20,toma(3,0,99,-1,1.04),1.,0); capa('llanto',c.llanto+.235,toma(3,0,99,-3.2,1.04),.45,-.6); capa('llanto',c.llanto+.26,toma(3,0,99,2.1,1.04),.30,.6); capa('llanto',c.llanto+.20,toma(4,0,99,-2,.86),.35,.2)
dron(c.llanto,c.reac,[28,33,39.9,45,46,57.9],2.2,.05,.006); racimo(c.llanto+.05,DL-.2,72,.55,.25,2)
S(c.reac,golpe(60,.5,.2),.8); racimo(c.reac,.75,79,.5,.02,3); S(c.reac+.55,pop(700,180,.12),.3); S(c.corri-.34,soplo(.42,500,5200,.6,1.),.8,-.4)
# ---------- 7. la carrera
t0,t1=c.corri,c.llegue; pasos(t0,t1,5.2,'tierra',.62); b=2/5.2; nb=int((t1-t0)/b)
for i in range(nb):
    t=t0+i*b; put('perc',t,golpe(50,.28,.08),.95 if i%2==0 else .55); put('perc',t+b/2,golpe(74,.16,.25),.4); put('perc',t+b*.75,golpe(90,.12,.3),.30)
    m=[45,45,46,45,48,46,45,44][i%8]; [cuerdas(t+q*b/4,[m,m+12],b/4*.6,1.35-.3*(q%2),.012) for q in range(4)]
    if i%4==3: put('perc',t+b*.5,chasquido(.7),1,.2)
dron(t0,t1,[33,39.9],1.2,.1); viento(t0,t1,1.6,520); [capa('llanto',t0+q,toma(0,a,a+2.0,-1,1.),.38,p) for q,a,p in ((.35,1.0,.3),(2.7,9.,-.35))]; [rama(t0+q,.30,p) for q,p in ((.7,-.6),(1.9,.6),(3.1,-.3),(4.2,.5))]; put('perc',c.eso,pizz(45,.9)); 
S(t1-.45,riser(.45,.8),.5); S(t1,golpe(42,1.2,.05),.9)
# ---------- 8. el pueblo
viento(t1,c.esta,1.0,380); pasos(t1,t1+.8*(c.oi-t1),4.6,'piedra',.55); S(t1+.35,np.concatenate([campana(45,5.,1.6)+0*0]),.8,.1); [put('fx',t1+q,campana(m,4.5,v),.7,.15) for q,m,v in ((.35,57,1.1),(.35,64.4,.6),(2.35,57,.7))]
dron(t1,c.apaga,[33,45],.6,.6); W(c.lejos0-1.0,toma(0,9.,12.4,-1,.95),.42,-.7); n=int(1.6*SR); k=np.arange(n)/SR
for q in (t1+.75*(c.oi-t1),t1+.95*(c.oi-t1)): [S(q+i*.26,soplo(.24,900,2300,.6,1.),.13) for i in range(2)]
S(c.salve+.25,soplo(.75,1900,500,.7,.7),.22); sec(c.pense,c.pero,['Fadd9'],.34,1,.5); caja([(c.pense+.1,84,.35,.2),(c.salve,81,.38,-.2)])
dron(c.pero,c.apaga,[33,34],.9,2.); caja([(c.pero+.2,76,.42,-.2),(c.cerca,72,.42,.2),(c.y2+.1,71,.42,-.1),(c.lejos,68,.5,0)]); a=c.estal; [S(a+(c.apaga-a)*i/8,tic(1.,900-40*i),.5,(-1)**i*.6) for i in range(9)]; [S(a+(c.apaga-a)*i/8,golpe(120,.12,.2),.16,(-1)**i*.6) for i in range(9)]
S(c.apaga,soplo(.4,2600,500),.35); S(c.apaga,golpe(38,1.4,.03),.8)
# silencio. un llanto muy, muy lejos. y el corazon
W(c.apaga+.35,toma(3,0,2.4,0,.9),.20,.8); [latido(c.mira+i*(.70-.05*i),.7+.12*i) for i in range(6) if c.mira+i*(.70-.05*i)<c.grito-.1]; S(c.esta-.2,riser(c.grito-c.esta+.1,.6),.55); racimo(c.deti,c.grito-c.deti,82,.12,1.0,2)
# ---------- 9. detras de ti
put('trueno',c.grito,trueno(1.6,1.4),1.); S(c.grito,golpe(36,.9,.1),1.3); racimo(c.grito,c.negro-c.grito-.02,74,1.25,.008,4); capa('llanto',c.grito,toma(5,.2,3.,2,1.3)[:int((c.negro-c.grito)*SR)],1.1,0); capa('llanto',c.grito+.01,toma(5,.2,3.,-5,1.3)[:int((c.negro-c.grito)*SR)],.6,.3)
# ---------- 10. despues del final
S(c.negro+.02,golpe(30,1.6,.02),.6); agua(c.negro+.3,c.end-.02,.6); grillos(c.vuelve-.1,c.end-.02,.9); S(c.vuelve+.03,soplo(.25,700,2600),.2,.3)
sec(c.si-.05,c.end,['C','Am','Fadd9','G'],.40,1,.6,[1.1,1,1.1,.8]); caja([(c.si,79,.42,.2),(c.si+.8,84,.36,-.2),(c.tamb,88,.40,.1)]); W(c.end-.9,toma(3,.0,1.1,-1,.95),.32,.35)
import ambiente_llorona as AL; AL.montar(toma); CAN=os.environ.get('CANCION')
# ---------- espacio y mezcla
db=lambda x: 10**(x/20); norm=lambda x,l: x*db(l)/np.sqrt((x**2).mean()+1e-12)
pi=filt(bus['piano'],'low',5200,1); pi=pi+.55*rev(pi,ir(3.2,3600,1)); cu=filt(bus['cuerdas'],'high',55); cu=cu+.45*rev(cu,ir(3.,2600,2)); pe=bus['perc']+.18*rev(bus['perc'],ir(1.2,3000,5,60)); fx=bus['fx']+.35*rev(bus['fx'],ir(1.9,5000,3)); su=filt(bus['susto'],'high',200); su=su+.4*rev(su,ir(1.6,6000,7))
ll=filt(bus['llanto'],'high',190); ll=ll+.75*rev(ll,ir(3.8,4200,8)); le=filt(filt(bus['lejos'],'band',[320,2300],1),'low',2600,1); le=.30*le+1.05*rev(le,ir(5.0,2400,9))
# corte seco al negro: nada suena despues del grito
corte=lambda x: x*np.interp(np.arange(N)/SR,[c.negro-.004,c.negro+.03,c.negro+.9,c.negro+.95],[1,.10,.02,1])[:,None]
v,sr=sf.read(f'{D}/voz_limpia.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N].astype(float)
# "esta detras de ti": mitad voz, mitad susurro (la misma voz sin cuerdas vocales: solo aire)
a,b=int((c.esta+.1)*SR),int((c.grito-.02)*SR); x=v[a:b]; from scipy.signal import stft,istft
_,_,Z=stft(x,SR,nperseg=1024,noverlap=768); mg=np.abs(Z); k9=np.ones(7)/7; mg=np.apply_along_axis(lambda q: np.convolve(q,k9,'same'),0,mg); _,su_=istft(mg*np.exp(1j*R.uniform(0,pi2,mg.shape)),SR,nperseg=1024,noverlap=768); su_=filt(filt(su_[:len(x)],'high',500),'low',9000); su_*=np.sqrt((x**2).mean()/(su_**2).mean()); v[a:b]=.95*x+.55*su_
p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=90,equalizer=f=240:t=q:w=1:g=-1,equalizer=f=3300:t=q:w=1.1:g=2.4,highshelf=f=8000:g=1.6,acompressor=threshold=-25dB:ratio=2.6:attack=8:release=140:makeup=2,deesser=i=0.25','-f','f32le','-'],input=v.astype('<f4').tobytes(),capture_output=True,check=True); v=np.frombuffer(p.stdout,'<f4')[:N].astype(float); v=np.pad(v,(0,N-len(v)))
rms=lambda x: np.sqrt((x**2).mean()); act=np.abs(v)>.02; v*=db(-19)/rms(v[act]); vs=np.stack([v,v],1); vs=(vs+.045*rev(vs,ir(.7,4600,4)))*10**(1.5/20)
iv=[]
for l in TL['lines']:
    for w in l['words']:
        if iv and w['t']-iv[-1][1]<.75: iv[-1][1]=w['e']
        else: iv.append([w['t'],w['e']])
duck=np.zeros(N); tq=np.arange(N)/SR
for a,b in iv: duck=np.maximum(duck,np.clip(np.minimum((tq-a+.22)/.18,(b+.50-tq)/.40),0,1))
duck=(duck*duck*(3-2*duck))[:,None]; baja=lambda d: 10**(-d*duck/20)
tt=np.arange(N)/SR; auto=lambda P: np.interp(tt,[p[0] for p in P],[db(p[1]) for p in P])[:,None]
if CAN: # la cancion, montada sobre la historia: calla cuando todo calla, el ritmo entra con la carrera y el pueblo cae en su parte vacia
    s0,_=sf.read(CAN); G=48.42/100; can=np.zeros((N,2)); lej=np.zeros((N,2)); B1=75.56-c.corri; L=c.end-c.vuelve
    def tramo(dst,a,b,x,ini=.02,fin=.02): n=int((b-a)*SR); i=int(x*SR); y=s0[i:i+n].copy(); q=np.arange(len(y))/SR; dst[int(a*SR):int(a*SR)+len(y)]+=y*np.clip(np.minimum(q/ini,(len(y)/SR-q)/fin),0,1)[:,None]
    def freno(dst,a,x,d=.55): n=int(d*SR); q=np.linspace(0,1,n); i=x*SR+np.cumsum((1-q)**1.3); y=np.stack([np.interp(i,np.arange(len(s0)),s0[:,k]) for k in (0,1)],1); dst[int(a*SR):int(a*SR)+n]+=y*((1-q)**.6)[:,None]
    tramo(can,0,c.callo,L,.001,.004); freno(can,c.callo,L+c.callo); tramo(can,c.yent,c.llegue,c.yent+B1,.9,.03); tramo(lej,c.llegue,c.apaga,124.0,.03,.004); freno(lej,c.apaga,124.0+c.apaga-c.llegue,.8); tramo(can,c.vuelve,c.end,0,.5,.001)
    bajo_=filt(can,'low',650,1); q=np.interp(tt,[c.yent,c.yent+.01,c.era,c.tit,c.cuentan-.1,c.cuentan+.4,c.una-.4,c.una,c.agua-.05,c.agua,c.desde,c.llanto-.05,c.llanto,c.end],[1,.12,.35,1,1,.55,.55,.9,1,.25,.30,.75,1,1])[:,None]; can=can*q+bajo_*(1-q)*1.25
    lej=filt(filt(lej,'low',1500,1),'high',120,1); lej=.65*lej+.8*rev(lej,ir(3.4,2200,21)); can=can+lej*.95; pres=can-filt(can,'low',900,1); can=can-.60*pres*duck
    can*=auto([(0,-9.5),(c.anoche-.2,-10),(c.anoche,-11.5),(c.callo,-11.5),(c.yent,-12),(c.era,-10.5),(c.tit-.02,-10),(c.tit,-6),(c.cuentan-.2,-6.5),(c.cuentan+.2,-11.5),(c.una,-10.5),(c.agua,-9.5),(c.desde,-11),(c.llanto-.1,-8),(c.llanto,-9.5),(c.reac,-9),(c.corri-.05,-8),(c.corri,-3.5),(c.corri+.12,-6.5),(c.patas-.9,-6.5),(c.patas-.2,-3.5),(c.patas,-7),(c.eso+1.25,-7.5),(c.eso+1.5,-3.5),(c.llegue-.1,-3.5),(c.llegue,-9),(c.apaga,-9),(c.vuelve,-10.5),(c.end,-9.5)]); can=filt(can,'low',7000,1); can*=db(3.2)*baja(7)*auto([(0,0),(c.llanto-.05,0),(c.llanto,2),(c.corri-.02,2),(c.corri,-.8),(c.llegue,-.8),(c.llegue+.1,.8),(c.end,0)])
    mu=corte(norm(pe,-31.5))*baja(6)*auto([(0,-60),(c.callo,-60),(c.callo+.3,0),(c.yent,0),(c.era-.2,-2),(c.cuentan-.1,0),(c.cuentan,-60),(c.agua,-60),(c.llanto-.01,-60),(c.llanto,0),(c.corri-.05,0),(c.corri,-60),(c.apaga-.05,-60),(c.apaga,0),(c.end,0)])+corte(can)
else: ga=np.interp(tt,[c.yent,c.yent+.3,c.era-.3,c.era,c.llanto-.05,c.llanto+.25,c.reac-.1,c.reac,c.corri,c.corri+.2,c.llegue-.2,c.llegue],[1,.78,.78,1,1,.60,.60,1,1,.62,.62,1])[:,None]; mu=corte(norm(pi,-28)+norm(cu,-28.5)+norm(pe,-29))*baja(7)*ga
det=bus['det']+.22*rev(bus['det'],ir(1.5,6000,31)); fo=.35*bus['fondo']+1.0*rev(filt(bus['fondo'],'low',2600,1),ir(4.2,2600,32)); am=filt(bus['amb'],'low',5200,1)*db(-12); am*=np.where((tt>c.callo)&(tt<c.callo+.05),1,1)[:,None]
am=corte(am)*baja(9); det=corte(np.tanh(det*db(-6.5)*1.4)/1.4)*baja(9.5); fo=corte(np.tanh(fo*db(-14.5)*1.4)/1.4)*baja(6)
fx=corte(norm(fx,-30))*baja(7); tr=corte(bus['trueno']+.3*rev(bus['trueno'],ir(3.,2500,11,40))); tr*=db(-9.5)/np.abs(tr).max()*baja(8); su=corte(norm(su,-30))*baja(5); gr=corte(np.tanh(ll/np.abs(ll).max()*3.2)*db(-6.5))*baja(9)+corte(np.tanh(le/np.abs(le).max()*2.4)*db(-11))*baja(6)
n=int(DUR*SR); resto_k=1-.32*np.clip(np.minimum((tt-c.era+.1)/.2,(c.tit-.03-tt)/.05),0,1)[:,None]*(tt<c.ella+.6)[:,None]*duck; fin=np.ones(N); fin[n-int(.03*SR):n]=np.linspace(1,0,int(.03*SR))
if CAN: fin[:]=1
resto=(mu+fx+su+gr+tr+am+det+fo)*resto_k; mix=(vs+resto)*fin[:,None]; print('pico previo',round(np.abs(mix).max(),2)); pm=max(1,np.abs(mix).max()/.95)
for nme,x in (('mezcla_previa',mix),('musica_sola',resto*fin[:,None])): sf.write(f'{O}/{nme}.wav',(x[:n]/max(1,np.abs(x).max()/.95)).astype(np.float32),SR)
seg=lambda x,a,b: round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); K=['sali','y','calla','ranas','yent','era','tit','cuentan','una','desde','llanto','reac','corri','llegue','pero','apaga','esta','grito','negro','vuelve','end']; pr=0
for q0 in K: b=C[q0]; print(f'{q0:8s}{pr:5.1f}-{b:4.1f} '+' '.join(f'{m} {seg(x,pr,b):6}' for m,x in (('voz',vs),('mus',mu),('amb',am),('det',det),('lej',fo),('fx',fx),('gr',gr),('su',su)))); pr=b

hab=lambda x: filt(x.mean(1),'band',[300,4000]); HV,HR=hab(vs),hab(resto); w=[]
for l in TL['lines']:
    a,b=int(l['words'][0]['t']*SR),int(l['words'][-1]['e']*SR); m=np.abs(HV[a:b])>.012; d=10*np.log10((HV[a:b][m]**2).mean()/((HR[a:b][m]**2).mean()+1e-12)); w.append(d); print(f"  voz sobre fondo {d:5.1f} dB  {' '.join(x['w'] for x in l['words'])[:46]}")
print('minimo',round(min(w),1))
