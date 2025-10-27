from . import Backend as Backend, Section as Section, register_backend as register_backend
from _typeshed import Incomplete
from typing import NamedTuple

HEADER: Incomplete
SECTION_HEADER: Incomplete

class HeaderType(NamedTuple):
    signature: Incomplete
    machine: Incomplete
    number_of_sections: Incomplete
    subsystem: Incomplete
    stripped_size: Incomplete
    address_of_entry_point: Incomplete
    base_of_code: Incomplete
    image_base: Incomplete
    data_directory_0_virtual_address: Incomplete
    data_directory_0_size: Incomplete
    data_directory_1_virtual_address: Incomplete
    data_directory_1_size: Incomplete

class SectionHeaderType(NamedTuple):
    section_name: Incomplete
    physical_address_virtual_size: Incomplete
    virtual_address: Incomplete
    size_of_raw_data: Incomplete
    pointer_to_raw_data: Incomplete
    pointer_to_relocations: Incomplete
    pointer_to_line_numbers: Incomplete
    number_of_relocations: Incomplete
    number_of_line_numbers: Incomplete
    characteristics: Incomplete

ARCH_MAPPING: Incomplete

class TE(Backend):
    is_default: bool
    @classmethod
    def is_compatible(cls, stream): ...
    header: Incomplete
    section_headers: Incomplete
    linked_base: Incomplete
    pic: Incomplete
    def __init__(self, *args, **kwargs) -> None: ...
