import unittest
from calculator import *

class TestCalculator(unittest.TestCase):
    def test_sum(self):
        self.assertEqual(sum(2,3), 5)
        self.assertEqual(sum(-2,3), 1)
        self.assertEqual(sum(-2,-3), -5)
        self.assertEqual(sum(-2,0), -2)

    # python -m unittest .\test_calculator_with_unittest.py
    def test_subtract(self):
        self.assertEqual(subtract(3,2),1)

    def test_divide(self):
        self.assertEqual(divide(6,3), 2)
        self.assertEqual(divide(-6,3), -2)
        self.assertEqual(divide(-6,-3), 2)
        self.assertEqual(divide(7,2), 3.5)
        self.assertEqual(round(divide(7,3),2), 2.33)


    def test_divide_by_zero(self):
        self.assertEqual(divide(6,0), "Error: division by zero")
