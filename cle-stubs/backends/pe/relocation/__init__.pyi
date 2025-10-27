from .arm import relocation_table_arm as relocation_table_arm
from .generic import relocation_table_generic as relocation_table_generic
from .mips import relocation_table_mips as relocation_table_mips
from .riscv import relocation_table_riscv as relocation_table_riscv
from _typeshed import Incomplete

ALL_RELOCATIONS: Incomplete
log: Incomplete
complaint_log: Incomplete

def get_relocation(arch, r_type): ...
