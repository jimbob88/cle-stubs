from _typeshed import Incomplete
from cle.address_translator import AT as AT
from cle.backends.backend import register_backend as register_backend
from cle.backends.elf import ELF as ELF
from cle.patched_stream import PatchedStream as PatchedStream

ELF_HEADER: Incomplete
CGC_HEADER: Incomplete

class CGC(ELF):
    is_default: bool
    os: str
    execstack: bool
    def __init__(self, binary, binary_stream, *args, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
    supported_filetypes: Incomplete
