"""12-08 05:4x: is 0,k log-periodic on its own? compare y(x) with y(x - c) for c near one burst spacing."""
import numpy as np
def curve(a):
    s=np.fromfile('h_0_%d.bin'%a); n=np.arange(1,len(s)+1,dtype=float); s=s[1:]; n=n[1:]
    x=np.log(n); return x, np.log(s)-2*x+np.log(x)
for k in [4,5,7,8]:
    x,y=curve(k); hi=x[-1]-0.01; grid=np.linspace(hi-0.9,hi,3000); ref=np.interp(grid,x,y)
    rows=[]
    for c in np.arange(0.35,0.65,0.002):
        r=np.interp(grid-c,x,y)-ref; rows.append((c,r.std(),r.mean()))
    c,rms,off=min(rows,key=lambda t:t[1])
    print("0,%d: best period %.3f in ln n (x%.4f), rms %.4f; one period earlier sits higher by %+.4f"%(k,c,np.exp(c),rms,off))
