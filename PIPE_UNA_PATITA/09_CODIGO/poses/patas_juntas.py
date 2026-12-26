"""Pose 'suplica': misma ilustracion oficial 'ilusion', con las patitas libres para juntarlas al frente.
Las patas son las mismas dibujadas en la lamina; su sitio original pasa a ser pliegue de la capucha."""
import sys,json,shutil,numpy as np
from PIL import Image
from scipy import ndimage as nd
P,C=sys.argv[1],sys.argv[2]; im=np.asarray(Image.open(f'{P}/ilusion.png').convert('RGBA')).copy(); base=np.asarray(Image.open(f'{C}/ilusion_base.png').convert('RGBA')).copy()
lum=im[...,:3].mean(2); r=json.load(open(f'{C}/rig.json')); H,W=lum.shape; yy,xx=np.mgrid[:H,:W]; info=[]; bel=np.asarray(Image.open(f'{C}/ilusion_belfos.png').convert('RGBA')).copy(); bx,by=r['ilusion']['lobes']; bh,bw=bel.shape[:2]
for i,(cx,cy) in enumerate([(351,776),(924,905)]):
    m=(lum>120)&(np.hypot(xx-cx,yy-cy)<135); m=nd.binary_opening(m,iterations=9); l,_=nd.label(m); k=l[cy,cx]; m=nd.binary_closing(nd.binary_dilation(l==k,iterations=9)&(lum>95),iterations=6); m=nd.binary_fill_holes(m); print(i,'area',m.sum(),'box',np.where(m.any(0))[0][[0,-1]],np.where(m.any(1))[0][[0,-1]])
    o=nd.binary_dilation(m,iterations=17); s=im.copy(); a=nd.gaussian_filter(o.astype(float),1.6); inner=nd.binary_erosion(m,iterations=2)
    s[~m,:3]=(11,7,8); s[...,3]=(a*255).astype(np.uint8); y0,y1=np.where(o.any(1))[0][[0,-1]]; x0,x1=np.where(o.any(0))[0][[0,-1]]; y0-=4;x0-=4;y1+=5;x1+=5
    Image.fromarray(s[y0:y1,x0:x1]).save(f'{C}/suplica_pata{i}.png'); info.append([int(x0),int(y0),cx-int(x0),cy-int(y0)])
    ring=nd.binary_dilation(m,iterations=24)&~nd.binary_dilation(m,iterations=12); rgb=im[...,:3].astype(int); wine=ring&(rgb[...,0]>65)&(rgb[...,1]<60)&(rgb[...,0]>rgb[...,1]*2); near=nd.binary_dilation(nd.binary_opening(wine,iterations=2),iterations=26); m=m|(nd.binary_dilation(m,iterations=19)&near&(lum<150)); m=nd.binary_opening(m,iterations=5)
    t=nd.gaussian_filter(m.astype(float),1.6)[...,None]; g=np.clip((yy-(cy-90))/190,0,1)[...,None]; col=np.array([124,12,37])*(1-g)+np.array([92,7,26])*g; sh=1.0; new=col*sh; base[...,:3]=(base[...,:3]*(1-t)+new*t).astype(np.uint8); T2=t[by:by+bh,bx:bx+bw]; bel[...,:3]=(bel[...,:3]*(1-T2)+new[by:by+bh,bx:bx+bw]*T2).astype(np.uint8)
Image.fromarray(base).save(f'{C}/suplica_base.png'); Image.fromarray(bel).save(f'{C}/suplica_belfos.png'); [shutil.copy(f'{C}/ilusion_ojo{i}.png',f'{C}/suplica_ojo{i}.png') for i in (0,1)]
q=dict(r['ilusion']); q.pop('paws'); q['manos']=info; r['suplica']=q; json.dump(r,open(f'{C}/rig.json','w'))
