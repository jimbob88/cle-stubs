from _typeshed import Incomplete
from cle.backends.backend import Backend
from enum import Enum

__all__ = ['MetaELF', 'Relro', 'maybedecode']

class Relro(Enum):
    NONE = 0
    PARTIAL = 1
    FULL = 2

def maybedecode(string): ...

class MetaELF(Backend):
    os: Incomplete
    elfflags: Incomplete
    relro: Incomplete
    def __init__(self, *args, **kwargs) -> None: ...
    supported_filetypes: Incomplete
    @property
    def plt(self): ...
    @property
    def reverse_plt(self): ...
    @property
    def is_ppc64_abiv1(self): ...
    @property
    def is_ppc64_abiv2(self): ...
    @property
    def ppc64_initial_rtoc(self): ...
    @staticmethod
    def extract_soname(path): ...
