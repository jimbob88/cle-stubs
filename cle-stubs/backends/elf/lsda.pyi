from _typeshed import Incomplete

class ExceptionTableHeader:
    lp_start: Incomplete
    ttype_encoding: Incomplete
    ttype_offset: Incomplete
    call_site_encoding: Incomplete
    call_site_table_len: Incomplete
    def __init__(self, lp_start, ttype_encoding, ttype_offset, call_site_encoding, call_site_table_len) -> None: ...

class CallSiteEntry:
    cs_start: Incomplete
    cs_len: Incomplete
    cs_lp: Incomplete
    cs_action: Incomplete
    def __init__(self, cs_start, cs_len, cs_lp, cs_action) -> None: ...

class LSDAExceptionTable:
    address: Incomplete
    base_offset: Incomplete
    stream: Incomplete
    entry_structs: Incomplete
    def __init__(self, stream, bits, little_endian: bool = True) -> None: ...
    def parse_lsda(self, address, offset): ...
