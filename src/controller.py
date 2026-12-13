import numpy as np

U = np.arange(101, dtype=float)  # output grid: 0, 1, ..., 100 %
LABELS = ['Low', 'Medium', 'High']
# Rows: temperature; columns: humidity. 0=Low, 1=Medium, 2=High.
RULES = np.array([[0, 0, 1],
                  [0, 1, 2],
                  [1, 2, 2]])
MODIFIED = RULES.copy()
MODIFIED[0, 2] = 0  


def membership(x, a, b, c):
    """Memberships (Low, Medium, High): left shoulder, triangle, right shoulder.

    a, b, c are the three interior breakpoints of the variable.
    """
    return np.array([
        np.clip((b - x) / (b - a), 0, 1),
        np.maximum(0, np.minimum((x - a) / (b - a), (c - x) / (c - b))),
        np.clip((x - b) / (c - b), 0, 1),
    ])


OUTPUT_MF = membership(U, 25, 50, 75) 


def fuzzify(t, h):
    """Return membership degrees (Low, Medium, High) of T and H."""
    return membership(t, 10, 20, 30), membership(h, 25, 50, 75)


def mamdani(t, h, rules=RULES):
    """Mamdani inference: min (AND, implication), max (aggregation), discrete centroid."""
    if not (0 <= t <= 40 and 0 <= h <= 100):
        raise ValueError('Input outside the model domain')
    mt, mh = fuzzify(t, h)
    alpha = np.minimum(mt[:, None], mh[None, :]).ravel()               
    clipped = np.minimum(alpha[:, None], OUTPUT_MF[rules.ravel()])   
    agg = clipped.max(axis=0)                                         
    den = agg.sum()
    num = U @ agg
    return dict(mt=mt, mh=mh, alpha=alpha, clipped=clipped, agg=agg,
                num=num, den=den, result=num / den if den > 0 else np.nan)
