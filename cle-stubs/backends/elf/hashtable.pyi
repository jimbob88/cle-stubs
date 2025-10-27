from _typeshed import Incomplete

class ELFHashTable:
    symtab: Incomplete
    buckets: Incomplete
    chains: Incomplete
    def __init__(self, symtab, stream, offset, arch) -> None: ...
    def get(self, k): ...
    @staticmethod
    def elf_hash(key): ...

class GNUHashTable:
    symtab: Incomplete
    c: Incomplete
    bloom: Incomplete
    buckets: Incomplete
    hash_ptr: Incomplete
    stream: Incomplete
    def __init__(self, symtab, stream, offset, arch) -> None: ...
    def get(self, k): ...
    @staticmethod
    def gnu_hash(key): ...
