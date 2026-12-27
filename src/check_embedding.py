"""Runs the proof of Theorem 1 as an algorithm on explicit graphs and checks every copy it returns.
Also checks the two expectation bounds of Steps 1 and 2 exactly on small graphs."""
import random
import sys
import time
from fractions import Fraction as F
from itertools import combinations
from math import comb, factorial

T0 = time.time()
LIMIT = 600
BAD = []
rng = random.Random(545)


def need(cond, text):
    print(("ok   " if cond else "FAIL ") + text)
    if not cond:
        BAD.append(text)


def ff(x, k):
    """falling factorial, 0 for x < k - 1"""
    if x < k:
        return 0
    out = 1
    for i in range(k):
        out *= x - i
    return out


# ---------- pattern graphs: list of neighbourhoods (subsets of range(q)) of the vertices of P ----------
def pattern(p, q, k, rich=True):
    """k vertices of P joined to all of Q; the others have degree k (rich) or a random degree <= k."""
    P = [frozenset(range(q)) for _ in range(k)]
    while len(P) < p:
        P.append(frozenset(rng.sample(range(q), k if rich else rng.randint(0, k))))
    rng.shuffle(P)
    return P


def index(P):
    """least k >= 1 such that at most k vertices of P have degree > k"""
    k = 1
    while sum(len(s) > k for s in P) > k:
        k += 1
    return k


# ---------- host graphs: adjacency of v in V2 as a bit mask over V1 ----------
def host(kind, N1, N2, a):
    """density at least 1/a"""
    if kind == "random":
        cells = [(u, v) for u in range(N1) for v in range(N2)]
        m = -(-N1 * N2 // a)
        adj = [0] * N2
        for u, v in rng.sample(cells, m):
            adj[v] |= 1 << u
        return adj
    if kind == "blocks":            # disjoint union of a complete bipartite graphs
        return [sum(1 << u for u in range(N1) if u % a == v % a) for v in range(N2)]
    if kind == "half":              # nested neighbourhoods, density about 1/2
        return [sum(1 << u for u in range(N1) if u * N2 <= v * N1 + N1) for v in range(N2)]
    if kind == "parity":            # u ~ v if <u,v> = 0 over F_2
        return [sum(1 << u for u in range(N1) if bin(u & v).count("1") % 2 == 0) for v in range(N2)]
    if kind == "dense corner":      # all edges at |V1| / a vertices of V1
        top = -(-N1 // a)
        return [(1 << top) - 1] * N2
    raise ValueError(kind)


def is_copy(P, q, adj, phiQ, phiP):
    """independent check: injective on both sides and all edges present"""
    if len(set(phiQ)) != q or len(set(phiP)) != len(P):
        return False
    return all((adj[phiQ[y]] >> phiP[i]) & 1 for i, s in enumerate(P) for y in s)


def embed(P, q, k, adj, N1, N2, a):
    """Steps 1 to 5 of the proof. Returns (phiQ, phiP, number of T tried, number of phi tried)."""
    p = len(P)
    mu = F(23, 24) * F(N2, a ** k)
    for tries in range(1, 20001):
        T = rng.sample(range(N1), k)
        mask = sum(1 << x for x in T)
        A = [v for v in range(N2) if adj[v] & mask == mask]
        X = len(A)
        if 2 * X ** k < mu ** k:
            continue
        if comb(X, k) > 60000:                                # too many k-sets to sum
            raise RuntimeError("instance too large")
        W = F(0)
        cs = {}
        for S in combinations(A, k):
            c = -1
            for v in S:
                c &= adj[v]
            c = bin(c).count("1")
            cs[c] = cs.get(c, 0) + 1
        W = sum(F(n, c ** k) for c, n in cs.items())
        # Z >= 0
        if X ** k - mu ** k / 2 - mu ** k * factorial(k) * F(N1 ** k, 2 * N2 ** k) * W < 0:
            continue
        low = [i for i in range(p) if len(P[i]) <= k]
        high = [i for i in range(p) if len(P[i]) > k]
        ext = {i: sorted(P[i]) + [y for y in range(q) if y not in P[i]][:k - len(P[i])] for i in low}
        target = F(len(low)) * W / comb(X, k)
        for t2 in range(1, 20001):
            phi = rng.sample(A, q)
            c = {}
            for i in low:
                z = -1
                for y in ext[i]:
                    z &= adj[phi[y]]
                c[i] = z
            if sum(F(1, bin(z).count("1") ** k) for z in c.values()) <= target:
                break
        else:
            raise RuntimeError("no phi found")
        order = sorted(low, key=lambda i: bin(c[i]).count("1"))
        phiP = [None] * p
        used = 0
        for x, i in zip(T, high):
            phiP[i] = x
            used |= 1 << x
        for j, i in enumerate(order, 1):
            size = bin(c[i]).count("1")
            if size < j + k:
                raise RuntimeError("Step 4 violated: c_%d = %d < %d" % (j, size, j + k))
            free = c[i] & ~used
            x = (free & -free).bit_length() - 1
            phiP[i] = x
            used |= 1 << x
        return phi, phiP, tries, t2
    raise RuntimeError("no T found")


# ---------- exact expectations on small graphs ----------
def exact(adj, N1, N2, k, a):
    EX = F(0)
    EW = F(0)
    n = comb(N1, k)
    for T in combinations(range(N1), k):
        mask = sum(1 << x for x in T)
        A = [v for v in range(N2) if adj[v] & mask == mask]
        EX += F(len(A), n)
        for S in combinations(A, k):
            c = -1
            for v in S:
                c &= adj[v]
            EW += F(1, n * bin(c).count("1") ** k)
    e = sum(bin(x).count("1") for x in adj)
    lowX = None
    d = F(e, N2)
    if d >= k - 1:
        lowX = N2 * F(1)
        for i in range(k):
            lowX *= (d - i) / (N1 - i)
    return EX, EW, lowX


cnt = 0
okX = okW = True
tight = F(0)
for k in (1, 2, 3):
    for kind in ("random", "blocks", "half", "parity", "dense corner"):
        for N1, N2 in ((8, 6), (9, 9)):
            adj = host(kind, N1, N2, 2)
            EX, EW, lowX = exact(adj, N1, N2, k, 2)
            bound = F(comb(N2, k), N1 ** k)
            okW &= EW <= bound
            if lowX is not None:
                okX &= EX >= lowX
            tight = max(tight, EW / bound)
            cnt += 1
need(okX, "Step 1: E|A| >= N2 f(d)/f(N1), exact, %d cases" % cnt)
need(okW, "Step 2: E W <= C(N2,k)/N1^k, exact, %d cases (largest ratio %.3f)" % (cnt, float(tight)))
full = [(1 << 8) - 1] * 6
EX, EW, _ = exact(full, 8, 6, 2, 2)
need(EW == F(comb(6, 2), 8 ** 2), "complete bipartite host: equality in Step 2")
need(not EW <= F(comb(6, 2), 9 ** 2), "control: the bound with N1 + 1 in place of N1 is violated")

# ---------- runs of the whole proof ----------
runs = skipped = 0
worst = (0, 0)
for k, p, q, a in ((1, 5, 6, 2), (1, 4, 5, 3), (2, 8, 5, 2), (2, 12, 6, 2), (2, 7, 4, 3), (3, 6, 4, 2), (3, 9, 5, 2)):
    N1, N2 = 6 * a ** k * p, 6 * a ** k * q
    for kind in ("random", "blocks", "half", "parity", "dense corner"):
        if kind in ("half", "parity") and a != 2:
            continue
        adj = host(kind, N1, N2, a)
        if a * sum(bin(x).count("1") for x in adj) < N1 * N2:
            need(False, "host %s has density below 1/%d" % (kind, a))
            continue
        for rich in (True, False):
            P = pattern(p, q, k, rich)
            if index(P) != k:
                continue
            try:
                phiQ, phiP, t1, t2 = embed(P, q, k, adj, N1, N2, a)
            except RuntimeError as e:
                if str(e) == "instance too large":
                    skipped += 1
                    continue
                need(False, "%s k=%d p=%d q=%d: %s" % (kind, k, p, q, e))
                continue
            if not is_copy(P, q, adj, phiQ, phiP):
                need(False, "%s k=%d p=%d q=%d: not a copy" % (kind, k, p, q))
            worst = (max(worst[0], t1), max(worst[1], t2))
            runs += 1
            last = (P, q, adj, phiQ, phiP)
        if time.time() - T0 > LIMIT:
            print("TIME LIMIT")
            sys.exit(2)
    print("     k=%d |P|=%d |Q|=%d density 1/%d |V1|=%d |V2|=%d: runs so far %d" % (k, p, q, a, N1, N2, runs))
need(runs >= 40, "the proof run as an algorithm: %d runs, every result is a copy (at most %d choices of T, %d of phi); %d instances skipped because C(|A|,k) > 60000" % (runs, *worst, skipped))

P, q, adj, phiQ, phiP = last
broken = list(phiP)
broken[0] = broken[1]
need(not is_copy(P, q, adj, phiQ, broken), "control: a map that is not injective is rejected")
i = max(range(len(P)), key=lambda i: len(P[i]))
y = min(P[i])
cut = list(adj)
cut[phiQ[y]] &= ~(1 << phiP[i])
need(not is_copy(P, q, cut, phiQ, phiP), "control: deleting one used edge of the host makes the check fail")
try:                                        # host without K_{2,2}: the points and lines of PG(2,7), density 8/57
    pts = [(1, x, y) for x in range(7) for y in range(7)] + [(0, 1, x) for x in range(7)] + [(0, 0, 1)]
    adj = [sum(1 << i for i, u in enumerate(pts) if sum(s * t for s, t in zip(u, v)) % 7 == 0) for v in pts]
    embed([frozenset((0, 1)), frozenset((0, 1)), frozenset((0, 1, 2)), frozenset((0, 1, 2))], 3, 2, adj, 57, 57, 2)
    need(False, "control: a host without K_{2,2}")
except RuntimeError as e:
    need(True, "control: in a host without K_{2,2} (below the density of the theorem) no copy is returned: " + str(e))
need(index([frozenset(range(5))] * 3 + [frozenset((0,))]) == 3, "k(P) = 3 for three vertices of degree 5 and one of degree 1")

print("ALL CHECKS PASSED" if not BAD else "%d CHECKS FAILED" % len(BAD))
sys.exit(1 if BAD else 0)
