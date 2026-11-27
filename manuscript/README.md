# Prime-factor densities in Euler forms

`note.tex` is self-contained. Build it with Tectonic 0.17.0 (`tectonic note.tex`),
or run `pdflatex note.tex` twice with Latin Modern and the packages named in the
preamble. The references are included in the TeX source.

`python3 verify.py` compares two enumerations for every positive integer up to
1,000,000: one from prime factorization, the other from the representation
`q s²` with `q ≡ 1 mod 4` prime and `v_q(s)` even. It checks membership and both
factor counts, including even Euler forms and special-prime powers. It also
compares the exponent cutoff in Theorem 2 with direct factorization on a finite
grid: least allowed primes 2 and 3, remaining parts at most 60, exponents 0
through 10, slopes −1, 3 and 4, and intercepts −4 through 20 in half-unit steps.
`checks.txt` gives the finite results. The infinite density and intercept
asymptotic statements are proved in Theorems 1 and 2.

The pinned Lean declarations `relative_density_pos` and `result` in
[`ZelinskyOmegaRatioDensity.lean`](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Arith/Abundancy/ZelinskyOmegaRatioDensity.lean)
establish the positive eventual lower bound and refute Conjecture 1 at the
nested pair `(4,0),(3,0)`. The definitions of `EulerForm` and `eulerCount` are in
[`StrongPseudoperfectEulerDensity.lean`](https://github.com/the-omega-institute/trureturing/blob/dc44a77dcd06fef386d395ef43e4d94a8f7b7788/D5/S3/Arith/Abundancy/StrongPseudoperfectEulerDensity.lean).

Copyright © 2026 Haobo Ma and Wenlin Zhang. Licensed under
[Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).
