from .generic import GenericAbsoluteAddendReloc, GenericCopyReloc, GenericIRelativeReloc, GenericJumpslotReloc, GenericPCRelativeAddendReloc, GenericRelativeReloc, GenericTLSDoffsetReloc, GenericTLSModIdReloc, GenericTLSOffsetReloc, RelocGOTMixin, RelocTruncate32Mixin
from _typeshed import Incomplete

__all__ = ['relocation_table_amd64']

class R_X86_64_64(GenericAbsoluteAddendReloc): ...
class R_X86_64_COPY(GenericCopyReloc): ...
class R_X86_64_RELATIVE(GenericRelativeReloc): ...
class R_X86_64_IRELATIVE(GenericIRelativeReloc): ...
class R_X86_64_GLOB_DAT(GenericJumpslotReloc): ...
class R_X86_64_JUMP_SLOT(GenericJumpslotReloc): ...
class R_X86_64_DTPMOD64(GenericTLSModIdReloc): ...
class R_X86_64_DTPOFF64(GenericTLSDoffsetReloc): ...
class R_X86_64_TPOFF64(GenericTLSOffsetReloc): ...

class R_X86_64_PC32(RelocTruncate32Mixin, GenericPCRelativeAddendReloc):
    check_sign_extend: bool

class R_X86_64_32(RelocTruncate32Mixin, GenericAbsoluteAddendReloc):
    check_zero_extend: bool

class R_X86_64_32S(RelocTruncate32Mixin, GenericAbsoluteAddendReloc):
    check_sign_extend: bool

class R_X86_64_PLT32(RelocTruncate32Mixin, GenericPCRelativeAddendReloc):
    check_sign_extend: bool

class R_X86_64_GOTPCREL(RelocGOTMixin, RelocTruncate32Mixin, GenericPCRelativeAddendReloc):
    check_sign_extend: bool

class R_X86_64_GOTPCRELX(RelocGOTMixin, RelocTruncate32Mixin, GenericPCRelativeAddendReloc):
    check_sign_extend: bool

class R_X86_64_REX_GOTPCRELX(RelocGOTMixin, RelocTruncate32Mixin, GenericPCRelativeAddendReloc):
    check_sign_extend: bool

relocation_table_amd64: Incomplete
