# Three shifted primes and a question of Sierpiński

**Letian Cheng** · Research draft · 17 December 2026

[Paper](three-shifted-primes.pdf) · [LaTeX source](three-shifted-primes.tex) · [Proof dependencies](DEPENDENCIES.md) · [Finite checks](verify.py)

[Problem 11 in Leo Moser's *Unsolved Problems and Conjectures*](https://math.libretexts.org/Bookshelves/Combinatorics_and_Discrete_Mathematics/An_Introduction_to_the_Theory_of_Numbers_%28Moser%29/zz%3A_Back_Matter) asks whether $\sigma(x)=m\sigma(y)$ has solutions for every positive integer $m$. Moser attributes the question to Sierpiński.

The draft gives a proof of a stronger statement. Every positive rational $g$ admits infinitely many representations

$$
g=\frac{\sigma(pq)}{\sigma(r)}
 =\frac{(p+1)(q+1)}{r+1}
$$

with three distinct primes. One can prescribe a lower bound for the primes and all three gaps. Any finite set of targets can share the same $p$.

For example, $7=\sigma(11\cdot13)/\sigma(23)$ and $5/3=\sigma(11\cdot59)/\sigma(431)$.

Theorem 1 extends this to a fixed nonzero shift $\nu$ when the numerator and denominator of $g$ are coprime to $\nu$. Theorem 3 gives matching bounds of order $X/(\log X)^2$ when $X<r\le2X$ and $(\log X)^T<p\le(\log X)^{2T}$ for sufficiently large fixed $T$.

## Status

The analytic input is [Huang et al., Theorem 13](https://github.com/woznickiainslie141-dot/phi-sigma-common-values/blob/41a5c9c35ec80d8d2419b211d2f8024bc1e71c08/paper/a_stmt.tex), a recent preprint estimate stated without conjectural assumptions. The draft explains its specialization in Section 3. The dependence on that estimate and the new argument both warrant independent review.

For the shift $+1$, this addresses [Elliott's Conjectures 2 and 3](https://www.kurims.kyoto-u.ac.jp/~kyodo/kokyuroku/contents/pdf/0886-01.pdf). Conjecture 1 asks for just two shifted primes and remains outside the result. [Qiming Li's six-prime preprint](https://github.com/Togawa-Sakico/shifted-prime-ratios) uses different analytic inputs.

## Reproduction

Run the following commands in this directory with a standard TeX distribution and Python 3.10 or later.

```sh
pdflatex -halt-on-error three-shifted-primes.tex
pdflatex -halt-on-error three-shifted-primes.tex
python verify.py
```

The script checks finite examples, spacing, divisor sums and the parameterization on a small range. It gives no certificate for the analytic estimates or the infinite conclusion.
