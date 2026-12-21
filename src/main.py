"""Точка входа CLI для ассемблера и интерпретатора УВМ."""

import sys
from typing import List

from assembler import assemble_lines, translate_to_machine_code
from interpreter import dump_memory, load_binary
from memory import Memory


def run_assemble(args: List[str]) -> None:
    """Запускает режим ассемблирования."""
    if len(args) < 2:
        print("Usage: assemble input.asm output.bin [--test]")
        return
    input_path, output_path = args[0], args[1]
    test_mode = "--test" in args
    with open(input_path, "r", encoding="utf-8") as file:
        program = assemble_lines(file.readlines())
    if test_mode:
        for mnemonic, operands in program:
            print(mnemonic, operands)
    code = translate_to_machine_code(program)
    with open(output_path, "wb") as file:
        file.write(bytes(code))


def run_interpret(args: List[str]) -> None:
    """Запускает режим интерпретации."""
    if len(args) < 4:
        print("Usage: interpret binary dump.json start end")
        return
    binary_path = args[0]
    dump_path = args[1]
    start, end = int(args[2]), int(args[3])
    load_binary(binary_path)
    memory = Memory()
    dump_memory(memory, dump_path, (start, end))


def main() -> None:
    """Точка входа программы."""
    if len(sys.argv) < 2:
        print("Usage: main.py {assemble|interpret} [args]")
        return
    mode = sys.argv[1]
    args = sys.argv[2:]
    if mode == "assemble":
        run_assemble(args)
    elif mode == "interpret":
        run_interpret(args)
    else:
        print(f"Unknown mode: {mode}")


if __name__ == "__main__":
    main()
