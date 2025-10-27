import archinfo
from .tls_object import ThreadManager as ThreadManager
from _typeshed import Incomplete

log: Incomplete

class ELFCoreThreadManager(ThreadManager):
    loader: Incomplete
    arch: Incomplete
    threads: Incomplete
    modules: Incomplete
    def __init__(self, loader, arch, **kwargs) -> None: ...
    def new_thread(self, insert: bool = False) -> None: ...
    def register_object(self, obj) -> None: ...

class ELFCoreThread:
    loader: Incomplete
    arch: Incomplete
    thread_pointer: Incomplete
    user_thread_pointer: Incomplete
    def __init__(self, loader, arch: archinfo.Arch, threadinfo) -> None: ...
    @property
    def dtv(self): ...
    def get_addr(self, module_id, offset): ...
