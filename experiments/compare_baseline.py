"""Section 5.3 Output smoothness (Table 5.3, Figure 5.1): H = 50 %, T = 13..17 C in 0.1 C steps.

Compares the Mamdani output with the crisp baseline around the 15 C threshold.
(Table 5.2, the five-case comparison, can be added to this file by whoever owns section 5.2.)
"""
import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.baseline import baseline
from src.controller import mamdani


def main(show=False):
    print('=== 5.3 OUTPUT SMOOTHNESS ===')
    ts = np.arange(130, 171) / 10
    ys = np.array([mamdani(t, 50)['result'] for t in ts])
    bs = np.array([baseline(t, 50) for t in ts])
    for t in [13, 14.9, 15, 15.1, 17]:
        print(f'T={t:4.1f} C: Mamdani={mamdani(t, 50)["result"]:.2f}%, baseline={baseline(t, 50):.2f}%')
    i149, i151 = int(np.argmin(abs(ts - 14.9))), int(np.argmin(abs(ts - 15.1)))
    print(f'Mamdani change (14.9 to 15.1): {ys[i151] - ys[i149]:.2f} pp')
    print(f'Baseline change:               {bs[i151] - bs[i149]:.2f} pp')
    print(f'Maximum adjacent Mamdani change: {np.max(np.abs(np.diff(ys))):.2f} pp')
    write_csv('Table_5_3_Smoothness.csv', ['T_C', 'Mamdani_pct', 'Baseline_pct'],
              [[float(t), round(float(y), 4), round(float(b), 4)] for t, y, b in zip(ts, ys, bs)])

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(ts, ys, label='Mamdani')
    ax.step(ts, bs, where='post', label='Crisp baseline')
    ax.axvline(15, linestyle=':', alpha=.6)
    ax.set(xlabel='Temperature T (C)', ylabel='Fan-speed command (%)', title='H = 50%')
    ax.grid(alpha=.2)
    ax.legend()
    save(fig, 'Figure_5_1_Smoothness.png')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))
