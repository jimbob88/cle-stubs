from .pereloc import PEReloc
from _typeshed import Incomplete

__all__ = ['relocation_table_arm']

class IMAGE_REL_BASED_ARM_MOV32(PEReloc): ...
class IMAGE_REL_BASED_THUMB_MOV32(PEReloc): ...

relocation_table_arm: Incomplete
