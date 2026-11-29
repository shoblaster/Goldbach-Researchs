import numpy as np, itertools, sys
P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]
H=[2,6,18,30,66,150,192,258,366,450,570,708,894,1044,1284,1422,1656,1902,2190,2460,2622]
p=np.array(P,float);h=np.array(H,float)
# residuals of ln h vs fit made on k>=9 only (out-of-sample for small k)
m=np.arange(21)>=8
A=np.vstack([np.log(p[m]),np.ones(m.sum())]).T
c=np.linalg.lstsq(A,np.log(h[m]),rcond=None)[0]
s=np.std(np.log(h[m])-A@c,ddof=2)
print("fit on k>=9: a=%.3f, resid sd=%.3f"%(c[0],s))
for k in range(3,13):
    r=np.log(H[k-1])-(c[0]*np.log(P[k-1])+c[1])
    print(" k=%2d  h2=%4d  residual %+.3f = %+.1f sd"%(k,H[k-1],r,r/s))
# count coverings of [1,L] with L=h2-1, via DFS with bitmask pruning
def count(k,L):
    ps=P[:k]; full=(1<<L)-1
    masks=[]
    for q in ps:
        ms=[]
        cl=[ [n for n in range(1,L+1) if n%q==r] for r in range(q)]
        cm=[sum(1<<(n-1) for n in c_) for c_ in cl]
        if q==2: ms=[(cm[r],(r,)) for r in range(2)]
        else: ms=[(cm[a]|cm[b],(a,b)) for a in range(q) for b in range(a+1,q)]
        masks.append(ms)
    # order primes by decreasing max coverage for pruning
    order=sorted(range(k),key=lambda i:-max(bin(m_).count('1') for m_,_ in masks[i]))
    best=[max(bin(m_).count('1') for m_,_ in masks[i]) for i in order]
    suf=[sum(best[j:]) for j in range(k+1)]
    sols=[]
    def dfs(d,cov,ch):
        if d==k:
            if cov==full: sols.append(tuple(ch))
            return
        need=L-bin(cov).count('1')
        if suf[d]<need: return
        for m_,cl_ in masks[order[d]]:
            nc=cov|m_
            ch.append(cl_); dfs(d+1,nc,ch); ch.pop()
    dfs(0,0,[])
    return len(sols)
for k in (3,4,5,6):
    L=H[k-1]-1
    print("k=%d L=%d number of choices covering [1,L]: %d"%(k,L,count(k,L)))
