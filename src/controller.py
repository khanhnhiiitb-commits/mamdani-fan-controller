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


def mamdani(t, h, rules=RULES, step=1.0):
    """Mamdani inference: min (AND, implication), max (aggregation), discrete centroid.

    step: output-grid step in % (default 1.0 -> u = 0, 1, ..., 100). A finer step is only
    used to show how the centroid depends on the grid (Section 4.7).
    """
    if not (0 <= t <= 40 and 0 <= h <= 100):
        raise ValueError('Input outside the model domain')
    if step == 1.0:
        u, out_mf = U, OUTPUT_MF
    else:
        u = np.linspace(0, 100, int(round(100 / step)) + 1)
        out_mf = membership(u, 25, 50, 75)
    mt, mh = fuzzify(t, h)
    alpha = np.minimum(mt[:, None], mh[None, :]).ravel()               # AND = min, R1..R9
    clipped = np.minimum(alpha[:, None], out_mf[rules.ravel()])        # implication = min
    agg = clipped.max(axis=0)                                          # aggregation = max
    den = agg.sum()
    num = u @ agg
    return dict(mt=mt, mh=mh, alpha=alpha, clipped=clipped, agg=agg,
                num=num, den=den, result=num / den if den > 0 else np.nan)
