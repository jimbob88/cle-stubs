from .elf import ELF as ELF
from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.backends import register_backend as register_backend
from cle.backends.blob import Blob as Blob
from cle.backends.region import Segment as Segment
from cle.errors import CLECompatibilityError as CLECompatibilityError, CLEError as CLEError
from cle.memory import Clemory as Clemory

log: Incomplete

class ELFCore(ELF):
    is_default: bool
    filename_lookup: Incomplete
    auxv: Incomplete
    pr_fname: Incomplete
    def __init__(self, *args, executable=None, remote_file_mapping=None, remote_file_mapper=None, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
    @property
    def threads(self): ...
    def thread_registers(self, thread=None): ...

auxv_codes: Incomplete
