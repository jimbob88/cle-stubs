import archinfo
from _typeshed import Incomplete
from cle.backends.tls.tls_object import ThreadManager as ThreadManager

class MinidumpThreadManager(ThreadManager):
    loader: Incomplete
    arch: Incomplete
    threads: Incomplete
    modules: Incomplete
    def __init__(self, loader, arch, **kwargs) -> None: ...
    def new_thread(self, insert: bool = False) -> None: ...
    def register_object(self, obj) -> None: ...

class MinidumpThread:
    loader: Incomplete
    arch: Incomplete
    teb: Incomplete
    thread_pointer: Incomplete
    user_thread_pointer: Incomplete
    def __init__(self, loader, arch: archinfo.Arch, registers) -> None: ...
    def get_tls_data_addr(self, tls_idx): ...
