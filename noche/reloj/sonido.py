"""Sonido sintetizado: tic-tac sincronizado con el escape + ambiente grave y piano suave."""
import numpy as np, math, sys
from scipy.signal import butter, sosfilt, fftconvolve
from scipy.io import wavfile
SR=48000; D=11.0; n=int(SR*D); t=np.arange(n)/SR; rg=np.random.default_rng(3)
L=np.zeros((n+SR*4,2))
def bp(x,a,b): return sosfilt(butter(2,[a,b],'bandpass',fs=SR,output='sos'),x)
def add(x,at,g=1,pan=0.):
    i=int(at*SR); 
    if i<0: return
    L[i:i+len(x),0]+=x*g*math.cos((pan+1)*math.pi/4); L[i:i+len(x),1]+=x*g*math.sin((pan+1)*math.pi/4)
def tick(hi):
    m=int(SR*.22); tt=np.arange(m)/SR; o=np.zeros(m)
    for d,g in ((0,.5),(.011,.35),(.026,1.)):          # desbloqueo, impulso y caída del áncora
        k=int(d*SR); e=tt[:m-k]
        s=rg.standard_normal(m-k)*np.exp(-e/.0016)*.8
        for f,q,a in ((3150,.012,.5),(4870,.009,.42),(7340,.006,.3),(1480,.016,.35),(620,.02,.3)):
            s=s+a*np.sin(2*np.pi*f*hi*e+rg.random()*6)*np.exp(-e/q)
        o[k:]+=g*s
    return bp(o,350,12000)
HB=.6; k=1
while True:                                            # mismos cruces por cero que escena.py
    at=(k*math.pi-.6)/(2*math.pi*HB)
    if at>D-.2: break
    g=.30 if at<3 else .34 if at<6 else .30*(1-.62*min(1,(at-6)/4))
    add(tick(1.0 if k%2 else .93),at,g,(-.15 if at<3 else .1)); k+=1
def note(m,dur,g):
    f=440*2**((m-69)/12); x=np.arange(int(SR*dur))/SR
    s=sum(a*np.sin(2*np.pi*f*h*math.sqrt(1+.0004*h*h)*x)*np.exp(-x*(.9+.55*h)) for h,a in ((1,1),(2,.42),(3,.2),(4,.1),(5,.05)))
    return s*np.minimum(1,x/.012)*np.minimum(1,(dur-x)/.3)*g
for at,m,g,p in ((.3,57,.10,-.2),(.75,64,.07,.2),(1.5,69,.08,0),(3.0,53,.11,-.2),(3.5,60,.07,.2),(4.3,69,.08,.1),(5.1,67,.06,-.1),(6.0,48,.13,-.2),(6.0,55,.09,.2),(6.6,64,.08,.1),(7.4,71,.08,-.1),(8.4,72,.08,.1),(8.4,57,.10,0),(9.2,76,.06,.2)):
    add(note(m,3.4,g),at,1,p)
for f,g in ((55,.05),(82.4,.03),(110,.022)):           # colchón grave
    for c,ph in ((0,0),(1,.7)): L[:n,c]+=g*np.sin(2*np.pi*f*(1+.0006*c)*t+ph)*(0.75+.25*np.sin(2*np.pi*.13*t+ph))
ir=rg.standard_normal((int(SR*2.4),2))*np.exp(-np.arange(int(SR*2.4))/SR/.5)[:,None]
for c in (0,1): ir[:,c]=bp(ir[:,c],200,6000)
ir/=np.sqrt((ir**2).sum(0))
wet=np.stack([fftconvolve(L[:,c],ir[:,c])[:len(L)] for c in (0,1)],1)
M=(L+.30*wet)[:n]; M*=(np.minimum(1,t/.5)*np.minimum(1,(D-t)/1.3))[:,None]
M=np.tanh(M/np.abs(M).max()*1.15)*.8
wavfile.write(sys.argv[1],SR,(M*32767).astype(np.int16)); print('picos',k-1,'rms',np.sqrt((M**2).mean()))
