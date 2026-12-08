"""12-07 17:4x: pool trough (and peak) points of all four seeds; one quadratic in ln n; residual per seed."""
import subprocess, re, numpy as np
out=subprocess.run(['python','envelope2.py'],capture_output=True,text=True).stdout
seed=None; D={'troughs':[], 'peaks':[]}
for line in out.splitlines():
    m=re.match(r'0,(\d):',line)
    if m: seed=int(m.group(1))
    for kind in D:
        if line.strip().startswith(kind):
            for n,y in re.findall(r'\((\d+), (-?[\d.]+)\)',line):
                n=int(n); y=float(y)
                if n>=20000 and not (kind=='peaks' and y<-1.0): D[kind].append((seed,n,y))
for kind,P in D.items():
    s=np.array([p[0] for p in P]); x=np.log([p[1] for p in P]); y=np.array([p[2] for p in P])
    c=np.polyfit(x,y,2); r=y-np.polyval(c,x)
    print(kind, 'n>=2e4, %d points, pooled quadratic rms %.4f'%(len(y), r.std()))
    for k in [4,5,7,8]: print('   0,%d mean resid %+.4f  max |r| %.4f'%(k, r[s==k].mean(), abs(r[s==k]).max()))
    # control: shift one seed's n by its burst phase (x1.28 ~ half a spacing) and see residual grow
    x2=x.copy(); x2[s==4]+=np.log(1.28); c2=np.polyfit(x2,y,2); r2=y-np.polyval(c2,x2)
    print('   control (0,4 points moved by x1.28 in n): rms %.4f, 0,4 mean resid %+.4f'%(r2.std(), r2[s==4].mean()))
