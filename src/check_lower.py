"""Proposition 6: R_r(K_s) > 2^((r-1)(s-4)/2).  Exact counts for the digraph D_p, and one colouring built as in the proof."""
import random
import sys
import time
from itertools import product
from math import comb

T0 = time.time()
LIMIT = 600
BAD = []
rng = random.Random(6)


def need(cond, text):
    print(("ok   " if cond else "FAIL ") + text)
    if not cond:
        BAD.append(text)


def ip(x, y):
    return bin(x & y).count("1") & 1


def vertices(p):
    return [(x, y) for x in range(1, 2 ** p) for y in range(1, 2 ** p) if ip(x, y)]


def forward_brute(p, s):
    """number of s-tuples (x_i, y_i) with <x_i, y_j> = 1 for all i <= j, by enumeration of the x_i and y_i"""
    def rec(j, ys):
        # ys = set of y with <x_i, y> = 1 for the x chosen so far
        if j == s:
            return 1
        tot = 0
        for x in range(1, 2 ** p):
            new = [y for y in ys if ip(x, y)]
            if new:
                tot += len(new) * rec(j + 1, new)
        return tot
    return rec(0, list(range(2 ** p)))


def forward_dp(p, s):
    """the same number: with rank t the x_i lie in an affine space of dimension t-1 that avoids 0"""
    f = {1: (2 ** p - 1) * 2 ** (p - 1)}
    for _ in range(s - 1):
        g = {}
        for t, n in f.items():
            g[t] = g.get(t, 0) + n * 2 ** (t - 1) * 2 ** (p - t)
            if t < p:
                g[t + 1] = g.get(t + 1, 0) + n * (2 ** p - 2 ** t) * 2 ** (p - t - 1)
        f = g
    return sum(f.values())


def longest_transitive(p, cap):
    """largest t <= cap such that D_p has v_1..v_t with an arc v_i -> v_j for all i < j"""
    V = vertices(p)
    best = 0

    def rec(chosen, cand):
        nonlocal best
        best = max(best, len(chosen))
        if best >= cap:
            return
        for v in cand:
            rec(chosen + [v], [w for w in cand if ip(v[0], w[1]) == 0])
    rec([], V)
    return best


for p in (2, 3, 4):
    V = vertices(p)
    need(len(V) == (2 ** p - 1) * 2 ** (p - 1), "D_%d has (2^p-1) 2^(p-1) = %d vertices" % (p, len(V)))
for p in (2, 3):
    need(longest_transitive(p, p + 1) == p, "D_%d: longest transitive tournament has %d vertices (control: %d is reached, %d is not)" % (p, p, p, p + 1))
need(forward_brute(2, 3) == forward_dp(2, 3) and forward_brute(3, 4) == forward_dp(3, 4) and forward_brute(3, 5) == forward_dp(3, 5),
     "number of forward independent tuples: enumeration = formula (p, s) = (2,3), (3,4), (3,5)")
direct = sum(all(ip(t[i][0], t[j][1]) for i in range(3) for j in range(i, 3)) for t in product(vertices(2), repeat=3))
need(direct == forward_dp(2, 3), "the same number from the definition for (2,3): %d" % direct)


def F_ok(s, slack=0):
    """F / N^s <= 2^(2 + 3s/2 - s^2/2), squared to stay in the integers"""
    p = s - 1
    N = (2 ** p - 1) * 2 ** (p - 1)
    return forward_dp(p, s) ** 2 * 2 ** (s * s + slack) <= N ** (2 * s) * 2 ** (4 + 3 * s)


need(all(F_ok(s) for s in range(4, 121)), "F <= N^s 2^(2 + 3s/2 - s^2/2) for 4 <= s <= 120")
need(not any(F_ok(s, 4 * s) for s in range(8, 121)), "control: with -s/2 in place of 3s/2 the bound is false for 8 <= s <= 120")


def union_ok(r, s, shift=4):
    """C(n,s) F^(r-1) < N^(s(r-1)) for n = floor(2^((r-1)(s-shift)/2))"""
    p = s - 1
    N = (2 ** p - 1) * 2 ** (p - 1)
    e = (r - 1) * (s - shift)
    n = 2 ** (e // 2) if e % 2 == 0 else int_sqrt(2 ** e)
    return comb(n, s) * forward_dp(p, s) ** (r - 1) < N ** (s * (r - 1))


def int_sqrt(x):
    from math import isqrt
    return isqrt(x)


need(all(union_ok(r, s) for r in range(2, 9) for s in range(4, 61)), "first moment below 1 for 2 <= r <= 8, 4 <= s <= 60")
need(not union_ok(4, 200, -4), "control: with s + 4 in place of s - 4 the first moment is not below 1 (r = 4, s = 200)")


# ---------- one colouring as in the proof: r = 4, s = 9, n = floor(2^(7.5)) = 181 ----------
def has_clique(adj, n, s):
    """is there a clique with s vertices?  adj = bit masks"""
    def rec(size, cand):
        if size == s:
            return True
        while bin(cand).count("1") >= s - size:
            low = cand & -cand
            v = low.bit_length() - 1
            cand ^= low
            if rec(size + 1, cand & adj[v]):
                return True
        return False
    return rec(0, (1 << n) - 1)


def colouring(r, s, n):
    p = s - 1
    maps = []
    for _ in range(r - 1):
        m = []
        while len(m) < n:
            x, y = rng.randrange(1, 2 ** p), rng.randrange(1, 2 ** p)
            if ip(x, y):
                m.append((x, y))
        maps.append(m)
    adj = [[0] * n for _ in range(r)]
    for i in range(n):
        for j in range(i + 1, n):
            c = next((c for c in range(r - 1) if ip(maps[c][i][0], maps[c][j][1]) == 0), r - 1)
            adj[c][i] |= 1 << j
            adj[c][j] |= 1 << i
    return adj


r, s, n = 4, 9, 181
done = False
for t in range(1, 21):
    adj = colouring(r, s, n)
    if not any(has_clique(adj[c], n, s) for c in range(r)):
        done = True
        break
    if time.time() - T0 > LIMIT:
        print("TIME LIMIT")
        sys.exit(2)
need(done, "4-colouring of K_181 without a monochromatic K_9, found in attempt %d" % t)
need(has_clique(adj[0], n, 5), "control: the clique search finds a K_5 in the first colour")
plus = list(adj[0])
for i in range(9):
    plus[i] |= ((1 << 9) - 1) ^ (1 << i)
need(has_clique(plus, n, 9), "control: after planting a K_9 the search finds it")

print("ALL CHECKS PASSED" if not BAD else "%d CHECKS FAILED" % len(BAD))
sys.exit(1 if BAD else 0)
