# Splits a source line into label / opcode / operand
from tables import OPTAB, DIRECTIVES


def parse(line):
    # Return (label, opcode, operand) for one source line.
    # Raises ValueError naming the mnemonic if it is not a valid instruction/directive
    known = lambda w: w.upper() in OPTAB or w.upper() in DIRECTIVES
    toks = line.split(None, 2)

    if known(toks[0]):                              # no label on this line
        parts = line.split(None, 1)
        return "", parts[0].upper(), parts[1].strip() if len(parts) > 1 else ""

    if len(toks) > 1 and known(toks[1]):            # label + mnemonic
        return toks[0], toks[1].upper(), toks[2].strip() if len(toks) > 2 else ""

    # Neither token is a valid mnemonic: an indented line has no label,
    # so its first token is the bad mnemonic; otherwise it is the second.
    if line[0].isspace() or len(toks) == 1:
        bad = toks[0]
    else:
        bad = toks[1]
    raise ValueError(f"invalid mnemonic '{bad}'")


def byte_len(operand):
    """Length in bytes of BYTE C'...' or X'...'."""
    body = operand[2:-1]
    return len(body) if operand[0].upper() == "C" else (len(body) + 1) // 2