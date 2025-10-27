from _typeshed import Incomplete
from cle.backends.backend import Backend as Backend
from cle.backends.relocation import Relocation as Relocation
from cle.errors import CLEError as CLEError

log: Incomplete

class ThreadManager:
    loader: Incomplete
    arch: Incomplete
    max_modules: Incomplete
    modules: Incomplete
    threads: Incomplete
    def __init__(self, loader, arch, max_modules: int = 256) -> None: ...
    def register_object(self, obj): ...
    @staticmethod
    def initialization_image(obj) -> bytes | None: ...
    def new_thread(self, insert: bool = True): ...

class InternalTLSRelocation(Relocation):
    AUTO_HANDLE_NONE: bool
    val: Incomplete
    def __init__(self, val, offset, owner) -> None: ...
    @property
    def value(self): ...

class TLSObject(Backend):
    def __init__(self, loader, arch) -> None: ...
