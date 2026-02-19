import unittest

from calculator import add, sub, mul, div, pow_, sqrt_


class TestCalculator(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertAlmostEqual(add(2.5, 0.5), 3.0)

    def test_sub(self):
        self.assertEqual(sub(5, 2), 3)

    def test_mul(self):
        self.assertEqual(mul(4, 3), 12)

    def test_div(self):
        self.assertEqual(div(10, 2), 5)
        with self.assertRaises(ValueError):
            div(1, 0)

    def test_pow(self):
        self.assertEqual(pow_(2, 3), 8)

    def test_sqrt(self):
        self.assertEqual(sqrt_(9), 3)
        with self.assertRaises(ValueError):
            sqrt_(-1)


if __name__ == "__main__":
    unittest.main()

