from .backend import Backend as Backend, register_backend as register_backend
from .relocation import Relocation as Relocation
from .symbol import Symbol as Symbol, SymbolType as SymbolType
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.errors import CLEError as CLEError

log: Incomplete
BINJA_NOT_INSTALLED_STR: str

class BinjaSymbol(Symbol):
    BINJA_FUNC_SYM_TYPES: Incomplete
    BINJA_DATA_SYM_TYPES: Incomplete
    BINJA_IMPORT_TYPES: Incomplete
    is_import: bool
    def __init__(self, owner, sym) -> None: ...

class BinjaReloc(Relocation):
    @property
    def value(self): ...

class BinjaBin(Backend):
    is_default: bool
    BINJA_ARCH_MAP: Incomplete
    bv: Incomplete
    raw_imports: Incomplete
    exports: Incomplete
    linking: Incomplete
    guess_simprocs: bool
    guess_simprocs_hint: Incomplete
    def __init__(self, binary, *args, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
    def in_which_segment(self, addr): ...
    def get_symbol_addr(self, sym): ...
    def function_name(self, addr): ...
    @property
    def min_addr(self): ...
    @property
    def max_addr(self): ...
    @property
    def entry(self): ...
    def get_strings(self): ...
    def set_got_entry(self, name, newaddr) -> None: ...
    def close(self) -> None: ...
