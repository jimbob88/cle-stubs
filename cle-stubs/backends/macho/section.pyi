from .segment import MachOSegment as MachOSegment
from _typeshed import Incomplete
from cle.backends.region import Section as Section

TYPE_MASK: int
ATTRIBUTES_MASK: int

class MachOSection(Section):
    filesize: Incomplete
    memsize: Incomplete
    segname: Incomplete
    sectname: Incomplete
    align: Incomplete
    reloff: Incomplete
    nreloc: Incomplete
    flags: Incomplete
    reserved1: Incomplete
    reserved2: Incomplete
    parent_segment: Incomplete
    def __init__(self, offset, vaddr, size, vsize, segname, sectname, align, reloff, nreloc, flags, r1, r2, parent_segment: MachOSegment | None = None) -> None: ...
    @property
    def type(self): ...
    @property
    def attributes(self): ...
    @property
    def is_readable(self): ...
    @property
    def is_writable(self): ...
    @property
    def is_executable(self): ...
    @property
    def only_contains_uninitialized_data(self): ...
