"""Тесты интерпретатора и памяти."""

import unittest

from memory import Memory


class TestMemory(unittest.TestCase):
    """Тесты модели памяти."""

    def test_write_and_read(self) -> None:
        """Проверяет запись и чтение значения."""
        memory = Memory()
        memory.write(10, 42)
        self.assertEqual(memory.read(10), 42)

    def test_address_out_of_range(self) -> None:
        """Проверяет ошибку при выходе за границы памяти."""
        memory = Memory()
        with self.assertRaises(ValueError):
            memory.read(999)


if __name__ == "__main__":
    unittest.main()
