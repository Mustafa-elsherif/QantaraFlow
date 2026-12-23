from unittest import TestCase
import numpy as np
from lab.design import optimize


class DesignTests(TestCase):
    def test_small_system(self):

        from itertools import product
        from lab.loss import score

        hist = np.array([[1, 5, 3], [1, 3, 5]])
        levels = np.arange(1, 6)

        def loss(q):
            return sum(score(np.array(q), row, 2) for row in hist)

        q = optimize(hist, 2, 1, levels)
        self.assertAlmostEqual(
            loss(q),
            min(
                loss(v) for v in product(levels, repeat=3) if max(abs(np.diff(v))) <= 1
            ),
        )
