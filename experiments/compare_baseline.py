"""Sections 5.2-5.3: baseline comparison.

5.2  Table 5.2: Mamdani vs crisp baseline on the five test cases C1-C5.
5.3  Table 5.3, Figure 5.1 (output smoothness): H = 50 %, T = 13..17 C in 0.1 C steps,
     Mamdani output vs crisp baseline around the 15 C threshold.
"""
import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.baseline import baseline
from src.controller import mamdani


CASES = [('C1', 0, 0), ('C2', 20, 50), ('C3', 40, 100), ('C4', 14.9, 50), ('C5', 15.1, 50)]


def main(show=False):
    print('=== 5.2 COMPARISON WITH THE CRISP BASELINE (Table 5.2) ===')
    rows = []
    for name, t, h in CASES:
        m, b = mamdani(t, h)['result'], baseline(t, h)
        print(f'{name}: T={t}, H={h} | Mamdani={m:.2f}% | Baseline={b:.2f}%')
        rows.append([name, t, h, round(float(m), 2), round(float(b), 2)])
    write_csv('Table_5_2_Comparison.csv', ['Case', 'T_C', 'H_pct', 'Mamdani_pct', 'Baseline_pct'], rows)

    print('\n=== 5.3 OUTPUT SMOOTHNESS ===')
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
    ax.set(xlabel='Temperature T (°C)', ylabel='Fan-speed command (%)', title='H = 50%')
    ax.grid(alpha=.2)
    ax.legend()
    save(fig, 'Figure_5_1_Smoothness.png')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))