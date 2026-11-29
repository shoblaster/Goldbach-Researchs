import numpy as np, math, time
from scipy.signal import fftconvolve
N=10_000_000
t=time.time()
s=np.ones(N+1,bool); s[:2]=False
for i in range(2,int(N**.5)+1):
    if s[i]: s[i*i::i]=False
f=s.astype(np.float64)
r=np.rint(fftconvolve(f,f)[:N+1]).astype(np.int64)
ev=np.arange(4,N+1,2)
G=((r[ev]+s[ev//2])//2).astype(np.float64)       # unordered, p<=q
print("counts done",round(time.time()-t),"s")
# singular series S(n)=prod_{p|n,p>2}(p-1)/(p-2)
S=np.ones(len(ev))
pr=np.flatnonzero(s)
for p in pr[1:]:
    if 2*p>N: break
    # even n divisible by p: n = 2p*m -> index (n-4)/2
    first=2*p; idx=(np.arange(first,N+1,2*p)-4)//2
    S[idx]*= (p-1)/(p-2)
print("S done",round(time.time()-t),"s")
C2=1.0
for p in pr[1:200000]: C2*=1-1/(p-1)**2
# J(n)=int_2^{n-2} dt/(ln t ln(n-t)); compute on grid of n and interpolate (smooth in n)
def J(n):
    x=np.linspace(2,n-2,20001); y=1/(np.log(x)*np.log(n-x)); return np.trapezoid(y,x)
gn=np.unique(np.round(np.geomspace(4,N,600)).astype(int)); gj=np.array([max(J(max(n,6)),1e-9) for n in gn])
Jn=np.exp(np.interp(np.log(ev),np.log(gn),np.log(gj)))
H=C2*S*Jn     # HL prediction for ordered r(n)/2 = unordered count
e=G/H-1
np.save("rel_err.npy",e.astype(np.float32)); np.save("G.npy",G.astype(np.float32))
print("C2=%.5f"%C2)
print(" range              mean(e)   sd(e)    max|e|   argmax n   minG")
lo=1000
while lo<N:
    hi=min(lo*2,N)
    m=(ev>=lo)&(ev<hi)
    if m.sum()>0:
        ee=e[m]; k=np.argmax(np.abs(ee))
        print(" [%8d,%8d) %+.4f  %.4f  %.4f  %8d  %d"%(lo,hi,ee.mean(),ee.std(),np.abs(ee).max(),ev[m][k],int(G[m].min())))
    lo*=2
