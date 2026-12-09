from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptimizeRoutingFor(str, Enum):
    """Determines whether routes prioritize shortest travel time (FastestRoute) or shortest physical distance
    (ShortestRoute) when calculating reachable areas. Default value: FastestRoute"""

    FASTEST_ROUTE = "FastestRoute"
    SHORTEST_ROUTE = "ShortestRoute"

    __str__ = str.__str__


OptimizeRoutingForOrStr: TypeAlias = Annotated[OptimizeRoutingFor | str, open_enum_validator(OptimizeRoutingFor)]
