"""Интерпретатор учебной виртуальной машины."""

import json
from typing import List, Tuple

from alu import bitwise_cyclic_left_shift
from memory import Memory


def load_binary(path: str) -> List[int]:
    """Читает двоичный файл и возвращает список байтов."""
    with open(path, "rb") as file:
        return list(file.read())


def dump_memory(
    memory: Memory, dump_path: str, dump_range: Tuple[int, int]
) -> None:
    """Сохраняет дамп памяти в формате JSON."""
    start, end = dump_range
    dump = {str(i): memory.read(i) for i in range(start, end + 1)}
    with open(dump_path, "w", encoding="utf-8") as file:
        json.dump(dump, file, indent=2)
