from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptimizeSequencingFor(str, Enum):
    """Specifies the optimization criteria for the calculated sequence. Default value: FastestRoute."""

    FASTEST_ROUTE = "FastestRoute"
    SHORTEST_ROUTE = "ShortestRoute"

    __str__ = str.__str__


OptimizeSequencingForOrStr: TypeAlias = Annotated[
    OptimizeSequencingFor | str, open_enum_validator(OptimizeSequencingFor)
]
