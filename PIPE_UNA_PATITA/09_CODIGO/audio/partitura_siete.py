"""Partitura y efectos del video 4 (7 dias siendo un asesino serial en Colombia; dramatizacion hipotetica). Suspenso original: latidos, cuerdas, piano y sonidos de cada lugar, todo sintetizado aqui.
Cada golpe nace de los mismos tiempos que la imagen (cues.json). uso: partitura_siete.py <datos> <salida>"""
import sys; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from efectos import *
def pad(t0,t1,ns,g,att=1.): cuerdas(t0-.1,ns,t1-t0+.1,g,att)
# ================= 1 · la calle: respiracion, sirena lejana y una fanfarria que se apaga
respira(.02,.52,.42); respira(.62,.62,.38,1); GG(.44,golpe(40,1.4,.04),.9); lluvia(.3,c.d1,.17,30); sirena(.5,c.no,.42); subgrave(.4,c.siete-.1,.85,36,.5)
[latido(t,.80) for t in rejilla(1.5,c.siete-.4,.92)]; dron(.6,c.siete-.15,[33,45,46],.75,1.2); crece(c.siete-.12,.9,.36); agudo(c.colo-.3,c.siete-.14,81,.8)
estalla(c.siete-.14,.95,40); dron(c.siete-.14,c.no,[28,33,45,48],1.15,.04); X(c.siete+.05,campana(57,2.4,1.),.26)
G1=rejilla(c.no,c.sin1,.30); [pulso(t,[33,33,36,33,41,40,36,33][i%8],.62) for i,t in enumerate(G1)]; pad(c.no,c.sin1,[45,52,57],.34,.4)
for t,m,d in ((c.sin1+.02,57,.24),(c.sin1+.30,64,.24),(c.sin1+.58,69,.5)): tromp(t,m,d,.42,.2)      # la fanfarria del heroe...
n=int(.40*SR); X(c.sin2-.04,np.sin(pi2*np.cumsum(np.linspace(430,48,n))/SR)*np.linspace(1,0,n)**.6*.24,.7)   # ...se frena: sin musica
estalla(c.miedo+.02,1.0,42); agudo(c.miedo,c.vict,83,.9); GG(c.vict,golpe(58,.6,.25),.8); P(c.vict+.03,57,.55,2.6); P(c.vict+.03,69,.42,2.2); estalla(c.cons,.95,38); dron(c.cons,c.ytodo,[28,33,34,45],1.3,.04); X(c.cons+.02,filt(np.sin(pi2*np.cumsum(np.linspace(620,1250,int(.30*SR)))/SR),'band',[400,2000])*np.hanning(int(.30*SR))*.25,.55,.4)
[X(c.ytodo+.20+i*.42,campana([81,76,77,72,74,69,71][i%7],1.4,.8),.17,(-1)**i*.5) for i in range(int((c.d1-c.ytodo-.3)/.42))]; dron(c.ytodo,c.d1,[33,45],.55,.6); agudo(c.cuenta-.7,c.d1-.02,84,.9); crece(c.d1-.02,.8,.28)
# ================= 2 · dia 1: el cuarto, el reloj y el trueno
GG(c.d1+.05,golpe(38,1.5,.04),.9); subgrave(c.d1,c.fam-.1,.7,34); lluvia(c.d1,c.fam,.15,20,1); [X(t,tic(.9,1250 if i%2 else 1000),.42,.45) for i,t in enumerate(rejilla(c.d1+.3,c.deci-.12,.5))]; dron(c.d1+.2,c.deci-.1,[33,40,45],.6,1.4); cello(c.d1+.4,45,1.5,.55); cello(c.ctrl-.2,46,1.3,.55)
[X(c.deci-.10+q,bip(980,.09),1.5,.3) for q in (0,.16)]; GG(c.deci-.08,golpe(44,1.1,.08),1.0); dron(c.deci,c.destr,[33,34,45],1.0,.2); crece(c.destr,.55,.30); trueno(c.destr,1.05); trueno(c.destr+.24,.5); [latido(c.destr+.35+i*.5,.8) for i in range(max(1,int((c.fam-c.destr-.5)/.5)))]
# ================= 3 · la mesa servida: piano y un reloj
[X(t,tic(.9,1300 if i%2 else 1050),.30,-.4) for i,t in enumerate(rejilla(c.fam+.4,c.d2-.1,.98))]; pad(c.fam,c.pierde,[45,57,60,64],.42); pad(c.pierde,c.d2-.1,[41,53,57,60],.48); mel([(c.fam+.15,69,.40,2.6),(c.fam+.15,45,.36,3.),(c.pierde-.3,72,.34,2.2),(c.persona,71,.34,2.),(c.jamas-.05,65,.38,2.6),(c.jamas-.05,41,.36,3.),(c.casa,64,.40,3.)]); metal(c.casa+.42,.10,.2,2100,.6)
# ================= 4 · dia 2: Medellin de dia; la luz se va con la palabra pesadilla
G4=rejilla(c.d2+.05,c.rostro,.25); [GU(t,[45,57,60,64,57,60,43,55][i%8]+0,.48 if i%4 else .66,1.,(-1)**i*.25) for i,t in enumerate(G4)]; [put('perc',t,shaker(.55),1,.3) for t in G4[1::2]]; cruza(c.d2+.35,2.0,.34,260,900); [metal(c.d2+.8+i*.17,.05,.4,1500) for i in range(8)]; [pajaro(c.d2+q,.18,p) for q,p in ((.4,-.7),(1.7,.6))]; GG(c.d2+.02,golpe(50,.6,.12),.7)
X(c.rostro-.05,rms_(filt(rn(int(.20*SR)),'band',[1500,6500]))*np.hanning(int(.20*SR))*2.6,.40,.4); GG(c.rostro+.05,golpe(62,.45,.3),.7); P(c.rostro+.05,69,.42,2.4); P(c.nombre-.05,76,.40,2.4); P(c.nombre-.05,45,.40,2.6); pad(c.rostro,c.para,[45,57,60,64],.50); mel([(c.yuna+.1,72,.36,2.),(c.donde-.35,71,.34,2.4),(c.donde-.35,40,.34,3.)])
pad(c.para,c.esu,[41,53,57,60],.42); mel([(c.para+.1,65,.34,2.2),(c.inter-.2,69,.32,2.)]); crece(c.pesa,.8,.30); agudo(c.esu,c.pesa,82,.8); estalla(c.pesa,.95,38); dron(c.pesa,c.d3-.1,[28,33,34,46],1.25,.05); [latido(c.pesa+.45+i*.55,.85) for i in range(max(1,int((c.d3-c.pesa-.6)/.55)))]
# ================= 5 · dia 3: la investigacion: pizzicato, plumon y fotos
GG(c.d3+.05,golpe(42,1.,.06),.8); G5=rejilla(c.d3+.1,c.d4-.1,.24); [put('perc',t,pizz([45,52,57,52,46,53,57,53][i%8],1.),.80,(-1)**i*.25) for i,t in enumerate(G5)]; [put('perc',t,tic(.5,1700),1,.35) for i,t in enumerate(G5) if i%4==2]; dron(c.d3,c.d4-.1,[33,45],.45,1.); zumba(c.d3,c.d4,.10,100)
X(c.recon-.2,lapiz(c.paso+.35-c.recon+.2,.9),.30,.1); [(X(t,pop(420,900,.08),.45,p),GG(t,golpe(80,.25,.2),.5)) for t,p in ((c.recon+.02,-.3),((c.recon+c.paso)/2+.1,.1),(c.paso+.25,.4))]; [(P(c.ycada+.35+i*.34,[69,70,75][i%3],.36,1.6),X(c.ycada+.35+i*.34,pop(300,720,.12),.42,(-1)**i*.4)) for i in range(3)]; pulso(c.preg,33,.9,.3); GG(c.preg,golpe(44,.9,.05),.7)
# ================= 6 · dia 4: la cortina, el balon y el farol
GG(c.d4+.05,golpe(46,.9,.06),.6); GU(c.d4+.1,45,.6,1.8); GU(c.d4+.4,60,.4,1.5,.2); GU(c.d4+.7,64,.4,1.5,-.2); pad(c.d4,c.fami,[45,57,60],.34); brisa(c.d4,c.d5,.20,130,480); cortina(c.barrio+.15,c.ruti+.25,.62)
[X(t,rms_(filt(rn(int(.12*SR)),'band',[1800,5200]))*np.hanning(int(.12*SR))*1.6,.10,.7) for t in np.arange(c.ruti-.9,c.ruti-.1,.17)]
u=np.linspace(0,1,4000); b=1-(1-np.clip(u,0,1)**1.25)**3; tb=c.fami+.1+u*(c.desa+.45-c.fami-.1); [GG(tb[np.argmin(np.abs(b-k*np.pi/21))],golpe(150,.14,.35),.62*max(.12,1-k*np.pi/21),.1) for k in range(1,7)]
pad(c.fami,c.tranq,[41,53,57,60],.42); dron(c.miedo2,c.d5-.1,[33,34,45],.75,1.2); grillos(c.miedo2,c.d5,.12); [X(c.tranq-.35+q,filt(rn(int(.05*SR)),'band',[900,5200])*np.exp(-np.arange(int(.05*SR))/SR/.010),.34,.5) for q in (0,.13,.21,.38)]; zumba(c.tranq-.1,c.d5,.16,120); mel([(c.fami+.1,65,.36,2.4),(c.miedo2-.3,64,.34,2.2),(c.desa,57,.40,3.),(c.desa,69,.32,3.)])
# ================= 7 · dia 5: los titulares y, detras, la familia
G7=rejilla(c.d5+.05,c.titu-.12,.21); [pulso(t,[33,33,45,33,40,33,43,40][i%8],.70) for i,t in enumerate(G7)]; [put('perc',t,tic(.6,2300),1,(-1)**i*.4) for i,t in enumerate(G7)]; GG(c.d5+.05,golpe(48,.8,.15),.9); [X(c.d5+.1+i*.16,bip([880,1175,988,1318][i%4],.07),.42,(-1)**i*.6) for i in range(12)]; [obtur(c.noti+q-.1,.55,p) for q,p in ((0,-.6),(.42,.7),(.75,-.3),(1.5,.5),(1.86,-.7),(2.3,.2),(2.62,.6))]; dron(c.d5,c.pais-.1,[33,45],.6,.3)
estalla(c.pais-.02,.95,42); dron(c.pais,c.titu,[28,33,45,46],1.1,.05); [X(c.pais+.1+i*.19,campana(81+[0,3,7,10][i%4],.6,.7),.10,(-1)**i*.7) for i in range(int((c.titu-c.pais-.2)/.19))]
piedra(c.titu-.10,.85,.42); GG(c.titu+.74,golpe(52,.5,.2),.7); pad(c.hay-.1,c.d6-.1,[41,53,57,60,65],.85,.5); cello(c.hay,53,1.9,.8); mel([(c.hay,69,.44,2.6),(c.hay,41,.42,3.),(c.just-.5,72,.40,2.2),(c.just,76,.42,2.4),(c.just,45,.40,2.6)])
# ================= 8 · dia 6: la lampara, el pulso que sube y el espejo
zumba(c.d6,c.d7-.1,.22,120); GG(c.d6+.05,golpe(36,1.6,.04),1.0); subgrave(c.d6,c.yano,.9,35); dt=np.linspace(.86,.40,30); q=c.d6+.35+np.cumsum(dt)-dt[0]; [latido(t,.95) for t in q[q<c.yano-.1]]; piedra(c.pres-.2,c.yano-c.pres,.24); dron(c.pres-.2,c.yano-.05,[33,34,45,46],1.05,1.4); agudo(c.pres,c.yano-.04,83,.9); GG(c.yano-.02,golpe(50,.8,.15),1.0)
X(c.yano+.3,tic(.8,1100),.3); X(c.yano+1.1,tic(.8,1300),.3); subgrave(c.yano+.2,c.nada-.1,.45,34); crece(c.nada-.02,.55,.24); pad(c.nada,c.d7-.1,[45,52,57,60,64],.80,.25); GG(c.nada,golpe(40,1.5,.04),.9); P(c.nada+.02,69,.44,2.6); P(c.nada+.5,64,.38,2.4)
# ================= 9 · dia 7: el juzgado: cuerdas solemnes
GG(c.d7+.05,golpe(40,1.6,.05),1.0); X(c.d7+.05,campana(45,3.6,1.2),.36); pad(c.d7,c.deci2,[33,45,52,57,60],.85,.5); pad(c.deci2,c.fan,[41,53,57,60],.85,.5); cello(c.d7+.5,45,1.5,.8); cello(c.deci2,41,1.4,.8); cello(c.pes2,40,1.3,.9); [tom(c.pes2+.2+i*.22,40,.5*(1-.15*i)) for i in range(4)]
pad(c.fan,c.caso,[40,52,56,59],.70,.4); aire(c.crim-.40,.34,.24,1500,300); GG(c.crim+.02,golpe(88,.30,.6),1.2); GG(c.crim+.02,golpe(44,1.,.08),1.0); dron(c.caso,c.con,[33,45],.8,.1); pad(c.con,c.yjus,[41,53,57,60,65],.80,.3); P(c.con+.1,69,.42,2.4); P(c.con+.1,41,.40,2.6)
pad(c.yjus,c.s7-.1,[43,55,59,62,67],.85,.3); [metal(c.yjus+.1+i*.42,.12*(1-i*.15),(-1)**i*.4,1900+200*i,.6) for i in range(5)]; X(c.resp+.1,campana(67,2.6,1.),.28); cello(c.yjus,43,2.,.9)
# ================= 10 · siete fichas y todas las vidas que tumban
subgrave(c.s7,c.domr,.55,34); X(c.s7+.05,tic(.8,1100),.4); [ficha(c.dom0+(i+1)*c.domd,.62+.05*i,-.4+.12*i,1250-70*i) for i in range(6)]; [P(c.dom0+(i+1)*c.domd,[69,67,65,64,62,60][i],.34,1.4) for i in range(6)]; crece(c.domr+.1,.7,.26)
[ficha(c.domr+.12+.16*k+.045*j+.10,.42,(-1)**j*.5,820-60*k) for k in range(4) for j in range(3)]; estalla(c.domr+.18,.95,36); GG(c.domr+.62,golpe(38,1.6,.05),1.0); pad(c.muchas,c.crimen-.2,[33,45,48,52],.60,.2); P(c.vidas,57,.44,3.2); P(c.vidas,45,.42,3.4)
# ================= 11 · amanece
def abre(a,b,q,v): [GU(t,([q[0]]+q[1:]+q[1:][::-1])[i%6],(.58 if i%6==0 else .34)*v,1.3,.12*(-1)**i) for i,t in enumerate(rejilla(a,b,.30))]
brisa(c.crimen,c.end,.24,140,520); grillos(c.crimen,c.te2+1.,.10); pad(c.crimen,c.te2,[41,53,57,60],.60); mel([(c.crimen+.35,65,.40,2.6),(c.ley-.3,64,.36,2.2),(c.crimen+.35,41,.38,3.)])
pad(c.te2,c.soy-.2,[43,55,59,62],.72); mel([(c.te2,67,.40,2.4),(c.respo-.05,71,.38,2.2),(c.respo-.05,43,.38,2.6)]); GG(c.respo,golpe(44,1.,.05),.55)
Q=[(c.soy-.1,[48,55,60,64]),(c.yesta,[45,57,60,64]),(c.nunca-.1,[41,57,60,65]),(c.rea-.1,[43,55,59,62]),(c.logo,[48,55,60,64]),(c.logo+1.8,[48,55,60,67])]
for i,(t,q) in enumerate(Q): e=Q[i+1][0] if i+1<len(Q) else c.end-.7; abre(t,e,q,.9); pad(t,e,q,.72,.5); P(t+.02,q[0],.42,2.2)
mel([(c.pipe,76,.38,1.6),(c.yesta+.3,72,.34,1.8),(c.nunca,77,.36,1.8),(c.rea,74,.38,1.6),(c.logo+.1,79,.40,1.6),(c.logo+.7,76,.36,1.6),(c.logo+1.3,84,.40,2.4)]); X(c.logo-.05,pop(320,760,.12),.5); [X(c.logo+.3+i*.08,campana([84,88,91,96][i],1.3,.8),.15,-.4+.27*i) for i in range(4)]; [pajaro(t,.24,p) for t,p in ((c.soy+.2,-.7),(c.nunca+.4,.7),(c.logo+.9,-.5),(c.logo+2.,.6))]
# ================= mezcla: la voz manda
def ir(T,lp,seed,hp=180): r=np.random.default_rng(seed); n=int(T*1.3*SR); t=np.arange(n)/SR; x=r.normal(size=(n,2))*np.exp(-t*6.9/T)[:,None]; x[:int(.018*SR)]=0; x=filt(filt(x,'low',lp),'high',hp); return x/np.sqrt((x**2).sum(0))
rev=lambda x,I: np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in (0,1)],1); db=lambda x: 10**(x/20); norm=lambda x,l: x*db(l)/np.sqrt((x**2).mean()+1e-12)
pi_=filt(bus['piano'],'low',5000,1); pi_=pi_+.60*rev(pi_,ir(3.4,3600,1)); cu=filt(bus['cuerdas'],'high',50); cu=cu+.50*rev(cu,ir(3.2,2600,2)); gu=filt(bus['guit'],'low',6000,1); gu=gu+.30*rev(gu,ir(1.8,4200,12)); tr=filt(filt(bus['tromp'],'low',4200,1),'high',220); tr=.6*tr+.75*rev(tr,ir(2.6,3600,13)); pe=bus['perc']+.18*rev(bus['perc'],ir(1.3,2800,5,60))
det=bus['det']+.26*rev(bus['det'],ir(1.8,5600,31)); go=bus['golpes']+.24*rev(bus['golpes'],ir(2.6,2200,11,45)); am=filt(bus['amb'],'low',6000,1)
v,sr=sf.read(f'{D}/voz_limpia.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N].astype(float)
p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=75,equalizer=f=170:t=q:w=1:g=1.4,equalizer=f=320:t=q:w=1.1:g=-1.2,equalizer=f=3300:t=q:w=1.1:g=2.4,highshelf=f=8000:g=1.4,acompressor=threshold=-25dB:ratio=2.6:attack=8:release=140:makeup=2,deesser=i=0.25','-f','f32le','-'],input=v.astype('<f4').tobytes(),capture_output=True,check=True); v=np.frombuffer(p.stdout,'<f4')[:N].astype(float); v=np.pad(v,(0,N-len(v)))
rms=lambda x: np.sqrt((x**2).mean()); act=np.abs(v)>.02; v*=db(-17.5)/rms(v[act]); vs=np.stack([v,v],1); vs=vs+.05*rev(vs,ir(.9,4200,4))
iv=[]
for l in TL['lines']:
    for w in l['words']:
        if iv and w['t']-iv[-1][1]<.55: iv[-1][1]=w['e']
        else: iv.append([w['t'],w['e']])
tt=np.arange(N)/SR; duck=np.zeros(N)
for a,b in iv: duck=np.maximum(duck,np.clip(np.minimum((tt-a+.16)/.14,(b+.36-tt)/.30),0,1))
duck=(duck*duck*(3-2*duck))[:,None]; baja=lambda d: 10**(-d*duck/20); auto=lambda P: np.interp(tt,[p[0] for p in P],[db(p[1]) for p in P])[:,None]
mus=norm(pi_,-29)+norm(cu,-28.5)+norm(gu,-32)+norm(tr,-36)+norm(pe,-28); pres=mus-filt(mus,'low',1100,1); mus=mus-.45*pres*duck   # la voz se queda con su franja
mus*=baja(8)*auto([(0,2),(c.siete,2),(c.no,2),(c.sin2-.02,2),(c.sin2+.10,-22),(c.miedo-.05,-22),(c.miedo,3),(c.d1,2),(c.fam,1.5),(c.d2,2),(c.d3,2),(c.d5,2.5),(c.titu,2),(c.d6,2),(c.yano,1),(c.nada,1.5),(c.d7,2.5),(c.s7,1.5),(c.crimen,1.5),(c.soy,1.5),(c.end,1.5)])
go=np.tanh(go/np.abs(go).max()*2.0)*db(-5.2)*baja(9); det=np.tanh(norm(det,-30)*1.5)/1.5*baja(8); am=norm(am,-37)*baja(7)
resto=mus+go+det+am; n=int(DUR*SR); fin=np.ones(N); fin[n-int(.45*SR):n]=np.linspace(1,0,int(.45*SR))**1.3; fin[n:]=0; ini=np.minimum(1,np.arange(N)/SR/.004); mix=(vs+resto)*(fin*ini)[:,None]; print('pico previo',round(np.abs(mix).max(),2))
for nme,x in (('mezcla_previa',mix),('musica_sola',resto*fin[:,None])): sf.write(f'{O}/{nme}.wav',(x[:n]/max(1,np.abs(x).max()/.95)).astype(np.float32),SR)
seg=lambda x,a,b: round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); pr=0
for q0 in ('voz','siete','no','miedo','ytodo','d1','fam','d2','para','d3','d4','d5','titu','d6','yano','d7','caso','s7','crimen','soy','logo','end'): b=C[q0]; print(f'{q0:7}{pr:5.1f}-{b:5.1f} '+' '.join(f'{m} {seg(x,pr,b):6}' for m,x in (('voz',vs),('mus',mus),('golp',go),('det',det),('amb',am)))); pr=b
hab=lambda x: filt(x.mean(1),'band',[300,4000]); HV,HR=hab(vs),hab(resto); w=[]
for l in TL['lines']:
    a,b=int(l['words'][0]['t']*SR),int(l['words'][-1]['e']*SR); m=np.abs(HV[a:b])>.012; d=10*np.log10((HV[a:b][m]**2).mean()/((HR[a:b][m]**2).mean()+1e-12)); w.append(d); print(f"  voz sobre fondo {d:5.1f} dB  {' '.join(x['w'] for x in l['words'])[:46]}")
print('minimo',round(min(w),1))
