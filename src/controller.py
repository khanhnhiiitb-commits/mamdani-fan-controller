"""Mamdani fuzzy controller: membership functions, nine rules, inference, discrete centroid.

Parameters follow Table 3.2 of the report (T: 10/20/30, H: 25/50/75, u: 25/50/75).
Defuzzification is the DISCRETE centroid on the output grid u = 0, 1, ..., 100 (step 1 %).
If a parameter or a rule changes, update code, figures, tables and report together.
"""
import numpy as np

U = np.arange(101, dtype=float)  # output grid: 0, 1, ..., 100 %
LABELS = ['Low', 'Medium', 'High']
# Rows: temperature; columns: humidity. 0=Low, 1=Medium, 2=High.
RULES = np.array([[0, 0, 1],
                  [0, 1, 2],
                  [1, 2, 2]])
MODIFIED = RULES.copy()
MODIFIED[0, 2] = 0  # sensitivity case: R3 (Low T, High H) Fan Medium -> Fan Low


def membership(x, a, b, c):
    """Memberships (Low, Medium, High): left shoulder, triangle, right shoulder.

    a, b, c are the three interior breakpoints of the variable.
    """
    return np.array([
        np.clip((b - x) / (b - a), 0, 1),
        np.maximum(0, np.minimum((x - a) / (b - a), (c - x) / (c - b))),
        np.clip((x - b) / (c - b), 0, 1),
    ])


OUTPUT_MF = membership(U, 25, 50, 75)  # shape (3, 101)


def fuzzify(t, h):
    """Return membership degrees (Low, Medium, High) of T and H."""
    return membership(t, 10, 20, 30), membership(h, 25, 50, 75)


def mamdani(t, h, rules=RULES):
    """Mamdani inference: min (AND, implication), max (aggregation), discrete centroid."""
    if not (0 <= t <= 40 and 0 <= h <= 100):
        raise ValueError('Input outside the model domain')
    mt, mh = fuzzify(t, h)
    alpha = np.minimum(mt[:, None], mh[None, :]).ravel()               # firing strengths R1..R9
    clipped = np.minimum(alpha[:, None], OUTPUT_MF[rules.ravel()])    # implication (clipping)
    agg = clipped.max(axis=0)                                          # aggregation
    den = agg.sum()
    num = U @ agg
    return dict(mt=mt, mh=mh, alpha=alpha, clipped=clipped, agg=agg,
                num=num, den=den, result=num / den if den > 0 else np.nan)
