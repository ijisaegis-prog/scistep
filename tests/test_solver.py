import math
import unittest
from scistep.solver import rk4_step


class TestSciStep(unittest.TestCase):
    def test_rk4_exponential(self):
        y = 1.0
        for i in range(100):
            y = rk4_step(lambda t, val: val, i * 0.01, y, 0.01)
        self.assertAlmostEqual(y, math.e, places=6)


if __name__ == "__main__":
    unittest.main()
