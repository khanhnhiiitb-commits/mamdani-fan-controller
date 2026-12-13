"""Section 3.3 Membership functions: Figures 3.2 (T), 3.3 (H) and 3.4 (u), parameters of Table 3.2."""
import numpy as np
import matplotlib.pyplot as plt

from common import finish, parse_show, save
from src.controller import membership

# (variable, symbol, unit, domain, interior breakpoints a, b, c, file name)
VARIABLES = [
    ('Temperature', 'T', '°C', (0, 40), (10, 20, 30), 'Figure_3_2_MF_Temperature.png'),
    ('Relative humidity', 'H', '%', (0, 100), (25, 50, 75), 'Figure_3_3_MF_Humidity.png'),
    ('Fan-speed command', 'u', '%', (0, 100), (25, 50, 75), 'Figure_3_4_MF_Output.png'),
]


def main(show=False):
    for name, sym, unit, (lo, hi), (a, b, c), filename in VARIABLES:
        x = np.linspace(lo, hi, 1001)
        low, med, high = membership(x, a, b, c)
        fig, ax = plt.subplots(figsize=(7, 3.2))
        ax.plot(x, low, label='Low')
        ax.plot(x, med, label='Medium')
        ax.plot(x, high, label='High')
        ax.plot(x, low + med + high, 'k:', linewidth=1, label='Sum')
        ax.set(xlabel=f'{name} {sym} ({unit})', ylabel='Membership degree',
               xlim=(lo, hi), ylim=(0, 1.05))
        ax.grid(alpha=.3)
        ax.legend(ncol=4, loc='upper center', bbox_to_anchor=(.5, 1.18), frameon=False)
        save(fig, filename)
        assert np.allclose(low + med + high, 1.0)   # fuzzy partition (Section 3.3)
        print(f'{name}: {filename}')
    finish(show)


if __name__ == '__main__':
    main(show=parse_show(__doc__))
