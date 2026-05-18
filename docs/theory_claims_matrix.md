# Theory Claims Matrix

This repository is organized so that the main claims in *Dynamical Structure Functions in Linear Networked Systems* are paired with an executable demonstration, an artifact, and—when appropriate—a unit test.

| Claim | Demonstration | Main notebook section | Artifact family | Automated test |
|---|---|---|---|---|
| A DSF sits between state-space and transfer-function descriptions | Comparison table | §1 | `artifacts/tables/section_01_*` | — |
| Canonical DSF derivation produces `W`, `V`, `D`, `Q`, and `P` | Exact symbolic derivation | §2 | `artifacts/symbolic/section_02_*` | `test_dsf_derivation.py` |
| `G=(I-Q)^{-1}P` | Symbolic identity checks | §2–§5 | symbolic and CSV outputs | multiple tests |
| Hidden states can induce manifest-level DSF edges | Exact paper example | §3 | graph and symbolic artifacts | `test_dsf_derivation.py` |
| One transfer function can admit multiple DSFs | Exact paper example | §4 | comparison table and graphs | `test_nonuniqueness.py` |
| Target specificity makes recovery possible | Exact paper example | §5 | recovered `Q,P` tables | `test_target_specific_recovery.py` |
| Ambiguity returns without the structural assumption | Counterexample using `Q=0, P=G` | §5 | ambiguity table | `test_target_specific_recovery.py` |
| DSF-compatible realizations can preserve structure hidden by transfer-minimal realizations | Realization-order vignette | §6 | order-comparison table | `test_latent_complexity.py` |
| DSF structure exposes linkwise vulnerability pathways | Frequency-grid return-map ranking | §7 | heat map, CSV, magnitude plot | `test_vulnerability_metrics.py` |
| Signal-structure constraints are conceptually distinct from transfer sparsity | Controller graph vignette | §8 | signal graph | — |

## Scope boundaries

The repository directly verifies or illustrates the claims above. It does **not** yet reproduce the full algorithms and theorems for:

- general DSF reconstruction under arbitrary identifiability conditions;
- robust structure reconstruction under noisy finite data;
- passive reconstruction algorithms;
- general DSF-minimal realization algorithms;
- arbitrary signal-structure controller synthesis.

Those are deliberately separated from this first public executable companion so that the repository stays rigorous, legible, and faithful to the document's role as a theory-oriented overview.
