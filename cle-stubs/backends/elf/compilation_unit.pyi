from .subprogram import Subprogram as Subprogram
from .variable import Variable as Variable
from _typeshed import Incomplete
from cle.address_translator import AT as AT

class CompilationUnit:
    name: Incomplete
    comp_dir: Incomplete
    file_path: Incomplete
    low_pc: Incomplete
    high_pc: Incomplete
    ranges: Incomplete
    language: Incomplete
    functions: dict[int, Subprogram]
    global_variables: list[Variable]
    def __init__(self, name, comp_dir, low_pc, high_pc, language, elf_object, ranges) -> None: ...
    @property
    def min_addr(self): ...
    @property
    def max_addr(self): ...
