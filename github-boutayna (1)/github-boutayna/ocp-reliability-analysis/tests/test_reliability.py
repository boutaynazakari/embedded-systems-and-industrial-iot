"""python -m unittest discover -s tests"""
import os, sys, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import pandas as pd
from generate_synthetic import generate
from reliability import by_equipment, pareto_classes, summary


class T(unittest.TestCase):
    def test_calibration(self):
        df = generate()
        f = df[df.event_type == "défaillance"]
        self.assertEqual((len(df), len(f)), (314, 183))
        self.assertAlmostEqual(f.downtime_h.sum(), 69.1, delta=0.01)

    def test_known_values(self):
        df = pd.DataFrame({"equipment": ["A", "A", "B"], "event_type": ["défaillance"] * 3,
                           "downtime_h": [1.0, 3.0, 2.0], "cause": ["x"] * 3})
        s = summary(df, 100)
        self.assertAlmostEqual(s["MTTR (h)"], 2.0)
        self.assertAlmostEqual(s["MTBF (h)"], 94 / 3)
        self.assertAlmostEqual(s["disponibilité (%)"], 94.0)
        g = by_equipment(df, 100)
        self.assertEqual(g.index[0], "A")
        self.assertEqual(pareto_classes(g), ["A", "B"])  # A = 66,7 % < 80 % -> B nécessaire


if __name__ == "__main__":
    unittest.main()
