# Primary sources

## Published Lean proof and formal verification

- Lean FRO and Mathlib Initiative, “Lean verification of the Riemann Hypothesis”, 21 November 2026: https://leanprover-community.github.io/blog/posts/riemann-hypothesis/
- Levent Alpöge's announcement and original artifact reference: https://alpo.ge/remark.pdf
- Short Lean rewrite by Luke Sernau and collaborators: https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207
- Compact source README: https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh-compact/README.md

## Community maintenance of the Alpöge proof

- Lean community cleanup repository: https://github.com/leanprover-community/riemann-hypothesis
- Pinned snapshot: https://github.com/leanprover-community/riemann-hypothesis/commit/cd181234705059a5719c24808d66945e79a23cab
- Its README identifies the readable Sernau edition at 72fead102f663d5c7a407964a13dc0cf9d977207 as its code base. It is a maintenance lineage, not a third independent proof.

## Mathematical exposition and independent checks

- Michael Rubinstein, “Alpöge/Claude proof of the Generalized Riemann Hypothesis”: https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/
- Shortened-proof outline, version 1.5.15, revised 11 December 2026, linked from the Rubinstein page.
- Andrew Sutherland (MIT), verification material linked from the Rubinstein page: https://math.mit.edu/~drew/grh/

## Second formalization line: extended Dedekind-zeta results

- OpenAI Math repository, December 12, 2026 snapshot: https://github.com/openai/math/tree/0a7d702ba75db81ba09de7600adeefcd637588c1
- Pinned formalization scope document: https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/lean/docs/384.md
- Manuscript: *The extended Riemann hypothesis for Dedekind zeta functions* (December 11, 2026 edition), in the pinned repository snapshot.
- Michael Rubinstein, independent OpenAI ERH checking record: https://mrubinst.github.io/openai-erh-lean-check/
- Environment at the pinned commit: Lean v4.34.1, Mathlib d13f23b723b8a846827a245b89c10fc7d3f11612.

## Institutional status

- Clay Mathematics Institute, Riemann Hypothesis page: https://www.claymath.org/millennium/riemann-hypothesis/
- Clay Mathematics Institute, Millennium Prize Problems Update, 23 December 2026: https://www.claymath.org/news/millennium-prize-problems-update-2/
- Clay Mathematics Institute, rules for Millennium Prize Problems: https://www.claymath.org/programs-and-prizes/millennium-prize-problems/rules/

## Classical equivalent criteria

- Xian-Jin Li, “The Positivity of a Sequence of Numbers and the Riemann Hypothesis,” *Journal of Number Theory* 65 (1997), no. 2, 325–333. Correct DOI: https://doi.org/10.1006/jnth.1997.2137. The symmetric zero-sum convention is discussed in Lagarias's exposition: https://arxiv.org/abs/math/0404394.
- André Weil, “Sur les ‘formules explicites’ de la théorie des nombres premiers,” *Comm. Lund* (volume dedicated to Marcel Riesz), 1952, 252–265. A precise modern formulation of the strengthened quadratic-functional criterion is in Enrico Bombieri, “Remarks on Weil's quadratic functional in the theory of prime numbers, I,” *Rendiconti di Matematica e delle sue Applicazioni*, series 9, 11 (2000), no. 3, 183–233: https://www.bdim.eu/item?fmt=pdf&id=RLIN_2000_9_11_3_183_0.
- Bertil Nyman, *On the One-Dimensional Translation Group and Semi-Group in Certain Function Spaces*, Ph.D. thesis, Uppsala University (1950); Arne Beurling, “A Closure Problem Related to the Riemann Zeta-Function,” *Proceedings of the National Academy of Sciences* 41 (1955), no. 5, 312–314, DOI: https://doi.org/10.1073/pnas.41.5.312; Anne de Roton, “Généralisation du critère de Beurling et Nyman pour l'hypothèse de Riemann,” *Comptes Rendus Mathématique* 340 (2005), 191–194, DOI: https://doi.org/10.1016/j.crma.2004.11.023.
- Guy Robin, “Grandes valeurs de la fonction somme des diviseurs et hypothèse de Riemann,” *Journal de Mathématiques Pures et Appliquées* 63 (1984), fascicle 2, 187–213. Original-paper scan: https://zakuski.utsa.edu/~jagy/Robin_1984.pdf.
- Jeffrey C. Lagarias, “An Elementary Problem Equivalent to the Riemann Hypothesis,” *The American Mathematical Monthly* 109 (2002), no. 6, 534–543. DOI: https://doi.org/10.1080/00029890.2002.11919883. Author preprint: https://arxiv.org/abs/math/0008177.
- Helge von Koch, “Sur la distribution des nombres premiers,” *Acta Mathematica* 24 (1901), no. 1, 159–182. DOI: https://doi.org/10.1007/BF02403071. Original article: https://projecteuclid.org/journals/acta-mathematica/volume-24/issue-none/Sur-la-distribution-des-nombres-premiers/10.1007/BF02403071.pdf. For the von Koch and Chebyshev-function error-term equivalences, see the American Institute of Mathematics RH notes, sections C.1.b and C.2.a.i: https://www.aimath.org/WWN/rh/rh.pdf.

Bibliographic records are maintained in bibliography.bib. Exact statements, conventions, and remaining obligations are summarized in criteria/; the cross-criterion comparison is criteria/COMPARISON.md.

## Graph connections and infinitesimal covariant Laplacians

- Adrien Kassel and Thierry Lévy, “Determinantal linear spanning forests,” arXiv:2610.16963 (12 October 2026): https://arxiv.org/abs/2610.16963. The paper treats covariant graph Laplacians for arbitrary finite-rank unitary local systems, including SU(2), and proves a leading-order determinant expansion near the trivial connection (Section 7, Theorem 7.1). Its Schur-expansion proposition identifies the leading coefficient with the squared norm of the wedge of the infinitesimal connection columns projected onto ker d<sub>h₀</sub><sup>*</sup>. For the trivial connection, this is the graph cycle space. The theorem is finite-graph and fixed-rank; it does not establish a refinement limit.


## Frozen graph-theoretic research sources

- RFT-SIRM, [Evgeny-Theorem at commit f3f0442c2070d938d72a7487260d1a50784ab687](https://github.com/RFT-SIRM/Evgeny-Theorem/tree/f3f0442c2070d938d72a7487260d1a50784ab687): graph builder, ordered face traversal, and SU(2) operator files. This is the immutable graph and operator convention used in the finite-graph calculations.
- RFT-SIRM, [General-Field-Theory LEVEL_RECURRENCE.md at commit cb553d701feac8cbeab3ddbe49dc77fb6f0be82b](https://github.com/RFT-SIRM/General-Field-Theory/blob/cb553d701feac8cbeab3ddbe49dc77fb6f0be82b/LEVEL_RECURRENCE.md), Lemma 2: three-copy gluing and the exceptional copy-2 edge-order reversal.
- Adrien Kassel and Thierry Lévy, [“Determinantal linear spanning forests,” arXiv:2610.16963](https://arxiv.org/abs/2610.16963), 12 October 2026, Section 7: fixed-graph infinitesimal covariant-Laplacian determinant expansion. The theorem does not provide an infinite-refinement limit.
