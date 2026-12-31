"""Recorta la voz y sus tiempos para una prueba corta. uso: recorta.py <datos> <salida> <desde> <hasta> <cues.json> <linea[:n]> ..."""
import sys,json,os,numpy as np,soundfile as sf
D,O,a,b,Q=sys.argv[1:6]; a,b=float(a),float(b); T=json.load(open(f'{D}/timeline.json')); os.makedirs(O,exist_ok=True); L=[]
for q in sys.argv[6:]:
    i,_,n=q.partition(':'); w=T['lines'][int(i)]['words'][:int(n) if n else None]; w=[{**x,'t':round(x['t']-a,3),'e':round(x['e']-a,3)} for x in w]; L.append({'words':w,'e':w[-1]['e']})
json.dump({'lines':L,'dur':b-a},open(f'{O}/timeline.json','w'),ensure_ascii=False); json.dump(json.load(open(Q)),open(f'{O}/cues.json','w'))
v,sr=sf.read(f'{D}/voz_limpia.wav'); o=np.zeros(int((b-a)*sr)); t=np.arange(len(o))/sr
for l in L:
    x=max(0,l['words'][0]['t']-.10); y=l['e']+.22; k=np.clip(np.minimum((t-x)/.03,(y-t)/.10),0,1); s=v[int(a*sr):int(a*sr)+len(o)]; o[:len(s)]+=s*k[:len(s)]
sf.write(f'{O}/voz_limpia.wav',o,sr); print(O,round(b-a,2),'s')
