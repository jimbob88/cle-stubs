from .backend import Backend as Backend
from .symbol import Symbol as Symbol, SymbolType as SymbolType
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from typing import Any

log: Incomplete

class Relocation:
    owner: Incomplete
    arch: Incomplete
    symbol: Incomplete
    relative_addr: Incomplete
    resolvedby: Symbol | None
    resolved: bool
    resolvewith: Incomplete
    def __init__(self, owner: Backend, symbol: Symbol | None, relative_addr: int) -> None: ...
    AUTO_HANDLE_NONE: bool
    def resolve_symbol(self, solist: list[Any], thumb: bool = False, extern_object=None, **kwargs): ...
    def resolve(self, obj, extern_object=None) -> None: ...
    @property
    def rebased_addr(self): ...
    @property
    def linked_addr(self): ...
    @property
    def dest_addr(self): ...
    @property
    def value(self) -> int: ...
    def relocate(self): ...
    @property
    def owner_obj(self): ...
