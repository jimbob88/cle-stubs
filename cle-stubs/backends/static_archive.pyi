from .backend import Backend as Backend, register_backend as register_backend
from _typeshed import Incomplete
from cle.errors import CLEError as CLEError

log: Incomplete

class StaticArchive(Backend):
    @classmethod
    def is_compatible(cls, stream): ...
    is_default: bool
    is_outer: bool
    has_memory: bool
    pic: bool
    def __init__(self, *args, **kwargs) -> None: ...
