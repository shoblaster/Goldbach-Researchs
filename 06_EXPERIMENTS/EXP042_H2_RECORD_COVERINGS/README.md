# EXP042: is the k = 6 bump in h2(k)/p_k^2 explained? How many record coverings exist?

**Question.** h2(6)/13^2 = 0.89 is the largest ratio in the table, against about 0.5 for k >= 17. Is this an isolated outlier, and how many choices of residue classes achieve the record length h2(k) - 1?

**Method.** (a) Fit ln h2 = a ln p + b on k >= 9 and report the out-of-sample residual of k = 3..12 in standard deviations. (b) For k = 3..7, count by exhaustive depth-first search (bitmask coverage with a per-prime upper bound) all choices of classes (one mod 2, two mod each odd prime) that cover [1, h2(k) - 1]. Script `03_CODE/h2_record_coverings_count.py`.

**Results.**
* The k >= 9 fit is not a good description of small k: k = 3, 4, 5 sit 3.4 to 5.0 standard deviations *below* it, and k = 6 sits 3.4 above, so k = 6 is part of an irregular early region and not a single stray point. From k = 7 on the residuals are within about 2 standard deviations.
* The record coverings are almost unique: 1 choice for k = 3, 6 for k = 4, 1 for k = 5, 1 for k = 6, 4 for k = 7 (the search spaces contain 10^3 to 10^9 choices). A covering with exactly one choice must equal its own reflection (n -> L + 1 - n), since reflection maps coverings of [1, L] to coverings of [1, L].
* So the record length is set by one or a handful of isolated extremal configurations.

**Interpretation (inference, not proved).** The value h2(k) is not an average quantity; it is the length at which the last rare covering disappears. That is consistent with the irregular early values and with a smooth trend only emerging later, and it means that a proof of an upper bound cannot rest on typical behaviour of random choices. I did not find an arithmetic cause for the k = 6 jump; the count shows it is a rare configuration, which is a description, not an explanation. The number of record coverings is a candidate quantity to track for larger k.

## Addendum (30 Nov 2026): counts for k = 3..13 with the enumerating search

`03_CODE/h2_record_coverings_count_bb.cpp` is the fast decision search (EXP040) changed to count every choice that covers [1, h2(k) - 1] (when everything is already covered it multiplies the number of class choices of the unassigned primes). It reproduces the exhaustive counts above for k = 3..7 and extends them (`RAW_OUTPUT_counts_k3_to_13.txt`):

| k | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 |
|---|---|---|---|---|---|---|---|----|----|----|----|
| number of record coverings | 1 | 6 | 1 | 1 | 4 | 2 | 2 | 14 | 8 | 4 | 1 |

The record is reached by very few choices at every k up to 13 (at most 14), while the search space grows to about 10^20 choices; at k = 13 exactly one choice reaches it. Each non-symmetric covering has a mirror image, so the counts are mostly even; the odd counts (k = 3, 5, 6, 13) contain a mirror-symmetric covering. These are exact counts under the covering model; they say how isolated the extremal configurations are and nothing about H.
