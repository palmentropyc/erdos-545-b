# Erdős problem 545 for bipartite graphs

Problem 545 (Erdős and Graham) asks whether, among graphs with m edges and no isolated vertices, the one closest to a complete graph has the largest Ramsey number. This folder does not solve it.

**Theorem.** Let G be a bipartite graph with m edges and no isolated vertices. Then R_r(G) ≤ 12·m·r^{√m} for every number r ≥ 2 of colours.

**Consequence.** For every r ≥ 4 and m ≥ 45451, every such bipartite G satisfies R_r(G) < R_r(K_n), where C(n,2) ≤ m < C(n+1,2). So the r-colour form of the question has a positive answer for all bipartite graphs when r ≥ 4. For r ≥ 29 and large m this already follows from known bounds (Fox and Sudakov, Bradač). For two and three colours it is proved only for bipartite graphs without a dense core on one side.

- `PROOF.md`: statements, what was known, complete proof, limits, credits.
- `NOTES.md`: how it was found, doubts, sources, searches.
- `src/`: three programs that check the finite steps of the proof, with controls that must be rejected.
- `run_all.sh`: runs them (about 5 seconds; python3 with mpmath) and exits with a non-zero code if one fails. The outputs are in `logs/`.

**Use of AI.** Claude Opus 5.6 in Claude Code wrote the proof, the programs and the text at the request of Daniel Seijo. No human mathematician has checked it.
