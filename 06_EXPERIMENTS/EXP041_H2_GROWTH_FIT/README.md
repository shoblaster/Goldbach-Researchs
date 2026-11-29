# EXP041: how fast does h2(k) grow? (heuristic fit, not a proof)

**Question.** The conjecture H says h2(k) < p_k^2 - p_k for all k >= 3. The table of h2(k) is exact for k <= 21 (OEIS A288815; k <= 14 reproduced in EXP040). Does the growth trend of the known values suggest the ratio h2(k)/p_k^2 stays safely below 1 for larger k?

**Method.** Least-squares fits of the 16, 13 and 11 largest known values (k >= 6, 9, 11) to two growth laws: (A) h2 = C p^a and (B) h2 = C p (ln p)^beta (the second has the shape of the Maier-Pomerance conjecture for the classical Jacobsthal function, p (log p)^(2+o(1))). Script `03_CODE/h2_growth_fit.py`, output `RAW_OUTPUT.txt`.

**Results.**
* Exponent in model A: a = 1.70 +/- 0.04, 1.77 +/- 0.05, 1.79 +/- 0.06 for the three fit ranges (standard errors from the regression; they ignore the correlation between neighbouring values). It stays below 2 in every range, and the fitted ratio h2/p^2 *decreases* with p.
* Exponent in model B: beta = 2.4, 2.9, 3.1 (+/- 0.15 to 0.22). Residual standard deviations of the two models are comparable (0.05 to 0.09 in log units), so the data cannot tell the two laws apart.
* Extrapolated ratio h2/p^2 at p = 1000 is between 0.10 and 0.28 depending on the model and fit range, and keeps falling. The observed ratio at k = 21 is 0.49.

**What this does and does not say.** Within the known range the data point to growth slower than p^2, and the ratio has been drifting down (about 0.5 for k = 17..21, versus 0.89 at k = 6). That is consistent with H being true with room to spare, and it is the same direction as the classical-function conjecture. It is an extrapolation of 11 to 16 data points to values of p many times larger than any sampled; both fits could be wrong by a lot, and a few extra terms at k = 22, 23 could move the exponent. It is **not** evidence in the sense of a bound, and it proves nothing about H or Goldbach.
