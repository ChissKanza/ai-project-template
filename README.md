# Project title

> One sentence: what this project does and for whom.

## Problem

What question does this project answer? Why does it matter?

## Data

- Source: (link, licence, date collected)
- Size: (rows, columns, period)
- Raw data stays out of Git; see [`data/README.md`](data/README.md).

## Method

1. Exploration (`notebooks/`)
2. Pre-processing (`src/`)
3. Models tried and how they were compared
4. Evaluation protocol (train/validation/test split, metrics)

## Results

| Model | Metric | Score |
|---|---|---|
| Baseline | | |
| Final model | | |

Always compare against a simple baseline. Report only numbers you actually measured.

## Limitations

What the model cannot do, and where the results may not hold.

## Run it locally

```bash
git clone <this-repo-url>
cd <repo-name>
python -m venv .venv
# Windows: .venv\Scripts\activate    macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
pytest
```

## Project structure

```
data/         data notes (raw files are not versioned)
notebooks/    exploration, numbered in order (01_..., 02_...)
src/          reusable code imported by notebooks and scripts
tests/        pytest tests for src/
```

## License

MIT, see [LICENSE](LICENSE).
