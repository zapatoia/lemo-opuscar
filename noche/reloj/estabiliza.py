"""Filtro temporal con compensación de movimiento: quita el hervor del reductor de ruido.
Promedia cada fotograma con sus vecinos (±R) solo donde coinciden; lo que cambia de verdad se queda igual.
Uso: estabiliza.py DIR_ENTRADA DIR_SALIDA [PLANO:INI-FIN ...]   (se salta los ya hechos)"""
import cv2, numpy as np, os, sys
from multiprocessing import Pool
N={'A':72,'B':72,'C':120}; R=3; T=13.
yy,xx=np.mgrid[0:1080,0:1920].astype('f4')
gris=lambda a:cv2.cvtColor(a,cv2.COLOR_BGR2GRAY)
def flujo(ref,src):
    # A media resolución y suavizado: sigue los objetos, no el ruido.
    p=lambda a:cv2.GaussianBlur(cv2.resize(gris(a),(960,540),interpolation=cv2.INTER_AREA),(0,0),1.2)
    f=cv2.DISOpticalFlow_create(2).calc(p(ref),p(src),None)
    f=cv2.GaussianBlur(cv2.medianBlur(f,5),(0,0),3)
    return cv2.resize(f,(1920,1080),interpolation=cv2.INTER_LINEAR)*2
def filtra(D,s,i):
    lee=lambda j:cv2.imread(f'{D}/{s}_{j:04d}.png')
    b=lee(i); bf=b.astype('f4'); ac=bf.copy(); w=np.ones((1080,1920,1),'f4')
    for j in range(max(1,i-R),min(N[s],i+R)+1):
        if j==i: continue
        n=lee(j); f=flujo(b,n)
        n=cv2.remap(n,xx+f[...,0],yy+f[...,1],cv2.INTER_CUBIC,borderMode=cv2.BORDER_CONSTANT,borderValue=(0,0,0)).astype('f4')
        dif=n-bf
        # Diferencia local de estructura (suavizada) y de píxel: ambas deben ser pequeñas.
        e=np.abs(cv2.GaussianBlur(dif,(0,0),4)).max(2); q=cv2.GaussianBlur(np.abs(dif).max(2),(0,0),1.5)
        k=np.exp(-(e/(T*.45))**2-(q/T)**2)[...,None]*np.exp(-(abs(j-i)/3.)**2)
        ac+=n*k; w+=k
    return np.clip(ac/w+.5,0,255).astype('u1')
def uno(a):
    cv2.setNumThreads(1); D,O,s,i=a; o=f'{O}/{s}_{i:04d}.png'
    if not os.path.exists(o): cv2.imwrite(o+'.tmp.png',filtra(D,s,i)); os.replace(o+'.tmp.png',o)
if __name__=='__main__':
    D,O=sys.argv[1:3]; os.makedirs(O,exist_ok=True); t=[]
    for g in sys.argv[3:] or [f'{s}:1-{n}' for s,n in N.items()]:
        s,r=g.split(':'); a,b=map(int,r.split('-')); t+=[(D,O,s,i) for i in range(a,b+1)]
    with Pool(int(os.environ.get('P',4))) as p: p.map(uno,t,1)
