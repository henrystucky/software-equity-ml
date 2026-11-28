# Roadmap: ML for Buy-Side Software Equity Research

## Why this project exists

I'm working toward a career move into **buy-side equity research**, focused on **technology / software**. This project builds the skills in stages, from machine learning basics to a working idea-generation screen for software stocks. It ends the way buy-side research does: with **investment pitches**.

**End goal:** an ML screen that ranks a universe of public software companies by fundamental quality and 10-K language signals, and produces **one long and one short pitch** I can present in buy-side interviews.

**Background:** CFA Level II candidate; completed the CFA Institute's *Machine Learning in Finance* course.

---

## Guiding principles

- **The pitch is the product.** The model generates ideas; the research and the variant view are what matter.
- **Rigor over impressive numbers.** No look-ahead bias, walk-forward validation only, and limitations disclosed honestly.
- **Use the right model for the data.** Gradient-boosted trees for tabular fundamentals; neural networks where they earn their place (text, RL).
- **Free, reproducible data.** Anyone can clone the repo and rerun the analysis.
- **Write it up as I go.** Each phase ends with a short write-up of what I learned.

---

## Phase 1: ML fundamentals with Snake + DQN (2–4 weeks)

Learn the mechanics of neural networks by teaching one to play Snake.

**Learning goals:** PyTorch basics, training loops, loss functions, the exploration/exploitation trade-off, debugging models that won't learn.

- [ ] Set up Python 3.12, a virtual environment, and `pygame`, `numpy`, `torch` and `matplotlib`
- [ ] Build a playable Snake game on a grid, with `reset()` and `step(action)` and rendering kept separate
- [ ] Train a tabular Q-learning agent on a small board (no neural net)
- [ ] Replace the Q-table with a small neural network (DQN) and add a replay buffer
- [ ] Plot score vs. games played; run with rendering on and off
- [ ] **Write-up:** what changed when the table became a network, and why

**Done when:** the agent reliably beats random play and I can explain every line of the training loop.

---

## Phase 2: Financial data pipeline (3–4 weeks)

Build a clean, reproducible dataset for the software universe from free sources.

**Learning goals:** pandas, REST APIs, XBRL financial data, data cleaning, point-in-time thinking.

- [ ] Define the universe: SEC SIC codes 7370–7374, *including* companies that stopped filing (acquired or delisted)
- [ ] Pull fundamentals from the SEC EDGAR XBRL `companyfacts` API (about 2009 onward)
- [ ] Record each data point's **filing date** (not just its period end) to avoid look-ahead bias
- [ ] Compute software metrics: revenue growth, deferred revenue and RPO growth, SBC / revenue, FCF and FCF minus SBC, Rule of 40, receivables growth vs. revenue growth, capitalized software trends
- [ ] Pull prices (`yfinance` or Stooq) and benchmark / factor data (Kenneth French library, FRED)
- [ ] Document data gaps and survivorship-bias exposure
- [ ] **Write-up:** data dictionary plus a short EDA notebook on the software universe

**Done when:** one script rebuilds a point-in-time panel of software company fundamentals and forward returns.

---

## Phase 3: Fundamental quality model (1–2 months)

Predict which software companies will outperform or underperform, using accounting-quality and growth-quality signals.

**Learning goals:** feature engineering, supervised learning, XGBoost/LightGBM, walk-forward cross-validation, feature importance (SHAP).

- [ ] Define the target: forward 6- or 12-month return relative to the sector median (or top/bottom quintile)
- [ ] Baseline models: simple factor ranks and linear/logistic regression
- [ ] Gradient-boosted trees with **walk-forward** validation (train on the past, test on the next period)
- [ ] Compare against the baselines; check stability across time periods
- [ ] Explain predictions with SHAP: which signals drive the rankings?
- [ ] **Write-up:** what worked, what didn't, and why

**Done when:** a model with honest out-of-sample results that I can explain to a portfolio manager in two minutes.

---

## Phase 4: 10-K text-change signal (1–2 months)

Test whether changes in annual-report language predict returns, based on the "Lazy Prices" research (Cohen, Malloy & Nguyen, *Journal of Finance*).

**Learning goals:** NLP basics, text parsing, similarity measures, embeddings / transformers.

- [ ] Download 10-K filings from EDGAR and extract the Risk Factors (Item 1A) and MD&A (Item 7) sections
- [ ] Measure year-over-year change: cosine similarity on TF-IDF as the baseline
- [ ] Upgrade to sentence embeddings (a transformer model) and compare
- [ ] Test the signal alone, then add it to the Phase 3 model
- [ ] **Write-up:** does language change add information beyond fundamentals?

**Done when:** the text signal has been tested on its own and alongside the fundamentals model, with honest results.

---

## Phase 5: Combine, backtest, pitch (about 1 month)

Turn the model into buy-side output.

- [ ] Combine the signals into one ranking; run a simple long/short backtest (with transaction-cost assumptions)
- [ ] Pick **one long and one short** from the current model output
- [ ] Do fundamental research on each: business model, unit economics, variant view, catalysts, valuation, risks
- [ ] Write each pitch in buy-side format (2–4 pages plus a valuation model)
- [ ] **Final write-up:** methodology, results, limitations, pitches

**Done when:** I can present a pitch, defend it, and explain how the model surfaced it.

---

## Pitfalls to avoid (and to document)

| Pitfall | What it means | How this project handles it |
|---|---|---|
| Look-ahead bias | Using data before it was public | Use XBRL filing dates and lag features to when they became available |
| Survivorship bias | Ignoring delisted or acquired companies | Build the universe from EDGAR filers; disclose gaps in free price data |
| Overfitting | A model that memorizes noise | Walk-forward validation, simple baselines, few tuning passes |
| Data snooping | Trying many ideas and reporting the winner | Log every experiment, including the failures |
| Unrealistic backtests | Ignoring costs and liquidity | Transaction-cost assumptions; liquidity filters |

---

## Data sources (all free)

| Need | Source |
|---|---|
| Financial statements | SEC EDGAR XBRL API (`companyfacts`, `frames`) |
| 10-K text | SEC EDGAR full-text filings |
| Prices | `yfinance`, Stooq |
| Factors | Kenneth French Data Library |
| Macro | FRED |
| *Optional paid upgrade* | Sharadar (via Nasdaq Data Link), which includes delisted companies |

> SEC EDGAR requires a `User-Agent` header with contact info. Keep it in a local `.env` file, which `.gitignore` keeps out of the repo.

---

## Alongside the code

- Read software earnings call transcripts and investor-day decks regularly
- Learn the SaaS metrics vocabulary: ARR, NRR, gross retention, CAC payback, magic number
- Practice stock pitches out loud
- Keep a running list of software companies whose model output surprised me

---

## Progress log

| Date | Phase | Notes |
|---|---|---|
| 2026-11-24 | Planning | Roadmap written; repo created |
