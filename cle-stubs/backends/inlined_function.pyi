from dataclasses import dataclass, field

@dataclass
class InlinedFunction:
    name: str | None = ...
    ranges: list[tuple[int, int]] = field(default_factory=list)
    @property
    def low_pc(self): ...
    @property
    def high_pc(self): ...
