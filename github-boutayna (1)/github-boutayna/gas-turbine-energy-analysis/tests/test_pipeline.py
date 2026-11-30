"""python -m unittest discover -s tests"""
import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pandas as pd
from data import FEATURES, build_features, clean
from generate_synthetic import generate
from pv_sizing import annual_energy_mwh


class Tests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.df = generate(seed=1)

    def test_size_and_scale(self):
        self.assertEqual(len(self.df), 3 * 365)
        self.assertAlmostEqual(self.df.production_mwh.sum(), 219_583, delta=5)

    def test_clean_removes_bad_rows(self):
        bad = self.df.copy()
        bad.loc[0, "production_mwh"] = -5
        bad.loc[1, "temp_c"] = 500
        bad = pd.concat([bad, bad.iloc[[5]]])          # doublon
        self.assertEqual(len(clean(bad)), len(self.df) - 2)

    def test_no_leakage(self):
        f = build_features(self.df)
        first = f[f.unit == 1].iloc[0]
        prev = self.df[(self.df.unit == 1) & (self.df.date < first.date)].sort_values("date").iloc[-1]
        self.assertAlmostEqual(first.aux_lag1, prev.auxiliaires_mwh)

    def test_features_present(self):
        self.assertTrue(set(FEATURES).issubset(build_features(self.df).columns))

    def test_pv_reference_case(self):
        self.assertAlmostEqual(annual_energy_mwh(609.7, 5.36, 0.80), 955, delta=2)


if __name__ == "__main__":
    unittest.main()
