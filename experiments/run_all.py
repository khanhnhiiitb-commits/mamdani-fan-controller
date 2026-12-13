"""Run every experiment script that exists and save figures + CSV tables to ../results.

Usage:
  python experiments/run_all.py          # run all
  python experiments/run_all.py --show   # also open figure windows

Add a new script's file name to SCRIPTS (e.g. 'simulation.py' for section 4.8) when it is ready.
Missing scripts are skipped, so each member can add theirs without breaking the others.
"""
import subprocess
import sys
from pathlib import Path

SCRIPTS = [
    'plot_membership.py',    # 3.3 membership-function figures (Figures 3.2-3.4)
    'verify_example.py',     # 4.2-4.5, 4.7 worked example
    'simulation.py',         # 4.8 simulation tables and figures
    'compare_baseline.py',   # 5.2-5.3 baseline comparison, smoothness
    'sensitivity_r3.py',     # 5.4 sensitivity (rule R3)
    'coverage.py',           # 5.5 coverage and consistency
]

if __name__ == '__main__':
    here = Path(__file__).resolve().parent
    failed = []
    for name in SCRIPTS:
        path = here / name
        if not path.exists():
            print(f'[skip] {name} (not found)')
            continue
        print(f'\n########## {name} ##########', flush=True)
        if subprocess.run([sys.executable, str(path), *sys.argv[1:]]).returncode != 0:
            failed.append(name)
    print('\nFAILED:' if failed else '\nAll experiments finished.', *failed)
    sys.exit(1 if failed else 0)
