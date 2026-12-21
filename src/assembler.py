"""Ассемблер учебной виртуальной машины."""

from typing import Dict, List, Tuple

COMMAND_SIZES = {
    "LOAD_CONST": 5,
    "READ_MEM": 3,
    "WRITE_MEM": 3,
    "SHIFT_LEFT": 4,
}

OPCODES = {
    "LOAD_CONST": 1,
    "READ_MEM": 25,
    "WRITE_MEM": 51,
    "SHIFT_LEFT": 10,
}


def parse_command(line: str) -> Tuple[str, Dict[str, int]]:
    """Разбирает строку ассемблера в промежуточное представление."""
    line = line.strip()
    if not line or line.startswith(";"):
        raise ValueError("Empty or comment line")

    parts = line.split(None, 1)
    mnemonic = parts[0].upper()
    if mnemonic not in COMMAND_SIZES:
        raise ValueError(f"Unknown command: {mnemonic}")

    operands: Dict[str, int] = {}
    if len(parts) > 1:
        for item in parts[1].split(","):
            item = item.strip()
            if not item:
                continue
            key, value = item.split("=", 1)
            operands[key.strip().upper()] = int(value.strip(), 0)

    return mnemonic, operands


def assemble_lines(lines: List[str]) -> List[Tuple[str, Dict[str, int]]]:
    """Преобразует строки программы в список команд."""
    program: List[Tuple[str, Dict[str, int]]] = []
    for line in lines:
        if not line.strip() or line.strip().startswith(";"):
            continue
        program.append(parse_command(line))
    return program


def translate_to_machine_code(
    program: List[Tuple[str, Dict[str, int]]]
) -> List[int]:
    """Переводит промежуточное представление в машинный код."""
    code: List[int] = []
    for mnemonic, operands in program:
        opcode = OPCODES[mnemonic]
        code.append(opcode)
        for key in sorted(operands):
            value = operands[key]
            code.append(value & 0xFF)
    return code
