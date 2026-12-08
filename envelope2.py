"""(far run, h_0_k.bin from stanley_big.js) Peaks/troughs of y = log a_n - 2 log n + log log n, per seed; spacing and slopes."""
import numpy as np, sys
for a in [int(x) for x in sys.argv[1:]] or [4,5,7,8]:
    s=np.fromfile('h_0_%d.bin'%a); n=np.arange(1,len(s)+1.0)
    m=n>=300; n=n[m]; s=s[m]; x=np.log(n); y=np.log(s)-2*x+np.log(x)
    g=np.diff(s); loc=2*s[:-1]/n[:-1]
    big=np.where(g>8*loc)[0]; B=[]
    for i in big:
        if B and i-B[-1][-1] < 0.01*n[i]: B[-1].append(i)
        else: B.append([i])
    B=[b for b in B if len(b)>=3 or n[b[0]]<2000]
    # trough = y at burst start, peak = y at burst end+1; keep main bursts (separated by >1.3x)
    main=[]
    for b in B:
        if main and n[b[0]]/n[main[-1][0]]<1.3: main[-1]=main[-1]+b
        else: main.append(b)
    T=[(n[b[0]],y[b[0]]) for b in main]; P=[(n[b[-1]+1],y[b[-1]+1]) for b in main]
    T=[t for t in T if t[0]>=1000]; P=[p for p in P if p[0]>=1000]
    st=np.polyfit(np.log([t[0] for t in T]),[t[1] for t in T],1)[0]
    sp=np.polyfit(np.log([p[0] for p in P]),[p[1] for p in P],1)[0]
    r=[T[k+1][0]/T[k][0] for k in range(len(T)-1)]
    print("0,%d: bursts at n=%s"%(a,[int(t[0]) for t in T]))
    print("     spacing %s  geo-mean %.3f"%(" ".join("%.3f"%v for v in r), np.exp(np.mean(np.log(r)))))
    print("     trough slope %.3f (delta est), peak slope %.3f; troughs %s"%(st,sp," ".join("%.2f"%t[1] for t in T)))
    print("     troughs (n, y):", " ".join("(%d, %.3f)"%t for t in T))
    print("     peaks   (n, y):", " ".join("(%d, %.3f)"%p for p in P))
    print("     n_max %d, a_max %d"%(len(s)+299, s[-1]))
