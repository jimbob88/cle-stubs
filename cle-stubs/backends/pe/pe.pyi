from .regions import PESection as PESection
from .relocation import get_relocation as get_relocation
from .relocation.generic import DllImport as DllImport, IMAGE_REL_BASED_ABSOLUTE as IMAGE_REL_BASED_ABSOLUTE, IMAGE_REL_BASED_HIGHADJ as IMAGE_REL_BASED_HIGHADJ
from .symbol import WinSymbol as WinSymbol
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.backends.backend import Backend as Backend, FunctionHint as FunctionHint, FunctionHintSource as FunctionHintSource, register_backend as register_backend
from cle.backends.symbol import SymbolType as SymbolType
from cle.utils import extract_null_terminated_bytestr as extract_null_terminated_bytestr

PDB_SUPPORT_ENABLED: Incomplete
SECTION_NAME_STRING_TABLE_OFFSET_RE: Incomplete
VALID_SYMBOL_NAME_RE: Incomplete
log: Incomplete

class PE(Backend):
    is_default: bool
    segments: Incomplete
    os: str
    mapped_base: Incomplete
    deps: Incomplete
    provides: Incomplete
    tls_index_address: Incomplete
    tls_callbacks: Incomplete
    supports_nx: Incomplete
    pic: Incomplete
    load_config: Incomplete
    linking: Incomplete
    jmprel: Incomplete
    is_dotnet: Incomplete
    def __init__(self, *args, debug_symbols=None, **kwargs) -> None: ...
    @classmethod
    def is_compatible(cls, stream): ...
    @classmethod
    def check_magic_compatibility(cls, stream): ...
    @classmethod
    def check_compatibility(cls, spec, obj): ...
    def close(self) -> None: ...
    def get_symbol(self, name): ...
    def load_symbols_from_pdb(self, pdb_path) -> None: ...
