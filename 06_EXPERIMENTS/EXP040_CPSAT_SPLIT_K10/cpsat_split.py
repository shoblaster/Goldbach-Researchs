import sys,time,json,itertools,os
from ortools.sat.python import cp_model
P=[5,7,11,13,17,19,23,29,31]
k=int(sys.argv[1]);L=int(sys.argv[2]);tl=float(sys.argv[3]);out=sys.argv[4]
ps=P[:k-2]
done=set()
if os.path.exists(out):
    for l in open(out): done.add(tuple(json.loads(l)["fix"]))
pairs=lambda p:list(itertools.combinations(range(1,p),2))
for a in pairs(5):
  for b in pairs(7):
    fix=(a,b)
    key=tuple(map(tuple,fix))
    if key in done: continue
    m=cp_model.CpModel()
    x={(p,r):m.NewBoolVar(f"x{p}_{r}") for p in ps for r in range(1,p)}
    for p in ps: m.Add(sum(x[p,r] for r in range(1,p))==2)
    for p,pr in ((5,a),(7,b)):
        for r in range(1,p): m.Add(x[p,r]==(1 if r in pr else 0))
    for q in range(1,L+1): m.AddBoolOr([x[p,q%p] for p in ps if q%p])
    s=cp_model.CpSolver(); s.parameters.max_time_in_seconds=tl; s.parameters.num_workers=2
    t=time.time(); st=s.Solve(m)
    res={cp_model.INFEASIBLE:"INFEASIBLE",cp_model.UNKNOWN:"TIMEOUT"}.get(st,"FEASIBLE" if st in(cp_model.OPTIMAL,cp_model.FEASIBLE) else str(st))
    open(out,"a").write(json.dumps({"fix":[list(a),list(b)],"res":res,"sec":round(time.time()-t,1)})+"\n")
