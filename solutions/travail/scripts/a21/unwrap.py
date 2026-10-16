import numpy as np, math, json, sys
from PIL import Image
sys.path.insert(0,'/private/tmp/claude-501/-Users-nbrown-code-personnal-exkalibur-fable/bdddf0bf-827c-4aff-b713-5a21a862a9f6/scratchpad/chantier4/scripts')
from rect import make_T, c0, S
T,u,k=make_T('inner'); Ti=np.linalg.inv(T)
im=Image.open(S+'/work/w2014_half.png'); a=np.asarray(im)
ROT=-1.29  # axe d'Arthur dans le repère redressé
# bande des noms (rho 820-985), 0.1°/px, angle relatif à l'axe d'Arthur, sens horaire
th=np.arange(0,360,0.1); rho=np.arange(985,815,-1)
TH,RH=np.meshgrid(th,rho)
ang=np.radians(TH+ROT)
vx=RH*np.sin(ang); vy=-RH*np.cos(ang)
X=c0[0]+Ti[0,0]*vx+Ti[0,1]*vy; Y=c0[1]+Ti[1,0]*vx+Ti[1,1]*vy
strip=a[np.clip(np.round(Y).astype(int),0,a.shape[0]-1),np.clip(np.round(X).astype(int),0,a.shape[1]-1)]
Image.fromarray(strip).save(S+'/work/band_strip.png')
for i in range(6):
    Image.fromarray(strip[:,i*600:(i+1)*600]).resize((1200,340)).save(S+f'/work/band_{i}.png')
# vue redressée complète (pour l'annotation) 2000x2000, échelle 1 px = 1 unité redressée
N=2100; xs=np.arange(N)-N/2; X2,Y2=np.meshgrid(xs,xs)
# rotate rectified frame so Arthur axis is up
r=math.radians(ROT); vx=X2*math.cos(r)-Y2*math.sin(r); vy=X2*math.sin(r)+Y2*math.cos(r)
X=c0[0]+Ti[0,0]*vx+Ti[0,1]*vy; Y=c0[1]+Ti[1,0]*vx+Ti[1,1]*vy
ok=(X>=0)&(X<a.shape[1]-1)&(Y>=0)&(Y<a.shape[0]-1)
img=a[np.clip(np.round(Y).astype(int),0,a.shape[0]-1),np.clip(np.round(X).astype(int),0,a.shape[1]-1)]
img[~ok]=0
Image.fromarray(img).save(S+'/work/table_redressee.png')
