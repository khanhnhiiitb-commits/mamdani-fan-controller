"""Regression tests for the numbers quoted in the report.  Run:  python -m unittest discover tests"""
import sys
import unittest
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from src.baseline import BASELINE_LEVELS, baseline          # noqa: E402
from src.controller import MODIFIED, mamdani                # noqa: E402


class WorkedExample(unittest.TestCase):
    def test_24_55(self):
        d = mamdani(24, 55)
        self.assertTrue(np.allclose(d['mt'], [0, .6, .4]))
        self.assertTrue(np.allclose(d['mh'], [0, .8, .2]))
        self.assertAlmostEqual(d['den'], 33.2, places=9)
        self.assertAlmostEqual(d['num'], 2088.4, places=9)
        self.assertAlmostEqual(d['result'], 62.9036, places=4)
        self.assertEqual(int(np.count_nonzero(d['alpha'])), 4)

    def test_grid_step_dependence(self):
        self.assertAlmostEqual(mamdani(24, 55, step=0.1)['result'], 62.70, places=2)


class Table45(unittest.TestCase):
    def test_pairs(self):
        expected = {(0, 0): 19.18, (15, 37.5): 34.21, (25, 60): 65.79,
                    (25, 62.5): 65.79, (40, 100): 80.82, (24, 55): 62.90}
        for (t, h), u in expected.items():
            self.assertAlmostEqual(mamdani(t, h)['result'], u, places=2)


class Baseline(unittest.TestCase):
    def test_levels(self):
        self.assertTrue(np.allclose(BASELINE_LEVELS, [19.18, 50.0, 80.82], atol=0.005))

    def test_threshold_jump(self):
        self.assertAlmostEqual(baseline(15.1, 50) - baseline(14.9, 50), 30.82, places=2)
        self.assertAlmostEqual(mamdani(15.1, 50)['result'] - mamdani(14.9, 50)['result'], 0.57, places=2)
        self.assertEqual(baseline(15, 37.5), 50.0)      # boundary values belong to Medium


class Sensitivity(unittest.TestCase):
    def test_r3(self):
        for (t, h), (a, b) in {(5, 90): (50.00, 19.18), (10, 60): (31.35, 21.22),
                               (15, 75): (65.79, 50.00)}.items():
            self.assertAlmostEqual(mamdani(t, h)['result'], a, places=2)
            self.assertAlmostEqual(mamdani(t, h, MODIFIED)['result'], b, places=2)
        for t, h in [(0, 0), (20, 50), (40, 100), (14.9, 50), (15.1, 50)]:   # R3 not active
            self.assertAlmostEqual(mamdani(t, h)['result'], mamdani(t, h, MODIFIED)['result'])


class Coverage(unittest.TestCase):
    def test_grid(self):
        vals = np.array([[mamdani(t, h)['result'] for h in range(101)] for t in range(41)])
        den = np.array([[mamdani(t, h)['den'] for h in range(101)] for t in range(41)])
        self.assertTrue(np.all(den > 0))
        self.assertAlmostEqual(den.min(), 22.12, places=2)
        self.assertAlmostEqual(vals.min(), 19.18, places=2)
        self.assertAlmostEqual(vals.max(), 80.82, places=2)
        self.assertEqual(int(np.count_nonzero(np.diff(vals, axis=0) < -1e-9)), 328)
        self.assertEqual(int(np.count_nonzero(np.diff(vals, axis=1) < -1e-9)), 312)

    def test_domain(self):
        with self.assertRaises(ValueError):
            mamdani(41, 50)


if __name__ == '__main__':
    unittest.main()