import ctypes
from .backend import Backend as Backend, register_backend as register_backend
from .region import Section as Section, Segment as Segment
from .relocation import Relocation as Relocation
from .symbol import Symbol as Symbol, SymbolType as SymbolType
from _typeshed import Incomplete
from cle.utils import extract_null_terminated_bytestr as extract_null_terminated_bytestr
from enum import IntEnum, IntFlag

log: Incomplete

class IMAGE_FILE_MACHINE(IntEnum):
    I386 = 332
    AMD64 = 34404

class CoffFileHeader(ctypes.LittleEndianStructure): ...

class IMAGE_SCN(IntFlag):
    MEM_EXECUTE = 536870912
    MEM_READ = 1073741824
    MEM_WRITE = 2147483648
    CNT_UNINITIALIZED_DATA = 128

class CoffSectionTableEntry(ctypes.LittleEndianStructure): ...

class IMAGE_SYM_CLASS(IntEnum):
    EXTERNAL = 2
    STATIC = 3
    LABEL = 6
    FUNCTION = 101

class CoffSymbolTableEntry(ctypes.LittleEndianStructure): ...

class IMAGE_REL_I386(IntEnum):
    DIR32 = 6
    DIR32NB = 7
    REL32 = 20
    SECTION = 10
    SECREL = 11

class IMAGE_REL_AMD64(IntEnum):
    ADDR64 = 1
    ADDR32NB = 3
    REL32 = 4
    SECTION = 10
    SECREL = 11

class CoffRelocationTableEntry(ctypes.LittleEndianStructure): ...

class CoffParser:
    data: bytes
    header: CoffFileHeader
    sections: list[CoffSectionTableEntry]
    relocations: list[list[CoffRelocationTableEntry]]
    symbols: list[CoffSymbolTableEntry]
    idx_to_symbol_name: dict[int, str]
    symbol_name_to_idx: dict[str, int]
    def __init__(self, data: bytes) -> None: ...
    def get_symbol_name(self, symbol_idx: int, true_name: bool = False) -> str: ...
    def get_section_name(self, section_idx: int) -> str: ...

class CoffSection(Section):
    filesize: Incomplete
    def __init__(self, name: str, file_offset: int, file_size: int, virtual_addr: int, virtual_size: int, coff_sec: CoffSectionTableEntry) -> None: ...
    @property
    def is_readable(self): ...
    @property
    def is_writable(self): ...
    @property
    def is_executable(self): ...
    @property
    def only_contains_uninitialized_data(self): ...

class CoffRelocation(Relocation):
    PACK_FORMAT: str
    def relocate(self): ...

class CoffRelocationREL32(CoffRelocation):
    @property
    def value(self): ...

class CoffRelocationDIR32(CoffRelocation):
    @property
    def value(self): ...

class CoffRelocationDIR32NB(CoffRelocation):
    @property
    def value(self): ...

class CoffRelocationADDR32NB(CoffRelocation):
    PACK_FORMAT: str
    @property
    def value(self) -> int: ...

class CoffRelocationADDR64(CoffRelocation):
    PACK_FORMAT: str
    @property
    def value(self): ...

class CoffRelocationSECTION(CoffRelocation):
    PACK_FORMAT: str
    @property
    def value(self): ...

class CoffRelocationSECREL(CoffRelocation):
    PACK_FORMAT: str
    @property
    def value(self): ...

RELOC_CLASSES: dict[IntEnum, dict[IntEnum, type[Relocation]]]
COFF_MACHINE_TO_ARCH_NAME: Incomplete

class Coff(Backend):
    is_default: bool
    mapped_base: int
    pic: bool
    os: str
    supports_nx: bool
    def __init__(self, *args, **kwargs) -> None: ...
    @classmethod
    def is_compatible(cls, stream): ...
    def get_symbol(self, name: str, produce_extern_symbols: bool = False) -> Symbol | None: ...
