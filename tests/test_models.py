from unittest import TestCase
from lab.dataset import load
from lab.features import features
import numpy as np


class FeatureTests(TestCase):
    def test_features(self):
        d = load()

        x, y, year = features(d)
        d.loc[120:, "vessels"] = 1
        np.testing.assert_equal(x.loc[:120].values, features(d)[0].loc[:120].values)
        self.assertEqual(sum(year >= 2022), 48)
