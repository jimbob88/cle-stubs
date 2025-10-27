from .backend import Backend

__all__ = ['SRec']

class SRec(Backend):
    is_default: bool
    @staticmethod
    def calc_checksum(data) -> None: ...
    @staticmethod
    def parse_record(line): ...
    @staticmethod
    def coalesce_regions(regions): ...
    os: str
    regions: list[tuple[int, int]]
    def __init__(self, *args, ignore_missing_arch: bool = False, **kwargs) -> None: ...
    @staticmethod
    def is_compatible(stream): ...
