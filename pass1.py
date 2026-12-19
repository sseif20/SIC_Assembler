# Pass 1: assign addresses, build the symbol table and intermediate lines.
from models import Line
from parser import parse, byte_len
from tables import OPTAB


def pass1(source_lines):
    symtab, inter, loc = {}, [], 0
    for n, raw in enumerate(source_lines, 1):
        if not raw.strip() or raw.lstrip().startswith("."):
            continue
        try:
            label, op, opr = parse(raw)
        except ValueError as e:
            raise ValueError(f"Line {n}: {e} in: {raw.strip()}")
        if op == "START":
            loc = int(opr, 16)
        inter.append(Line(loc, label, op, opr))
        if op == "END":
            break
        if label:
            if label in symtab:
                raise ValueError(f"Line {n}: duplicate symbol {label}")
            symtab[label] = loc
        if op in OPTAB or op == "WORD":
            loc += 3
        elif op == "RESW":
            loc += 3 * int(opr)
        elif op == "RESB":
            loc += int(opr)
        elif op == "BYTE":
            loc += byte_len(opr)
        elif op != "START":
            raise ValueError(
                f"Line {n}: invalid opcode '{op}' in: {raw.strip()}\n"
                f"Check the instruction name on this line or the one before it for a typo.")
    return inter, symtab