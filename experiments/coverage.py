"""Section 5.5 Rule coverage and consistency (Table 5.5) on the 41 x 101 = 4,141 input grid."""
import numpy as np

from common import OUT, parse_show, write_csv
from src.controller import RULES, mamdani


def main():
    print('=== 5.5 RULE COVERAGE AND CONSISTENCY ===')
    shape = (41, 101)  # T = 0..40 (step 1 C), H = 0..100 (step 1 %)
    values, den, strength, count = (np.empty(shape) for _ in range(4))
    for t in range(41):
        for h in range(101):
            d = mamdani(t, h)
            values[t, h], den[t, h] = d['result'], d['den']
            strength[t, h], count[t, h] = d['alpha'].max(), np.count_nonzero(d['alpha'])
    covered = int(np.count_nonzero(count > 0))
    undefined = int(np.count_nonzero(~np.isfinite(values)))
    dec = {}
    for axis, label in [(0, 'T'), (1, 'H')]:
        diff = np.diff(values, axis=axis)
        dec[label] = (int(np.count_nonzero(diff < -1e-9)), diff.size)

    table = [
        ['Unique antecedent combinations', f'{RULES.size}/9'],  # by construction: 3 x 3 table
        ['Input pairs with active rules', f'{covered}/{count.size}'],
        ['Active rules per pair', f'{count.min():.0f}-{count.max():.0f}'],
        ['Minimum of maximum firing strengths', f'{strength.min():.2f}'],
        ['Minimum centroid denominator', f'{den.min():.2f}'],
        ['Undefined outputs', undefined],
        ['Output range on grid (%)', f'{np.nanmin(values):.2f}-{np.nanmax(values):.2f}'],
        ['Decreasing T steps (H fixed)', f'{dec["T"][0]}/{dec["T"][1]}'],
        ['Decreasing H steps (T fixed)', f'{dec["H"][0]}/{dec["H"][1]}'],
    ]
    for k, v in table:
        print(f'{k:<40}{v}')
    print(f'Example at H=20%: T=15 -> {values[15, 20]:.2f}%; T=20 -> {values[20, 20]:.2f}%')
    write_csv('Table_5_5_Coverage.csv', ['Criterion', 'Result'], table)
    write_csv('Grid_Output_41x101.csv', ['T_C'] + [f'H_{h}' for h in range(101)],
              [[t] + [round(float(v), 4) for v in values[t]] for t in range(41)])
    assert covered == 4141 and np.all(den > 0) and np.all(np.isfinite(values))
    print('CSV tables saved to:', OUT)


if __name__ == '__main__':
    parse_show(__doc__)
    main()