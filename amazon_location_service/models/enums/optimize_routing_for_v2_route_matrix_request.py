from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OptimizeRoutingForV2RouteMatrixRequest(str, Enum):
    """Controls the trade-off between finding the shortest travel time (FastestRoute) and the shortest distance
    (ShortestRoute) when calculating reachable areas. Default value: FastestRoute"""

    FASTEST_ROUTE = "FastestRoute"
    SHORTEST_ROUTE = "ShortestRoute"

    __str__ = str.__str__


OptimizeRoutingForV2RouteMatrixRequestOrStr: TypeAlias = Annotated[
    OptimizeRoutingForV2RouteMatrixRequest | str, open_enum_validator(OptimizeRoutingForV2RouteMatrixRequest)
]
