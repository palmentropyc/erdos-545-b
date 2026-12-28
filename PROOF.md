# Erdős problem 545 for bipartite graphs: R_r(G) ≤ 12·m·r^{√m}, and the r-colour question for every r ≥ 4

## 1. The problem and the question treated here

Let m = C(n,2) + t with 0 ≤ t < n, and let H be K_n together with one more vertex joined to t vertices of K_n (H = K_n if t = 0). Problem 545 (Erdős and Graham) asks whether, for m large, R(G) ≤ R(H) for every graph G with m edges and no isolated vertices.

R_r(G) is the least N such that every colouring of the edges of K_N with r colours contains a monochromatic copy of G, and R = R_2. The same question can be asked for r colours: is R_r(G) ≤ R_r(H)?

**This note does not solve Problem 545.** For m large it answers the r-colour question positively for all bipartite graphs G and every r ≥ 4 (Theorem 5), and Problem 545 itself for those bipartite graphs, and graphs close to bipartite, that have no dense core on one of the sides (Theorem 7).

Logarithms are to base 2, ln is the natural logarithm. For a bipartite graph G with parts P and Q, let k(P) be the least integer k ≥ 1 such that at most k vertices of P have degree greater than k. Let k(G) be the minimum of k(P) over all ways to write G with two parts and over both parts.

If G has m ≥ 1 edges, then k(G) ≤ √m: if k = k(P) ≥ 2, then k − 1 does not have the property, so at least k vertices of P have degree at least k, and m ≥ k².

## 2. Results

**Theorem 1.** Let 0 < α ≤ 1/2. Let G be a bipartite graph with at least one edge and parts P, Q, and let k = k(P). Let Γ be a bipartite graph with parts V₁, V₂, at least α|V₁||V₂| edges, |V₁| ≥ 6α^{−k}|P| and |V₂| ≥ 6α^{−k}|Q|. Then Γ contains a copy of G with P in V₁ and Q in V₂.

**Corollary 2.** Let G be a bipartite graph with h vertices and at least one edge, and k = k(G). Then R_r(G) ≤ 6·r^k·h for every r ≥ 2.

**Corollary 3.** Let G be a bipartite graph with m ≥ 1 edges and no isolated vertices. Then R_r(G) ≤ 12·m·r^{√m} for every r ≥ 2.

**Theorem 4.** Let G be a graph and A a set of a ≥ 0 vertices such that G − A is bipartite with h' ≥ 1 vertices. Let k = k(G − A), with k = 1 if G − A has no edges. Then R_r(G) ≤ r^{ra}·(6·r^k·h' + 1) for every r ≥ 2.

**Theorem 5.** Let r ≥ 4 and C(n,2) ≤ m < C(n+1,2). Let G be a graph with m edges and no isolated vertices.
(a) If G is bipartite and n ≥ 302, then R_r(G) < R_r(K_n) ≤ R_r(H).
(b) The same holds if n ≥ 620 and G can be made bipartite by deleting at most n/(100·log r) vertices.

**Proposition 6** (Bradač, with explicit constants). R_r(K_s) > 2^{(r−1)(s−4)/2} for all r ≥ 2 and s ≥ 4.

**Theorem 7.** Let C(n,2) ≤ m < C(n+1,2) with n ≥ 4, and let G be a graph with m edges and no isolated vertices. Let A be a set of a ≥ 0 vertices such that G − A is bipartite, and k = k(G − A) as in Theorem 4.
(a) If 2a + k ≤ n/2 − 2·log n − 3, then R(G) < R(K_n) ≤ R(H).
(b) If (3a + k)·log 3 ≤ n − 2·log n − 7, then R_3(G) < R_3(K_n) ≤ R_3(H).

**Corollary 8.** Put κ = n/2 − 2·log n − 3 and suppose κ ≥ 1. If a bipartite graph G with m edges and no isolated vertices is a counterexample to Problem 545, then for every way to write G with two parts, each part has more than ⌊κ⌋ vertices of degree more than ⌊κ⌋.

So the vertices of large degree of one part alone carry at least (1/2 − o(1))m edges. All statements are proved by hand; programs check the finite steps.

## 3. What was known

**Upper bounds, bipartite G with m edges and no isolated vertices.** Alon, Krivelevich and Sudakov: R(G) ≤ 2^{16√m+1} (we read it in Fox and Sudakov's survey, arXiv:0909.3271). Johst and Person (arXiv:1311.5471, Theorem 2): R_r(G) ≤ 2⁶·m^{3/2}·r^{2√(rm)+1/2}, which for two colours is 2^{(2√2+o(1))√m}. For r ≥ 5 colours a better exponent follows from Fox and Sudakov (arXiv:0707.4159, Theorem 1.4 with δ = 1 and ε = 1/r): a bipartite graph with m edges is ⌊√m⌋-degenerate, it has maximum degree at most m and at most 2m vertices, so R_r(G) ≤ 2^{13}·m²·r^{4√m+2}. So the best exponent that we know from the literature is min(2√r, 4)·√m·log r + O(log m). Corollary 3 has √m·log r: for two colours the constant 2√2 becomes 1, and for r ≥ 4 colours the constant 4 becomes 1.

For all graphs with m edges and no isolated vertices, Draganić and Sudakov (arXiv:2612.02430) prove R_r(G) ≤ r^{16r√m}. For non-bipartite graphs an exponent that grows linearly with r cannot be avoided: G = K_n has √m ≤ n/√2 and Proposition 6 gives log R_r(K_n) > (r−1)(n−4)/2.

**The method of Theorem 1.** The class of graphs is not new. Füredi (1991) and Alon, Krivelevich and Sudakov (2003) bound the Turán number of bipartite graphs with degrees at most k in one part by O(N^{2−1/k}). By the survey of Füredi and Simonovits (arXiv:1306.5167, Section on the universal graph and dependent random choice), Alon, Krivelevich and Sudakov remark that both proofs allow k additional vertices of unrestricted degree in that part.

The plan of our proof is that of Alon, Krivelevich and Sudakov (*Turán numbers of bipartite graphs and related Ramsey-type questions*, Theorem 6.1 and the last remark of their Section 7). They sample a sequence T of vertices, give a set S of common neighbours of T the weight 1/|N(S)|, choose a random subset of the common neighbourhood as the image of one part, embed the other part greedily with the sets in nondecreasing order of |N(S)|, and use the vertices of T as images of vertices joined to the whole part. For our graphs their theorem gives a copy of G if the host graph has about 4(|P|+1)(r|Q|)^k vertices, that is, 2^{O(√m·log m)} in Corollary 3. The bound becomes linear in |P| and |Q| with the factor α^{−k} by the weight |N(S)|^{−k} together with the k-th moment of |𝒜|. This combination is in Lee (arXiv:1505.04773, Lemma 2.2): for the common neighbourhood A of a random sequence of t vertices, and the weight ω(Q) = θ/|N(Q)| on the d-tuples Q with |N(Q)| < θ (and 0 on the others), Lee bounds the average of ω(Q)^s over A^d, s ≤ t, with the d-th moment of |A|. Here t = s = d = k, and no threshold θ is used. New is Theorem 1 itself, with up to k vertices of any degree in P, the constant 6 and no condition that P or Q is large, and its corollaries.

**Linear bounds.** The graphs of Theorem 1 are k-degenerate, so linear bounds for them are known, with other constants: Lee (arXiv:1505.04773, Theorem 1.2) has α^{−ck}·h with an unspecified constant c for h ≥ α^{−ck²}, and Chen and Lin (arXiv:2612.04043) have 2^{O(k)}·h for two colours and all h. If in addition all degrees in P are at most k, sharper bounds are known: (1+ε)α^{−k}·h by Lee (Theorem 1.3, with a condition on the size of the other part), and Δ^{1/k}·2^{k+5}·h for two colours by Conlon, Fox and Sudakov (arXiv:1507.00547), where Δ is the largest degree in Q. New in Corollary 2 is the exact factor r^k with the constant 6, without a condition on h or Δ, and with k vertices of any degree in P. We did not find Corollaries 2 and 3 in the sources that we searched (NOTES.md).

Without the vertices of T, one can delete the a vertices of degree more than d one at a time and use Lee's theorem for the rest. With r colours this costs r^{ra+d}, and with ad ≤ m the best exponent is again 2√(rm).

**The r-colour question.** For r ≥ 29 and m large the bipartite case follows from the bound of Fox and Sudakov above and the lower bound of Bradač below, because 4(log r)/√2 < (r−1)/2 exactly for r ≥ 29 (among r ≥ 3). For 4 ≤ r ≤ 28 we found no source, nor for explicit m.

**Lower bounds for R_r(K_s).** For r = 2, R(K_s) > 2^{s/2} for s ≥ 3 (Erdős 1947). For r ≥ 3: Conlon and Ferber (arXiv:2009.10458), Wigderson, Sawin (arXiv:2105.08850: 2^{(0.383796(r−2)+1/2)s+o(s)}), small improvements by Campos and Pohoata (arXiv:2601.15183) and by Attwa and coauthors (arXiv:2602.02155), and Bradač (arXiv:2605.28793, Theorem 1.6): R_r(K_s) = Ω(2^{(r−1)s/2}) for fixed r ≥ 3. Proposition 6 is his proof with explicit constants; we include it so that Theorem 5 has explicit thresholds and does not depend on a preprint. With Sawin's bound the case r ≥ 5, n large, of Theorem 5(a) also follows from Corollary 3 (for r = 5: 0.383796·3 + 0.5 = 1.6513… against (log 5)/√2 = 1.6418…). The case r = 4 needs Bradač's bound.

**Problem 545.** The problem page has four counted partial results. For graphs close to bipartite the nearest one is submission 3eeh6b at erdosproblemaday.com. Its Proposition P4 is R(G) ≤ 4^{|A|}(2^{b+1}h + 2b² + b + 2) if G − A is bipartite with a part of size b. Theorem 4 has r colours, and k(G − A) in place of b (always k(G − A) ≤ b for b ≥ 1, and it can be much smaller). Theorem 2(c) of the submission says: for every δ > 0 there is ε > 0 such that the conclusion R(G) < R(K_n) holds for m large if the graph G_ε induced by the vertices of degree at least ε√m has a set A such that G_ε − A is bipartite with a part of size b and 2|A| + b ≤ (1/2 − δ)n. Theorem 7(a) asks more about the vertices of small degree (G − A itself has to be bipartite) and less about the others: b is replaced by k, δn by a logarithmic term, and there is no "m large". Neither statement contains the other. Y. Yu (doi:10.5281/zenodo.24722892, 1 December 2026; we read the abstract only) proves for large k that R(K_k ⊔ B) = R(K_k) if B has at most 2^{k/32} vertices and becomes bipartite, with degrees at most ⌊k/64⌋ on one side, after deleting at most ⌊k/64⌋ vertices. With k = n this contains the conclusion R(G) ≤ R(K_n) for the graphs G with a + k(G − A) ≤ ⌊n/64⌋ and n large. New in Theorem 7(a) are the range up to 2a + k of about n/2 and the explicit n. Our first note on this problem (R(G) ≤ 2^{4√m+O(log m)} for all G, by another method) gives for bipartite graphs less than the bound of Johst and Person.

## 4. Proof of Theorem 1

Write p = |P|, q = |Q|, N₁ = |V₁|, N₂ = |V₂|.

**Step 0: p ≥ k and q ≥ k.** This holds for k = 1 because G has an edge. For k ≥ 2 at least k vertices of P have degree at least k (Section 1).

**Step 1: the sample.** Let f(x) = x(x−1)…(x−k+1) for x ≥ k − 1 and f(x) = 0 for x < k − 1. This function is convex and nondecreasing. Let T be a uniformly random sequence of k distinct vertices of V₁ (N₁ ≥ 6·2^k·p ≥ k). Let 𝒜 ⊂ V₂ be the set of common neighbours of the entries of T, and X = |𝒜|. A vertex v ∈ V₂ of degree d_v is in 𝒜 with probability f(d_v)/f(N₁). The mean of d_v is at least αN₁, and

αN₁ ≥ 6α^{1−k}p ≥ 6·2^{k−1}·k ≥ k.

By convexity,

E X ≥ N₂·f(αN₁)/f(N₁) = N₂·∏_{0≤i<k} (αN₁ − i)/(N₁ − i) ≥ N₂·α^k·∏_{0≤i<k} (1 − i/(αN₁)) ≥ N₂·α^k·(1 − k(k−1)/(2αN₁)).

Here k(k−1)/(2αN₁) ≤ (k−1)/(12·2^{k−1}) ≤ 1/24, because (k−1)/2^{k−1} ≤ 1/2. So

E X ≥ μ, where μ := (23/24)·α^k·N₂ ≥ (23/4)q.

**Step 2: a weight for the k-sets.** For a k-subset S of V₂ let c(S) be the number of common neighbours of S in V₁. If S ⊂ 𝒜, then all entries of T are common neighbours of S, so c(S) ≥ k. Put

W = Σ c(S)^{−k}, the sum over all k-subsets S of 𝒜.

If c(S) ≥ k, then S ⊂ 𝒜 has probability f(c(S))/f(N₁) ≤ (c(S)/N₁)^k; if c(S) < k, the probability is 0. So each S contributes at most N₁^{−k} to E W, and

E W ≤ C(N₂,k)·N₁^{−k} ≤ N₂^k/(k!·N₁^k).

Since E X^k ≥ (E X)^k ≥ μ^k, the random variable

X^k − μ^k/2 − (μ^k·k!·N₁^k/(2N₂^k))·W

has nonnegative expectation. Fix T such that it is nonnegative. Then

(1) X ≥ 2^{−1/k}·μ, and W ≤ 2·X^k·N₂^k/(k!·μ^k·N₁^k).

**Step 3: the images of Q.** By (1), X ≥ 2^{−1/k}·(23/4)q ≥ q. Call v ∈ P *low* if its degree is at most k, and *high* otherwise; there are at most k high vertices. Let ℓ be the number of low vertices. If ℓ = 0, any injection of Q into 𝒜 will do below. For each low v choose a set e_v ⊂ Q with exactly k elements that contains all neighbours of v (possible since q ≥ k). Let φ be a uniformly random injection Q → 𝒜. Then φ(e_v) is a uniformly random k-subset of 𝒜, so

E Σ_{v low} c(φ(e_v))^{−k} = ℓ·W/C(X,k) ≤ ℓ·2·(N₂/(μN₁))^k·X^k/f(X).

Since k − 1 < X, X^k/f(X) = ∏_{0≤i<k} (1 − i/X)^{−1} ≤ (1 − (k−1)/X)^{−k}. So φ can be fixed with

(2) Σ_{v low} c(φ(e_v))^{−k} ≤ ℓ·B^{−k}, where B = 2^{−1/k}·(μN₁/N₂)·(1 − (k−1)/X).

We claim B ≥ (5/2)p. We have μN₁/N₂ = (23/24)α^kN₁ ≥ (23/4)p. For k = 1, B ≥ (23/8)p. For k ≥ 2, X ≥ 2^{−1/k}·(23/4)k by (1) and q ≥ k, so 1 − (k−1)/X ≥ 1 − 2^{1/k}·(4/23) and

B ≥ 2^{−1/k}·(23/4)·p·(1 − 2^{1/k}·4/23) = (2^{−1/k}·23/4 − 1)p ≥ (23/(4√2) − 1)p > 3p.

**Step 4: many common neighbours.** Order the low vertices as v_1, …, v_ℓ so that c_j := c(φ(e_{v_j})) is nondecreasing in j. By (2), j·c_j^{−k} ≤ Σ_{i≤j} c_i^{−k} ≤ ℓ·B^{−k}, so

c_j ≥ B·(j/ℓ)^{1/k} ≥ (5/2)·p·(j/ℓ)^{1/k}.

First, p·(j/ℓ)^{1/k} ≥ p·j/ℓ ≥ j. Second, p·(j/ℓ)^{1/k} ≥ p^{1−1/k} ≥ k^{1−1/k} ≥ k/3^{1/3} ≥ (2/3)k, because ℓ ≤ p, k ≤ p, and k^{1/k} ≤ 3^{1/3} < 3/2 for all integers k ≥ 1. Therefore

(3) c_j ≥ j + (3/2)·(2/3)·k = j + k for 1 ≤ j ≤ ℓ.

**Step 5: the images of P.** Map the high vertices of P to different entries of T. Every entry of T is adjacent to all of 𝒜 ⊃ φ(Q), so all edges at high vertices are present. Then treat v_1, …, v_ℓ in this order and map v_j to a common neighbour of φ(e_{v_j}) in V₁ that is not used yet. At most k + (j − 1) vertices of V₁ are used at that moment, and by (3) there are at least j + k candidates. The neighbours of v_j lie in e_{v_j}, so all edges at v_j are present. This is a copy of G. ∎

## 5. Proof of Corollaries 2 and 3 and of Theorem 4

**Corollary 2.** Choose the parts so that k(P) = k. Let N = 6r^k·h and let the edges of K_N have r colours. Some colour c has at least C(N,2)/r edges. Split the vertex set at random into V₁ and V₂ with |V₁| = 6r^k|P| and |V₂| = 6r^k|Q|. Each edge goes between V₁ and V₂ with probability |V₁||V₂|/C(N,2), so for some split at least |V₁||V₂|/r edges between V₁ and V₂ have colour c. Apply Theorem 1 with α = 1/r. ∎

**Corollary 3.** h ≤ 2m and k(G) ≤ √m. ∎

**Theorem 4.** Let N ≥ r^{ra}(6r^k·h' + 1) and let the edges of K_N have r colours. Keep a vertex set U, at the start all vertices, and for each colour c a set S_c, at the start empty. In each step let c be a colour with the largest number of edges inside U. If |S_c| = a, stop. Otherwise there is a vertex v ∈ U joined to at least (|U| − 1)/r vertices of U in colour c; put v into S_c and replace U by the set of its neighbours in U in colour c.

At all times S_c is a clique in colour c and all edges between S_c and U have colour c. The process stops after at most ra steps. A step changes |U| = u into some u' ≥ (u − 1)/r, that is, u' + 1/(r−1) ≥ (u + 1/(r−1))/r. So at the end

|U| ≥ N/r^{ra} − 1/(r−1) ≥ 6r^k·h' + 1 − 1 = 6r^k·h'.

At the end the colour c has at least C(|U|,2)/r edges inside U and |S_c| = a. The proof of Corollary 2 applied inside U (to a random subset split as there) gives a copy of G − A in colour c in U; if G − A has no edges, any h' vertices of U will do. Put A on S_c. ∎

(In a random pair of disjoint sets of the sizes 6r^k|P| and 6r^k|Q| inside U each edge of U lies between them with probability |V₁||V₂|/C(|U|,2), so |U| may be larger than 6r^k·h'.)

## 6. Proof of Proposition 6

This is the argument of Bradač (arXiv:2605.28793, his lemma on forward independent tuples over F₂ and the proof of his bound for r(s;ℓ)). He notes that Conlon and Ferber use nearly the same count, and that the random maps go back to He and Wigderson and to Alon and Rödl.

Let p = s − 1 ≥ 3. Let D be the digraph whose vertices are the pairs (x, y) with x, y ∈ F₂^p and ⟨x,y⟩ = 1, with an arc from (x, y) to (x', y') if ⟨x,y'⟩ = 0. There are no loops. The number of vertices is N = (2^p − 1)·2^{p−1}.

*D has no s vertices v_1, …, v_s with arcs v_i → v_j for all i < j.* Otherwise ⟨x_i,y_j⟩ = 0 for i < j and ⟨x_i,y_i⟩ = 1, so the s × s matrix (⟨x_i,y_j⟩) is triangular with ones on the diagonal and has rank s. But its rank is at most p = s − 1.

*Few independent sequences.* Let F be the number of sequences (v_1, …, v_s) of vertices, repetitions allowed, without an arc v_i → v_j for all i < j. Then ⟨x_i,y_j⟩ = 1 for all i ≤ j. Let t_j be the dimension of the span of x_1, …, x_j, so t_1 = 1. Given the earlier choices, there are at most 2^{p−t_j} choices for y_j. If t_j = t_{j−1}, there are at most 2^{t_j} choices for x_j, and otherwise at most 2^p. If the final dimension is t, the steps in which the dimension grows give the factor ∏_{i=1}^t 2^{2p−i} and the other s − t steps give 2^p each. There are at most C(s,t) ways to place the growing steps. So

F ≤ Σ_{t=1}^{p} C(s,t)·2^{pt + ps − t(t+1)/2} ≤ 2^s·2^{ps + p(p−1)/2},

because pt − t(t+1)/2 ≤ p(p−1)/2 for integers t ≤ p (the left side takes this value at t = p and t = p − 1 and is concave in t). Further N^s = 2^{(2p−1)s}(1 − 2^{−p})^s ≥ 2^{(2p−1)s}/2, since s·2^{−p} = s·2^{1−s} ≤ 1/2 for s ≥ 4. With p = s − 1,

F/N^s ≤ 2^{1 + s + ps + p(p−1)/2 − (2p−1)s} = 2^{2 + 3s/2 − s²/2}.

*The colouring.* Let n = ⌊2^{(r−1)(s−4)/2}⌋. If n < s, then R_r(K_s) ≥ s > n. Let n ≥ s. For c = 1, …, r − 1 let φ_c be a uniformly random map from {1, …, n} to the vertices of D, all independent. For i < j give the edge ij the least colour c ≤ r − 1 such that D has an arc φ_c(i) → φ_c(j), and the colour r if there is none. A monochromatic K_s in a colour c < r would give s vertices of D with arcs v_i → v_j for all i < j, which do not exist. A given s-set is monochromatic in colour r with probability (F/N^s)^{r−1}. The expected number of such sets is at most

C(n,s)·2^{(r−1)(2 + 3s/2 − s²/2)} ≤ (n^s/s!)·2^{(r−1)(2 + 3s/2 − s²/2)} ≤ 2^{(r−1)(2 − s/2)}/s! < 1,

since n^s ≤ 2^{(r−1)(s²−4s)/2} and s ≥ 4. So some colouring has no monochromatic K_s, and R_r(K_s) ≥ n + 1 > 2^{(r−1)(s−4)/2}. ∎

## 7. Proof of Theorems 5 and 7 and of Corollary 8

In all cases K_n ⊂ H, so R_r(K_n) ≤ R_r(H). We have m ≤ C(n+1,2) − 1 = (n² + n − 2)/2, so h ≤ 2m ≤ n² + n − 2 for the number h of vertices of G, and √m < (n + 1/2)/√2.

**Theorem 5(a).** By Corollary 3, log R_r(G) ≤ log(6(n² + n − 2)) + (n + 1/2)(log r)/√2. By Proposition 6 it is enough that

g(n,r) := (r−1)(n−4)/2 − log(6(n² + n − 2)) − (n + 1/2)(log r)/√2 ≥ 0.

For r ≥ 4 the derivative in r is (n−4)/2 − (n + 1/2)/(√2·r·ln 2) ≥ (n−4)/2 − 0.26(n + 1/2) > 0. For r = 4 the derivative in n is 3/2 − √2 − (2n+1)/((n²+n−2)·ln 2), which is positive for n ≥ 302 (it is more than 0.085 − 0.010). And g(302, 4) = 0.133… > 0. ∎

**Theorem 5(b).** Let A be the set of deleted vertices, a ≤ n/(100·log r). Here h' ≥ 1, because G has at least n > a vertices. G − A has at most m edges, so k(G − A) ≤ √m, and h' ≤ 2m. Since 6r^k·h' + 1 ≤ 7r^k·h', Theorem 4 gives

log R_r(G) ≤ r·a·log r + log(7(n² + n − 2)) + (n + 1/2)(log r)/√2, and r·a·log r ≤ rn/100.

The function g(n,r) − rn/100 − log(7/6) has the derivative (n−4)/2 − (n + 1/2)/(√2·r·ln 2) − n/100 > 0 in r for r ≥ 4 and n ≥ 620, the derivative 3/2 − √2 − 1/25 − (2n+1)/((n²+n−2)·ln 2) > 0 in n for r = 4 and n ≥ 620, and the value 0.318… > 0 at n = 620, r = 4. ∎

**Theorem 7.** By Theorem 4, R_r(G) ≤ 7·r^{ra+k}·h' ≤ 7(n² + n − 2)·r^{ra+k} ≤ 8n²·r^{ra+k}, because n² − 7n + 14 > 0 for all n. (If h' = 0, then G has at most a < n vertices, so G ⊂ K_{n−1} and it cannot have C(n,2) edges.) For r = 2 the hypothesis gives R(G) ≤ 2^{n/2} < R(K_n) by the bound of Erdős. For r = 3 it gives log R_3(G) ≤ 3 + 2·log n + (3a + k)·log 3 ≤ n − 4, and R_3(K_n) > 2^{n−4} by Proposition 6. ∎

**Corollary 8.** Let P be a part of G. If at most ⌊κ⌋ vertices of P had degree more than ⌊κ⌋, then k(G) ≤ k(P) ≤ ⌊κ⌋, and Theorem 7(a) with A empty would give R(G) < R(H). ∎

## 8. Limits

1. **The order r^k·h is best possible for each fixed k and r.** (For two colours this example is in the introduction of Lee's paper.) For q large, R_r(K_{k,q}) > ⌊r^k·q/2⌋, and k(K_{k,q}) = k for q ≥ k. Proof: colour the edges of K_N, N = ⌊r^kq/2⌋, uniformly at random. For k given vertices and a colour, the number of vertices joined to all of them in that colour is binomial with mean less than q/2, so it is at least q with probability at most (e/4)^{q/2}. There are at most r·N^k choices, and r·N^k·(e/4)^{q/2} → 0.
2. **What is missing for bipartite graphs with two colours.** Theorem 7 leaves out dense cores such as G = K_{b,b} with n/2 < b ≤ √m ≈ n/√2. For them the method gives 2^{b+O(log b)}, which is the exponent in all upper bounds for R(K_{b,b}) that we know (the best are due to Mubayi, arXiv:2609.32937, and Person, arXiv:2609.40288: density p ≤ 1/2 and parts of size at least 128·p^{−b} force K_{b,b}, so the factor h of Corollary 2 is not needed for these graphs), and the lower bound for R(K_n) has the exponent n/2. A positive answer for K_{b,b} by comparing such bounds needs an exponential improvement of one of them.
3. **Three colours.** The exponent for bipartite graphs is up to (log 3)n/√2 = 1.1207…n and the lower bound for R_3(K_n) has the exponent n. So Theorem 7(b) has a gap, k between 0.631n and 0.707n.
4. **Graphs far from bipartite** are not treated. For them R_r has another order of growth in r (Section 3).
5. The constants 6, 302, 620 and 100 are not optimised.

## 9. Credits

Dependent random choice is due to several authors (see the survey arXiv:0909.3271). The class of graphs in Theorem 1: Füredi; Alon, Krivelevich and Sudakov. The weight on sets of common neighbours, the random subset, the greedy embedding in nondecreasing order and the use of the sampled vertices: Alon, Krivelevich and Sudakov. A weight and a random injection used to get a linear bound, and a power of the weight together with the d-th moment of the size of the common neighbourhood: Lee (Lemma 2.2). The chain of vertices in Theorem 4 is the argument of Erdős and Szekeres. Proposition 6: Bradač, after Conlon and Ferber, Alon and Rödl, and He and Wigderson. New here, as far as we could find: Theorem 1 itself (up to k vertices of any degree in P, the constant 6, no condition that P or Q is large), Corollaries 2 and 3, Theorem 5 for 4 ≤ r ≤ 28 and with explicit thresholds, and Theorem 7 and Corollary 8 beyond the range of Yu.
