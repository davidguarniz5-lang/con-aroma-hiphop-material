"""Mezcla compartida: trae la voz al frente (ecualiza, comprime) y aparta la musica y los efectos mientras alguien habla.
uso: from mezcla_voz import *  (despues de escribir la partitura) ; mezclar(volumenes)"""
from efectos import *
def ir(T,lp,seed,hp=180): r=np.random.default_rng(seed); n=int(T*1.3*SR); t=np.arange(n)/SR; x=r.normal(size=(n,2))*np.exp(-t*6.9/T)[:,None]; x[:int(.018*SR)]=0; x=filt(filt(x,'low',lp),'high',hp); return x/np.sqrt((x**2).sum(0))
rev=lambda x,I: np.stack([fftconvolve(x[:,k],I[:,k])[:len(x)] for k in (0,1)],1); db=lambda x: 10**(x/20); norm=lambda x,l: x*db(l)/np.sqrt((x**2).mean()+1e-12)
pi_=filt(bus['piano'],'low',5000,1); pi_=pi_+.60*rev(pi_,ir(3.4,3600,1)); cu=filt(bus['cuerdas'],'high',50); cu=cu+.50*rev(cu,ir(3.2,2600,2)); ba=filt(bus['bajo'],'low',1400,1); gu=filt(bus['guit'],'low',6000,1); gu=gu+.30*rev(gu,ir(1.8,4200,12)); tr=filt(filt(bus['tromp'],'low',4200,1),'high',220); tr=.6*tr+.75*rev(tr,ir(2.6,3600,13)); pe=bus['perc']+.18*rev(bus['perc'],ir(1.3,2800,5,60))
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
seg=lambda x,a,b: round(20*np.log10(np.sqrt((x[int(a*SR):int(b*SR)]**2).mean())+1e-9),1); hab=lambda x: filt(x.mean(1),'band',[300,4000])
def mezclar(auto_mus,niv=None,bajada=8,cola=.6,golpes=-6.5):
    q=dict(piano=-33,cuerdas=-31,guit=-29.5,perc=-27.5,bajo=-27,tromp=-34,amb=-38,det=-31,cancion=-20.5); q.update(niv or {}); vacio=lambda x: np.abs(x).max()<1e-7; no=lambda x,l: x*0 if vacio(x) else norm(x,l)
    mus=no(pi_,q['piano'])+no(cu,q['cuerdas'])+no(gu,q['guit'])+no(pe,q['perc'])+no(ba,q['bajo'])+no(tr,q['tromp']); mus=mus+(bus['cancion'][:N]*db(q['cancion']) if 'cancion' in bus else 0); mus=mus-.45*(mus-filt(mus,'low',1100,1))*duck; mus*=baja(bajada)*auto(auto_mus)
    g=go*0 if vacio(go) else np.tanh(go/np.abs(go).max()*1.8)*db(golpes)*baja(bajada+1); d=np.tanh(no(det,q['det'])*1.5)/1.5*baja(bajada); a=no(am,q['amb'])*baja(5)
    resto=mus+g+d+a; n=int(DUR*SR); fin=np.ones(N); k=int(cola*SR); fin[n-k:n]=np.linspace(1,0,k)**1.3; fin[n:]=0; ini=np.minimum(1,np.arange(N)/SR/.05); mix=(vs+resto)*(fin*ini)[:,None]
    sf.write(f'{O}/mezcla_previa.wav',(mix[:n]/max(1,np.abs(mix).max()/.95)).astype(np.float32),SR); HV,HR=hab(vs),hab(resto); w=[]
    for l in TL['lines']:
        for m0 in range(0,len(l['words']),4):
            ws=l['words'][m0:m0+4]; x,y=int(ws[0]['t']*SR),int(ws[-1]['e']*SR); m=np.abs(HV[x:y])>.012; e=10*np.log10((HV[x:y][m]**2).mean()/((HR[x:y][m]**2).mean()+1e-12)); w.append(e); print(f"  voz sobre fondo {e:5.1f} dB  {' '.join(z['w'] for z in ws)}")
    print('pico previo',round(np.abs(mix).max(),2),'| minimo voz/fondo',round(min(w),1),'| musica',seg(mus,0,DUR),'golpes',seg(g,0,DUR),'detalles',seg(d,0,DUR),'ambiente',seg(a,0,DUR))
