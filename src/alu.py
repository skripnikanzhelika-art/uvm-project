"""Арифметико-логическое устройство УВМ."""

BIT_WIDTH = 8
MASK = 0xFF


def bitwise_cyclic_left_shift(value: int, shift: int = 1) -> int:
    """Выполняет побитовый циклический сдвиг влево."""
    shift = shift % BIT_WIDTH
    value &= MASK
    return ((value << shift) | (value >> (BIT_WIDTH - shift))) & MASK
