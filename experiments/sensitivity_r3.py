"""Section 5.4 Sensitivity analysis (Table 5.4, Figure 5.2): R3 changed from Fan Medium to Fan Low."""
import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.controller import MODIFIED, mamdani

CASES = [('C1', 0, 0), ('C2', 20, 50), ('C3', 40, 100), ('C4', 14.9, 50), ('C5', 15.1, 50),
         ('S1', 5, 90), ('S2', 10, 60), ('S3', 15, 75)]


def main(show=False):
    print('=== 5.4 SENSITIVITY ANALYSIS ===')
    print('R3: Low temperature AND High humidity -> Fan Medium changed to Fan Low')
    before, after = [], []
    for name, t, h in CASES:
        a, b = mamdani(t, h)['result'], mamdani(t, h, MODIFIED)['result']
        before.append(a)
        after.append(b)
        print(f'{name}: T={t}, H={h} | Original={a:.2f}% | Modified={b:.2f}% | Delta={b - a:+.2f} pp')
    write_csv('Table_5_4_Sensitivity.csv',
              ['Case', 'T_C', 'H_pct', 'Original_pct', 'Modified_pct', 'Delta_pp'],
              [[n, t, h, round(a, 4), round(b, 4), round(b - a, 4)]
               for (n, t, h), a, b in zip(CASES, before, after)])

    x = np.arange(3)
    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(x - .18, before[-3:], .36, label='Original R3')
    ax.bar(x + .18, after[-3:], .36, label='Modified R3')
    ax.set_xticks(x, ['S1: 5 °C, 90%', 'S2: 10 °C, 60%', 'S3: 15 °C, 75%'])
    ax.set(ylabel='Fan-speed command (%)', ylim=(0, 100))
    ax.legend()
    ax.grid(axis='y', alpha=.2)
    save(fig, 'Figure_5_2_Sensitivity.png')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))