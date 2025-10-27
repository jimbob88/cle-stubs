from .tls_object import InternalTLSRelocation as InternalTLSRelocation, TLSObject as TLSObject, ThreadManager as ThreadManager
from _typeshed import Incomplete
from cle.address_translator import AT as AT

class PEThreadManager(ThreadManager):
    def register_object(self, obj): ...

class PETLSObject(TLSObject):
    used_modules: Incomplete
    data_start: Incomplete
    used_data: int
    pic: bool
    def __init__(self, thread_manager: PEThreadManager) -> None: ...
    def get_tls_data_addr(self, tls_idx): ...
    @property
    def max_addr(self): ...
    @property
    def thread_pointer(self): ...
    @property
    def user_thread_pointer(self): ...
