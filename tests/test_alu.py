"""Тесты арифметико-логического устройства."""

import unittest

from alu import bitwise_cyclic_left_shift


class TestAlu(unittest.TestCase):
    """Тесты операции циклического сдвига влево."""

    def test_shift_left_basic(self) -> None:
        """Проверяет базовый сдвиг влево."""
        self.assertEqual(bitwise_cyclic_left_shift(0b10000000), 0b00000001)

    def test_shift_left_zero(self) -> None:
        """Проверяет сдвиг нуля."""
        self.assertEqual(bitwise_cyclic_left_shift(0), 0)


if __name__ == "__main__":
    unittest.main()
