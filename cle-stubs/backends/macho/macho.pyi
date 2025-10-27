import ctypes
import typing
from .section import MachOSection as MachOSection
from .segment import MachOSegment as MachOSegment
from .symbol import AbstractMachOSymbol
from _typeshed import Incomplete
from cle.backends.backend import Backend
from cle.backends.regions import Regions
from sortedcontainers import SortedKeyList

__all__ = ['MachO', 'MachOSection', 'MachOSegment', 'SymbolList']

class SymbolList(SortedKeyList):
    def __init__(self, **kwargs) -> None: ...
    def add(self, value: AbstractMachOSymbol): ...
    def get_by_name_and_ordinal(self, name: str, ordinal: int, include_stab: bool = False) -> list[AbstractMachOSymbol]: ...

class MachO(Backend):
    is_default: bool
    MH_MAGIC_64: int
    MH_CIGAM_64: int
    MH_MAGIC: int
    MH_CIGAM: int
    ncmds: int
    sizeofcmds: int
    symbols: Incomplete
    struct_byteorder: Incomplete
    cputype: Incomplete
    cpusubtype: Incomplete
    filetype: int
    flags: Incomplete
    imported_libraries: Incomplete
    sections_by_ordinal: Incomplete
    exports_by_name: Incomplete
    entryoff: Incomplete
    unixthread_pc: Incomplete
    os: str
    lc_data_in_code: Incomplete
    lc_function_starts: list[int] | None
    mod_init_func_pointers: Incomplete
    mod_term_func_pointers: Incomplete
    export_blob: bytes | None
    binding_blob: bytes | None
    lazy_binding_blob: bytes | None
    weak_binding_blob: bytes | None
    rebase_blob: bytes | None
    symtab_offset: Incomplete
    symtab_nsyms: Incomplete
    binding_done: bool
    strtab: bytes | None
    pic: Incomplete
    linked_base: Incomplete
    def __init__(self, *args, **kwargs) -> None: ...
    memory: Incomplete
    def set_arch(self, arch) -> None: ...
    @property
    def min_addr(self): ...
    @classmethod
    def check_compatibility(cls, spec, obj): ...
    @staticmethod
    def extract_soname(path): ...
    @classmethod
    def is_compatible(cls, stream): ...
    def is_thumb_interworking(self, address): ...
    def decode_thumb_interworking(self, address): ...
    def find_segment_by_name(self, name): ...
    def do_binding(self) -> None: ...
    def get_string(self, start): ...
    def parse_lc_str(self, f, start, limit: int | None = None): ...
    S = typing.TypeVar('S', bound=ctypes.Structure | ctypes.Union)
    def get_symbol_by_address_fuzzy(self, address): ...
    def get_symbol(self, name, include_stab: bool = False, fuzzy: bool = False): ...
    def get_symbol_by_insertion_order(self, idx: int) -> AbstractMachOSymbol: ...
    def get_segment_by_name(self, name): ...
    def __getitem__(self, item): ...
    segments: Regions[MachOSegment]
