from .elfreloc import ELFReloc
from _typeshed import Incomplete

__all__ = ['relocation_table_sparc']

class R_SPARC_HI22(ELFReloc):
    @property
    def value(self): ...

class R_SPARC_WDISP30(ELFReloc):
    @property
    def value(self): ...

class R_SPARC_LO10(ELFReloc):
    @property
    def value(self): ...

relocation_table_sparc: Incomplete
