# Sample-aware TCR repertoire overlap

This code compares precomputed clonotype labels between cell groups in each sample. It reports unique and shared clones, the proportion of clones shared in either direction and Jaccard overlap.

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



Clone overlap depends on sequencing depth and on how clones were assigned upstream. The code keeps samples separate, and the example uses simulated clone labels with no receptor sequences.

The tests check overlap calculations and sample handling using simulated clone IDs. No unpublished data or institution-specific code is included.

[Back to the computational biology portfolio](https://github.com/HarshJindia)

## Source notes

This example was adapted from earlier HPC workflows and uses public or simulated inputs. The [source history](historical-source/README.md) records the original file timestamps; Git commits record the public release.
