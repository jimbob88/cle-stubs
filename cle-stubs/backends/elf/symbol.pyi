from .symbol_type import ELFSymbolType as ELFSymbolType
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.backends.symbol import Symbol as Symbol, SymbolType as SymbolType

def maybedecode(string): ...

class ELFSymbol(Symbol):
    version: Incomplete
    binding: Incomplete
    is_hidden: Incomplete
    section: Incomplete
    is_static: Incomplete
    is_common: Incomplete
    is_weak: Incomplete
    is_local: Incomplete
    is_import: Incomplete
    is_export: Incomplete
    def __init__(self, owner, symb) -> None: ...
    @property
    def subtype(self) -> ELFSymbolType: ...
