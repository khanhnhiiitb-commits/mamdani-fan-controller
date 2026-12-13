from fractions import Fraction

import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.controller import LABELS, RULES, U, mamdani


def mu_manual(u):
    """Aggregated output of the worked example (24 C, 55 %) in closed form (Section 4.4)."""
    u = Fraction(u)
    if u <= 25:
        return Fraction(0)
    if u < 40:
        return (u - 25) / 25
    if u <= 60:
        return Fraction(6, 10)
    if u < 65:
        return (75 - u) / 25
    return Fraction(4, 10)


SEGMENTS = [(0, 25), (26, 39), (40, 60), (61, 64), (65, 100)]   # Table 4.4 (manual sums)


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

    print('\n=== 4.5 MANUAL CENTROID SUMS BY SEGMENT (Table 4.4) ===')
    rows, tot_m, tot_um = [], Fraction(0), Fraction(0)
    for lo, hi in SEGMENTS:
        pts = range(lo, hi + 1)
        sm = sum(mu_manual(u) for u in pts)
        sum_um = sum(u * mu_manual(u) for u in pts)
        tot_m, tot_um = tot_m + sm, tot_um + sum_um
        print(f'{lo:>3}-{hi:<3} points={len(pts):>3}  sum mu={float(sm):8.2f}  sum u*mu={float(sum_um):9.2f}')
        rows.append([f'{lo}-{hi}', len(pts), float(sm), float(sum_um)])
    rows.append(['Total', 101, float(tot_m), float(tot_um)])
    write_csv('Table_4_4_Manual_Segments.csv', ['Segment_u', 'Points', 'Sum_mu', 'Sum_u_mu'], rows)
    assert tot_m == Fraction(332, 10) and tot_um == Fraction(20884, 10)
    assert np.allclose([float(mu_manual(u)) for u in U], d['agg'])   # manual curve = program curve

    print('\n=== 4.7 NUMERICAL VERIFICATION (manual vs program) ===')
    manual = float(tot_um / tot_m)
    print(f'Numerator   manual {float(tot_um):.1f} | program {d["num"]:.1f}')
    print(f'Denominator manual {float(tot_m):.1f} | program {d["den"]:.1f}')
    print(f'u*          manual {manual:.4f} | program {d["result"]:.4f}')
    write_csv('Table_4_7_Manual_vs_Program.csv', ['Quantity', 'Manual', 'Program'],
              [['Numerator', float(tot_um), round(float(d['num']), 4)],
               ['Denominator', float(tot_m), round(float(d['den']), 4)],
               ['u* (%)', round(manual, 4), round(float(d['result']), 4)]])
    fine = mamdani(t, h, step=0.1)['result']
    print(f'Output grid step 0.1%: u* = {fine:.2f}% (step 1%: {d["result"]:.2f}%)')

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