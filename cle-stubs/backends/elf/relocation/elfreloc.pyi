from _typeshed import Incomplete
from cle.backends.relocation import Relocation as Relocation

log: Incomplete

class ELFReloc(Relocation):
    is_rela: bool
    def __init__(self, owner, symbol, relative_addr, addend=None) -> None: ...
    @property
    def addend(self): ...
    @property
    def value(self): ...
