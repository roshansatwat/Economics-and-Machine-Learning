# Economics and Machine Learning

> **This is a continued project.** It is a work in progress and has not been released yet. A release is planned soon, and more files will be added here as the work develops.

## Question

Can machine learning models beat a standard hedonic regression at predicting house prices, when the machine learning models are trained on prior house prices?

## Approach

- **Baseline:** a hedonic regression, the standard economics approach that explains a house price from its characteristics.
- **Challengers:** machine learning models trained on prior house prices.
- **Comparison:** both are evaluated on the same held-out data with the same error metrics.

Data, method details and results will be added as they are finalised.

## Structure

| Folder | What goes there |
| --- | --- |
| `data/` | Raw and processed data (not committed, see `data/README.md`) |
| `notebooks/` | Exploration and analysis notebooks |
| `src/data/` | Loading and cleaning |
| `src/features/` | Feature construction |
| `src/models/` | Hedonic regression and machine learning models |
| `src/evaluation/` | Metrics and model comparison |
| `paper/` | Write-up |
| `results/` | Figures and tables |
| `tests/` | Tests |

## Status

| Part | State |
| --- | --- |
| Project structure | Done |
| Data | Not started |
| Hedonic baseline | Not started |
| Machine learning models | Not started |
| Evaluation | Not started |
| Paper | In progress |

## Setup

```sh
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```
