"""Simple monthly expenditure trend baseline, not a demand forecast."""
import numpy as np

def forecast(history, periods=3):
    y = np.asarray(history, dtype=float)
    if y.ndim != 1 or len(y) < 3 or not np.isfinite(y).all() or (y < 0).any():
        raise ValueError("Provide at least three consecutive non-negative monthly totals")
    if not isinstance(periods, int) or not 1 <= periods <= 36:
        raise ValueError("Forecast horizon must be 1–36 months")
    slope, intercept = np.polyfit(np.arange(len(y)), y, 1)
    return np.maximum(0, intercept + slope * np.arange(len(y), len(y) + periods)).tolist()
