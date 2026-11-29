import numpy as np
P=[2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73]
H=[2,6,18,30,66,150,192,258,366,450,570,708,894,1044,1284,1422,1656,1902,2190,2460,2622]
p=np.array(P,float);h=np.array(H,float)
def fit(X,y,lo):
    m=np.arange(len(y))>=lo
    A=np.vstack([X[m],np.ones(m.sum())]).T
    c,res,_,_=np.linalg.lstsq(A,y[m],rcond=None)
    r=y[m]-A@c
    s=np.sqrt((r**2).sum()/(m.sum()-2))
    cov=s**2*np.linalg.inv(A.T@A)
    return c,s,np.sqrt(np.diag(cov))
for lo in (5,8,10):   # start index (k = lo+1)
    print("== fit on k >=",lo+1,"(n=%d)"%(len(P)-lo))
    # model A: ln h = a ln p + b
    c,s,se=fit(np.log(p),np.log(h),lo)
    print(" A: h ~ C p^a   a=%.3f +/-%.3f  C=%.3f  resid sd=%.3f"%(c[0],se[0],np.exp(c[1]),s))
    a,b=c
    for pp in (100,1000,10**4,10**6):
        print("    p=%g predicted h2/p^2 = %.3f"%(pp,np.exp(b)*pp**a/pp**2))
    # model B: ln(h/p) = beta ln ln p + b   (h = C p (ln p)^beta)
    c2,s2,se2=fit(np.log(np.log(p)),np.log(h/p),lo)
    print(" B: h ~ C p (ln p)^beta  beta=%.3f +/-%.3f  C=%.3f resid sd=%.3f"%(c2[0],se2[0],np.exp(c2[1]),s2))
    be,bb=c2
    for pp in (100,1000,10**4,10**6):
        print("    p=%g predicted h2/p^2 = %.3f"%(pp,np.exp(bb)*np.log(pp)**be/pp))
