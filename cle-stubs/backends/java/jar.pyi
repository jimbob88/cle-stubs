from .soot import Soot as Soot
from _typeshed import Incomplete
from cle.backends.backend import register_backend as register_backend

log: Incomplete

class Jar(Soot):
    is_default: bool
    manifest: Incomplete
    def __init__(self, jar_path, binary_stream, entry_point=None, entry_point_params=('java.lang.String[]',), jni_libs=None, jni_libs_ld_path=None, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
    def get_manifest(self, binary_path=None): ...
