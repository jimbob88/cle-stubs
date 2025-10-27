from .cgc import CGC as CGC
from _typeshed import Incomplete
from cle.backends.backend import register_backend as register_backend
from cle.backends.region import Segment as Segment

class FakeSegment(Segment):
    is_readable: bool
    is_writable: bool
    is_executable: bool
    def __init__(self, start, size) -> None: ...

class BackedCGC(CGC):
    is_default: bool
    memory_backer: Incomplete
    register_backer: Incomplete
    writes_backer: Incomplete
    permissions_map: Incomplete
    current_allocation_base: Incomplete
    def __init__(self, *args, memory_backer=None, register_backer=None, writes_backer=None, permissions_map=None, current_allocation_base=None, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
    @property
    def threads(self): ...
    def thread_registers(self, thread=None): ...
