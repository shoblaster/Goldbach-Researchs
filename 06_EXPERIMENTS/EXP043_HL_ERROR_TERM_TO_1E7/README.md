# EXP043: size and decay of the error in the Hardy-Littlewood prediction, all even n <= 10^7

**Question.** A circle-method proof of Goldbach would need the error in the partition count G(n) to be smaller than the main term for every n. How large is that error in the range we can compute, and how fast does it shrink?

**Method.** G(n) (unordered pairs p <= q, p + q = n) for every even n in [4, 10^7] by exact FFT convolution (as EXP028). Prediction H(n) = C2 * S(n) * J(n), with C2 = 0.66016, S(n) the product over odd primes p | n of (p-1)/(p-2), and J(n) = integral from 2 to n-2 of dt/(ln t ln(n-t)) (computed on a log grid of 600 points and interpolated; the integral form removes the large lower-order error of n/ln^2 n). Relative error e(n) = G(n)/H(n) - 1. Scripts `03_CODE/hl_error_term_1e7.py` and `03_CODE/hl_error_term_fit.py`; output `RAW_OUTPUT.txt`.

**Results** (dyadic blocks of n):
* The worst relative error falls from 28.7% (block [1000, 2000)) to 1.75% (block [8.2e6, 1e7), worst at n = 8,930,354). The standard deviation falls from 7.3% to 0.28%.
* Fits over 12 dyadic blocks (n >= 4000): sd(e) ~ n^(-0.381 +/- 0.004); max|e| ~ n^(-0.345 +/- 0.010); |mean e| ~ n^(-0.433 +/- 0.015). The quoted errors are regression errors only.
* sd(e) * sqrt(mean G) is 0.48, 0.53, 0.56, 0.58 for blocks starting at 10^4, 10^5, 10^6, 4*10^6. So the fluctuation is about half of the Poisson size 1/sqrt(G) (slowly rising), and since G ~ n/ln^2 n the observed local exponent about -0.38 is what c * ln n / sqrt(n) looks like in this range.

**Reading (inference, not a theorem).** In the computed range the error behaves like square-root-size noise with a constant below 1, and the main term beats the worst error by a factor of about 57 at n = 10^7 and a growing factor beyond. So nothing in the data suggests the main term is wrong or that the error threatens it. The obstacle to a proof is not the size of the error here; it is that no one can prove a bound on the error that holds for every even n (as far as I know the known unconditional results control it only for almost all n, with an exceptional set, and even under the generalized Riemann hypothesis the binary problem is not known for all n). The literature was not re-checked for this experiment.

**Limits.** An extrapolation of 12 blocks; the main-term interpolation was not validated against a high-precision integral at every n; the mean offset (about -0.16% at 10^7) reflects lower-order terms the prediction omits. This does not prove or disprove anything.
