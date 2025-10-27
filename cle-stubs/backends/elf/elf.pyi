from .compilation_unit import CompilationUnit
from .metaelf import MetaELF
from .subprogram import Subprogram
from .symbol import ELFSymbol as ELFSymbol
from .variable import Variable
from _typeshed import Incomplete
from sortedcontainers import SortedDict

__all__ = ['ELFSymbol', 'ELF']

class ELF(MetaELF):
    is_default: bool
    imports: Incomplete
    resolved_imports: Incomplete
    hashtable: Incomplete
    relocs: Incomplete
    jmprel: Incomplete
    rela_type: Incomplete
    has_dwarf_info: Incomplete
    build_id: Incomplete
    addr_to_line: SortedDict[int, set[tuple[int, int]]]
    variables: list[Variable] | None
    compilation_units: list[CompilationUnit] | None
    functions_debug_info: dict[int, Subprogram]
    is_relocatable: Incomplete
    pic: Incomplete
    tls_block_offset: Incomplete
    deps: Incomplete
    mapped_base: int
    guess_simprocs: bool
    def __init__(self, *args, addend=None, debug_symbols=None, discard_section_headers: bool = False, discard_program_headers: bool = False, **kwargs) -> None: ...
    def close(self) -> None: ...
    @classmethod
    def check_compatibility(cls, spec, obj): ...
    @classmethod
    def check_magic_compatibility(cls, stream): ...
    @staticmethod
    def is_compatible(stream): ...
    @staticmethod
    def extract_arch(reader): ...
    @property
    def initializers(self): ...
    @property
    def finalizers(self): ...
    @property
    def symbols_by_name(self): ...
    def get_symbol(self, symid, symbol_table=None): ...
    def rebase(self, new_base) -> None: ...
