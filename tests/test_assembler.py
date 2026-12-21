"""Тесты ассемблера."""

import unittest

from assembler import parse_command, translate_to_machine_code


class TestAssembler(unittest.TestCase):
    """Тесты разбора и трансляции команд."""

    def test_parse_load_const(self) -> None:
        """Проверяет разбор команды загрузки константы."""
        mnemonic, operands = parse_command("LOAD_CONST A=1, B=78, C=82")
        self.assertEqual(mnemonic, "LOAD_CONST")
        self.assertEqual(operands["A"], 1)

    def test_translate_load_const(self) -> None:
        """Проверяет машинный код загрузки константы."""
        program = [("LOAD_CONST", {"A": 1, "B": 78, "C": 82})]
        code = translate_to_machine_code(program)
        self.assertEqual(code[0], 1)


if __name__ == "__main__":
    unittest.main()
