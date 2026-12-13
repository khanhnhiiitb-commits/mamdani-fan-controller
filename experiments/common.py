import argparse
import csv
import sys
from pathlib import Path

import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:          # lets scripts do `from src.controller import ...`
    sys.path.insert(0, str(ROOT))

OUT = ROOT / 'results'
OUT.mkdir(exist_ok=True)


def save(fig, filename):
    fig.tight_layout()
    fig.savefig(OUT / filename, dpi=300, bbox_inches='tight')


def write_csv(filename, header, rows):
    with open(OUT / filename, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(header)
        w.writerows(rows)


def parse_show(description):
    """Flag shared by all scripts: --show opens the figure windows."""
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument('--show', action='store_true', help='open figure windows')
    return parser.parse_args().show


def finish(show):
    if show:
        plt.show()
    else:
        plt.close('all')
