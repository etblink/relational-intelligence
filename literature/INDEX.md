# Literature map — LIT-0 revision 0.3

2026-12-08; L0 literature intake and scoped comparison, not a replication or scientific qualification. [LIT-0 #8](https://github.com/etblink/relational-intelligence/issues/8). [Detailed audit and laboratory consequences](AUDIT_2026_12_08.md).

Evidence tiers: selected substantive sections of a primary publication/report inspected (P); pinned repository documentation inspected, not code audit (R); abstract or bibliographic record only (A); deferred lead (L). P does not mean complete reading, proof, data, or implementation audit. These 20 rows are source groups, not 20 full audits. Publication type matters: blog reports and recent preprints/working notes are provisional evidence; Tracr (NeurIPS 2023), Geiger et al. (NeurIPS 2021 / ICML 2022), and foundational conference/book records have distinct publication histories. All empirical results are source-reported, not independently reproduced by RI. Use versioned papers and commit-pinned code when relying on a specific result; a mutable web article is dated, not asserted immutable.

| ID | Primary source / revision | Intake | Relevant target |
|---|---|---|---|
| LIT-WSP-01 | [Takehi, Teoh, Zhang, Khattab, Sparks, Nov 2; response Nov 12 2026](https://rikiyat.github.io/blog/weight-space-programming/); [logs](https://github.com/RikiyaT/lm_understand-logs/blob/4d09ba6d6a7e891dd8063974dfe81b3d78e3494f/README.md) | P/R | F3, F5, LAB-0 |
| LIT-WSP-02 | [Huang, I Tried to Break Weight Programming, Nov 3 2026](https://flecart.github.io/posts/2026-11-03-i-tried-to-break-weight-programming/); [repository](https://github.com/Flecart/weight-programming/blob/31d02f6a9489f29dca29397186e2b4f59dd767c9/README.md) | R | F3, F5 |
| LIT-WSP-03 | [shapor, independent replication, pinned README](https://github.com/shapor/weight-space-experiments/blob/0a6e2b919ee5a14cbeb6338bc685279bfa4ff41c/README.md) | R | F5, SUB-0 |
| LIT-WSP-04 | [Honnibal critique, Nov 3 2026](https://honnibal.dev/blog/astra-read-write-misleading) | P | access/feedback distinctions |
| LIT-WSP-05 | [Goworek et al., Replicating and Extending WSP, arXiv:2611.21449v1](https://arxiv.org/html/2611.21449v1) | P | F3, F5, SUB-0 |
| LIT-WSP-06 | [Srivastava & Nandwani, Extinguishing the Sparks, arXiv:2612.07194v1](https://arxiv.org/html/2612.07194v1) | P | F5 negative controls |
| LIT-TRACR-01 | [Lindner et al., Tracr, arXiv:2301.05062v5](https://arxiv.org/abs/2301.05062v5); [pinned implementation README](https://github.com/google-deepmind/tracr/blob/9ce2b8c82b6ba10e62e86cf6f390e7536d4fd2cd/README.md) | A/R | F3, LAB-0 |
| LIT-SCC-01 | [Geiger et al., Causal Abstractions of Neural Networks, NeurIPS 2021](https://papers.neurips.cc/paper_files/paper/2021/hash/4f5c422f4d49a5a807eda27434231040-Abstract.html); [arXiv](https://arxiv.org/abs/2106.02997) | P | F5 causal alignment |
| LIT-SCC-02 | [Geiger et al., Inducing Causal Structure, ICML 2022](https://proceedings.mlr.press/v162/geiger22a.html) | A | F5 learned interventions |
| LIT-PAW-01 | [Zhang et al., Program-as-Weights, arXiv:2607.02512](https://arxiv.org/abs/2607.02512) | P | SUB-0 trained compiler |
| LIT-IWSP-01 | [Mehta et al., Interpretable WSP, arXiv:2611.18114](https://arxiv.org/abs/2611.18114) | P | F3/F5 iterative construction |
| LIT-WB-01 | [Marasini et al., WeightBench, arXiv:2611.18553](https://arxiv.org/abs/2611.18553) | P | F5/SUB-0 impossible edits, compression |
| LIT-WB-02 | [Moreira & Lumburovska, OpenWSP, arXiv:2611.36676](https://arxiv.org/abs/2611.36676) | A | L4 later benchmark |
| LIT-WSP-07 | [Hennara et al., Edits Without Abilities, arXiv:2611.39858](https://arxiv.org/abs/2611.39858) | A | F5 proxy/regression controls |
| LIT-REL-01 | [Abiteboul, Hull, Vianu, Foundations of Databases, 1995](https://books.google.com/books?id=HN9QAAAAMAAJ); [Vianu, Datalog Unchained, 2021](https://doi.org/10.1145/3452021.3458815) | A | F1/LAB-0 positive ground rules |
| LIT-PROV-01 | [Green, Karvounarakis, Tannen, Provenance Semirings, PODS 2007](https://doi.org/10.1145/1265530.1265535) | A | F1/F2 provenance alternatives |
| LIT-EPI-01 | [Belnap, A Useful Four-Valued Logic, 1977](https://doi.org/10.1007/978-94-010-1161-7_2) | A | F2 information order |
| LIT-EQV-01 | [Zaheer et al., Deep Sets, arXiv:1703.06114](https://arxiv.org/abs/1703.06114) | P | F1/SUB-0 permutation controls |
| LIT-EQV-02 | [Xu et al., How Powerful are GNNs?, arXiv:1810.00826](https://arxiv.org/abs/1810.00826) | P | F1/F5 representation collisions |
| LIT-QWEN-01 | [Qwen project](https://github.com/QwenLM) | L | historical catalyst only; no specific model or license verified/selected |

Deferred follow-up: full primary Datalog/provenance/Belnap chapters, formal causal-abstraction hypotheses, precise paper versions for unversioned preprint links, executable benchmark/license review, model editing/unlearning and weight-space equivariant networks. No pretrained substrate selection or reproduction authorized in L0. Preserve exact negative and unresolved results rather than imply the literature settles RI.
