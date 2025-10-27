import ctypes
import enum
from ctypes import Structure

FilePointer = int
FileOffset = int
MemoryPointer = int

class HelperStruct(Structure): ...

class DyldImportFormats(enum.IntEnum):
    DYLD_CHAINED_IMPORT = (1,)
    DYLD_CHAINED_IMPORT_ADDEND = (2,)
    DYLD_CHAINED_IMPORT_ADDEND64 = (3,)

class DyldChainedPtrFormats(enum.IntEnum):
    DYLD_CHAINED_PTR_ARM64E = 1
    DYLD_CHAINED_PTR_64 = 2
    DYLD_CHAINED_PTR_32 = 3
    DYLD_CHAINED_PTR_32_CACHE = 4
    DYLD_CHAINED_PTR_32_FIRMWARE = 5
    DYLD_CHAINED_PTR_64_OFFSET = 6
    DYLD_CHAINED_PTR_ARM64E_KERNEL = 7
    DYLD_CHAINED_PTR_64_KERNEL_CACHE = 8
    DYLD_CHAINED_PTR_ARM64E_USERLAND = 9
    DYLD_CHAINED_PTR_ARM64E_FIRMWARE = 10
    DYLD_CHAINED_PTR_X86_64_KERNEL_CACHE = 11
    DYLD_CHAINED_PTR_ARM64E_USERLAND24 = 12

class dyld_chained_ptr_arm64e_auth_rebase(HelperStruct): ...
class dyld_chained_ptr_arm64e_auth_bind(HelperStruct): ...
class dyld_chained_ptr_arm64e_rebase(HelperStruct): ...
class dyld_chained_ptr_arm64e_bind(HelperStruct): ...
class dyld_chained_ptr_arm64e_bind24(HelperStruct): ...
class dyld_chained_ptr_arm64e_auth_bind24(HelperStruct): ...

class Arm64e(ctypes.Union):
    authRebase: dyld_chained_ptr_arm64e_auth_rebase
    authBind: dyld_chained_ptr_arm64e_auth_bind
    rebase: dyld_chained_ptr_arm64e_rebase
    bind: dyld_chained_ptr_arm64e_bind
    bind24: dyld_chained_ptr_arm64e_bind24
    authBind24: dyld_chained_ptr_arm64e_auth_bind24
    @property
    def sign_extended_addend(self): ...
    @property
    def unpack_target(self): ...
    @staticmethod
    def check_valid_pointer_format(pointer_format: DyldChainedPtrFormats) -> bool: ...

class dyld_chained_ptr_64_rebase(HelperStruct):
    target: FilePointer | FileOffset
    high8: int
    next: int
    bind: int
    @property
    def unpackedTarget(self): ...

class dyld_chained_ptr_64_bind(HelperStruct):
    ordinal: int
    addend: int
    next: int
    bind: int

class Generic64(ctypes.Union):
    rebase: dyld_chained_ptr_64_rebase
    bind: dyld_chained_ptr_64_bind
    @staticmethod
    def check_valid_pointer_format(pointer_format: DyldChainedPtrFormats) -> bool: ...

class ChainedFixupPointerOnDisk(ctypes.Union):
    generic64: Generic64
    arm64e: Arm64e
    def isBind(self, pointer_format: DyldChainedPtrFormats) -> tuple[int, int] | None: ...
    def isRebase(self, pointer_format: DyldChainedPtrFormats, preferredLoadAddress: MemoryPointer) -> MemoryPointer | None: ...

class DyldImportStruct(HelperStruct):
    lib_ordinal: int
    weak_import: bool
    name_offset: FileOffset
    @staticmethod
    def get_struct(pointer: DyldImportFormats) -> type[DyldImportStruct]: ...

class dyld_chained_import(DyldImportStruct): ...

class dyld_chained_import_addend(DyldImportStruct):
    addend: int

class dyld_chained_import_addend64(DyldImportStruct):
    addend: int

class dyld_chained_fixups_header(HelperStruct):
    fixups_version: int
    starts_offset: FileOffset
    imports_offset: FileOffset
    symbols_offset: FileOffset
    imports_count: int
    imports_format: DyldImportFormats
    symbols_format: int

class dyld_chained_starts_in_image(ctypes.Structure):
    seg_count: int
    seg_info_offset: ctypes.Array

DYLD_CHAINED_PTR_START_NONE: int
DYLD_CHAINED_PTR_START_MULTI: int
DYLD_CHAINED_PTR_START_LAST: int

class dyld_chained_starts_in_segment(HelperStruct):
    page_size: int
    segment_offset: int
    max_valid_pointer: int
    page_count: int
    page_start: int
    @property
    def pointer_format(self) -> DyldChainedPtrFormats: ...

BIND_SPECIAL_DYLIB_WEAK_LOOKUP: int
