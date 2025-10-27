from .simdata import SimData as SimData
from _typeshed import Incomplete
from cle.backends.relocation import Relocation as Relocation
from cle.backends.symbol import SymbolType as SymbolType

class StaticData(SimData):
    type: Incomplete
    data: bytes
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...

class StaticWord(SimData):
    type: Incomplete
    word: int
    wordsize: int
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...

class PointTo(SimData):
    pointto_name: str
    pointto_type: SymbolType
    type: SymbolType
    addend: int
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...
    def relocations(self): ...

class SimDataSimpleRelocation(Relocation):
    addend: Incomplete
    preresolved: Incomplete
    def __init__(self, owner, symbol, addr, addend, preresolved: bool = False) -> None: ...
    def resolve_symbol(self, solist, **kwargs) -> None: ...
    @property
    def value(self): ...
