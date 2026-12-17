"""Finite checks for Three shifted primes. Run with Python 3.10 or later."""

from fractions import Fraction
from itertools import count, combinations
from math import gcd, isqrt


def prime(n):
    """Trial division is enough for the small examples here."""
    if n < 2 or n % 2 == 0:
        return n == 2
    return all(n % k for k in range(3, isqrt(n) + 1, 2))


def sigma(n):
    return sum(k + (n // k if k * k != n else 0)
               for k in range(1, isqrt(n) + 1) if n % k == 0)


def phi(n):
    return sum(gcd(i, n) == 1 for i in range(1, n + 1))


def check(triples, nu, gap):
    used = {p for p, q, r in triples.values()}
    assert len(used) == 1
    for target, (p, q, r) in triples.items():
        assert all(prime(z) and z + nu > 0 and z > gap for z in (p, q, r))
        assert Fraction((p + nu) * (q + nu), r + nu) == target
        assert q not in used and r not in used and q != r
        used.update([q, r])
        if nu in (1, -1):
            f = sigma if nu == 1 else phi
            assert Fraction(f(p * q), f(r)) == target
    assert all(abs(p - q) > gap for p, q in combinations(used, 2))


def examples(nu, ratios, gap=10):
    """Search a bounded range for the common-prime pattern in Theorem 1."""
    assert nu and all(g > 0 and gcd(g.numerator * g.denominator, nu) == 1
                      for g in ratios)
    for p in range(max(2, gap + 1, 1 - nu), 300):
        if not prime(p):
            continue
        triples, used = {}, [p]
        for target in ratios:
            a, b = target.numerator, target.denominator
            for n in range(1, 3000):
                q, r = a * n - nu, b * (p + nu) * n - nu
                if min(q, r) <= gap or abs(q - r) <= gap:
                    continue
                if any(abs(z - w) <= gap for z in (q, r) for w in used):
                    continue
                if prime(q) and prime(r):
                    triples[target] = p, q, r
                    used.extend([q, r])
                    break
            else:
                break
        else:
            check(triples, nu, gap)
            return triples
    raise AssertionError("The finite search box was exhausted.")


def count_by_product(nu, target, x, y):
    """Direct enumeration with p in (y,2y], r in (x,2x]."""
    a, b = target.numerator, target.denominator
    result = set()
    for p in range(y + 1, 2 * y + 1):
        if not prime(p) or p + nu <= 0:
            continue
        for r in range(x + 1, 2 * x + 1):
            if not prime(r) or r + nu <= 0:
                continue
            shifted, rem = divmod(a * (r + nu), b * (p + nu))
            q = shifted - nu
            if rem == 0 and prime(q) and len({p, q, r}) == 3:
                result.add((p, q, r))
    return result


def count_by_parameter(nu, target, x, y):
    """The construction imposes a | q+nu, so it can give a proper subset."""
    a, b = target.numerator, target.denominator
    result = set()
    for p in range(y + 1, 2 * y + 1):
        if not prime(p) or p + nu <= 0:
            continue
        for n in count(1):
            q, r = a * n - nu, b * (p + nu) * n - nu
            if r > 2 * x:
                break
            if r > x and prime(q) and prime(r) and len({p, q, r}) == 3:
                result.add((p, q, r))
    return result


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions for these checks.")
    assert sigma(11 * 13) == 7 * sigma(23) == 168
    print("Common p, distinct primes, all gaps larger than 10")
    for nu in (1, -1, 2, -3, 6):
        ratios = [g for g in map(Fraction, ["1", "7", "5/3", "11/5"])
                  if gcd(nu, g.numerator * g.denominator) == 1]
        for g, triple in examples(nu, ratios).items():
            print(f"shift {nu:+d}   target {str(g):>4}   {triple}")
    direct = subfamily = 0
    for nu in (1, -1, 2, -3):
        for g in map(Fraction, ["1", "5/3", "7", "11/5"]):
            if gcd(nu, g.numerator * g.denominator) != 1:
                continue
            all_triples = count_by_product(nu, g, 6000, 20)
            built = count_by_parameter(nu, g, 6000, 20)
            assert built == {t for t in all_triples if (t[1] + nu) % g.numerator == 0}
            direct += len(all_triples)
            subfamily += len(built)
    assert 0 < subfamily < direct
    print(f"Dyadic test: {direct} triples, {subfamily} from the construction")
    print("Finite checks passed. They do not test the asymptotic estimates.")


if __name__ == "__main__":
    main()
