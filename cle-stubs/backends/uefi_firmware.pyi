from . import Backend as Backend, register_backend as register_backend
from .pe import PE as PE
from .te import TE as TE
from _typeshed import Incomplete
from cle.errors import CLEError as CLEError, CLEUnknownFormatError as CLEUnknownFormatError
from dataclasses import dataclass
from uuid import UUID

log: Incomplete

class UefiDriverLoadError(Exception): ...

class UefiFirmware(Backend):
    is_default: bool
    @classmethod
    def is_compatible(cls, stream): ...
    has_memory: bool
    pic: bool
    def __init__(self, *args, **kwargs) -> None: ...

@dataclass
class UefiModulePending:
    name: str | None = ...
    pe_image: bytes | None = ...
    te_image: bytes | None = ...
    def build(self, parent: UefiFirmware, guid: UUID) -> UefiModuleMixin: ...

class UefiModuleMixin(Backend):
    guid: Incomplete
    user_interface_name: Incomplete
    pic: bool
    def __init__(self, *args, guid: UUID, name: str | None, **kwargs) -> None: ...

class UefiPE(UefiModuleMixin, PE): ...
class UefiTE(UefiModuleMixin, TE): ...
