from .elfreloc import ELFReloc

__all__ = ['GenericTLSDoffsetReloc', 'GenericTLSOffsetReloc', 'GenericTLSDescriptorReloc', 'GenericTLSModIdReloc', 'GenericIRelativeReloc', 'GenericAbsoluteAddendReloc', 'GenericPCRelativeAddendReloc', 'GenericJumpslotReloc', 'GenericRelativeReloc', 'GenericAbsoluteReloc', 'GenericCopyReloc', 'MipsGlobalReloc', 'MipsLocalReloc', 'RelocTruncate32Mixin', 'RelocGOTMixin']

class GenericTLSDoffsetReloc(ELFReloc):
    @property
    def value(self): ...
    def resolve_symbol(self, solist, **kwargs): ...

class GenericTLSOffsetReloc(ELFReloc):
    AUTO_HANDLE_NONE: bool
    def relocate(self) -> None: ...

class GenericTLSDescriptorReloc(ELFReloc):
    RESOLVER_ADDR: int
    AUTO_HANDLE_NONE: bool
    def relocate(self) -> None: ...

class GenericTLSModIdReloc(ELFReloc):
    AUTO_HANDLE_NONE: bool
    def relocate(self) -> None: ...

class GenericIRelativeReloc(ELFReloc):
    AUTO_HANDLE_NONE: bool
    def relocate(self) -> None: ...

class GenericAbsoluteAddendReloc(ELFReloc):
    @property
    def value(self): ...

class GenericPCRelativeAddendReloc(ELFReloc):
    @property
    def value(self): ...

class GenericJumpslotReloc(ELFReloc):
    @property
    def value(self): ...

class GenericRelativeReloc(ELFReloc):
    AUTO_HANDLE_NONE: bool
    @property
    def value(self): ...

class GenericAbsoluteReloc(ELFReloc):
    @property
    def value(self): ...

class GenericCopyReloc(ELFReloc):
    def resolve_symbol(self, solist, **kwargs) -> None: ...
    def relocate(self): ...

class MipsGlobalReloc(GenericAbsoluteReloc): ...

class MipsLocalReloc(ELFReloc):
    AUTO_HANDLE_NONE: bool
    def resolve_symbol(self, solist, **kwargs) -> None: ...
    def relocate(self) -> None: ...

class RelocTruncate32Mixin:
    check_zero_extend: bool
    check_sign_extend: bool
    def relocate(self): ...

class RelocGOTMixin:
    def resolve(self, symbol, extern_object=None) -> None: ...
