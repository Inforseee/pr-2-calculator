import unittest
import math
import calculator as c


class TestCalculator(unittest.TestCase):

    # --- Сложение ---
    def test_add_positive(self):
        self.assertEqual(c.add(2, 3), 5)

    def test_add_negative(self):
        self.assertEqual(c.add(-2, -3), -5)

    def test_add_float(self):
        self.assertAlmostEqual(c.add(0.1, 0.2), 0.3, places=7)

    # --- Вычитание ---
    def test_subtract_positive(self):
        self.assertEqual(c.subtract(10, 4), 6)

    def test_subtract_negative_result(self):
        self.assertEqual(c.subtract(3, 10), -7)

    # --- Умножение ---
    def test_multiply_positive(self):
        self.assertEqual(c.multiply(3, 7), 21)

    def test_multiply_by_zero(self):
        self.assertEqual(c.multiply(42, 0), 0)

    def test_multiply_negative(self):
        self.assertEqual(c.multiply(-3, 4), -12)

    # --- Деление ---
    def test_divide_positive(self):
        self.assertEqual(c.divide(20, 4), 5)

    def test_divide_float(self):
        self.assertAlmostEqual(c.divide(1, 3), 0.3333333, places=6)

    def test_divide_by_zero_raises(self):
        with self.assertRaises(ValueError):
            c.divide(10, 0)

    # --- Остаток от деления ---
    def test_modulo_positive(self):
        self.assertEqual(c.modulo(10, 3), 1)

    def test_modulo_exact(self):
        self.assertEqual(c.modulo(10, 5), 0)

    def test_modulo_by_zero_raises(self):
        with self.assertRaises(ValueError):
            c.modulo(10, 0)

    # --- Sin ---
    def test_sin_zero(self):
        self.assertAlmostEqual(c.sin(0), 0, places=7)

    def test_sin_pi_half(self):
        self.assertAlmostEqual(c.sin(math.pi / 2), 1, places=7)

    # --- Cos ---
    def test_cos_zero(self):
        self.assertAlmostEqual(c.cos(0), 1, places=7)

    def test_cos_pi(self):
        self.assertAlmostEqual(c.cos(math.pi), -1, places=7)

    # --- Возведение в степень ---
    def test_power_positive(self):
        self.assertEqual(c.power(2, 8), 256)

    def test_power_zero_exp(self):
        self.assertEqual(c.power(5, 0), 1)

    def test_power_negative_exp(self):
        self.assertAlmostEqual(c.power(2, -2), 0.25, places=7)

    # --- Квадратный корень ---
    def test_sqrt_positive(self):
        self.assertEqual(c.sqrt(16), 4)

    def test_sqrt_zero(self):
        self.assertEqual(c.sqrt(0), 0)

    def test_sqrt_negative_raises(self):
        with self.assertRaises(ValueError):
            c.sqrt(-1)

    # --- Floor ---
    def test_floor_positive(self):
        self.assertEqual(c.floor(3.7), 3)

    def test_floor_negative(self):
        self.assertEqual(c.floor(-3.2), -4)

    def test_floor_integer(self):
        self.assertEqual(c.floor(5), 5)

    # --- Ceil ---
    def test_ceil_positive(self):
        self.assertEqual(c.ceil(3.2), 4)

    def test_ceil_negative(self):
        self.assertEqual(c.ceil(-3.7), -3)

    def test_ceil_integer(self):
        self.assertEqual(c.ceil(5), 5)

    # --- Память ---
    def test_memory_add(self):
        c.memory_clear()
        self.assertEqual(c.memory_add(5), 5)
        self.assertEqual(c.memory_add(3), 8)

    def test_memory_subtract(self):
        c.memory_clear()
        c.memory_add(10)
        self.assertEqual(c.memory_subtract(4), 6)

    def test_memory_recall(self):
        c.memory_clear()
        c.memory_add(42)
        self.assertEqual(c.memory_recall(), 42)

    def test_memory_clear(self):
        c.memory_add(100)
        c.memory_clear()
        self.assertEqual(c.memory_recall(), 0)


if __name__ == '__main__':
    unittest.main()
