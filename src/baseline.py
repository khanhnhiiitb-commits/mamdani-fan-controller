"""Crisp threshold baseline (Section 3.6).

Thresholds sit at the 0.5 crossings of adjacent membership functions; a value exactly on a
threshold belongs to Medium. The same 3x3 rule table is used. Output levels are the DISCRETE
centroids of the full output sets on the grid (about 19.18, 50.00 and 80.82 %), i.e. the same
defuzzification as the Mamdani controller.
"""
from src.controller import OUTPUT_MF, RULES, U

BASELINE_LEVELS = [float(U @ mf / mf.sum()) for mf in OUTPUT_MF]


def classify(x, low, high):
    """0 = Low (x < low), 2 = High (x > high), 1 = Medium (boundary values included)."""
    return 0 if x < low else (2 if x > high else 1)


def baseline(t, h):
    ti = classify(t, 15, 25)        # temperature thresholds (C)
    hi = classify(h, 37.5, 62.5)    # humidity thresholds (%)
    return BASELINE_LEVELS[RULES[ti, hi]]
