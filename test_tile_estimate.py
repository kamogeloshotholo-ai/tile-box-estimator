from decimal import Decimal as D
from unittest import TestCase
from tile_estimate import estimate


class EstimateTests(TestCase):
    def test_typical_room(self):
        self.assertEqual(estimate('4', '3', '0.6', '0.6', '10', 6), (D('12'), 37, 7))

    def test_exact_fit(self):
        self.assertEqual(estimate('2', '2', '0.5', '0.5', '0', 4), (D('4'), 16, 4))

    def test_rounds_up_to_one_tile(self):
        self.assertEqual(estimate('0.1', '0.1', '1', '1', '0', 8), (D('0.01'), 1, 1))

    def test_rejects_zero_negative_and_nonfinite_dimensions(self):
        for bad in ('0', '-1', 'NaN', 'Infinity', 'abc'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                estimate('2', bad, '0.5', '0.5', '0', 4)

    def test_rejects_invalid_waste(self):
        for bad in ('-1', '101', 'NaN'):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                estimate('2', '2', '0.5', '0.5', bad, 4)

    def test_rejects_invalid_box_size(self):
        for bad in (0, -1, True, 2.5):
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                estimate('2', '2', '0.5', '0.5', '0', bad)
