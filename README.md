# ML for Software Equity Research

A learning project that goes from machine-learning basics to an **ML-driven idea-generation screen for public software stocks**, ending in buy-side style long/short investment pitches.

See **[ROADMAP.md](ROADMAP.md)** for the full plan.

## Phases

| # | Phase | Status |
|---|---|---|
| 1 | ML fundamentals: Snake + Deep Q-Network (PyTorch) | Not started |
| 2 | Financial data pipeline (SEC EDGAR XBRL) | Not started |
| 3 | Fundamental quality model (XGBoost, walk-forward) | Not started |
| 4 | 10-K text-change signal (NLP) | Not started |
| 5 | Combined backtest and stock pitches | Not started |

## Setup

```bash
python -m venv .venv
.venv\Scripts\activate      # Windows
pip install -r requirements.txt
```

## Data

All data comes from free, public sources (SEC EDGAR, Kenneth French Data Library, FRED, public price data). Raw data is not committed; scripts in this repo rebuild it.

*This project is for education and research. Nothing here is investment advice.*
