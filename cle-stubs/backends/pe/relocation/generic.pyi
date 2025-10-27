from .pereloc import PEReloc
from _typeshed import Incomplete

__all__ = ['DllImport', 'IMAGE_REL_BASED_ABSOLUTE', 'IMAGE_REL_BASED_HIGHADJ', 'IMAGE_REL_BASED_HIGHLOW', 'IMAGE_REL_BASED_DIR64', 'IMAGE_REL_BASED_HIGH', 'IMAGE_REL_BASED_LOW']

class DllImport(PEReloc): ...

class IMAGE_REL_BASED_ABSOLUTE(PEReloc):
    def relocate(self) -> None: ...

class IMAGE_REL_BASED_HIGHADJ(PEReloc):
    next_rva: Incomplete
    def __init__(self, owner, addr, next_rva) -> None: ...
    @property
    def value(self): ...

class IMAGE_REL_BASED_HIGHLOW(PEReloc):
    @property
    def value(self): ...

class IMAGE_REL_BASED_DIR64(PEReloc):
    @property
    def value(self): ...

class IMAGE_REL_BASED_HIGH(PEReloc):
    @property
    def value(self): ...

class IMAGE_REL_BASED_LOW(PEReloc):
    @property
    def value(self): ...
