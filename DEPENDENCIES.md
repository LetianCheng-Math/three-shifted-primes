# What the proof uses

The paper is a proposed proof. This checklist identifies the theorem on which the lower bounds depend and the points at which its hypotheses matter.

## External estimate

The input is [Huang et al., version 1.0, Appendix A, Theorem 13, p. 16](https://github.com/woznickiainslie141-dot/phi-sigma-common-values/blob/41a5c9c35ec80d8d2419b211d2f8024bc1e71c08/paper/phi-sigma-common-values.pdf#page=16). The [source statement](https://github.com/woznickiainslie141-dot/phi-sigma-common-values/blob/41a5c9c35ec80d8d2419b211d2f8024bc1e71c08/paper/a_stmt.tex) specifies the allowed multiplier weights. The [authors' audit](https://github.com/woznickiainslie141-dot/phi-sigma-common-values/blob/41a5c9c35ec80d8d2419b211d2f8024bc1e71c08/AUDIT.md) describes its review status.

| Source parameter | Use in this paper |
| --- | --- |
| Fixed shift | The same nonzero integer $\nu$ in $dh-\nu$. |
| $A,C$ | Take $A=5$ and $C=2$ throughout. |
| $F,w$ | Choose $f=f_0>2$ above the source threshold and $B$ sufficiently large, then $F=(\log X)^f$ and $w=(\log X)^B$. |
| Number of prime factors | Choose a fixed $K$ above the threshold, at least $10^5$. Sum over the 102 fixed indices from $K$ to $K+101$. Each is eventually below the source's growing ceiling. |
| Size and divisor condition | Lemma 6 checks both endpoints, squarefreeness and the divisor condition for every divisor. |
| Weights | Fix $m$ and the target first. The weight on $h$ is supported on $h=bemn$ and is bounded by 1. The sign of the entire discrepancy at $d$ is then a function of $d$ alone. |
| Summing exceptions | For each $m$, their reciprocal mass is $O(m(\log X)^{-4})$. Weighting by $1/m$ and summing over $m\le\log X$ gives $O((\log X)^{-3})$. |

The ability to select a sign for each entire $d$ is used in (6). The multiplier in [Hughes, Theorem 12](https://arxiv.org/pdf/2612.15815v1#page=5) factors over the band primes. That statement alone would not justify (6).

## New deduction

1. In Lemma 4 the second linear form is only sifted. The weighted prime in the first form is counted in progressions of modulus $cs$ with $s$ a product of small primes. At a prime dividing $c$ the local density is $1/\ell$.
2. At the larger scale, Lemma 5 selects multipliers that support all the targets. Its exceptional set estimate is uniform in $m$. No joint primality test is included in the weight on $d$.
3. At the smaller scale the leftover factor $s$ in (7) is allowed to be composite. Requiring $s$ to be prime would need a stronger lower bound. The linear sieve acts on $s$ with $p$ prime. The summed errors reduce to Bombieri–Vinogradov with divisor weights in (9).
4. The disjoint factor ranges recover a unique decomposition of each retained $(p+\nu)/e$. The small-prime count exceeds the exceptional-set cost. Each surviving $p$ gives a family of distinct triples via (2).
5. The upper bound uses all solutions in the specified range. The parameterization in (2) constructs only a subfamily. The proof makes no matching-order claim after the restriction on $p$ is removed.

## Scope of verification

The external estimate is cited as a preprint result. This repository does not contain a reproof or a formalization of it. The finite checks cover exact identities and the difference between the full set of triples and the subfamily. In the test box $20<p\le40$, $6000<r\le12000$, summed over the admissible shifts and targets in the script, direct enumeration finds 662 triples. Exactly 480 satisfy the additional divisibility condition from (2).
