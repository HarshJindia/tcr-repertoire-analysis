import unittest
import numpy as np
import pandas as pd
from repertoire import clonotype_sharing


class WorkflowTests(unittest.TestCase):
    def test_clones_not_pooled_across_samples(self):
        t = pd.DataFrame({"sample": [1, 1, 1, 2, 2], "group": ["A", "A", "B", "A", "B"], "clone": ["x", "y", "x", "y", "z"]})
        r = clonotype_sharing(t).set_index("sample")
        self.assertEqual(r.loc[1, "jaccard"], .5)
        self.assertEqual(r.loc[2, "shared"], 0)


if __name__ == "__main__":
    unittest.main()
