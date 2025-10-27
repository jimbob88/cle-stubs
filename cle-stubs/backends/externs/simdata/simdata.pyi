from _typeshed import Incomplete
from cle.backends.relocation import Relocation as Relocation
from cle.backends.symbol import Symbol as Symbol, SymbolType as SymbolType

class SimData(Symbol):
    name: str
    type: SymbolType
    libname: str
    @classmethod
    def static_size(cls, owner) -> int: ...
    def value(self) -> bytes: ...
    def relocations(self) -> list[Relocation]: ...

registered_data: Incomplete

def register(simdata_cls: type[SimData]): ...
def lookup(name: str, libname) -> type[SimData] | None: ...
