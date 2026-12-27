"""Finite steps of PROOF.md: the inequalities of Theorem 1 and the thresholds of Theorem 5 and Theorem 7.
Exact integer or rational arithmetic, except the block marked "high precision"."""
import sys
from fractions import Fraction as F
from math import isqrt
from mpmath import mp, mpf, log

mp.dps = 40
BAD = []


def need(cond, text):
    print(("ok   " if cond else "FAIL ") + text)
    if not cond:
        BAD.append(text)


# ---------- Theorem 1 ----------
K = 2000
need(all(F(k - 1, 2 ** (k - 1)) <= F(1, 2) for k in range(1, K)), "(k-1)/2^(k-1) <= 1/2")
need(F(23, 8) >= F(5, 2), "k = 1: B/p >= 23/8 >= 5/2")
need(all(23 ** k * 2 ** k >= 2 * 7 ** k * 4 ** k for k in range(2, K)), "k >= 2: 2^(-1/k) * 23/4 - 1 >= 5/2")
need(all(k ** 3 <= 3 ** k for k in range(1, K)) and 3 <= F(145, 100) ** 3 and F(3, 2) / F(145, 100) >= 1,
     "k^(1/k) <= 3^(1/3) <= 1.45 <= 1.5")


def last_step(num, den, kmax=9, pmax=40):
    """B = (num/den) p. Is B (j/l)^(1/k) >= j + k for all 1 <= j <= l <= p, p >= k?  Returns a counterexample or None."""
    for k in range(1, kmax + 1):
        for p in range(k, pmax + 1):
            for l in range(1, p + 1):
                for j in range(1, l + 1):
                    if (num * p) ** k * j < (den * (j + k)) ** k * l:
                        return k, p, l, j
    return None


need(last_step(5, 2) is None, "B = 5p/2: c_j >= j + k for all k <= 9, p <= 40 (all j, l)")
w = last_step(3, 2)
need(w is not None, f"control: with B = 3p/2 the same inequality is violated, at (k,p,l,j) = {w}")


# ---------- Theorem 5 and Theorem 7: comparison with the lower bound for complete graphs ----------
def bipartite_ok(r, n):
    """12 m r^k <= 2^((r-1)(n-4)/2) for the largest m with this n (m = n(n+1)/2 - 1), k = floor(sqrt m)."""
    m = n * (n + 1) // 2 - 1
    return (12 * m * r ** isqrt(m)) ** 2 <= 2 ** ((r - 1) * (n - 4))


def almost_ok(r, n):
    """r^(ra) (6 r^k h + 1) <= 2^((r-1)(n-4)/2) with h = 2m and the largest a with 100 a log2(r) <= n, that is r^(100a) <= 2^n."""
    m = n * (n + 1) // 2 - 1
    a = 0
    while r ** (100 * (a + 1)) <= 2 ** n:
        a += 1
    return (r ** (r * a) * (12 * m * r ** isqrt(m) + 1)) ** 2 <= 2 ** ((r - 1) * (n - 4)), a


NMAX = 1500
fails4 = [n for n in range(4, NMAX) if not bipartite_ok(4, n)]
print("     r = 4: last n <= %d at which the comparison fails: %d" % (NMAX, max(fails4)))
need(max(fails4) < 302, "r = 4: comparison holds for 302 <= n < %d" % NMAX)
need(all(bipartite_ok(r, n) for r in range(5, 41) for n in range(302, 702, 7)), "5 <= r <= 40: holds for sampled n in [302, 700]")
need(not any(bipartite_ok(3, n) for n in range(4, NMAX)), "control: r = 3: the comparison fails for every n < %d" % NMAX)
res = [almost_ok(4, n) for n in range(620, NMAX)]
need(all(x[0] for x in res), "r = 4 with a <= n/(100 log2 r) deleted vertices: holds for 620 <= n < %d" % NMAX)
need(all(almost_ok(r, n)[0] for r in range(5, 21) for n in range(620, 1220, 60)), "same for 5 <= r <= 20 and sampled n")

# high precision: the real-variable functions used in the proof for all n
s2 = mp.sqrt(2)


def g(n, r=4, extra=mpf(0), c=6):
    n = mpf(n)
    return (r - 1) * (n - 4) / 2 - log(c * (n * n + n - 2), 2) - (n + mpf(1) / 2) / s2 * log(r, 2) - extra * n


need(g(302) > 0.01, "g(302) = %s > 0 for r = 4" % mp.nstr(g(302), 6))
need(g(299) < 0, "control: g(299) = %s < 0" % mp.nstr(g(299), 6))
need(mpf(3) / 2 - s2 - (2 * 302 + 1) / ((mpf(302) ** 2 + 300) * log(2)) > 0, "g increasing in n from 302 on")
need(g(620, extra=mpf(4) / 100, c=7) > 0.05, "with deletion: g(620) = %s > 0 for r = 4" % mp.nstr(g(620, extra=mpf(4) / 100, c=7), 6))
need(mpf(3) / 2 - s2 - mpf(4) / 100 - (2 * 620 + 1) / ((mpf(620) ** 2 + 618) * log(2)) > 0, "increasing in n from 620 on")
need(all((mpf(n) - 4) / 2 - (mpf(n) + 0.5) / (s2 * 4 * log(2)) - mpf(n) / 100 > 0 for n in (302, 620)), "increasing in r from r = 4 on")

# Theorem 7: 6(n^2+n-2) <= 8 n^2 and 7(n^2+n-2) <= 8n^2
need(all(7 * (n * n + n - 2) <= 8 * n * n for n in range(1, 10 ** 5)), "7(n^2+n-2) <= 8 n^2")


# ---------- the comparison with Johst and Person and with Fox and Sudakov ----------
def jp(r):
    return s2 * mp.sqrt(r) * log(r, 2) < mpf(r - 1) / 2


r0 = max(r for r in range(2, 5000) if not jp(r)) + 1
print("     Johst-Person exponent 2 sqrt(rm) log2 r is below the exponent (r-1)n/2 exactly from r =", r0, "on (r < 5000)")
need(r0 == 724, "Johst and Person with Bradac: the bipartite case for large m exactly from r = 724 on")


def fs(r):
    """Fox-Sudakov, Theorem 1.4 with delta = 1: exponent 4 sqrt(m) log2 r, sqrt(m) = n/sqrt 2."""
    return 4 * log(r, 2) / s2 < mpf(r - 1) / 2


r1 = max(r for r in range(3, 5000) if not fs(r)) + 1
print("     Fox-Sudakov exponent 4 sqrt(m) log2 r is below the exponent (r-1)n/2 exactly from r =", r1, "on (r < 5000)")
need(r1 == 29, "Fox and Sudakov with Bradac: the bipartite case for large m exactly from r = 29 on")


# ---------- control: r^(k-1) in place of r^k would be false (stars, k = 1) ----------
def star_colouring(r, q):
    """Circulant colouring of K_N, N = r(q-1)+1, q odd: every vertex has exactly q-1 neighbours of each colour."""
    N = r * (q - 1) + 1
    per = (q - 1) // 2
    col = {d: (d - 1) // per for d in range(1, (N - 1) // 2 + 1)}
    deg = [[0] * r for _ in range(N)]
    for u in range(N):
        for v in range(u + 1, N):
            d = min(v - u, N - v + u)
            deg[u][col[d]] += 1
            deg[v][col[d]] += 1
    return N, max(max(x) for x in deg)


N, top = star_colouring(8, 41)
need(top == 40 and N == 321, "K_321 has an 8-colouring with all colour degrees equal to 40, so R_8(K_{1,41}) > 321")
need(6 * 42 < N <= 6 * 8 * 42, "control: 6 r^(k-1) h = 252 is not an upper bound; 6 r^k h = 2016 is not contradicted")

print("ALL CHECKS PASSED" if not BAD else "%d CHECKS FAILED" % len(BAD))
sys.exit(1 if BAD else 0)
