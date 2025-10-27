from .elfreloc import ELFReloc
from .generic import GenericAbsoluteAddendReloc, GenericCopyReloc, GenericJumpslotReloc, GenericRelativeReloc, GenericTLSDoffsetReloc, GenericTLSModIdReloc, GenericTLSOffsetReloc
from _typeshed import Incomplete

__all__ = ['relocation_table_ppc']

class R_PPC_ADDR32(GenericAbsoluteAddendReloc): ...

class R_PPC_ADDR24(ELFReloc):
    @property
    def value(self): ...

class R_PPC_ADDR16(ELFReloc):
    @property
    def value(self): ...

class R_PPC_ADDR16_LO(ELFReloc):
    @property
    def value(self): ...
    def relocate(self): ...

class R_PPC_ADDR16_HI(ELFReloc):
    @property
    def value(self): ...
    def relocate(self): ...

class R_PPC_ADDR16_HA(ELFReloc):
    @property
    def value(self): ...
    def relocate(self): ...

class R_PPC_ADDR14(ELFReloc):
    @property
    def value(self): ...

class R_PPC_ADDR14_BRTAKEN(ELFReloc):
    @property
    def value(self): ...

class R_PPC_ADDR14_BRNTAKEN(ELFReloc):
    @property
    def value(self): ...

class R_PPC_REL24(ELFReloc):
    @property
    def value(self): ...

class R_PPC_REL14(ELFReloc):
    @property
    def value(self): ...

class R_PPC_REL14_BRTAKEN(ELFReloc):
    @property
    def value(self): ...

class R_PPC_REL14_BRNTAKEN(ELFReloc):
    @property
    def value(self): ...

class R_PPC_COPY(GenericCopyReloc): ...
class R_PPC_GLOB_DAT(GenericJumpslotReloc): ...

class R_PPC_JMP_SLOT(GenericJumpslotReloc):
    def relocate(self) -> None: ...

class R_PPC_RELATIVE(GenericRelativeReloc): ...

class R_PPC_UADDR32(ELFReloc):
    @property
    def value(self): ...

class R_PPC_UADDR16(ELFReloc):
    @property
    def value(self): ...

class R_PPC_REL32(ELFReloc):
    @property
    def value(self): ...

class R_PPC_SECTOFF(ELFReloc):
    @property
    def value(self): ...

class R_PPC_SECTOFF_LO(ELFReloc):
    @property
    def value(self): ...

class R_PPC_SECTOFF_HI(ELFReloc):
    @property
    def value(self): ...

class R_PPC_SECTOFF_HA(ELFReloc):
    @property
    def value(self): ...

class R_PPC_ADDR30(ELFReloc):
    @property
    def value(self): ...

class R_PPC_DTPMOD32(GenericTLSModIdReloc): ...
class R_PPC_DTPREL32(GenericTLSDoffsetReloc): ...
class R_PPC_TPREL32(GenericTLSOffsetReloc): ...

relocation_table_ppc: Incomplete
