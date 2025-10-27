from .common import PointTo as PointTo, StaticWord as StaticWord
from .simdata import SimData as SimData, register as register
from _typeshed import Incomplete
from cle.backends.symbol import SymbolType as SymbolType

class DummyProgname(SimData):
    name: str
    type: Incomplete
    libname: str
    progname: bytes
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...

class Progname(PointTo):
    pointto_name: str
    pointto_type: Incomplete
    name: str
    libname: str
    type: Incomplete
    addend: int

class PrognameFull(PointTo):
    pointto_name: str
    pointto_type: Incomplete
    name: str
    libname: str
    type: Incomplete
    addend: int

class EnvironmentPointer(StaticWord):
    name: str
    libname: str
    word: int

class EnvironmentPointerAlso(StaticWord):
    name: str
    libname: str
    word: int

class OptInd(StaticWord):
    name: str
    libname: str
    word: int
    wordsize: int

class OptArg(StaticWord):
    name: str
    libname: str
    word: int

class Errno(StaticWord):
    type: Incomplete
    name: str
    libname: str
    word: int
    wordsize: int

class LibcStackEnd(StaticWord):
    name: str
    libname: str
    word: int

class RTLDGlobal(SimData):
    name: str
    type: Incomplete
    libname: str
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...

class RTLDGlobalRO(SimData):
    name: str
    type: Incomplete
    libname: str
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...
