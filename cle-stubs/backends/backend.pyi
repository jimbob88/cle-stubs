import archinfo
from .regions import Regions as Regions
from .relocation import Relocation as Relocation
from .symbol import Symbol as Symbol
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.backends import Section as Section, Segment as Segment
from cle.errors import CLEError as CLEError, CLEOperationError as CLEOperationError
from cle.loader import Loader as Loader
from cle.memory import Clemory as Clemory
from cle.backends.elf.regions import ELFSection
from cle.backends.elf.symbol import ELFSymbol
from typing import Any, BinaryIO, MutableSequence

log: Incomplete

class FunctionHintSource:
    EH_FRAME: int
    EXTERNAL_EH_FRAME: int

class FunctionHint:
    addr: Incomplete
    size: Incomplete
    source: Incomplete
    def __init__(self, addr, size, source) -> None: ...

class ExceptionHandling:
    start_addr: Incomplete
    size: Incomplete
    handler_addr: Incomplete
    type: Incomplete
    func_addr: Incomplete
    def __init__(
        self, start_addr, size, handler_addr=None, type_=None, func_addr=None
    ) -> None: ...

class Backend:
    is_default: bool
    is_outer: bool
    load_args: dict[str, Any]
    binary: Incomplete
    binary_basename: Incomplete
    unpacked_name: str | None
    is_main_bin: Incomplete
    has_memory: Incomplete
    sections_map: dict[str, ELFSection]
    symbols: MutableSequence[ELFSymbol]
    imports: dict[str, Relocation]
    resolved_imports: Incomplete
    relocs: list[Relocation]
    irelatives: Incomplete
    jmprel: Incomplete
    os: Incomplete
    compiler: Incomplete
    extra_load_path: Incomplete
    guess_simprocs: bool
    guess_simprocs_hint: Incomplete
    force_main_object: Incomplete
    md5: Incomplete
    sha256: Incomplete
    mapped_base_symbolic: int
    mapped_base: int
    deps: Incomplete
    child_objects: list[Backend]
    parent_object: Incomplete
    linking: Incomplete
    pic: Incomplete
    execstack: bool
    aslr: bool
    tls_used: bool
    tls_block_size: Incomplete
    tls_data_size: Incomplete
    tls_data_start: Incomplete
    tls_module_id: Incomplete
    exception_handlings: list[ExceptionHandling]
    function_hints: list[FunctionHint]
    addr_to_line: Incomplete
    provides: Incomplete
    memory: Clemory
    cached_content: bytes | None
    def __init__(
        self,
        binary,
        binary_stream,
        loader=None,
        is_main_bin: bool = False,
        entry_point=None,
        arch=None,
        base_addr=None,
        force_rebase: bool = False,
        has_memory: bool = True,
        **kwargs,
    ) -> None: ...
    @property
    def arch(self) -> archinfo.Arch: ...
    @property
    def loader(self) -> Loader: ...
    def close(self) -> None: ...
    def set_arch(self, arch) -> None: ...
    def set_load_args(self, **kwargs) -> None: ...
    @property
    def image_base_delta(self): ...
    @property
    def entry(self): ...
    @property
    def segments(self) -> Regions[Segment]: ...
    @segments.setter
    def segments(self, v: Regions[Segment] | list[Segment]): ...
    @property
    def sections(self) -> Regions[Section]: ...
    @sections.setter
    def sections(self, v: Regions[Section] | list[Section]): ...
    @property
    def symbols_by_addr(self): ...
    def rebase(self, new_base) -> None: ...
    def relocate(self) -> None: ...
    def contains_addr(self, addr): ...
    def find_loadable_containing(self, addr): ...
    def find_segment_containing(self, addr: int) -> Segment | None: ...
    def find_section_containing(self, addr: int) -> Section | None: ...
    def addr_to_offset(self, addr: int) -> int | None: ...
    def offset_to_addr(self, offset: int) -> int | None: ...
    @property
    def min_addr(self) -> int: ...
    @property
    def max_addr(self) -> int: ...
    @property
    def initializers(self) -> list[int]: ...
    @property
    def finalizers(self) -> list[int]: ...
    @property
    def threads(self) -> list: ...
    def thread_registers(self, thread=None) -> dict[str, Any]: ...
    def initial_register_values(self): ...
    def get_symbol(self, name: str) -> Symbol | None: ...
    @staticmethod
    def extract_soname(path) -> str | None: ...
    @classmethod
    def is_compatible(cls, stream) -> bool: ...
    @classmethod
    def check_compatibility(cls, spec, obj) -> bool: ...
    @classmethod
    def check_magic_compatibility(cls, stream: BinaryIO) -> bool: ...
    def __contains__(self, thing: int) -> bool: ...

ALL_BACKENDS: dict[str, type[Backend]]

def register_backend(name, cls) -> None: ...
