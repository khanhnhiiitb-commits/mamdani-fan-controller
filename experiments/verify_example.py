import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.controller import LABELS, RULES, U, mamdani


def main(t=24, h=55, show=False):
    d = mamdani(t, h)
    print(f'T = {t} C, H = {h}%')

    print('\n=== 4.2 FUZZIFICATION (Table 4.1) ===')
    print('Temperature memberships (Low, Medium, High):', d['mt'])
    print('Humidity memberships    (Low, Medium, High):', d['mh'])
    write_csv('Table_4_1_Fuzzification.csv', ['Variable', 'Low', 'Medium', 'High'],
              [[f'T={t}', *map(float, d['mt'])], [f'H={h}', *map(float, d['mh'])]])

    print('\n=== 4.3 RULE EVALUATION ===')
    print(f'{"Rule":<5}{"T set":<10}{"H set":<10}{"Output":<10}{"muT":>6}{"muH":>6}{"alpha":>8}')
    rows = []
    for i, a in enumerate(d['alpha']):
        j, k = divmod(i, 3)
        print(f'R{i+1:<4}{LABELS[j]:<10}{LABELS[k]:<10}{LABELS[RULES[j, k]]:<10}'
              f'{d["mt"][j]:6.2f}{d["mh"][k]:6.2f}{a:8.2f}')
        rows.append([f'R{i+1}', LABELS[j], LABELS[k], LABELS[RULES[j, k]],
                     round(float(d['mt'][j]), 4), round(float(d['mh'][k]), 4), round(float(a), 4)])
    write_csv('Table_4_3_Rule_Evaluation.csv',
              ['Rule', 'T set', 'H set', 'Consequent', 'mu_T', 'mu_H', 'alpha'], rows)

    print('\n=== 4.4 IMPLICATION AND AGGREGATION ===')
    for k, name in enumerate(LABELS):
        height = max(d['alpha'][RULES.ravel() == k])
        print(f'Fan {name}: clipping height = {height:.2f}')
    print(f'Discrete centroid: {d["num"]:.2f} / {d["den"]:.2f} = {d["result"]:.4f}%')
    assert np.isclose(d['result'], 2088.4 / 33.2)

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(U, d['clipped'][4], '--', label='R5: Medium (0.6)')
    ax.plot(U, d['clipped'][5], ':', label='R6 / R9: High (0.2)')
    ax.plot(U, d['clipped'][7], '-.', label='R8: High (0.4)')
    ax.fill_between(U, d['agg'], alpha=.15)
    ax.plot(U, d['agg'], linewidth=2, label='Aggregated output')
    ax.set(xlabel='Fan-speed command u (%)', ylabel='Membership degree',
           xlim=(0, 100), ylim=(0, 1.05))
    ax.grid(alpha=.2)
    ax.legend()
    save(fig, 'Figure_4_1_Aggregation.png')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))
