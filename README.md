# Dynamical Structure Functions in Linear Networked Systems: Executable Theory Demo

This repository is a public, reproducible computational companion to the document **Dynamical Structure Functions in Linear Networked Systems**. It is designed to make the paper's central structural claims concrete through symbolic derivations, exact algebraic checks, graph visualizations, human-readable tables, and saved artifacts.

The central artifact is:

```text
notebooks/dsf_theory_and_examples.ipynb
```

The notebook is meant to be read top-to-bottom like an executable technical note. Every substantial figure, table, or symbolic expression shown inline is also written to `artifacts/`.

## What this repository demonstrates

The notebook and tests cover:

1. the distinction among state-space descriptions, dynamical structure functions (DSFs), and transfer functions;
2. the canonical DSF derivation from a partially observed LTI system;
3. symbolic verification of
   \[
   G(s) = (I-Q(s))^{-1}P(s);
   \]
4. a hidden-state-mediated manifest edge that appears in the DSF signal structure;
5. two structurally different DSFs that induce the same transfer function;
6. target-specific recovery of `Q` and `P` from an invertible transfer matrix `G`;
7. return of DSF ambiguity when the structural assumption is removed;
8. a realization-order vignette showing that transfer-minimal behavior can collapse manifest multiplicity preserved by a DSF;
9. a small link-vulnerability vignette using return maps and frequency-grid approximations;
10. a controller signal-structure vignette illustrating why DSF structure is not the same as transfer-matrix sparsity.

## Repository layout

```text
src/dsf_demo/        reusable symbolic and visualization utilities
notebooks/           the public executable companion notebook
tests/               claim-focused tests
artifacts/           saved tables, figures, symbolic LaTeX, JSON manifests
docs/                roadmap, reproducibility, and theory-coverage notes
```

## Installation

### Python virtual environment

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

### Conda alternative

```bash
conda env create -f environment.yml
conda activate dsf-demo
```

## Quickstart

Run the unit tests:

```bash
pytest -q
```

Execute the notebook and regenerate artifacts:

```bash
jupyter nbconvert \
  --to notebook \
  --execute notebooks/dsf_theory_and_examples.ipynb \
  --output dsf_theory_and_examples.executed.ipynb \
  --ExecutePreprocessor.timeout=900
```

## Artifacts

The notebook writes reproducibility and demonstration outputs to:

```text
artifacts/
├── figures/
├── tables/
├── symbolic/
├── csv/
├── json/
└── logs/
```

Representative artifacts include:

- symbolic matrices `W`, `V`, `Q`, `P`, and `G` as LaTeX fragments;
- DSF signal-structure graphs;
- nonuniqueness and identifiability comparison tables;
- realization-order tables;
- vulnerability rankings, heat maps, and frequency-response plots;
- a run manifest containing package versions and execution metadata.

## Scope and limitations

This repository is deliberately rigorous about what it claims to reproduce.

It **directly verifies or illustrates** the central algebraic and conceptual claims used in the accompanying theory document. It does **not yet fully reimplement**:

- general reconstruction algorithms under arbitrary identifiability conditions;
- robust reconstruction under noisy finite data;
- passive reconstruction algorithms;
- general DSF-minimal realization algorithms;
- full sequential controller synthesis under arbitrary signal-structure constraints.

Those topics are identified as natural future extensions and are documented in `docs/theory_claims_matrix.md`.

## Continuous integration

GitHub Actions runs:

- `pytest -q` for claim-focused validation;
- notebook execution with `nbconvert` to ensure the public reference notebook remains runnable.

## Citation

A starter `CITATION.cff` file is included. After pushing the repository to GitHub, update its `repository-code` field to the final URL.

## License

MIT.
