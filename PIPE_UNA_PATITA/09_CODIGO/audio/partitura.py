"""Partitura de la pelicula: misterio -> juego -> elevacion -> cuentas claras -> abrazo. Cada nota y efecto nace de cues.json (los mismos tiempos de la imagen).
uso: partitura.py <carpeta con timeline.json, cues.json, voz_limpia.wav> <salida>"""
import sys; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from instrumentos import *
from types import SimpleNamespace
c=SimpleNamespace(**C); A=lambda i,j=0: TL['lines'][i]['words'][j]['t']
def ritmo(t0,t1,acordes,v=.42,cu=.5,kick=1,sh=1,sn=1,pz=0,bj=1):
    """acordes=[(nombre,pulsos)...]; el pulso se ajusta para empezar y terminar exactamente en los cortes"""
    n=sum(k for _,k in acordes); b=(t1-t0)/n; i=0
    for ch,k in acordes:
        lo,hi=V[ch]; no=[lo[0],lo[1],*hi]; ta=t0+i*b
        if cu: cuerdas(ta-.12,[lo[1]]+hi,k*b+.2,cu,.6)
        for q in range(k):
            t=ta+q*b; P(t,no[0] if q==0 else no[2+q%3],v+(.06 if q==0 else 0),b*2); P(t+b/2,no[2+(q*2+1)%3]+(12 if q%2 else 0),v-.10,b*1.4)
            if bj and q%2==0: put('perc',t,bajo(lo[0] if lo[0]<46 else lo[0]-12,b*1.5,.8*bj))
            if kick and q%2==0: put('perc',t,bombo(.75*kick))
            if sn and q%2==1: put('perc',t,chasquido(.42*sn),1,.12)
            if sh: [put('perc',t+x*b,shaker((.9,.45,.65,.45)[z]*sh),1,.35) for z,x in enumerate((0,.25,.5,.75))]
            if pz: put('perc',t+b*.5,pizz(no[2+(q+1)%3]+12,.55*pz),1,-.35); put('perc',t+b*.75,pizz(no[3]+12,.35*pz),1,.4)
        i+=k
    return b
# 1. EL PRIMER CONTACTO: cuarto a oscuras, una nota sola, la pantalla que despierta
cuerdas(.0,[45,52],c.hola-.2,.55,.9); mel([(.42,76,.34,3),(1.12,83,.26,2.5),(1.70,81,.24,2)])
sec(c.hola-.02,c.encanta,['C','Am','Fadd9','G'],.37,1,.40,[1.0,1.1,1.2,.7]); mel([(c.hola,79,.42,2.5),(c.hola+.02,84,.36,2.5),(c.ladea,83,.28,2.5),(c.pero,81,.32,2)])
sec(c.encanta,c.toque,['Gsus'],.34,2,.7)
# 2. MI MUNDO: juego y ritmo
bt=ritmo(c.abre-.02,c.sueno,[('C',4),('G/B',4),('Am',4),('F',4),('C/E',2),('Dm7',2),('G',2)],.40,.45,1,1,1,1)
mel([(c.abre,84,.48,2),(c.inventar,79,.34,1.2),(c.personajes,81,.36,1.2),(c.personajes+.42,84,.36,1.5),(c.convertir+.25,76,.30,1.5),(c.convertir+.6,79,.32,1.5),(c.convertir+.9,84,.36,2),(c.curio2,86,.32,1.5),(c.libro+.3,88,.34,1.5),(c.avent+.1,91,.38,1.8),(c.sonreir,88,.40,2.5),(c.sonreir+.35,84,.34,2.5)])
# 3. EL SUENO: respira, se eleva y aparece el telefono
sec(c.sueno,c.tel,['Am','Fadd9','Gsus'],.36,1,.85,[1.1,1,.9]); mel([(c.sueno+.1,76,.36,3),(c.mira,79,.34,2.5),(c.portal,81,.32,2)])
ritmo(c.tel,c.meta,[('Fadd9',3),('G',2),('Am',3),('F',3)],.44,1.0,1,.7,.6,0,1.1); mel([(c.tel,79,.50,3),(c.tel+.02,84,.46,3),(c.iphone,88,.46,3),(c.iphone+.45,86,.36,2),(c.grabar,84,.38,2),(c.editar,83,.34,2),(c.calidad,84,.38,2),(c.tarjeta,89,.40,3)])
# 4. LA META REAL: cuentas claras
sec(c.meta,c.dos-.1,['Am','Em','F'],.32,1,.35,[1,1,1.1]); T=c.dos-.1; sec(T,c.falta,['C'],.42,2,.65); sec(c.falta,c.completar-.1,['F','C/E','Dm7'],.36,2,.55); sec(c.completar-.1,c.sol,['Gsus','G'],.42,2,.95); mel([(c.padres,76,.34,2.5),(c.pesos,84,.42,3),(c.falta+.3,81,.32,2.5),(c.setec,79,.32,2),(c.mil,86,.42,3)])
# 5. UNA INVITACION: el abrazo
sec(c.sol,c.signif,['Cadd9','G/B','Am'],.44,2,.95,[1.2,1,1]); sec(c.signif,c.puedes,['F'],.44,2,1.0); sec(c.puedes,c.comienza,['C/E','F','G'],.40,2,.7); mel([(c.sol,79,.48,3),(c.sol,84,.42,3),(c.ayudarme,83,.32,2),(c.aporte,81,.32,2),(c.signif,84,.44,3),(c.signif+.45,86,.38,2.5),(c.puedes,79,.32,2),(c.seguir,83,.34,2),(c.comparte,84,.36,2)])
h=c.choca; ritmo(c.comienza,h-.02,[('F',2),('G',2)],.44,1.0,.9,.8,.7); mel([(c.comienza+.1,81,.40,1.5),(c.comienza+.75,83,.42,1.5),(c.una+.1,86,.42,1.2)])
q=c.cierre; arp(h,q,'Cadd9',.50,0,2,(1,2,3,4,3,4)); cuerdas(h-.1,[48,55,64,67,72],q-h+.3,1.1,.35); mel([(h,84,.54,3.5),(h,88,.44,3.5)])
sec(q,q+3.5,['Am','F','G'],.38,2,.75,[1,1,1]); mel([(q+.12,79,.36,2.5),(q+.75,84,.40,2.5),(q+1.5,81,.32,2.5),(q+2.3,83,.34,2.5)]); u=q+3.5; cuerdas(u-.1,[48,55,64,67,72],DUR-u-.9,.95,.4); mel([(u,48,.44,4),(u,64,.36,4),(u,67,.34,4),(u,76,.40,4),(u+.28,79,.36,4),(u+.56,84,.44,4)])
# ---- efectos: pegados a la imagen y ubicados en el espacio
ambiente(0,c.encanta,1.0,70,420); ambiente(c.sol,c.end,.45,400,2600); ambiente(c.avent-.15,c.sonrie,1.6,500,3200)
S(c.on,golpe(58,.5,.05),.42); S(c.on,bip(3400,.22,1),.28,.05); S(c.on+.02,soplo(.35,2600,700),.10); S(c.on+.12,lapiz(.92),.30,-.25); [S(c.color+i*.09,campana([79,84,88,91][i],1.3),.15,-.2+.15*i) for i in range(4)]; S(c.color,soplo(.7,500,2600),.09,.1)
S(c.oreja,pop(520,900,.07),.16); S(c.oreja+.09,pop(600,980,.06),.12); S(c.giro-.05,soplo(.36,500,2800),.16); [S(c.giro+i*.055,campana(88+[0,3,7,10,12,15,19][i],.7),.08,-.6+.2*i) for i in range(7)]; S(c.giro+.26,golpe(95,.22,.2),.32); [S(c.hola+.05+i*.21,soplo(.16,900,2200),.06,-.3+.3*(i%2)) for i in range(3)]
S(c.cerca-.05,soplo(.3,400,1300),.08); S(c.ladea,pop(300,430,.16),.10); [(S(c.nombre+i*.15+.29,golpe(120+14*i,.2,.25),.42,-.35+.23*i),S(c.nombre+i*.15+.29,campana([72,76,79,84][i],1.4),.20,-.35+.23*i),S(c.nombre+i*.15,soplo(.3,2600,600),.06,-.35+.23*i)) for i in range(4)]
S(c.encanta-.04,soplo(.35,700,2400),.09); S(c.toque-.32,soplo(.36,500,1600),.09,-.3); S(c.toque,campana(84,2.0),.30,-.25); S(c.toque,campana(91,1.7),.18,-.25); S(c.toque,golpe(64,.6,.05),.45,-.1); S(c.abre,soplo(.85,260,5200,.6,1.3),.34); [S(c.abre+.05+i*.05,campana(84+[0,2,4,7,9,12,14,16,19,21][i],.9),.09,-.6+.13*i) for i in range(10)]
for i,(t,p) in enumerate(((c.inventar+.30,-.5),(c.personajes+.08,.5),(c.personajes+.42,.1))): S(t-.12,soplo(.16,1500,3800),.10,p); S(t,pop([300,240,360][i],[820,620,1000][i],.13),.40,p); S(t+.02,campana([79,76,84][i],1.1),.17,p)
S(c.personajes+.62,soplo(1.0,500,1900,.7,1.2),.12,.4); [(S(c.convertir+.24+i*.30,pop(170+40*i,420+90*i,.22),.34,[-.5,.5,-.2][i]),S(c.convertir+.32+i*.30,campana([79,84,88][i],1.5),.16,[-.5,.5,-.2][i])) for i in range(3)]; S(c.convertir,soplo(1.5,250,1500,.6,1.4),.10)
[S(getattr(c,k)-.17,soplo(.36,700,3400,.5),.20,p) for k,p in (('curios',.3),('libro',.3),('avent',.3),('sonrie',-.3),('sueno',.3),('puedes',.3))]
[S(c.curios+.36+i*.22,pop(380+70*i,680+120*i,.10),.24,[-.4,.4,.1][i]) for i in range(3)]; S(c.curio2-.05,campana(93,1.4),.14,.2); S(c.curio2-.2,bip(1300,.18),.20,.2)
S(c.libro+.02,lapiz(.18,.8),.22,-.2); S(c.libro+.10,soplo(.45,300,2200),.13); [S(c.libro+.16+i*.09,pop(220+55*i,520+100*i,.11),.24,[-.1,-.5,-.3,.5,.4][i]) for i in range(5)]; [S(c.libro+.55+i*.1,campana([88,91,95][i],1.2),.12,.4-.3*i) for i in range(3)]
S(c.avent+.05,soplo(1.5,500,2600,.7,1.),.20,-.1); S(c.sonreir-.28,pop(280,560,.14),.28); [S(c.sonreir+i*.09,campana([84,88,91,96][i],1.6),.15,-.3+.2*i) for i in range(4)]
S(c.mira-.08,pop(300,480,.12),.14,-.2); S(c.portal-.35,riser(c.tel-c.portal+.35),.42); S(c.tel,golpe(44,1.5,.04),.62); S(c.tel+.02,campana(67,2.6),.20); S(c.tel+.05,soplo(1.2,3800,500,.5,.8),.12,.2); S(c.iphone-.25,soplo(.5,700,4200),.13,-.2); [S(c.iphone+i*.05,campana([88,91,95,100][i],1.8),.13,-.3+.2*i) for i in range(4)]
S(c.grabar-.15,soplo(.45,500,2800),.14,.1); [S(c.grabar+.28+i*.16,bip(1180,.075),.55,.15) for i in range(2)]; S(c.editar-.03,tic(1,1500),.6,.1); [S(c.editar+.08+i*.10,pop(1100-120*i,520,.03),.30,-.1+.15*i) for i in range(4)]; S(c.calidad+.02,soplo(.75,900,5200,.4,1.4),.13,.2); S(c.tarjeta-.12,campana(96,1.4),.14,.2)
S(c.tarjeta-.02,soplo(.5,500,3000),.16); S(c.tarjeta+.42,golpe(105,.24,.2),.34); [S(c.tarjeta+.15+i*.055,tic(.7,1700+30*i),.20,-.2) for i in range(int((c.meta-.15-c.tarjeta-.15)/.055))]; S(c.meta-.1,soplo(.5,2400,500),.14); [S(c.meta+.12+i*.05,tic(.7,1500+20*i),.22) for i in range(19)]; S(c.meta+1.08,campana(88,1.8),.20)
S(c.padres,pop(320,640,.11),.24,-.3); S(c.dos-.70,pop(260,620,.13),.26,-.4); t0,t1=c.dos-.30,c.pesos; SC=(60,62,64,67,69,72,74,76,79,81,84); [S(t0+(t1-t0)*(i/len(SC))**.9,campana(m+12,1.2),.13+.008*i,-.6+.5*i/len(SC)) for i,m in enumerate(SC)]; [S(t0+i*.2856/2,golpe(150,.07,.3),.13,-.6+.05*i) for i in range(int((t1-t0)/.1428))]; S(t1,campana(96,2.2),.24,-.05); S(t1,golpe(120,.2,.2),.34)
S(c.falta+.05,soplo(.6,500,2200),.12,.3); S(c.falta+.58,golpe(110,.18,.2),.32,.35); [S(c.falta+.62+i*.065,tic(.8,1900+20*i),.22,.1) for i in range(int((c.setec+.42-c.falta-.62)/.065))]; S(c.mil,campana(91,2.2),.26,.15); S(c.mil,campana(86,2.2),.18,.15); S(c.completar+.1,pop(320,700,.12),.22,.3); S(c.sol-.75,riser(.78),.36)
S(c.sol,golpe(50,1.2,.03),.40); S(c.sol+.05,campana(79,2.6),.16); [S(c.camina+(i+1)*.4987,golpe(92+8*(i%2),.12,.3),.34,(-1)**i*.12) for i in range(3)]; S(c.aporte-.15,soplo(.3,600,1800),.09,-.2); S(c.signif,pop(260,560,.14),.32); [S(c.signif+.05+i*.08,campana([84,88,91,96,100][i],1.8),.15,-.4+.2*i) for i in range(5)]; [S(c.signif-.05+i*.09,soplo(.3,500,1500),.07,-.8+.2*i) for i in range(8)]
S(c.seguir-.10,pop(360,860,.12),.34,-.35); S(c.seguir+.02,campana(88,1.2),.16,-.35); S(c.comparte-.10,pop(420,980,.12),.34,.35); S(c.comparte+.02,campana(91,1.2),.16,.35); S(c.comparte+.05,soplo(.5,900,3600),.12,.5)
S(c.comienza,soplo(.8,300,2400,.6,1.2),.18); [S(c.comienza+.06+i*.07,soplo(.28,500,1700),.09,-.8+.2*i) for i in range(9)]; [S(c.comienza+.1+i*.09,pop(260+40*i,520+70*i,.09),.14,-.7+.2*i) for i in range(8)]; S(c.una-.02,pop(300,560,.12),.20); S(h-.45,soplo(.46,400,2600,.5,2.),.20,-.4)
pal=filt(R.normal(size=int(.12*SR)),'band',[450,3400])*np.exp(-np.arange(int(.12*SR))/SR/.020); S(h,pal,.62,-.15); S(h,golpe(125,.24,.15),.60,-.1); [S(h+i*.05,campana([84,88,91,96,100,103][i],2.3),.17,-.4+.16*i) for i in range(6)]
[S(q+.12+i*.09+.28,golpe(125+12*i,.18,.22),.30,-.3+.2*i) for i in range(4)]; S(q+.14,pop(240,620,.15),.30); S(q+.60,pop(420,900,.11),.24,.4); S(q+.66,campana(91,1.6),.14,.3); S(q+2.4,campana(88,1.8),.10,.2)
# ---- espacio y mezcla
def ir(T,lp,seed): r=np.random.default_rng(seed); n=int(T*1.3*SR); t=np.arange(n)/SR; x=r.normal(size=(n,2))*np.exp(-t*6.9/T)[:,None]; x[:int(.018*SR)]=0; x=filt(filt(x,'low',lp),'high',180); return x/np.sqrt((x**2).sum(0))
rev=lambda x,I: np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in (0,1)],1)
pi=filt(bus['piano'],'low',5200,1); pi=pi+.42*rev(pi,ir(2.6,3800,1)); cu=filt(bus['cuerdas'],'high',150); cu=cu+.5*rev(cu,ir(2.8,3000,2)); fx=bus['fx']+.32*rev(bus['fx'],ir(1.6,6000,3)); pe=bus['perc']+.12*rev(bus['perc'],ir(.8,5000,5))
v,sr=sf.read(f'{D}/voz_limpia.wav'); v=np.pad(v,(0,max(0,N-len(v))))[:N]
p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar','48000','-ac','1','-i','-','-af','highpass=f=110,equalizer=f=260:t=q:w=1:g=-2,equalizer=f=3400:t=q:w=1.1:g=2.6,highshelf=f=8000:g=2,acompressor=threshold=-24dB:ratio=2.6:attack=8:release=140:makeup=2,deesser=i=0.25','-f','f32le','-'],input=v.astype('<f4').tobytes(),capture_output=True,check=True); v=np.frombuffer(p.stdout,'<f4')[:N].astype(float); v=np.pad(v,(0,N-len(v)))
rms=lambda x: np.sqrt((x**2).mean()); act=np.abs(v)>.02; v*=10**(-19/20)/rms(v[act]); vs=np.stack([v,v],1); vs=vs+.075*rev(vs,ir(.7,5000,4))
e=np.sqrt(np.convolve(v**2,np.ones(2400)/2400,'same')); k=np.zeros(N); s=0.; ek=np.clip(e[::48]/.05,0,1); q=np.zeros(len(ek))
for i,z in enumerate(ek): s+=(z-s)*(.035 if z>s else .0035); q[i]=s
duck=np.interp(np.arange(N),np.arange(len(q))*48,q)[:,None]
db=lambda x: 10**(x/20); norm=lambda x,l: x*db(l)/np.sqrt((x**2).mean()+1e-12)
mu=norm(pi,-25.5)+norm(cu,-31)+norm(pe,-31); mu*=1-.42*duck; fx=fx*db(-2.5)*(1-.30*duck); fade=np.clip((DUR-np.arange(N)/SR)/1.3,0,1)[:,None]**1.4
mix=(vs+mu+fx)*fade; n=int(DUR*SR); pk=np.abs(mix).max(); print('pico previo',round(pk,2))
for nme,x in (('mezcla_previa',mix),('musica_sola',(mu+fx)*fade),('musica_instrumental',(norm(pi,-20)+norm(cu,-25.5)+norm(pe,-25.5))*fade),('voz_mezcla',vs*fade)): sf.write(f'{O}/{nme}.wav',(x[:n]/max(1,np.abs(x).max()/.95)).astype(np.float32),SR)
seg=lambda x,a,b: round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); K=['hola','nombre','toque','curios','sonrie','sueno','tel','meta','dos','falta','sol','signif','comienza','choca','cierre','end']; pr=0
for q0 in K: b=C[q0]; print(f'{q0:7s}{pr:6.1f}-{b:5.1f}  voz {seg(vs,pr,b):6}  musica {seg(mu,pr,b):6}  fx {seg(fx,pr,b):6}'); pr=b
