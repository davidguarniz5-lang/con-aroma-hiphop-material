"""Musica y sonido de las tres pruebas del video 5: A juego, B patio de noche, C jardin de dia. Musica ORIGINAL; no usa ni imita la del juego.
uso: partitura_pruebas.py <datos> <salida> <A|B|C>"""
import sys; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from efectos import *
Q=sys.argv[3]; bus['bajo']=np.zeros((N,2))
def pad(t0,t1,ns,g,att=.5): cuerdas(t0-.1,ns,t1-t0+.1,g,att)
def corte(t,g=.55): GG(t,golpe(50,.6,.05),g)                       # golpe grave y corto en el cambio de plano
def pasos(ts,g=.5): [GG(t,golpe(62,.22,.16),g*(1 if i%2 else .8),(-1)**i*.15) for i,t in enumerate(ts)]
if Q=='A':
    e8=.30; ac=[[33,57,60,64],[29,57,60,65],[36,55,60,64],[31,55,59,62]]
    def base(a,b,v=1.,p=1.):
        for i,t in enumerate(rejilla(a,b,e8)):
            q=ac[(i//8)%4]; k=i%8
            if k in (0,3,6): put('bajo',t,bajo(q[0]+(12 if k==6 else 0),.42,1.),.62*v)
            if k in (0,4): put('perc',t,bombo(.8),.75*v)
            if k%2: put('perc',t,shaker(.5),.5*v,.3)
            if k in (1,3,5,6): GU(t,q[1+(i*2)%3]+12*(k==6),.40*p,.7,(-1)**i*.3)
    base(.05,c.a4-.05); pad(0,c.a3,[45,57,60,64],.5,.3); pad(c.a3,c.a4,[41,53,57,60,65],.55,.2); [corte(t) for t in (c.a2,c.a3)]
    crece(c.zomb,.9,.22); corte(c.a4,.8); GG(c.zomb,golpe(42,1.2,.05),.9); dron(c.a4,c.a5+.3,[33,40,45],.8,.1); X(c.zomb,campana(57,2.0,1.),.20)
    corte(c.a5,.7); pasos([c.a5+.35+i*.62 for i in range(int((c.a6-c.a5-.3)/.62))],.75); [put('bajo',c.a5+.35+i*.62,bajo(33-(i%2),.5,1.),.7) for i in range(int((c.a6-c.a5-.3)/.62))]; pad(c.a5,c.a6,[33,45,52,60],.55,.4); dron(c.a5,c.a6,[33,45],.45,.3)
    corte(c.a6,.8); base(c.a6+.05,c.guep+.45,1.05,.8); cruza(c.guep+.05,.7,.30,2200,480); pad(c.a6,c.a7,[41,53,57,60],.45,.2)
    corte(c.a7,.7); GG(c.nofun+.62,golpe(40,1.3,.04),.8); pad(c.a7,c.end-.2,[33,45,52,57,60],.6,.15); [GU(c.nofun+.62+i*.02,m,.45,1.8,-.2+.13*i) for i,m in enumerate([45,52,57,60,64])]
    grillos(c.a3,c.end,.55); subgrave(c.a4,c.a6,.35,40)
    import mezcla_voz as mz; mz.mezclar([(0,2),(c.a4,2),(c.a5,1),(c.a6,2),(c.end,2)],dict(amb=-43))
if Q=='B':
    grillos(0,c.end,1.); subgrave(0,c.end,.16,52); [A(t,gota(520+90*(i%5))*.8,.050*(.5+.5*R.random()),(-1)**i*.5+.2) for i,t in enumerate(np.sort(R.uniform(.1,c.end-.3,15)))]
    n=int(c.end*SR); k=np.arange(n)/SR; A(0,rms_(filt(rn((n,2)),'band',[260,900],1)*(.35+.65*np.clip(np.sin(pi2*.31*k+1)*np.sin(pi2*.17*k)+.4,0,1))[:,None])*orilla(n,.8,.8)[:,None],.32)      # el agua toca el borde
    H=[(0.,[38,50,57,62,66]),(c.soy-.1,[35,50,54,59,66]),(c.esta-.05,[43,50,55,59,66]),(c.y-.1,[45,52,57,61,64]),(c.diez-.1,[38,50,57,62,66]),(c.ult-.1,[34,46,53,58,62]),(c.es-.05,[33,45,52,57,60])]
    for i,(t,q) in enumerate(H):
        e=H[i+1][0] if i+1<len(H) else c.end-.1; pad(t,e+.15,q,.75,.35); put('bajo',t,bajo(q[0],min(1.4,e-t),1.),.5)
        [GU(u,q[1+j%4]+12,.40,1.8,(-1)**j*.28) for j,u in enumerate(rejilla(t,e,.31))]
    [P(t,m,v,d) for t,m,v,d in ((.35,78,.34,2.2),(.80,81,.30,2.2),(c.pipe,78,.34,2.),(c.pipe+.31,86,.30,2.4))]; cruza(c.soy-.45,.5,.10,500,1700); GG(c.soy-.12,golpe(70,.25,.15),.35)
    [X(c.diez+i*.07,campana([86,90,93][i],1.8,.8),.13,-.3+.3*i) for i in range(3)]; GG(c.diez,golpe(50,.8,.05),.55); GG(c.es,golpe(38,1.6,.03),.75); dron(c.ult,c.end-.2,[33,45],.5,.5); X(c.es+.9,campana(69,2.2,.9),.12,.2)
    import mezcla_voz as mz; mz.mezclar([(0,3),(c.soy,2),(c.fin,2),(c.end,3)],dict(amb=-36,perc=-60),cola=.7)
if Q=='C':
    brisa(0,c.end,.55,200,900); [pajaro(t,.28,p,b) for t,p,b in ((.35,-.6,2700),(1.0,.7,3200),(2.25,-.4,3000),(c.exi+.75,.6,2800),(c.exi+1.55,-.6,3300))]
    H=[(0.,[43,50,55,59,62]),(c.sec-.05,[36,52,55,60,64]),(c.dos+.1,[43,50,55,59,67]),(c.el-.05,[38,50,57,62,66])]; f1=c.no-.04
    for i,(t,q) in enumerate(H):
        e=H[i+1][0] if i+1<len(H) else f1; pad(t,e+.1,q,.55,.3); put('bajo',t,bajo(q[0],.6,1.),.55); [GU(u,q[1+(j*2)%4]+(12 if j%3 else 0),.46,1.1,(-1)**j*.3) for j,u in enumerate(rejilla(t,e,.21))]; [put('perc',u,shaker(.4),.35,.3) for u in rejilla(t,e,.42)]
    GG(c.sec,golpe(60,.5,.08),.5); X(c.sec,campana(79,1.4,.8),.13); [X(c.giras-.02+i*.06,campana([83,86,91][i],1.2,.7),.10,-.3+.3*i) for i in range(3)]
    for i in range(6): t=c.no+.02+.11*i; n=int(.42*SR); k=np.linspace(0,1,n); X(t,np.sin(pi2*np.cumsum(620*(.34/1)**k*(1-.05*i))/SR)*np.sin(np.pi*k)**.8*.30,.20,(-1)**i*.5); X(t+.75,rms_(filt(rn(int(.16*SR)),'band',[240,1500]))*np.hanning(int(.16*SR))*2.2,.16,(-1)**i*.5)   # cada flor se recoge y toca la tierra
    pad(f1+.1,c.end-.2,[40,52,55,59,62],.50,.9); P(c.exi+.70,71,.32,2.6); P(c.exi+1.15,67,.28,2.6)
    import mezcla_voz as mz; mz.mezclar([(0,0),(c.no,0),(c.end,0)],dict(amb=-38,guit=-31),cola=.7)
