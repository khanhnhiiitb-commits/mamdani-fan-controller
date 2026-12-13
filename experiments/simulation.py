"""Section 4.8 Simulation results: Table 4.5, Figure 4.2 (output vs T) and Figure 4.3 (surface).

Grid: T = 0..40 C (step 1 C), H = 0..100 % (step 1 %), output grid 0..100 % (step 1 %).
"""
import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save, write_csv
from src.controller import mamdani

PAIRS = [(0, 0), (15, 37.5), (25, 60), (25, 62.5), (40, 100), (24, 55)]   # Table 4.5
FIXED_H = [20, 50, 80]                                                     # Figure 4.2


def main(show=False):
    print('=== 4.8 SIMULATION RESULTS (Table 4.5) ===')
    rows = []
    for t, h in PAIRS:
        u = mamdani(t, h)['result']
        print(f'T = {t}, H = {h}, u = {u:.2f} %')
        rows.append([t, h, round(float(u), 2)])
    write_csv('Table_4_5_Simulation.csv', ['T_C', 'H_pct', 'u_pct'], rows)

    ts = np.arange(0, 41)
    hs = np.arange(0, 101)

    # Figure 4.2: output versus temperature at fixed humidity
    fig, ax = plt.subplots(figsize=(9, 5))
    for h in FIXED_H:
        us = [mamdani(t, h)['result'] for t in ts]
        ax.plot(ts, us, label=f'H = {h}%')
        dec = [(int(t), round(float(us[i]), 2), round(float(us[i + 1]), 2))
               for i, t in enumerate(ts[:-1]) if us[i + 1] < us[i] - 1e-9]
        if dec:
            print(f'H = {h}%: decreasing from T={dec[0][0]} ({dec[0][1]}%) '
                  f'to T={dec[-1][0] + 1} ({dec[-1][2]}%)')
        else:
            print(f'H = {h}%: no decreasing step')
    ax.set(xlabel='Temperature T (°C)', ylabel='Fan-speed command u (%)',
           title='Fan-speed command versus temperature', xlim=(0, 40), ylim=(0, 100))
    ax.grid(alpha=.3)
    ax.legend()
    save(fig, 'Figure_4_2_Output_vs_Temperature.png')

    # Figure 4.3: output surface
    grid = np.array([[mamdani(t, h)['result'] for t in ts] for h in hs])
    tg, hg = np.meshgrid(ts, hs)
    fig = plt.figure(figsize=(10, 7))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(tg, hg, grid, cmap='viridis', edgecolor='none')
    ax.set(xlabel='Temperature T (°C)', ylabel='Relative humidity H (%)',
           zlabel='Fan-speed command u (%)', title='Mamdani fan-speed output surface')
    fig.colorbar(surf, ax=ax, shrink=.6, label='Fan-speed command (%)')
    save(fig, 'Figure_4_3_Output_Surface.png')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))
