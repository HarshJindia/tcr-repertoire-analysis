# Sample-aware TCR repertoire overlap

Quantify within-sample clonal sharing across cell groups using precomputed, opaque clonotype labels. Report unique clones, shared counts, directional proportions, and Jaccard overlap.

![Synthetic example](examples/output/overview.svg)

*Illustrative synthetic results only; no private research data or unpublished findings.*

## Repository contents

- `repertoire.py`: reusable analysis functions
- `run_demo.py`: deterministic synthetic demonstration
- `examples/output/`: generated example figure and tables
- `tests/`: validation of important edge cases

## Quick start

```bash
git clone https://github.com/HarshJindia/tcr-repertoire-analysis.git
cd tcr-repertoire-analysis
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m unittest discover -s tests -v
python run_demo.py
```

## Inputs and outputs

One row per cell with `sample`, `group`, and an opaque `clone` identifier. Clonotypes may be defined upstream; this workflow does not infer sequence identity.



## Interpretation and limitations

Clone overlap depends on sequencing depth and upstream clone definitions. IDs are never pooled across biological samples. The synthetic demonstration contains no actual receptor sequences.

The Python example uses arbitrary identifiers and fixed random seeds; the tests check data integrity, not biological validation. The workflow is adapted from transferable analysis methods, with institution-specific code, sensitive metadata, and research datasets excluded.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Development history

The underlying research workflow predates this public repository. Related original analysis scripts in the HPC source archive have recorded last-modified dates of **October 1 and October 23, 2026**. The portable implementation, synthetic demonstration and documentation were prepared for public release on **December 2, 2026**. Git commits record the portfolio publication and refactoring rather than the dates of the original research. Archive timestamps indicate recorded source-file modification dates, not a complete version history.
