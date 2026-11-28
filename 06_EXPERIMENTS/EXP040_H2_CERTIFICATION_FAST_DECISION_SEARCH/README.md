# EXP040: certification of h2(k) for k = 8..14 by a fast decision branch and bound

**Question.** Can the decision search used for M_k (EXP039) also certify the paired Jacobsthal values h2(k) much faster than EXP030/EXP032, and how far does it reach?

**Method.** `03_CODE/h2_cover_decision_bb.cpp` is the EXP039 decision search with the window length set by the environment variable `WIN` and the survivor budget B = 0: does some choice (one class mod 2, two classes mod each odd prime up to p_k, classes may include 0) cover every integer of {1..L}? At every node each unassigned prime can cover at most its top-two class counts of the still-uncovered integers; a node is pruned when uncovered minus the sum of these maxima exceeds 0. It branches on the prime with the largest such gain and keeps only class pairs that can still cover everything. By translation invariance (`08_PROOFS/ELEMENTARY_FACTS_H2_MK.md`, Fact 1) the window position does not matter, and h2(k) = 1 + max{L : a covering exists}. Coverability is monotone in L, so one coverable L = h2 - 1 and one non-coverable L = h2 settle the value.

**Results** (k >= 8 shown; nodes and seconds from the raw logs; one core):

| k | h2(k) table | L = h2-1 coverable | L = h2 not coverable (nodes, time) | agrees |
|---|---|---|---|---|
| 8 | 258 | yes | 9,376, 0.0 s | yes |
| 9 | 366 | yes | 40,342, 0.0 s | yes |
| 10 | 450 | yes | 498,028, 0.3 s | yes |
| 11 | 570 | yes | 4,227,076, 3.4 s | yes |
| 12 | 708 | yes | 26,258,422, 23.3 s | yes |
| 13 | 894 | yes | 145,955,176, 167.6 s | yes |
| 14 | 1044 | yes (47.9 s) | 1,914,842,842, 2324 s | yes |

For comparison EXP032 certified k = 11 with 1.39e10 nodes by smallest-uncovered-position branching; the node counts are not the same unit of work, but the wall time here is seconds. The growth per step in k is about 10x to 15x at k = 12..14, so k = 15 would take on the order of 9 hours and k = 16 about a week on this machine; the search does not reach beyond the published k = 21 (and k = 22 would be a new value but is far out of reach).

**What this establishes.** h2(k) for k = 12, 13, 14 (708, 894, 1044) is reproduced by an exhaustive search, extending the repository's certified range from k = 11 to k = 14, and k = 8..11 are confirmed by a second, much faster algorithm. In each case the found covering for L = h2 - 1 was recounted by the program from the definition.

**Limits.** One implementation, one pruning family, the same covering model as the source. The source (Ziller-Morack) already computed h2(k) exactly up to k = 21, so this is a reproduction, not new values. Novelty is not established; the speed-up over EXP032 is the only new element, and it has not been compared with the source's own algorithm. A proof of H is not touched.
