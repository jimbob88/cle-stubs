from .common import PointTo as PointTo
from .simdata import SimData as SimData, register as register
from _typeshed import Incomplete
from cle.backends.symbol import SymbolType as SymbolType

log: Incomplete

def io_file_data_for_arch(arch): ...

class IoFilePointer(PointTo):
    libname: str
    pointto_type: Incomplete

class IoStdinPointer(IoFilePointer):
    name: str
    pointto_name: str

class IoStdoutPointer(IoFilePointer):
    name: str
    pointto_name: str

class IoStderrPointer(IoFilePointer):
    name: str
    pointto_name: str

class IoFile(SimData):
    libname: str
    type: Incomplete
    fd: int
    @classmethod
    def static_size(cls, owner): ...
    def value(self): ...

class IoStdin(IoFile):
    name: str
    fd: int

class IoStdout(IoFile):
    name: str
    fd: int

class IoStderr(IoFile):
    name: str
    fd: int
