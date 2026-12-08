"""12-08 05:4x: whole-curve phase test. Shift seed k's y(ln n) by c and compare with 0,4's on a window."""
import numpy as np
def curve(a):
    s=np.fromfile('h_0_%d.bin'%a); n=np.arange(1,len(s)+1,dtype=float); s=s[1:]; n=n[1:]  # n from 1; drop a_1=0
    x=np.log(n); return x, np.log(s)-2*x+np.log(x)
x4,y4=curve(4)
lo,hi=np.log(1e5),np.log(4.5e5)
grid=np.linspace(lo,hi,4000); ref=np.interp(grid,x4,y4)
for k in [5,7,8]:
    xk,yk=curve(k)
    best=None; rows=[]
    for c in np.arange(-0.5,0.5,0.002):  # y_k(x+c) vs y_4(x)
        g=grid+c
        if g[-1]>xk[-1] or g[0]<xk[0]: continue
        r=np.interp(g,xk,yk)-ref; r=r-r.mean()  # allow a constant offset, report it separately
        rms=r.std(); rows.append((c,rms,(np.interp(g,xk,yk)-ref).mean()))
        if best is None or rms<best[1]: best=rows[-1]
    c,rms,off=best
    half=np.log(1.64)/2
    wrong=min(rows,key=lambda t:abs(t[0]-(c+half if c+half<0.5 else c-half)))
    print("0,%d: best shift %+.3f in ln n (x%.3f), rms %.4f, mean offset %+.4f; half-spacing-off shift %+.3f rms %.4f"
          %(k,c,np.exp(c),rms,off,wrong[0],wrong[1]))
