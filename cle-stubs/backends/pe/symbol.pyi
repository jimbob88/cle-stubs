from _typeshed import Incomplete
from cle.backends.symbol import Symbol as Symbol, SymbolType as SymbolType

log: Incomplete

class WinSymbol(Symbol):
    is_import: Incomplete
    is_export: Incomplete
    ordinal_number: Incomplete
    forwarder: Incomplete
    is_forward: Incomplete
    def __init__(self, owner, name, addr, is_import, is_export, ordinal_number, forwarder, symbol_type=...) -> None: ...
    resolvedby: Incomplete
    def resolve_forwarder(self): ...
