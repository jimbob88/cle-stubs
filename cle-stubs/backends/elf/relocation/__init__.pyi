from .amd64 import relocation_table_amd64 as relocation_table_amd64
from .arm import relocation_table_arm as relocation_table_arm
from .arm64 import relocation_table_arm64 as relocation_table_arm64
from .i386 import relocation_table_i386 as relocation_table_i386
from .mips import relocation_table_mips as relocation_table_mips
from .ppc import relocation_table_ppc as relocation_table_ppc
from .ppc64 import relocation_table_ppc64 as relocation_table_ppc64
from .s390x import relocation_table_s390x as relocation_table_s390x
from .sparc import relocation_table_sparc as relocation_table_sparc
from _typeshed import Incomplete

ALL_RELOCATIONS: Incomplete
log: Incomplete
complaint_log: Incomplete

def get_relocation(arch, r_type): ...
