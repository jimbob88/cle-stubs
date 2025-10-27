from .variable import Variable as Variable
from _typeshed import Incomplete
from cle.backends.inlined_function import InlinedFunction as InlinedFunction

class LexicalBlock:
    ranges: Incomplete
    low_pc: Incomplete
    high_pc: Incomplete
    child_blocks: list[LexicalBlock]
    def __init__(self, low_pc: int | None, high_pc: int | None, ranges: list[tuple[int, int]] | None = None) -> None: ...

class Subprogram(LexicalBlock):
    subprogram: Incomplete
    name: Incomplete
    local_variables: list[Variable]
    inlined_functions: list[InlinedFunction]
    def __init__(self, name: str | None, low_pc: int | None, high_pc: int | None, ranges: list[tuple[int, int]] | None = None) -> None: ...
