import sys,time
from ortools.sat.python import cp_model
P=[5,7,11,13,17,19,23,29,31]
def solve(k,L,tl,workers=2):
    ps=P[:k-2]; m=cp_model.CpModel()
    x={(p,r):m.NewBoolVar(f"x{p}_{r}") for p in ps for r in range(1,p)}
    for p in ps: m.Add(sum(x[p,r] for r in range(1,p))==2)
    for q in range(1,L+1):
        m.AddBoolOr([x[p,q%p] for p in ps if q%p])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=workers
    st=s.Solve(m)
    if st in(cp_model.OPTIMAL,cp_model.FEASIBLE):
        ch={p:[r for r in range(1,p) if s.Value(x[p,r])] for p in ps}
        ok=all(any(q%p in ch[p] for p in ps) for q in range(1,L+1))  # independent verify
        return "FEASIBLE(verified=%s)"%ok
    return {cp_model.INFEASIBLE:"INFEASIBLE",cp_model.UNKNOWN:"TIMEOUT"}.get(st,str(st))
k=int(sys.argv[1]);L=int(sys.argv[2]);tl=float(sys.argv[3])
t=time.time();r=solve(k,L,tl);print(f"k={k} L={L} {r} {time.time()-t:.1f}s",flush=True)
