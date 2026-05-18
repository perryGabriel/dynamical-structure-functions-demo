# Reproducibility

## Recommended setup

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -e ".[dev]"
```

or, with Conda:

```bash
conda env create -f environment.yml
conda activate dsf-demo
```

## Run the test suite

```bash
pytest -q
```

## Execute the notebook from the repository root

```bash
jupyter nbconvert \
  --to notebook \
  --execute notebooks/dsf_theory_and_examples.ipynb \
  --output dsf_theory_and_examples.executed.ipynb \
  --ExecutePreprocessor.timeout=900
```

Executing the notebook regenerates the public artifacts in:

```text
artifacts/
├── figures/
├── tables/
├── symbolic/
├── csv/
├── json/
└── logs/
```

The notebook writes a run manifest to `artifacts/json/run_manifest.json` with package versions and execution metadata.
