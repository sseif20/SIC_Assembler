# Data model for one line of the intermediate file."""
from dataclasses import dataclass


@dataclass
class Line:
    loc: int
    label: str
    op: str
    operand: str
    obj: str = ""          # object code, filled in by pass 2