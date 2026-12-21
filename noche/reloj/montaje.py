"""Acabado (halo, viñeta, grano, fundidos) y montaje. Uso: montaje.py DIR_FOTOGRAMAS audio.wav salida.mp4"""
import numpy as np, subprocess, sys, imageio.v3 as iio
from scipy.ndimage import gaussian_filter, zoom
D,W,O=sys.argv[1:4]; seq=[('A',i) for i in range(1,73)]+[('B',i) for i in range(1,73)]+[('C',i) for i in range(1,121)]
rg=np.random.default_rng(1); w,h=1920,1080
y,x=np.mgrid[-1:1:h*1j,-1:1:w*1j]; vig=(1-.26*np.clip((x*x*.8+y*y*.6),0,1.4)**1.4)[...,None].astype('f4')
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{w}x{h}','-r','24','-i','-','-i',W,'-c:v','libx264','-crf','15','-preset','slow','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709','-c:a','aac','-b:a','256k','-shortest','-movflags','+faststart',O],stdin=subprocess.PIPE)
for k,(s,i) in enumerate(seq):
    a=iio.imread(f'{D}/{s}_{i:04d}.png'); a=a[...,:3].astype('f4')/np.iinfo(a.dtype).max
    hi=np.clip(a-.72,0,1)[::4,::4]; b=sum(gaussian_filter(hi,(q,q,0))*g for q,g in ((3,.35),(11,.4),(30,.45)))
    b=np.repeat(np.repeat(b,4,0),4,1); b=gaussian_filter(b,(2,2,0)); a=1-(1-a)*(1-np.clip(b,0,1)); a*=vig
    a+=rg.standard_normal((h,w,1)).astype('f4')*.011
    a*=min(1,(k+1)/14)*min(1,(len(seq)-k)/16)
    p.stdin.write((np.clip(a,0,1)*255+rg.random((h,w,1))).clip(0,255).astype('u1').tobytes())
p.stdin.close(); sys.exit(p.wait())
