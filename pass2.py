# Pass 2: generate object code using the symbol table and op table.
from tables import OPTAB


def pass2(inter, symtab):
    for ln in inter:
        op, opr = ln.op, ln.operand
        if op in OPTAB:
            if op == "RSUB":
                ln.obj = OPTAB[op] + "0000"
            else:
                indexed = opr.upper().endswith(",X")
                name = opr[:-2] if indexed else opr
                if name not in symtab:
                    raise ValueError(f"Undefined symbol: {name}")
                addr = symtab[name] + (0x8000 if indexed else 0)
                ln.obj = OPTAB[op] + format(addr, "04X")
        elif op == "WORD":
            ln.obj = format(int(opr) & 0xFFFFFF, "06X")
        elif op == "BYTE":
            body = opr[2:-1]
            if opr[0].upper() == "C":
                ln.obj = "".join(format(ord(c), "02X") for c in body)
            else:
                ln.obj = body.upper()
    return inter