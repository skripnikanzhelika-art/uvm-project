"""Модель памяти учебной виртуальной машины."""

MEMORY_SIZE = 256


class Memory:
    """Модель памяти УВМ с раздельными областями команд и данных."""

    def __init__(self, size: int = MEMORY_SIZE) -> None:
        """Инициализирует память заданного размера нулями."""
        self.size = size
        self.data = [0] * size
        self.commands = [0] * size

    def read(self, address: int) -> int:
        """Читает значение из памяти данных по адресу."""
        self._check_address(address)
        return self.data[address]

    def write(self, address: int, value: int) -> None:
        """Записывает значение в память данных по адресу."""
        self._check_address(address)
        self.data[address] = value & 0xFF

    def _check_address(self, address: int) -> None:
        """Проверяет корректность адреса памяти."""
        if address < 0 or address >= self.size:
            raise ValueError(f"Address out of range: {address}")
