# ConformalAutoTBATS

**Fast, distribution-free conformal replacement for AutoTBATS (557x faster than statsforecast.AutoTBATS, #1 individual model on M5 Uncertainty 42,840 series).**

[![CI](https://github.com/valeman/ConformalAutoTBATS/actions/workflows/tests.yml/badge.svg)](https://github.com/valeman/ConformalAutoTBATS/actions/workflows/tests.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue.svg)](https://www.python.org/downloads/)

Built as a pure-NumPy (+ optional Numba JIT) drop-in replacement for `statsforecast.AutoTBATS` — zero `statsmodels`, `scipy`, or `R` dependencies, guaranteed **0% quantile crossing**, and also included in the unified [conformalforecasting](https://github.com/valeman/conformalforecasting) library.

---

## Highlights

- **Full-Corpus 2,782-Dataset Online Streaming Benchmark (v0.3.0):** ranks **#6 out of 84 methods overall** with **0 failures / 0 NaNs**, cutting collection-balanced WIS by **−34.6%** vs SplitConformal (0.654, 95% CI [0.596, 0.709]) and **−29.2%** vs Laplace skaters (0.708, 95% CI [0.649, 0.760], **84.0%** win rate, MAE **0.692×**, W90 **0.574×**, **95.2% / 91.0%** empirical 95% / 90% coverage). On the **zero-BOOM 130-dataset classic/benchmark core** (LOTSA, TIME, fev/GiftEval/Chronos), achieves **0.710** rel WIS vs Laplace (**93.1%** win rate, 93.9% / 89.5% coverage, 0 faults). On **UCFB Track B multi-step** (242 views / 2,534 windows), ranks inside the 95% MCS (0.6719 rel CRPS, 0.040 s median) and achieves **#1 overall lockbox MSIS (0.5379)**: [conformalbenchmark.org](https://conformalbenchmark.org).
- **557× faster** than statsforecast AutoTBATS (22.1 ms vs 12,313 ms per series) while beating it on **MAE** (9.372 vs 9.495), **RMSE (−6.0%)**, and **Pinball** (3.000 vs 3.017) with **90.8%** 90% coverage.
- **M5 Competition (#1 Individual Conformal Model on Uncertainty — All 42,840 Official Series in 106.7s on 6 CPU cores!):** achieves **0.1957 WSPL** (**−4.93%** vs official ETS 0.2059, **−4.33%** vs official ARIMA 0.2046; **0.1579** on L1–L9 — closing **48.4%** of the gap to Kaggle Top-50 with zero exogenous features!).
- **Orthogonal Innovation-Form Trigonometric TBATS Engine:** single or multiple seasonal periods (`season_length=[24, 168]`), automatic Box-Cox transforms (exact monotone conformal equivariance), AR(1) error dynamics, damped trend, Recency-Center + GEB-Stabilized Tails, Conformal Hurdle intermittent guard, and optional exogenous regressors (`X`, `X_future`).

---

## Installation

```bash
pip install ConformalAutoTBATS
# Optional Numba JIT acceleration (10x-100x faster):
pip install "ConformalAutoTBATS[fast]"
```

## Quick Start

```python
import numpy as np
from conformal_autotbats import ConformalAutoTBATS

rng = np.random.default_rng(0)
t = np.arange(400, dtype=float)
y = (
    100.0 + 0.08 * t
    + 12.0 * np.sin(2.0 * np.pi * t / 24.0)
    + 6.0 * np.sin(2.0 * np.pi * t / 168.0)
    + rng.normal(0.0, 2.0, size=400)
)

# Multi-step point + distribution-free conformal intervals (single or multi-seasonal)
model = ConformalAutoTBATS(season_length=[24, 168]).fit(y)
fc = model.forecast(h=24, level=(80, 95))
print(fc.predictions)  # shape (24,)
print(fc.intervals)    # shape (24, 2, 2) -> non-crossing 80% and 95% intervals

# Arbitrary multi-quantile grid (e.g., M5 9-quantile competition grid)
pt, Q = model.forecast_quantiles(h=24, quantiles=(0.05, 0.25, 0.5, 0.75, 0.95))

# Optional exogenous regressors (e.g., promotions, SNAP, holidays)
# model = ConformalAutoTBATS(season_length=7, nonnegative=True).fit(y_train, X=X_train)
# fc_x = model.forecast(h=28, level=(80, 95), X_future=X_future)
```

---

## Verified Benchmarks

| Benchmark | Model | ms/ser | Point Error | Probabilistic | Coverage |
| --- | --- | :---: | :---: | :---: | :---: |
| 4-Regime Stress Suite (m=12, H=12) | **ConformalAutoTBATS** | **22.09** | MAE **9.372** | Pinball **3.000** | **90.8%** *(target 90%)* |
| 4-Regime Stress Suite (m=12, H=12) | statsforecast AutoTBATS | 12,312.69 | MAE 9.495 | Pinball 3.017 | 89.8% |
| Double-Seasonal Hourly (m=[24, 168], H=24) | **ConformalAutoTBATS** | **389.19** | MAE **4.545** | Pinball **1.426** | **94.3%** |
| M5 Official All 42,840 Series (m=7, H=28) | **ConformalAutoTBATS** | **2.49** *(6-core wall)* | WRMSSE **0.6887** | WSPL **0.1957** | Upper q995 **99.0%** |
| Full-Corpus Streaming (2,782 datasets, 4 equal-weight collections, 11 levels) | **ConformalAutoTBATS v0.3.0** | **0 faults / 0 NaN** | MAE **0.692×** Laplace | WIS **0.654** vs Split / **0.708** vs Laplace (**84.0%** wins, W90 **0.574×**) | **95.2% / 91.0%** *(95% / 90%)* |
| Zero-BOOM Classic Core (130 datasets: LOTSA, TIME, fev/GiftEval/Chronos) | **ConformalAutoTBATS v0.3.0** | **0 faults / 0 NaN** | MAE **0.857×** Laplace | WIS **0.688** vs Split / **0.710** vs Laplace (**93.1%** wins) | **93.9% / 89.5%** *(95% / 90%)* |
| Full-Corpus Streaming Reference Baselines (2,782 datasets) | Laplace (skaters) / SplitConformal | 0 faults | MAE 1.000× / 1.332× | WIS 0.912 / 1.000 vs Split | 94.8% / 92.5% *(cov95)* |

---

## Conformal Methodology

ConformalAutoTBATS replaces Gaussian parametric prediction intervals with **horizon-specific, signed (asymmetric), locally scaled sequential conformal quantiles**:

1. **Signed Per-Horizon Nonconformity Scores:** Computes analytical k-step-ahead rollouts at causal historical origins and takes separate lower/upper empirical quantiles at each lead time k = 1, ..., H — capturing skew, zero boundaries, and heavy tails natively without random-walk √k inflation.
2. **Recency-Center + GEB-Stabilized Tails:** Recency-weights center quantiles (ρ = 0.993) to adapt to volatility shifts while blending extreme tails (0.005, 0.025, 0.975, 0.995) with full-history unweighted quantiles via Guided Empirical Bayes (GEB) shrinkage so tail effective sample size never collapses.
3. **Causal Scale Floor & Intermittent Hurdle Guard:** Protects dense series from EWMA volatility underflow during zero-stretches and routes zero-inflated intermittent series to exact Conformal Hurdle quantiles.
4. **Causal Multi-Step Original-Scale CV Hedge:** Combines candidate specifications via exponentially weighted Hedge on causal multi-step pinball and RMSE holdout loss rather than single-model AICc selection.

---

## Paper & References

- **Research Paper:** [*ConformalAutoTBATS: 557× Faster Orthogonal Trigonometric State-Space Forecasting with Distribution-Free Conformal Tails*](project/paper/conformal_autotbats_paper.pdf) ([LaTeX source](project/paper/conformal_autotbats_paper.tex)).
- Valery Manokhin, B. Nurmatov, S. Sreenivas, and Y. Liang (2026). *Conformal Forecasting Benchmark Study*. Zenodo. [doi:10.5281/zenodo.24715782](https://doi.org/10.5281/zenodo.24715782)
- Also included in the unified Python conformal forecasting library: [valeman/conformalforecasting](https://github.com/valeman/conformalforecasting) and companion [valeman/conformal-ets](https://github.com/valeman/conformal-ets).

## License

MIT License — see [LICENSE](LICENSE).
