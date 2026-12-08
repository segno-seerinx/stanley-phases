"""12-08 06:4x: the note's one figure. (a) y_k(ln n) raw, four seeds; (b) seeds 5,7,8 shifted in ln n (and by a
constant) onto S(0,4) by the best whole-curve fit, as in shape.py. Palette: dataviz default slots 1-4, validated
light (contrast WARN -> lines named in a legend on both panels)."""
import numpy as np, matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
C={4:'#2a78d6',5:'#eb6834',7:'#1baf7a',8:'#eda100'}; INK='#2b2b29'; MUTED='#6b6a63'; GRID='#e6e5e0'; SURF='#fcfcfb'
def curve(a):
    s=np.fromfile('h_0_%d.bin'%a); n=np.arange(1,len(s)+1,dtype=float); s=s[1:]; n=n[1:]
    x=np.log(n); return x, np.log(s)-2*x+np.log(x)
cur={k:curve(k) for k in C}
lo,hi=np.log(1e5),np.log(4.5e5); grid=np.linspace(lo,hi,4000); ref=np.interp(grid,*cur[4])
fit={4:(0.0,0.0)}
for k in (5,7,8):
    xk,yk=cur[k]; best=None
    for c in np.arange(-0.5,0.5,0.002):
        g=grid+c
        if g[-1]>xk[-1] or g[0]<xk[0]: continue
        d=np.interp(g,xk,yk)-ref
        if best is None or d.std()<best[1]: best=(c,d.std(),d.mean())
    fit[k]=(best[0],best[2]); print(k,'shift %+.3f rms %.4f offset %+.4f'%best)
fig,ax=plt.subplots(2,1,figsize=(8,7.2),facecolor=SURF)
for a in ax:
    a.set_facecolor(SURF); a.grid(True,color=GRID,lw=0.8); a.set_axisbelow(True)
    for s in ('top','right'): a.spines[s].set_visible(False)
    for s in ('left','bottom'): a.spines[s].set_color(GRID)
    a.tick_params(colors=MUTED,labelsize=9)
step=lambda x: slice(None,None,max(1,len(x)//6000))
x0=np.log(2e3)
for k in C:
    x,y=cur[k]; m=x>=x0; xs,ys=x[m],y[m]; i=step(xs)
    ax[0].plot(xs[i],ys[i],color=C[k],lw=1.5)
ax[0].set_ylim(top=-0.53)
ax[0].set_title('(a)  y = ln aₙ − 2 ln n + ln ln n, four erratic seeds',loc='left',fontsize=10.5,color=INK)
ax[0].set_xlabel('ln n',color=MUTED,fontsize=9.5); ax[0].set_xlim(x0,max(cur[k][0][-1] for k in C)+0.05)
for k in C:
    c,off=fit[k]; x,y=cur[k]; g=grid; yy=np.interp(g+c,x,y)-off  # plotted at S(0,4)'s ln n
    ax[1].plot(g,yy,color=C[k],lw=1.5,alpha=0.95)
from matplotlib.lines import Line2D
h=[Line2D([],[],color=C[k],lw=2.5) for k in C]
L=['S(0,4)']+['S(0,%d), shifted %+.3f in ln n, %+.3f in y'%(k,-fit[k][0],-fit[k][1]) for k in (5,7,8)]
ax[1].legend(h,L,loc='upper right',frameon=False,fontsize=9,labelcolor=INK)
ax[0].legend(h,['S(0,%d)'%k for k in C],loc='upper right',ncol=4,frameon=False,fontsize=9,labelcolor=INK)
ax[1].set_title('(b)  the same curves for 10⁵ ≤ n ≤ 4.5·10⁵, each shifted onto S(0,4) (and by a constant)',loc='left',fontsize=10.5,color=INK)
ax[1].set_xlabel('ln n (in S(0,4)\'s phase)',color=MUTED,fontsize=9.5)
for a in ax: a.set_ylabel('y',color=MUTED,fontsize=9.5)
fig.tight_layout(); fig.savefig('stanley-fig.png',dpi=150,facecolor=SURF); print('saved')
