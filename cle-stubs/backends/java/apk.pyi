from .android_lifecycle import callback as callback
from .soot import Soot as Soot
from _typeshed import Incomplete
from cle.backends.backend import register_backend as register_backend
from pysoot.sootir.soot_method import SootMethod

PYAXMLPARSER_INSTALLED: bool
log: Incomplete
default_jni_archs: Incomplete

class Apk(Soot):
    is_default: bool
    components: Incomplete
    callbacks: Incomplete
    def __init__(self, apk_path, binary_stream, entry_point=None, entry_point_params=(), android_sdk=None, supported_jni_archs=None, jni_libs=None, jni_libs_ld_path=None, **options) -> None: ...
    def get_callbacks(self, class_name: str, callback_names: list[str]) -> list[SootMethod]: ...
    @staticmethod
    def is_compatible(stream): ...
