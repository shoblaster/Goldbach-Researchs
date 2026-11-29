import numpy as np
e=np.load("rel_err.npy").astype(float); ev=np.arange(4,10_000_001,2)
rows=[];lo=4000
while lo<10_000_000:
    hi=min(lo*2,10_000_000);m=(ev>=lo)&(ev<hi);ee=e[m]
    rows.append((np.sqrt(lo*hi),ee.std(),np.abs(ee).max(),ee.mean()));lo*=2
R=np.array(rows)
def fit(x,y,l):
    A=np.vstack([np.log(x),np.ones(len(x))]).T;c=np.linalg.lstsq(A,np.log(y),rcond=None)[0]
    res=np.log(y)-A@c;s=np.sqrt((res**2).sum()/(len(x)-2));se=s*np.sqrt(np.linalg.inv(A.T@A)[0,0])
    print("%s ~ n^%.3f +/- %.3f (resid sd %.2f in ln units, %d dyadic blocks)"%(l,c[0],se,s,len(x)))
fit(R[:,0],R[:,1],"sd of relative error  ")
fit(R[:,0],R[:,2],"max |relative error|  ")
fit(R[:,0],np.abs(R[:,3]),"|mean relative error| ")
G=np.load("G.npy").astype(float)
for lo in (10**4,10**5,10**6,4*10**6):
    m=(ev>=lo)&(ev<2*lo);print("n in [%d,%d): sd(e)*sqrt(mean G) = %.3f"%(lo,2*lo,e[m].std()*np.sqrt(G[m].mean())))
