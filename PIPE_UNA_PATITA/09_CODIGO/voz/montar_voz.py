"""Une las tomas de voz: alinea por letra, recorta silencios, ajusta tono y ritmo y crea timeline.json
uso: montar_voz.py <carpeta_tomas> <carpeta_salida> e1_n0 e2_n1 ..."""
import os,sys,json,subprocess,re,numpy as np,soundfile as sf
sys.path.insert(0,sys.argv[0].rsplit('/',1)[0]); from align import align
D,O,T=sys.argv[1],sys.argv[2],sys.argv[3:]; SR=48000; SEMI=float(os.environ.get('SEMI','0'))
GUION=[('e1','¡Hola! | Tal vez todavía | no me conozcas, | pero tengo | muchísimas historias | que quiero contarte.',2.40),
('e2','Me encanta animar, | inventar personajes | y convertir mis ideas | en pequeños mundos. | Quiero compartir | curiosidades, | historias interesantes, | aventuras | y muchas cosas | que espero que | te hagan sonreír.',.55),
('e3','Y hay algo que | me ayudaría muchísimo | a seguir creando: | conseguir un | iPhone 18 | para grabar, editar | y mejorar la calidad | de mis videos.',.75),
('e4','Mis papás me dijeron | que por ahora | pueden apoyarme con | dos millones de pesos. | Así que todavía | necesito reunir | dos millones setecientos mil | para completar mi meta.',.95),
('e5','Si quieres ayudarme, | cualquier aporte voluntario | significa muchísimo. | Y si no puedes, | puedes seguirme | y compartir mis historias.',.85),
('e6','¡Esto apenas comienza! | Una patita | ayuda a la otra.',.45)]
MAXG={',':.26,'.':.46,'…':.58,'':.14}; FINAL=5.4; TEMPO=float(os.environ.get('TEMPO','1.06'))
if os.environ.get('GUION'): J=json.load(open(os.environ['GUION'])); GUION=[tuple(x) for x in J['guion']]; FINAL=J['final']; MAXG.update(J.get('pausas',{}))   # otro video: guion en un archivo aparte
LIMPIA=lambda w: re.sub(r'([?!.])?(\.{3}|…)$',lambda m: m[1] or '…',w)   # como se ve en pantalla
def ff(x,sr,af):
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ar',str(sr),'-ac','1','-i','-','-af',af,'-ar',str(SR),'-ac','1','-f','f32le','-'],input=x.astype('<f4').tobytes(),capture_output=True,check=True); return np.frombuffer(p.stdout,'<f4').copy()
out=[];t=0.;L=[]
for (k,txt,gap),take in zip(GUION,T):
    G=txt.split(' | '); br=set(np.cumsum([len(g.split()) for g in G]).tolist()); txt=txt.replace(' | ',' '); cf=f'{D}/{take}.ali.json'
    if os.path.exists(cf): W,ch=json.load(open(cf))
    else: W,ch=align(f'{D}/{take}.wav',txt); json.dump([W,ch],open(cf,'w'))
    x,sr=sf.read(f'{D}/{take}.wav',dtype='float32'); x=x if x.ndim==1 else x.mean(1)
    words=txt.split(); assert len(W)==len(words),(len(W),len(words))
    # recorte de silencios largos (corte en el centro del silencio, con fundidos)
    segs=[];a=max(0,W[0]['t']-.06); mp=[]
    for i in range(len(W)-1):
        g=W[i+1]['t']-W[i]['e']; p=words[i][-3:]; m=MAXG['…'] if p=='...' else MAXG.get(words[i][-1],MAXG['']); 
        if g>m+.04: c=W[i]['e']+m*.6; d=W[i+1]['t']-m*.4; segs.append((a,c)); a=d
    segs.append((a,min(len(x)/sr,W[-1]['e']+.28))); y=[];pos=0.;f=int(.008*sr)
    for s,e in segs:
        z=x[int(s*sr):int(e*sr)].copy(); r=np.linspace(0,1,f); z[:f]*=r; z[-f:]*=r[::-1]; mp.append((s,e,pos)); y.append(z); pos+=len(z)/sr
    y=np.concatenate(y); M0=lambda u: next((p+u-s for s,e,p in mp if s-1e-3<=u<=e+1e-3), min(((abs(u-s),p) if u<s else (abs(u-e),p+e-s)) for s,e,p in mp)[1])
    M=lambda u: M0(u)/TEMPO
    y=ff(y,sr,f'rubberband=tempo={TEMPO}:pitch={2**(SEMI/12):.5f}:formant={os.environ.get("FORMANTE","shifted")}:pitchq=quality'); t+=gap
    pos/=TEMPO; print(k,take,'dur',round(pos,2),'conf',round(float(np.mean([w['p'] for w in W])),2),'min',min((w['p'],w['w']) for w in W))
    wd=[dict(w=LIMPIA(w['w']),t=round(t+M(w['t']),3),e=round(t+M(w['e']),3),**({'br':1} if i in br else {})) for i,w in enumerate(W)]; cs=[dict(c=c['c'],t=round(t+M(c['t']),3),e=round(t+M(c['e']),3)) for c in ch]
    L.append(dict(k=k,t=round(t,3),e=round(t+pos,3),words=wd,chars=cs)); out.append((t,y)); t+=pos
N=int((t+FINAL)*SR); v=np.zeros(N,np.float32)
for s,y in out: i=int(s*SR); v[i:i+len(y)]+=y[:N-i]
pk=np.abs(v).max(); v*=.7/pk; sf.write(f'{O}/voz_limpia.wav',v,SR)
env=[round(float(np.sqrt((v[int(i*SR/60):int(i*SR/60)+1200]**2).mean()+1e-12)),4) for i in range(int(len(v)/SR*60))]
json.dump(dict(dur=round(t+FINAL,3),lines=L,env=env),open(f'{O}/timeline.json','w'),ensure_ascii=False); print('TOTAL',round(t+FINAL,2))
