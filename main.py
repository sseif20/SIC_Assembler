# Entry point. Usage: python main.py [program.txt]   (default: input_SIC.txt)
# Outputs: intermediate.txt, symtab.txt, op_table.txt, output.txt
import sys
from pass1 import pass1
from pass2 import pass2
from tables import OPTAB


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "input_SIC.txt"
    try:
        with open(src) as f:
            lines = f.read().splitlines()
        inter, symtab = pass1(lines)
        result = pass2(inter, symtab)
    except FileNotFoundError as e:
        sys.exit(f"File not found: {e.filename}")
    except ValueError as e:
        sys.exit(f"Error: {e}")

    with open("intermediate.txt", "w") as f:
        for ln in inter:
            f.write(f"{ln.loc:04X}\t{ln.label}\t{ln.op}\t{ln.operand}\n")
    with open("symtab.txt", "w") as f:
        for s, a in symtab.items():
            f.write(f"{s}\t{a:04X}\n")
    with open("op_table.txt", "w") as f:
        for o, c in OPTAB.items():
            f.write(f"{o}\t{c}\n")
    with open("output.txt", "w") as f:
        for ln in result:
            row = f"{ln.loc:04X}\t{ln.label}\t{ln.op}\t{ln.operand}\t{ln.obj}"
            f.write(row + "\n")
            print(row)


if __name__ == "__main__":
    main()