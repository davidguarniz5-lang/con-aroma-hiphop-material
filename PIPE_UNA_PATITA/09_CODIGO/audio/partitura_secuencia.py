"""Musica y sonido de la secuencia de prueba del video 5. Tema ORIGINAL (La menor, travieso y nocturno); no usa ni copia la musica del juego ni la del video de referencia.
uso: partitura_secuencia.py <datos> <salida> [sin]   (sin = solo voz y efectos, para ponerle musica en TikTok)"""
import sys; sys.path.insert(0,sys.argv[0].rsplit('/',1)[0] if '/' in sys.argv[0] else '.')
from efectos import *
SIN=len(sys.argv)>3 and sys.argv[3]=='sin'; bus['bajo']=np.zeros((N,2)); BPM=122; b=60/BPM
M=(lambda *a,**k: None) if SIN else put
# ---------- instrumentos del tema
def caja_(v=1): n=int(.22*SR); k=np.arange(n)/SR; return v*(filt(rn(n),'band',[900,6500])*np.exp(-k/.055)*.85+np.sin(pi2*np.cumsum(190*(1+.6*np.exp(-k/.01)))/SR)*np.exp(-k/.05)*.7)
def palma(v=1): n=int(.16*SR); k=np.arange(n)/SR; e=sum(np.exp(-np.maximum(0,k-q)/.007)*(k>=q) for q in (0,.011,.022))+.6*np.exp(-np.maximum(0,k-.03)/.045)*(k>=.03); return v*.5*filt(rn(n),'band',[1000,3600])*e
def marimba(m,v=1): n=int(.55*SR); k=np.arange(n)/SR; w=f(m); return v*.5*(np.sin(pi2*w*k)*np.exp(-k/.16)+.30*np.sin(pi2*3.93*w*k)*np.exp(-k/.045)+.10*np.sin(pi2*9.6*w*k)*np.exp(-k/.012))*np.minimum(1,k/.002)
def caña(m,d,v=1): # clarinete travieso
    n=int((d+.05)*SR); k=np.arange(n)/SR; w=f(m)*(1-.035*np.exp(-k/.018)); ph=pi2*np.cumsum(w*(1+.004*np.sin(pi2*5.5*k)*np.clip(k-.12,0,1)))/SR; e=np.minimum(1,k/.012)*np.clip((d+.05-k)/.05,0,1); return v*.32*filt(sum(np.sin(h*ph)/h**1.15 for h in (1,3,5,7,9)),'low',3200)*e
def tuba(m,d,v=1): n=int((d+.06)*SR); k=np.arange(n)/SR; w=f(m); e=np.minimum(1,k/.010)*np.exp(-k/.34)*np.clip((d+.06-k)/.05,0,1); return v*.6*(np.sin(pi2*w*k)+.55*np.sin(pi2*2*w*k)+.28*np.sin(pi2*3*w*k)+.12*np.sin(pi2*4*w*k))*e
def stab(t,ns,v=.6): [M('tromp',t,sum(np.sin(pi2*f(m)*h*np.arange(int(.30*SR))/SR)/h for h in range(1,8))*np.exp(-np.arange(int(.30*SR))/SR/.11)*np.minimum(1,np.arange(int(.30*SR))/SR/.008)*.22,v,-.3+.2*i) for i,m in enumerate(ns)]
AC=[(33,[57,60,64]),(33,[57,60,64]),(29,[57,60,65]),(28,[56,59,64])]          # Am  Am  F  E
MEL=[(0,69),(.5,72),(1,71),(1.5,69),(2,76),(3,75),(3.5,76),(4,69),(4.5,72),(5,71),(5.5,69),(6,68),(7,64),(8,65),(8.5,69),(9,72),(9.5,69),(10,77),(11,76),(11.5,75),(12,76),(12.5,71),(13,68),(13.5,71),(14,74),(14.5,72),(15,71)]
def tema(a,z,v=1.,mel=1.,bat=1.,desde=0):
    k=0
    while a+k*b/2<z-.03:
        t=a+k*b/2; q=k+desde*2; B,ch=AC[(q//8)%4]; p=q%8
        if p%2==0: M('bajo',t,tuba(B+(7 if p in (2,6) else 0),b*.42,1),.74*v)
        else: [M('guit',t,pizz(m,1),.62*v,-.25+.25*i) for i,m in enumerate(ch)]
        if bat:
            if p in (0,4) or (p==3 and q%16>8): M('perc',t,bombo(1),.95*bat*v)
            if p in (2,6): M('perc',t,caja_(.55),.55*bat*v,.05); M('perc',t,palma(.8),.55*bat*v,-.1)
            M('perc',t,shaker(.7 if p%2 else .45),.55*bat*v,.3)
            if p==7: M('perc',t+b/4,shaker(.5),.45*bat*v,.3)
        k+=1
    if mel:
        for r in range(4):
            for q,m in MEL:
                t=a+(q-desde%16+16*r)*b
                if a-.01<=t<z-.05: M('piano',t,marimba(m,1),.70*mel*v,.18); M('tromp',t,caña(m-12 if m>74 else m,b*.38,1),.40*mel*v,-.2)
def corte(t,g=.6): GG(t,golpe(52,.5,.08),g)
def salta_(t,g=.5,p=0): X(t,np.sin(pi2*np.cumsum(np.linspace(190,430,int(.13*SR)))/SR)*np.hanning(int(.13*SR))**.7*.5,g*.55,p)
def cae_(t,g=.6,p=0): GG(t,golpe(74,.20,.30),g,p); X(t,rms_(filt(rn(int(.12*SR)),'band',[900,4200])*np.exp(-np.arange(int(.12*SR))/SR/.03)),g*.7,p)
def agua(t,g,d=.9,p=0): # chapoteo: golpe hueco, cortina de agua y burbujas
    n=int(d*SR); k=np.arange(n)/SR; X(t,rms_(filt(rn((n,2)),'band',[500,5200],1)*(np.exp(-k/(.16*d))*np.minimum(1,k/.006))[:,None])*2.0,g,p); GG(t,golpe(88,.34,.35),g*.8,p); [X(t+.05+.05*i+.03*R.random(),gota(R.uniform(420,1300)),g*.9*(1-.05*i),R.uniform(-.6,.6)) for i in range(int(14*d))]
# ---------- musica
fin3=c.b5+.04
tema(c.g1+.0,c.g4-.02,1.,.9); stab(c.g1,[57,64,69,76],.8); stab(c.diez,[57,60,64,69],.8)
tema(c.g4,c.b1-.06,.55,.0,.0); [M('perc',t,shaker(.6),.5,.3) for t in rejilla(c.g4,c.b1-.05,b/4)]; crece(c.b1,.75,.22)
tema(c.b1,c.b3,1.,1.,1.); stab(c.b1,[57,64,69,72],.9); tema(c.b3,c.b4,.72,.9,.35,desde=round((c.b3-c.b1)/b)); tema(c.b4,fin3-.10,1.,1.,1.,desde=round((c.b4-c.b1)/b))
if not SIN: # alguien se mueve en el patio: se corta el tema
    cuerdas(c.b5+.02,[45,52,56,59],c.b6-c.b5+.1,.55,.10); dron(c.b5,c.b7,[33,34],.55,.15); cuerdas(c.b6-.02,[44,50,53,59,62],c.b7-c.b6,.75,.06); [M('piano',c.b5+.22+i*.21,marimba(m,.8),.45,.2) for i,m in enumerate((69,68,67,66,65,64)) if c.b5+.22+i*.21<c.b6]
    [M('perc',t,golpe(48,.25,.05),.75) for t in rejilla(c.b5+.05,c.b7-.1,.42)]
tema(c.g5+.02,c.g7-.02,1.,1.,1.); stab(c.g5+.02,[57,64,69,76],.55); stab(c.g6,[53,60,65,69],.7); stab(c.eran,[56,59,64,68],.8); stab(c.zfin,[57,60,64,69],1.); M('bajo',c.zfin,tuba(33,.8,1),1.); M('perc',c.zfin,bombo(1),1.); M('piano',c.fin+.10,marimba(81,.8),.55)
# ---------- sonidos: cada uno responde a algo que se ve
salta_(c.g1+.02,.7); GG(c.g1+.03,golpe(120,.12,.5),.6); X(c.g1+.10,pop(500,210,.10),.55,.3)                       # el lanzaguisantes dispara
corte(c.g2,.75); [X(c.g2+.10+q,filt(rn(int(.09*SR)),'band',[300,1500])*np.hanning(int(.09*SR))*.7,.30,p) for q,p in ((0,-.4),(.19,.4))]
GG(c.g3+.02,golpe(40,.7,.10),1.); piedra(c.g3,.35,.30); [GG(t,golpe(66,.30,.30),.8) for t in (c.diez,c.diez+.26)]; X(c.diez,campana(81,1.,.8),.18)
cruza(c.g4-.10,.32,.22,500,2600); subgrave(c.g4,c.b1,.3,46)
cruza(c.b1-.34,.62,.55,260,3800); GG(c.b1,golpe(38,.9,.05),1.); agua(c.b1-.02,.22,.6)
per=.36; [ (salta_(c.b1+per*(i-.12),.35,.3-.2*i), cae_(c.b1+per*(i-.12+.72),.5,.3-.2*i)) for i in range(1,4) if c.b1+per*(i+.6)<c.b2]; X(c.pipe,campana(88,.9,.8),.16,.1)
cruza(c.b2-.10,.24,.20,700,3000); per=.33; [(salta_(c.b2+per*(i-.2),.35,-.2+.1*i), cae_(c.b2+per*(i-.2+.72),.55,-.2+.1*i)) for i in range(0,5) if c.b2+per*(i-.2)>c.b2-.02 and c.b2+per*(i+.5)<c.b3]
[X(c.b2+.30+q,rms_(filt(rn(int(.20*SR)),'band',[1600,6000])*np.hanning(int(.20*SR))),.34,p) for q,p in ((0,.5),(.36,.2),(.62,-.4))]      # hojas que rozan la camara
cruza(c.b3-.10,.26,.26,2400,500); agua(c.toque,.42,.7,.35); [X(c.toque+q,gota(w),.5,.35) for q,w in ((.24,620),(.50,760),(.74,900))]
A(c.b1,rms_(filt(rn((int((c.b5-c.b1)*SR),2)),'band',[260,900],1)*lento(int((c.b5-c.b1)*SR),2.2,.2)[:,None])*orilla(int((c.b5-c.b1)*SR),.2,.3)[:,None],.5); grillos(c.b1,c.b7,.9)
[(corte(q,.5),X(q+.03,pop(320+80*i,760+120*i,.12),.42,-.2+.2*i)) for i,q in enumerate((c.b4,c.r1,c.r2))]; X(c.todos,campana(88,1.,.8),.13); X(c.todos+.06,campana(93,1.,.8),.12,.2)
X(c.ruido-.02,rms_(filt(rn(int(.34*SR)),'band',[700,4500])*(.3+.7*np.abs(np.sin(pi2*9*np.arange(int(.34*SR))/SR)))*np.hanning(int(.34*SR))),1.1,.75); GG(c.ruido+.14,golpe(46,.9,.05),1.); cruza(c.ruido+.10,.24,.30,500,2800)                       # algo se mueve entre las matas
GG(c.b6,golpe(36,1.3,.04),1.1); trueno(c.b6+.02,.30,1.4); GG(c.b6+.42,golpe(46,.30,.03),.8); GG(c.b6+.59,golpe(40,.30,.02),.55)
salta_(c.salto-.02,.9,-.3); cruza(c.salto,c.cae-c.salto+.05,.34,500,2600); agua(c.cae,.85,1.1); GG(c.cae,golpe(44,.8,.2),1.1)
[GG(t,golpe(66,.30,.30),.55) for t in (c.g5+.04,c.uno)]; X(c.uno,campana(81,1.1,.8),.18); corte(c.g6,.8); cruza(c.g7-.10,.26,.28,2600,500)
corte(c.g7,.75); GG(c.zfin,golpe(40,1.2,.05),1.1); [X(c.eran-.12+q,filt(rn(int(.12*SR)),'band',[260,1300])*np.hanning(int(.12*SR))*.7,.32,p) for q,p in ((0,-.4),(.22,.4),(.46,-.1))]
import mezcla_voz as mz
mz.mezclar([(0,3),(c.g4,1),(c.b1,3),(c.b2-.3,1.5),(c.b3,2.5),(c.b5,1),(c.b7,1),(c.g5,1),(c.g6-.1,3),(c.fin,3.5),(c.end,3)],dict(guit=-28,perc=-25.5,bajo=-26,tromp=-31,piano=-28.5,cuerdas=-30,amb=-40,det=-29),bajada=8,cola=.35,golpes=-7.5)
