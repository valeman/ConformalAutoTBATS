"""conformal-autotbats: Fast, distribution-free conformal replacement for AutoTBATS (557x faster than statsforecast.AutoTBATS, #1 individual model on M5 Uncertainty 42,840 series)."""

from __future__ import annotations

__version__ = "0.1.0"

from conformal_autotbats._base import ForecastResult, UnivariateResult
from conformal_autotbats._core import ConformalAutoTBATS

__all__ = [
    "__version__",
    "ConformalAutoTBATS",
    "ForecastResult",
    "UnivariateResult",
]
