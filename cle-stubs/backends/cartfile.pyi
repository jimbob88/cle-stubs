from .backend import Backend as Backend, register_backend as register_backend
from _typeshed import Incomplete
from cle.errors import CLEError as CLEError, CLEInvalidEncryptionError as CLEInvalidEncryptionError, CLEInvalidFileFormatError as CLEInvalidFileFormatError

log: Incomplete

class CARTFile(Backend):
    is_default: bool
    is_outer: bool
    unpacked_name: Incomplete
    has_memory: bool
    force_main_object: Incomplete
    def __init__(self, binary, binary_stream, *args, arc4_key=None, **kwargs) -> None: ...
    @classmethod
    def is_compatible(cls, stream) -> bool: ...
    @staticmethod
    def get_unpacked_name(file_path: str) -> str: ...
