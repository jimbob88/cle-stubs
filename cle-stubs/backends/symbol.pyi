from .backend import Backend
from _typeshed import Incomplete
from enum import Enum

__all__ = ['SymbolType', 'SymbolSubType', 'Symbol']

class SymbolType(Enum):
    TYPE_OTHER = 0
    TYPE_NONE = 1
    TYPE_FUNCTION = 2
    TYPE_OBJECT = 3
    TYPE_SECTION = 4
    TYPE_TLS_OBJECT = 5

class SymbolSubType(Enum):
    def to_base_type(self) -> SymbolType: ...

class Symbol:
    owner: Backend
    name: Incomplete
    relative_addr: Incomplete
    size: Incomplete
    resolved: bool
    resolvedby: Incomplete
    def __init__(self, owner: Backend, name: str, relative_addr: int, size: int, sym_type: SymbolType) -> None: ...
    def resolve(self, obj) -> None: ...
    @property
    def type(self) -> SymbolType: ...
    @property
    def subtype(self) -> SymbolSubType: ...
    @property
    def rebased_addr(self): ...
    @property
    def linked_addr(self): ...
    @property
    def is_function(self): ...
    is_static: bool
    is_common: bool
    is_import: bool
    is_export: bool
    is_local: bool
    is_weak: bool
    is_extern: bool
    is_forward: bool
    def resolve_forwarder(self): ...
    @property
    def owner_obj(self): ...
