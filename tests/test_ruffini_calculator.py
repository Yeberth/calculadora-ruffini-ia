import math
import unittest

from src.ruffini_calculator import RuffiniCalculator


class RuffiniCalculatorTests(unittest.TestCase):
    def setUp(self):
        self.calculator = RuffiniCalculator()

    def test_parses_missing_terms_and_duplicates_terms(self):
        coefficients = self.calculator.parse_polynomial('x^4 - 1 + 2x^2 + 3x^2')
        self.assertEqual(coefficients, [1.0, 0.0, 5.0, 0.0, -1.0])

    def test_rejects_empty_and_invalid_polynomials(self):
        for polynomial in ('', 'x^', '2xx', 'abc', 'x^-2', 'x**2'):
            with self.subTest(polynomial=polynomial):
                with self.assertRaises(ValueError):
                    self.calculator.parse_polynomial(polynomial)

    def test_exact_division(self):
        result = self.calculator.calculate('x^3 - 6x^2 + 11x - 6', 1)
        self.assertTrue(result['success'])
        self.assertEqual(result['quotient'], 'x^2 - 5x + 6')
        self.assertEqual(result['remainder'], 0.0)

    def test_negative_root(self):
        result = self.calculator.calculate('x^3 + x^2 - 2x', -2)
        self.assertTrue(result['success'])
        self.assertEqual(result['quotient'], 'x^2 - x')
        self.assertEqual(result['remainder'], 0.0)

    def test_constant_polynomial(self):
        result = self.calculator.calculate('5', 2)
        self.assertTrue(result['success'])
        self.assertEqual(result['quotient'], '0')
        self.assertEqual(result['remainder'], 5.0)

    def test_rejects_non_finite_root(self):
        with self.assertRaises(ValueError):
            self.calculator.ruffini_division([1, 0, -4], math.inf)

    def test_complex_coefficients_and_root(self):
        coefficients = self.calculator.parse_polynomial('(2+3i)x^2 + (-1+i)x + 4')
        result = self.calculator.calculate('(2+3i)x^2 + (-1+i)x + 4', '1+i')
        self.assertTrue(result['success'])
        self.assertEqual(len(result['quotient_coefficients']), 2)


if __name__ == '__main__':
    unittest.main()
