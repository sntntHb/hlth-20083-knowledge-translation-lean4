# HLTH-20083: Lean 4 Mathematical Model Formalization for HLTH-20083: HLTH-20083: Formal Knowledge-Translation & Health-Systems Theory (A 15th Grand Challenge, Lean 4)

[![Verify Lean 4](https://github.com/sntntHb/hlth-20083-knowledge-translation-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20083-knowledge-translation-lean4/actions/workflows/verify-lean4.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25469149.svg)](https://doi.org/10.5281/zenodo.25469149)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20083** (Tikki Pang, Muir Gray, and Tim Evans, *"A 15th grand challenge for global public health"*, *The Lancet* **367**, 2006, `doi:10.1016/s0140-6736(06)68050-1`).

## Main Formalized Theorems (`KnowledgeTranslationResolution.lean`)
1. `know_do_gap_marginal_return`: Closing utilization/uptake beats pure discovery iff $U \Delta T < T \Delta U$.
2. `evidence_synthesis_variance_collapse`: Pooling $k > 1$ studies strictly reduces variance by $\frac{\sigma^2(k-1)}{k} > 0$.
3. `health_system_bottleneck_min_ceiling`: Last-mile delivery bottleneck $d < t$ strictly caps realized coverage below discovery potential $t$.
4. `discovery_vs_delivery_sos_optimum`: Exact SOS optimality for upstream discovery vs. knowledge-translation delivery funding.

## Citation

- **Version DOI (v1.0.0):** [10.5281/zenodo.25469149](https://doi.org/10.5281/zenodo.25469149)
- **Concept DOI (all versions):** [10.5281/zenodo.25469148](https://doi.org/10.5281/zenodo.25469148)
- **Zenodo Record:** https://zenodo.org/records/25469149

## Scope & Limitations

This repository provides a standalone Lean 4 (`v4.36.0`, `Init`-only) formalization of a theoretical mathematical model inspired by the cited literature. The machine-checked proofs establish properties of the formal mathematical model itself and **do not claim to resolve the underlying empirical, clinical, epidemiological, or public-health policy open problems** discussed in the referenced work.
