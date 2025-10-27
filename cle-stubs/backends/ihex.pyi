from .backend import Backend
from .region import Section
from _typeshed import Incomplete

__all__ = ['Hex']

class HexSection(Section):
    initialized: Incomplete
    readable: Incomplete
    writable: Incomplete
    executable: Incomplete
    def __init__(self, name, vaddr, size, initialized: bool = True, readable: bool = True, writable: bool = False, executable: bool = True) -> None: ...
    @property
    def is_readable(self): ...
    @property
    def is_writable(self): ...
    @property
    def is_executable(self): ...
    @property
    def only_contains_uninitialized_data(self) -> bool: ...

class Hex(Backend):
    is_default: bool
    @staticmethod
    def parse_record(line): ...
    @staticmethod
    def coalesce_regions(regions): ...
    os: str
    mapped_base: int
    regions: list[tuple[int, int]]
    def __init__(self, *args, ignore_missing_arch: bool = False, extra_regions: list[dict[str, int | bool]] = None, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
