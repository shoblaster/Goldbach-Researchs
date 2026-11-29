# EXP040: independent CP-SAT check of omega2(9) and omega2(10)

**Question.** Does a solver with no shared code, tree or bound reproduce the exact search results at k = 9 and k = 10?

**Method.** OR-tools CP-SAT 9.15 (2 workers). Boolean x[p,r] for each prime p in 5..p_k and nonzero residue r; exactly two true per prime; each position 1..L gets a clause (OR of x[p, q mod p] over p not dividing q). `cpsat.py` solves the whole model. `cpsat_split.py` fixes the pairs chosen for p = 5 (6 choices) and p = 7 (15 choices) and solves the 90 sub-models separately; the 90 cases cover every choice for those two primes. Every FEASIBLE answer in `cpsat.py` is re-verified by direct coverage check (the split script records the solver status only).

**Results.**
* k = 9: L = 61: all 90 sub-cases INFEASIBLE (total about 45 s); L = 60: 88 INFEASIBLE, 2 FEASIBLE. So omega2(9) = 60.
* k = 10: L = 74 FEASIBLE (verified by `cpsat.py`, see `val.log`); L = 75: all 90 sub-cases INFEASIBLE (total 1421 s, max 24.8 s per case, `split_k10_75.jsonl`). So omega2(10) = 74, h2(10) = 450, matching EXP030 and EXP029.
* k = 11: L = 94 FEASIBLE (`val.log`). The L = 95 infeasibility was NOT completed. Splitting on p = 5 and 7 gave pieces too slow to run; splitting on p = 5, 7, 11 (4050 pieces) took about 15-20 s per piece in a 4-piece sample, i.e. roughly 17 hours on 2 cores. Not run. k = 11 therefore still rests on one implementation (EXP032).

**Status.** FINITE COMPUTATION, second independent method for k = 10. Infeasibility rests on the solver's proof (CP-SAT's own correctness, not separately certified). An earlier single-model run for k = 10, L = 75 timed out at 1500 s, and a 55-minute rerun was killed by a session pause with no result; both are not evidence either way.
